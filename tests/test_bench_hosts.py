"""Tests for the toolkit bench-host setting adopted by this campaign."""
import csv
import importlib.util
import json
import os
import pathlib
import socket
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
FIXTURE = REPO_ROOT / "tests" / "fixtures" / "evo2_probe_argv.json"


def _load_script(relpath, name):
    path = REPO_ROOT / relpath
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    with mock.patch.object(sys, "argv", [str(path)]):
        spec.loader.exec_module(module)
    return module


class BenchHostTableTest(unittest.TestCase):
    def test_default_host_is_evo2_with_previous_route_and_work_root(self):
        from campaign_toolkit import hosts

        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("EVO2_SSH", None)
            host = hosts.resolve_host(None)
            self.assertEqual(host.name, "evo2")
            self.assertEqual(hosts.ssh_route(host), "evo2")
            self.assertEqual(host.hostname, "EVO-X2")
            self.assertEqual(hosts.work_dir(host, "tlinalg-benchmark"),
                             "$HOME/work/tlinalg-benchmark")
            self.assertEqual(hosts.display_work_dir(host, "tlinalg-benchmark"),
                             "~/work/tlinalg-benchmark")

    def test_submit_shim_exposes_the_toolkit_host_option(self):
        res = subprocess.run(
            [sys.executable, str(REPO_ROOT / "scripts" / "submit.py"), "--help"],
            check=False, capture_output=True, text=True,
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn("--host", res.stdout)
        self.assertIn("--ssh-route", res.stdout)


class ProbeSubmitHostTest(unittest.TestCase):
    def test_default_evo2_sbatch_argv_is_identical_to_recorded_output(self):
        recorded = json.loads(FIXTURE.read_text())
        files = {
            "conf": "data/probes/p431.1-conf-30abd4f3/scripts/submit.py",
            "conf_extra": "data/probes/p431.1-conf-30abd4f3/scripts/submit_extra.py",
            "conf_wake": "data/probes/p431.1-conf-30abd4f3/scripts/submit_wake.py",
            "154": "data/probes/p431.1-154-30abd4f3/scripts/submit.py",
        }
        for key, relpath in files.items():
            module = _load_script(relpath, f"probe_submit_{key}")
            module.configure(["--workdir", "<WORK>"])
            generated = []
            for name, script, args, tlimit, nice, deps in module.JOBS_SPEC:
                argv = module.base_cmd(name, tlimit, nice) + [str(script), *args]
                generated.append({"name": name, "argv": argv})
            self.assertEqual(generated, recorded[key], key)

    def test_probe_submit_accepts_host_workdir_and_checks_hostname(self):
        module = _load_script(
            "data/probes/p431.1-conf-30abd4f3/scripts/submit.py", "probe_submit_hostcheck")
        with mock.patch.object(socket, "gethostname", return_value="EVO-X2"):
            rest = module.configure([
                "--host", "evo2", "--workdir", "/tmp/probe-work",
                "--expected-hostname", "EVO-X2", "dry",
            ])
        self.assertEqual(rest, ["dry"])
        self.assertEqual(module.W, pathlib.Path("/tmp/probe-work"))
        self.assertEqual(module.SCRIPT, pathlib.Path("/tmp/probe-work/scripts/cell.sbatch"))
        with mock.patch.object(socket, "gethostname", return_value="EVO-X3"):
            with self.assertRaises(SystemExit) as ctx:
                module.configure([
                    "--host", "evo2", "--expected-hostname", "EVO-X2", "dry",
                ])
        self.assertIn("hostname mismatch", str(ctx.exception))


class CompareRunsHostTest(unittest.TestCase):
    def _write_run(self, path, hostname, samples="[1.0, 1.1]"):
        path.mkdir(parents=True, exist_ok=True)
        manifest = {
            "timing_policy": {"version": 2, "repetitions": 2},
            "host": {"hostname": hostname},
            "result_files": ["run0-test.csv"],
        }
        import yaml
        (path / "run.yaml").write_text(yaml.safe_dump(manifest, sort_keys=False))
        columns = [
            "regime", "family", "dtype", "m", "n", "batch", "row", "threads",
            "total_ms", "per_item_us", "status", "note", "samples_ms",
            "pool_threads", "vendor_threads",
        ]
        with (path / "run0-test.csv").open("w", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=columns)
            writer.writeheader()
            writer.writerow({
                "regime": "canary", "family": "eigh", "dtype": "f64",
                "m": "16", "n": "16", "batch": "1", "row": "faer-1lane",
                "threads": "1", "total_ms": "1.0", "per_item_us": "1000.0",
                "status": "ok", "note": "", "samples_ms": samples,
                "pool_threads": "1", "vendor_threads": "1",
            })

    def _compare(self, before, after):
        return subprocess.run(
            [sys.executable, str(REPO_ROOT / "scripts" / "compare_runs.py"),
             str(before), str(after)],
            cwd=str(REPO_ROOT), check=False, capture_output=True, text=True,
        )

    def test_different_hosts_are_refused_and_same_host_compares(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            before = root / "before"
            after = root / "after"
            self._write_run(before, "EVO-X2")
            self._write_run(after, "EVO-X3")
            res = self._compare(before, after)
            self.assertNotEqual(res.returncode, 0)
            self.assertIn("different hosts", res.stderr)
            self.assertIn("EVO-X2", res.stderr)
            self.assertIn("EVO-X3", res.stderr)
            self.assertNotIn("## Per cell", res.stdout)

            self._write_run(after, "EVO-X2")
            res = self._compare(before, after)
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertIn("## Per cell", res.stdout)


if __name__ == "__main__":
    unittest.main()
