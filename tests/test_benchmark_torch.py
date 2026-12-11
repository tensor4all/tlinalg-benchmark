"""Unit tests for `scripts/benchmark_torch.py` (functional/schema checks, no timing)."""
import csv
import json
import os
import pathlib
import statistics
import subprocess
import sys
import tempfile
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
RUNNER = REPO_ROOT / "scripts" / "benchmark_torch.py"

sys.path.insert(0, str(REPO_ROOT / "scripts"))
import benchmark_torch


def _run_cli(args, extra_env=None):
    env = dict(os.environ)
    env.pop("OMP_NUM_THREADS", None)
    env.pop("MKL_NUM_THREADS", None)
    if extra_env:
        env.update(extra_env)
    return subprocess.run(
        [sys.executable, str(RUNNER), *args],
        check=False, capture_output=True, text=True, env=env,
    )


class BenchmarkTorchTest(unittest.TestCase):
    def test_diagnostics_match_toolkit_reference(self):
        from campaign_toolkit import diagnostics as toolkit_diag

        values = [0.25, -1.5, 3.125, 0.0, 42.75, -0.001]
        # Compare standalone fallback directly against campaign_toolkit.diagnostics.
        total = sum(values)
        total_sq = sum(x * x for x in values)
        max_abs = max(abs(x) for x in values)
        weighted = sum(benchmark_torch._diag_weight(i) * x for i, x in enumerate(values))
        ref = toolkit_diag.diagnostics(values)
        self.assertEqual(total, ref["sum"])
        self.assertEqual(total_sq, ref["sum_sq"])
        self.assertEqual(max_abs, ref["max_abs"])
        self.assertEqual(weighted, ref["weighted"])
        self.assertEqual(benchmark_torch.compute_diagnostics(values), ref)

    def test_info_and_provider_json_record_torch_and_blas(self):
        res = _run_cli(["info", "--threads", "2"],
                       extra_env={"OMP_NUM_THREADS": "2", "MKL_NUM_THREADS": "2"})
        self.assertEqual(res.returncode, 0, res.stderr)
        fields = dict(line.split("=", 1) for line in res.stdout.splitlines() if "=" in line)
        self.assertEqual(fields["collector.name"], "torch")
        self.assertEqual(fields["torch.num_threads"], "2")
        self.assertEqual(fields["env.OMP_NUM_THREADS"], "2")
        self.assertEqual(fields["env.MKL_NUM_THREADS"], "2")
        self.assertTrue(fields["torch.version"])
        self.assertTrue(fields["torch.blas"])

        with tempfile.TemporaryDirectory() as tmp:
            out = pathlib.Path(tmp) / "torch-provider.json"
            res = _run_cli(["provider-json", "--out", str(out)])
            self.assertEqual(res.returncode, 0, res.stderr)
            entries = json.loads(out.read_text())
            self.assertEqual(len(entries), 1)
            entry = entries[0]
            self.assertEqual(entry["name"], "torch")
            self.assertTrue(entry["version"])
            self.assertTrue(entry["commit"])
            self.assertIn("bundled BLAS=", entry["note"])

    def test_refuses_mismatched_thread_env(self):
        res = _run_cli(["info", "--threads", "2"],
                       extra_env={"OMP_NUM_THREADS": "4", "MKL_NUM_THREADS": "2"})
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("OMP_NUM_THREADS", res.stderr)

    def test_verify_all_declared_families_square_and_rectangular(self):
        with tempfile.TemporaryDirectory() as tmp:
            csv_sq = pathlib.Path(tmp) / "verify-sq.csv"
            res = _run_cli([
                "verify",
                "--threads", "1",
                "--n", "4",
                "--batch", "2",
                "--dtype", "f64,c64",
                "--family", ",".join(benchmark_torch.ALL_FAMILIES),
                "--regime", "batch-small",
                "--rows", "torch",
                "--csv", str(csv_sq),
            ], extra_env={"OMP_NUM_THREADS": "1", "MKL_NUM_THREADS": "1",
                          "BENCH_FULL_TENSOR_BELOW": "100"})
            self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
            self.assertIn("all comparisons within tolerance", res.stdout)

            with csv_sq.open(newline="") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(len(rows), len(benchmark_torch.ALL_FAMILIES) * 2)
            by_key = {(r["family"], r["dtype"]): r for r in rows}
            for fam in benchmark_torch.SUPPORTED_FAMILIES:
                for dt in ("f64", "c64"):
                    row = by_key[(fam, dt)]
                    self.assertEqual(row["status"], "ok")
                    self.assertEqual(row["pool_threads"], "1")
                    self.assertEqual(row["vendor_threads"], "1")
                    for col in ("sum", "sum_sq", "max_abs", "weighted"):
                        self.assertTrue(row[col], f"missing diagnostic {col} for {fam}/{dt}")
                    if int(row["output_elements"]) < 100:
                        self.assertTrue((csv_sq.parent / row["tensor_file"]).is_file())
            for fam, reason in benchmark_torch.DECLARED_SKIP_FAMILIES.items():
                for dt in ("f64", "c64"):
                    row = by_key[(fam, dt)]
                    self.assertEqual(row["status"], "skipped")
                    self.assertIn(reason, row["note"])
                    self.assertEqual(row["sum"], "")

            # Rectangular check: qr/svd_thin ok, rank_revealing_qr declared skipped.
            csv_rect = pathlib.Path(tmp) / "verify-rect.csv"
            res_rect = _run_cli([
                "verify",
                "--threads", "1",
                "--n", "6x4",
                "--batch", "2",
                "--dtype", "f64",
                "--family", "qr,svd_thin,rank_revealing_qr",
                "--regime", "canary-rectangular",
                "--rows", "torch",
                "--csv", str(csv_rect),
            ], extra_env={"OMP_NUM_THREADS": "1", "MKL_NUM_THREADS": "1"})
            self.assertEqual(res_rect.returncode, 0, res_rect.stdout + res_rect.stderr)
            with csv_rect.open(newline="") as handle:
                rrows = {r["family"]: r for r in csv.DictReader(handle)}
            self.assertEqual(rrows["qr"]["status"], "ok")
            self.assertEqual(rrows["svd_thin"]["status"], "ok")
            self.assertEqual(rrows["rank_revealing_qr"]["status"], "skipped")

    def test_run_emits_harness_csv_schema_and_declared_skips(self):
        with tempfile.TemporaryDirectory() as tmp:
            csv_out = pathlib.Path(tmp) / "run0-batch-small-1t.csv"
            res = _run_cli([
                "run",
                "--threads", "1",
                "--n", "4",
                "--batch", "2",
                "--dtype", "f64",
                "--family", "cholesky,full_piv_lu,rank_revealing_qr",
                "--regime", "batch-small",
                "--rows", "torch",
                "--reps", "2",
                "--prime-ms", "1",
                "--statistic", "median",
                "--csv", str(csv_out),
            ], extra_env={"OMP_NUM_THREADS": "1", "MKL_NUM_THREADS": "1"})
            self.assertEqual(res.returncode, 0, res.stderr)
            with csv_out.open(newline="") as handle:
                reader = csv.DictReader(handle)
                self.assertEqual(reader.fieldnames, benchmark_torch.TIMING_CSV_COLUMNS)
                rows = {r["family"]: r for r in reader}
            chol = rows["cholesky"]
            self.assertEqual(chol["status"], "ok")
            self.assertEqual(chol["pool_threads"], "1")
            self.assertEqual(chol["vendor_threads"], "1")
            vals = json.loads(chol["samples_ms"])
            self.assertEqual(len(vals), 2)
            med = statistics.median(vals)
            self.assertAlmostEqual(float(chol["total_ms"]), med, delta=1e-6)
            self.assertAlmostEqual(float(chol["per_item_us"]), med * 1000.0 / 2, delta=1e-6)
            for fam, reason in (("full_piv_lu", benchmark_torch.DECLARED_SKIP_FAMILIES["full_piv_lu"]),
                                ("rank_revealing_qr", benchmark_torch.DECLARED_SKIP_FAMILIES["rank_revealing_qr"])):
                self.assertEqual(rows[fam]["status"], "skipped")
                self.assertEqual(rows[fam]["samples_ms"], "")
                self.assertIn(reason, rows[fam]["note"])


if __name__ == "__main__":
    unittest.main()
