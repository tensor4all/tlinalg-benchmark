#!/usr/bin/env python3
"""Extract per-row probe table (rows.tsv) and before/after summary from p242.1 evo2 runs.

Reads validated `record_run.py` outputs staged under `~/work/p242.1-tlinalg-156-evo2/out/`
(each cell directory contains `data/results/.../<run>/`, `guard-pre.json`, `guard-post.json`,
and `scontrol.txt`).

Every row written to `rows.tsv` carries the full 40-hex revision first, plus host, nproc,
and MEASURED MHz computed strictly from the cell's `*.freq.csv` sidecars (never the cap).
Fails closed if any guard failed, revision mismatches, or frequency samples are missing.
"""
from __future__ import annotations

import argparse
import csv
import json
import pathlib
import re
import statistics
import sys
from collections import defaultdict

import yaml

BEFORE_SHA = "4500603c5754f4925418c9f31630efd056b4131d"
AFTER_SHA = "6474e64553929b3d8299e84f449d81c3bcf17dd4"
IDLE_FLOOR_KHZ = 2_000_000

ROW_FIELDS = [
    "revision",
    "arm",
    "cell",
    "suite",
    "vendor",
    "slurm_job_id",
    "host",
    "nproc",
    "measured_mhz_min",
    "measured_mhz_median",
    "measured_mhz_mean",
    "measured_mhz_max",
    "active_mhz_min",
    "active_mhz_median",
    "active_mhz_max",
    "freq_samples",
    "active_samples",
    "freq_source",
    "cpus_measured",
    "cpus_observer",
    "regime",
    "family",
    "dtype",
    "m",
    "n",
    "batch",
    "row",
    "threads",
    "aa_round",
    "total_ms",
    "per_item_us",
    "status",
    "pool_threads",
    "vendor_threads",
]


def parse_scontrol(path: pathlib.Path) -> dict[str, str]:
    text = path.read_text()
    out: dict[str, str] = {}
    for key in ("JobId", "JobName", "Partition", "JobState", "RunTime", "TimeLimit", "StartTime", "EndTime", "ExitCode"):
        m = re.search(rf"\b{key}=(\S+)", text)
        if m:
            out[key] = m.group(1)
    return out


def parse_freq_csv(path: pathlib.Path) -> dict[str, object]:
    if not path.exists():
        raise SystemExit(f"FAIL-CLOSED: missing frequency sidecar {path}")
    all_khz: list[float] = []
    with path.open(newline="") as f:
        reader = csv.DictReader(f)
        for rec in reader:
            raw = (rec.get("freq_khz") or "").strip()
            if raw:
                all_khz.append(float(raw))
    if not all_khz:
        raise SystemExit(f"FAIL-CLOSED: no measured freq_khz samples in {path}")
    active_khz = [v for v in all_khz if v > IDLE_FLOOR_KHZ]
    to_mhz = lambda xs: [round(v / 1000.0, 2) for v in xs]
    all_mhz = to_mhz(all_khz)
    act_mhz = to_mhz(active_khz)
    return {
        "measured_mhz_min": round(min(all_mhz), 2),
        "measured_mhz_median": round(statistics.median(all_mhz), 2),
        "measured_mhz_mean": round(statistics.mean(all_mhz), 2),
        "measured_mhz_max": round(max(all_mhz), 2),
        "active_mhz_min": round(min(act_mhz), 2) if act_mhz else "",
        "active_mhz_median": round(statistics.median(act_mhz), 2) if act_mhz else "",
        "active_mhz_max": round(max(act_mhz), 2) if act_mhz else "",
        "freq_samples": len(all_khz),
        "active_samples": len(active_khz),
    }


def find_run_dir(cell_dir: pathlib.Path) -> pathlib.Path:
    manifests = list(cell_dir.glob("data/results/*/*/*/run.yaml"))
    if len(manifests) != 1:
        raise SystemExit(f"FAIL-CLOSED: expected 1 run.yaml under {cell_dir}, found {len(manifests)}")
    return manifests[0].parent


def load_cell(cell_dir: pathlib.Path) -> tuple[dict[str, object], list[dict[str, object]]]:
    name = cell_dir.name
    m = re.match(r"^(scaling|competition-openblas|competition-mkl)-(before|after)-job(\d+)$", name)
    if not m:
        raise SystemExit(f"unexpected cell dir name: {name}")
    cell_kind, arm, job_id = m.group(1), m.group(2), m.group(3)
    expected_sha = BEFORE_SHA if arm == "before" else AFTER_SHA

    for phase in ("pre", "post"):
        gp = cell_dir / f"guard-{phase}.json"
        if not gp.exists():
            raise SystemExit(f"FAIL-CLOSED: missing {gp}")
        gdoc = json.loads(gp.read_text())
        if not gdoc.get("passed"):
            raise SystemExit(f"FAIL-CLOSED: {name} guard-{phase} failed: {gdoc.get('fail_reason')}")

    sc = parse_scontrol(cell_dir / "scontrol.txt") if (cell_dir / "scontrol.txt").exists() else {}
    run_dir = find_run_dir(cell_dir)
    manifest = yaml.safe_load((run_dir / "run.yaml").read_text())

    rev = manifest["library"]["commit"]
    if rev != expected_sha:
        raise SystemExit(f"FAIL-CLOSED: {name} commit {rev} != expected {expected_sha}")
    if manifest["library"].get("dirty"):
        raise SystemExit(f"FAIL-CLOSED: {name} library checkout is dirty")

    host = manifest["host"]["hostname"]
    nproc = int(manifest["host"]["logical_cpus"])
    suite = manifest["suite_id"]
    vendor = (manifest.get("vendor") or {}).get("name") or "none"
    freq_source = (manifest.get("threads", {}).get("frequency") or {}).get("source") or "unknown"
    cpu_sets = manifest.get("threads", {}).get("cpu_sets") or {}
    observer_affinity = (manifest.get("threads", {}).get("observer") or {}).get("affinity") or "8-15"

    rows: list[dict[str, object]] = []
    cell_all_mhz: list[float] = []
    cell_act_mhz: list[float] = []

    for csv_path in sorted(run_dir.glob("run*-*t.csv")):
        cm = re.match(r"^run(\d+)-(.+)-(\d+)t\.csv$", csv_path.name)
        if not cm:
            continue
        aa_round = int(cm.group(1))
        freq_stats = parse_freq_csv(csv_path.with_suffix(".freq.csv"))
        with csv_path.with_suffix(".freq.csv").open(newline="") as ff:
            for frec in csv.DictReader(ff):
                raw = (frec.get("freq_khz") or "").strip()
                if raw:
                    val = float(raw) / 1000.0
                    cell_all_mhz.append(val)
                    if float(raw) > IDLE_FLOOR_KHZ:
                        cell_act_mhz.append(val)

        with csv_path.open(newline="") as f:
            for rec in csv.DictReader(f):
                threads = rec["threads"]
                rows.append({
                    "revision": rev,
                    "arm": arm,
                    "cell": cell_kind,
                    "suite": suite,
                    "vendor": vendor,
                    "slurm_job_id": job_id,
                    "host": host,
                    "nproc": nproc,
                    **freq_stats,
                    "freq_source": freq_source,
                    "cpus_measured": cpu_sets.get(str(threads), ""),
                    "cpus_observer": observer_affinity,
                    "regime": rec["regime"],
                    "family": rec["family"],
                    "dtype": rec["dtype"],
                    "m": rec["m"],
                    "n": rec["n"],
                    "batch": rec["batch"],
                    "row": rec["row"],
                    "threads": threads,
                    "aa_round": aa_round,
                    "total_ms": rec["total_ms"],
                    "per_item_us": rec["per_item_us"],
                    "status": rec["status"],
                    "pool_threads": rec["pool_threads"],
                    "vendor_threads": rec["vendor_threads"],
                })

    if not rows:
        raise SystemExit(f"FAIL-CLOSED: no timing rows extracted from {run_dir}")

    meta = {
        "name": name,
        "cell": cell_kind,
        "arm": arm,
        "revision": rev,
        "suite": suite,
        "vendor": vendor,
        "slurm_job_id": job_id,
        "partition": sc.get("Partition", "perf"),
        "runtime": sc.get("RunTime", ""),
        "timelimit": sc.get("TimeLimit", ""),
        "host": host,
        "nproc": nproc,
        "measured_mhz_min": round(min(cell_all_mhz), 2),
        "measured_mhz_median": round(statistics.median(cell_all_mhz), 2),
        "measured_mhz_mean": round(statistics.mean(cell_all_mhz), 2),
        "measured_mhz_max": round(max(cell_all_mhz), 2),
        "active_mhz_min": round(min(cell_act_mhz), 2) if cell_act_mhz else None,
        "active_mhz_median": round(statistics.median(cell_act_mhz), 2) if cell_act_mhz else None,
        "active_mhz_max": round(max(cell_act_mhz), 2) if cell_act_mhz else None,
        "row_count": len(rows),
        "run_dir": str(run_dir),
    }
    return meta, rows


def build_comparison_md(metas: list[dict[str, object]], rows: list[dict[str, object]]) -> str:
    grouped: dict[tuple[str, str, str, str, str, str, str, str], dict[str, list[float]]] = defaultdict(
        lambda: {"before": [], "after": []}
    )
    for r in rows:
        if r["status"] != "ok":
            continue
        key = (
            str(r["cell"]),
            str(r["regime"]),
            str(r["family"]),
            str(r["dtype"]),
            f"{r['m']}x{r['n']}",
            str(r["batch"]),
            str(r["row"]),
            str(r["threads"]),
        )
        grouped[key][str(r["arm"])].append(float(r["total_ms"]))

    lines = [
        "# `p242.1` Before/After Comparison (`tensor4all/tlinalg-rs#156`)",
        "",
        f"- `before`: `{BEFORE_SHA}`",
        f"- `after`: `{AFTER_SHA}`",
        "",
        "## Cell Summary (Measured MHz from `*.freq.csv`)",
        "",
        "| Revision (40-hex) | Arm | Cell | Job ID | Partition | Host | nproc | Walltime | Measured MHz (min/med/max) | Active MHz (min/med/max) | Rows |",
        "|---|---|---|---:|---|---|---:|---|---|---|---:|",
    ]
    for m in metas:
        act = (
            f"{m['active_mhz_min']} / {m['active_mhz_median']} / {m['active_mhz_max']}"
            if m["active_mhz_median"] is not None
            else "n/a"
        )
        lines.append(
            f"| `{m['revision']}` | `{m['arm']}` | `{m['cell']}` | `{m['slurm_job_id']}` "
            f"| `{m['partition']}` | `{m['host']}` | {m['nproc']} | `{m['runtime']}` "
            f"| {m['measured_mhz_min']} / {m['measured_mhz_median']} / {m['measured_mhz_max']} "
            f"| {act} | {m['row_count']} |"
        )

    lines += [
        "",
        "## Before vs After Medians (ms, median across AA rounds)",
        "",
        "| Cell | Regime | Family | Dtype | Shape | Batch | Row | T | Before (ms) | After (ms) | Speedup (before/after) |",
        "|---|---|---|---|---|---:|---|---:|---:|---:|---:|",
    ]
    for key in sorted(grouped):
        b_vals = grouped[key]["before"]
        a_vals = grouped[key]["after"]
        if not b_vals or not a_vals:
            continue
        b_med = statistics.median(b_vals)
        a_med = statistics.median(a_vals)
        speedup = b_med / a_med if a_med > 0 else 0.0
        cell, regime, family, dtype, shape, batch, row, threads = key
        lines.append(
            f"| `{cell}` | `{regime}` | `{family}` | `{dtype}` | `{shape}` | {batch} "
            f"| `{row}` | {threads} | {b_med:.6f} | {a_med:.6f} | {speedup:.3f}x |"
        )
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-root", required=True, type=pathlib.Path, help="evo2 out/ directory containing *-job*/ subdirs")
    ap.add_argument("--dest-dir", required=True, type=pathlib.Path, help="destination directory for rows.tsv and comparison.md")
    args = ap.parse_args()

    cell_dirs = sorted(
        p for p in args.out_root.iterdir()
        if p.is_dir() and re.match(r"^(scaling|competition-openblas|competition-mkl)-(before|after)-job\d+$", p.name)
    )
    if not cell_dirs:
        raise SystemExit(f"no matching cell directories under {args.out_root}")

    metas: list[dict[str, object]] = []
    all_rows: list[dict[str, object]] = []
    for cd in cell_dirs:
        meta, rows = load_cell(cd)
        metas.append(meta)
        all_rows.extend(rows)

    args.dest_dir.mkdir(parents=True, exist_ok=True)
    tsv_path = args.dest_dir / "rows.tsv"
    with tsv_path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=ROW_FIELDS, delimiter="\t")
        writer.writeheader()
        writer.writerows(all_rows)

    (args.dest_dir / "cells.json").write_text(json.dumps(metas, indent=2) + "\n")
    (args.dest_dir / "comparison.md").write_text(build_comparison_md(metas, all_rows))
    print(f"wrote {len(all_rows)} rows across {len(metas)} cells to {tsv_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
