#!/usr/bin/env python3
"""Extract verified per-row probe table (rows.tsv), cells.json, and README.md for p217.4.

Reads raw exclusive Slurm cell artifacts copied from `evo2:~/work/p217.4/out/` and
`evo2:~/work/p217.4/meta/build.json`.

Every row written to `rows.tsv` puts the full 40-hex revision first, followed by
host (`evo2`), nproc, measured MHz (from active `freq.csv` samples, never the 3000 MHz cap),
threads, dtype, shape, approach, metric (`whole` / `panel`), all 5 per-repeat times, and median.
Fails closed if any accepted cell has missing frequency evidence, revision mismatch, or failed guards.
"""
from __future__ import annotations

import argparse
import csv
import json
import pathlib
import re
import statistics

TARGET_SHA = "7bbdcb7f9c53bb1e8de46b1a9dfa98b499f45c16"
CONTROL_SHA = "5076ababa459e035bd5e35bde6c07a1ae0c6f977"
IDLE_FLOOR_KHZ = 2_000_000

ROW_FIELDS = [
    "revision",
    "control_pin",
    "host",
    "hostname",
    "nproc",
    "measured_mhz_min",
    "measured_mhz_median",
    "measured_mhz_mean",
    "measured_mhz_max",
    "active_mhz_min",
    "active_mhz_median",
    "active_mhz_mean",
    "active_mhz_max",
    "freq_samples",
    "active_samples",
    "freq_source",
    "slurm_job_id",
    "cpus_measured",
    "cpus_observer",
    "threads",
    "observed_degree",
    "dtype",
    "shape",
    "approach",
    "metric",
    "blocks",
    "rep1_ms",
    "rep2_ms",
    "rep3_ms",
    "rep4_ms",
    "rep5_ms",
    "median_ms",
    "min_ms",
    "max_ms",
    "median_us_per_block",
    "residual",
    "orthogonality",
    "bits_sha256",
    "status",
    "refused_reason",
]


def parse_scontrol(path: pathlib.Path) -> dict[str, str]:
    if not path.exists():
        return {}
    text = path.read_text()
    out: dict[str, str] = {}
    for key in ("JobId", "JobName", "Partition", "JobState", "RunTime", "TimeLimit", "StartTime", "EndTime", "ExitCode"):
        m = re.search(rf"\b{key}=(\S+)", text)
        if m:
            out[key] = m.group(1)
    return out


def parse_freq_csv(path: pathlib.Path) -> dict[str, object]:
    if not path.exists():
        return {"freq_samples": 0, "active_samples": 0}
    all_khz: list[float] = []
    with path.open(newline="") as f:
        for rec in csv.DictReader(f):
            raw = (rec.get("freq_khz") or "").strip()
            if raw:
                all_khz.append(float(raw))
    if not all_khz:
        return {"freq_samples": 0, "active_samples": 0}
    active_khz = [v for v in all_khz if v > IDLE_FLOOR_KHZ]
    all_mhz = [v / 1000.0 for v in all_khz]
    act_mhz = [v / 1000.0 for v in active_khz]
    return {
        "freq_samples": len(all_khz),
        "active_samples": len(active_khz),
        "measured_mhz_min": round(min(all_mhz), 2),
        "measured_mhz_median": round(statistics.median(all_mhz), 2),
        "measured_mhz_mean": round(statistics.mean(all_mhz), 2),
        "measured_mhz_max": round(max(all_mhz), 2),
        "active_mhz_min": round(min(act_mhz), 2) if act_mhz else "",
        "active_mhz_median": round(statistics.median(act_mhz), 2) if act_mhz else "",
        "active_mhz_mean": round(statistics.mean(act_mhz), 2) if act_mhz else "",
        "active_mhz_max": round(max(act_mhz), 2) if act_mhz else "",
    }


def ns_to_ms(ns: int) -> str:
    return f"{ns / 1_000_000.0:.6f}"


def load_cell(cell_dir: pathlib.Path) -> tuple[dict[str, object], list[dict[str, object]]]:
    m = re.match(r"^t(\d+)-(control|recursive)-job(\d+)$", cell_dir.name)
    if not m:
        raise SystemExit(f"unexpected cell dir name: {cell_dir.name}")
    threads_dir, approach_dir, job_id = int(m.group(1)), m.group(2), m.group(3)

    sc = parse_scontrol(cell_dir / "scontrol.txt")
    cell_json = cell_dir / "cell.json"
    if not cell_json.exists():
        meta = {
            "name": cell_dir.name,
            "slurm_job_id": job_id,
            "threads": threads_dir,
            "approach": approach_dir,
            "accepted": False,
            "refused_reason": "missing cell.json",
            "scontrol": sc,
        }
        return meta, []

    doc = json.loads(cell_json.read_text())
    guard_reasons: list[str] = []
    for phase in ("pre", "post"):
        gp = cell_dir / f"guard-{phase}.json"
        if not gp.exists():
            guard_reasons.append(f"missing guard-{phase}.json")
            continue
        gdoc = json.loads(gp.read_text())
        if not gdoc.get("passed"):
            guard_reasons.append(f"guard-{phase} failed: {gdoc.get('fail_reason')}")

    if doc.get("revision") != TARGET_SHA:
        guard_reasons.append(f"revision {doc.get('revision')} != {TARGET_SHA}")
    if doc.get("control_pin") != CONTROL_SHA:
        guard_reasons.append(f"control_pin {doc.get('control_pin')} != {CONTROL_SHA}")

    freq_stats = parse_freq_csv(cell_dir / "freq.csv")
    if freq_stats.get("freq_samples", 0) == 0:
        guard_reasons.append("unmeasured frequency (0 samples in freq.csv)")

    accepted = bool(doc.get("accepted")) and not guard_reasons
    reasons = [r for r in [doc.get("refused_reason"), *guard_reasons] if r]
    refused_reason = "; ".join(reasons) if reasons else ""

    rows: list[dict[str, object]] = []
    for metric in ("whole", "panel"):
        samples = (doc.get("samples") or {}).get(metric) or []
        summary = (doc.get("summaries") or {}).get(metric) or {}
        accuracy = doc.get("accuracy") or {}
        if len(samples) != 5 or not summary:
            continue
        ordered = sorted(samples, key=lambda x: x["rep"])
        med_ns = int(summary["median_ns"])
        blocks = int(summary.get("blocks", 0))
        med_us_per_block = f"{(med_ns / blocks) / 1000.0:.3f}" if blocks > 0 else "0"
        rows.append({
            "revision": doc["revision"],
            "control_pin": doc["control_pin"],
            "host": "evo2",
            "hostname": doc["host"],
            "nproc": doc["nproc"],
            "measured_mhz_min": freq_stats.get("measured_mhz_min", ""),
            "measured_mhz_median": freq_stats.get("measured_mhz_median", ""),
            "measured_mhz_mean": freq_stats.get("measured_mhz_mean", ""),
            "measured_mhz_max": freq_stats.get("measured_mhz_max", ""),
            "active_mhz_min": freq_stats.get("active_mhz_min", ""),
            "active_mhz_median": freq_stats.get("active_mhz_median", ""),
            "active_mhz_mean": freq_stats.get("active_mhz_mean", ""),
            "active_mhz_max": freq_stats.get("active_mhz_max", ""),
            "freq_samples": freq_stats.get("freq_samples", 0),
            "active_samples": freq_stats.get("active_samples", 0),
            "freq_source": doc.get("freq_source", ""),
            "slurm_job_id": job_id,
            "cpus_measured": doc["cpus_measured"],
            "cpus_observer": doc["cpus_observer"],
            "threads": doc["threads"],
            "observed_degree": summary.get("degree", ""),
            "dtype": doc["dtype"],
            "shape": doc["shape"],
            "approach": doc["approach"],
            "metric": metric,
            "blocks": blocks,
            "rep1_ms": ns_to_ms(int(ordered[0]["ns"])),
            "rep2_ms": ns_to_ms(int(ordered[1]["ns"])),
            "rep3_ms": ns_to_ms(int(ordered[2]["ns"])),
            "rep4_ms": ns_to_ms(int(ordered[3]["ns"])),
            "rep5_ms": ns_to_ms(int(ordered[4]["ns"])),
            "median_ms": ns_to_ms(med_ns),
            "min_ms": ns_to_ms(int(summary["min_ns"])),
            "max_ms": ns_to_ms(int(summary["max_ns"])),
            "median_us_per_block": med_us_per_block,
            "residual": f"{accuracy['residual']:.3e}" if "residual" in accuracy else "",
            "orthogonality": f"{accuracy['orthogonality']:.3e}" if "orthogonality" in accuracy else "",
            "bits_sha256": doc.get("bits_sha256", ""),
            "status": "accepted" if accepted else "refused",
            "refused_reason": refused_reason,
        })

    meta = {
        "name": cell_dir.name,
        "slurm_job_id": job_id,
        "revision": doc["revision"],
        "control_pin": doc["control_pin"],
        "host": "evo2",
        "hostname": doc["host"],
        "nproc": doc["nproc"],
        "threads": doc["threads"],
        "approach": doc["approach"],
        "cpus_measured": doc["cpus_measured"],
        "cpus_observer": doc["cpus_observer"],
        "accepted": accepted,
        "refused_reason": refused_reason or None,
        "freq": freq_stats,
        "freq_source": doc.get("freq_source"),
        "accuracy": doc.get("accuracy"),
        "bits_sha256": doc.get("bits_sha256"),
        "runtime": sc.get("RunTime", ""),
        "partition": sc.get("Partition", "perf"),
    }
    return meta, rows


def build_readme(
    build_doc: dict[str, object],
    metas: list[dict[str, object]],
    rows: list[dict[str, object]],
    jobs_rows: list[dict[str, str]],
) -> str:
    # Check bit identity across thread counts per approach
    bits_by_approach: dict[str, dict[int, str]] = {"control": {}, "recursive": {}}
    for m in metas:
        if m.get("accepted") and m.get("bits_sha256"):
            bits_by_approach[str(m["approach"])][int(m["threads"])] = str(m["bits_sha256"])

    by_key = {(r["metric"], int(r["threads"]), r["approach"]): r for r in rows}

    lines = [
        "# `p217.4` Probe: `tensor4all/tlinalg-rs#143` Recursive Householder Panel on `evo2`",
        "",
        "Refs tensor4all/tlinalg-rs#143",
        f"Control pin: `{CONTROL_SHA}` (`7bbdcb7f9c53bb1e8de46b1a9dfa98b499f45c16^1 == {CONTROL_SHA}`; `HH143_APPROACH=control` runs the existing panel from `5076abab` inside the same binary).",
        "",
        "## Driver & Provenance",
        "",
        "- **Target revision (full 40-hex):** `7bbdcb7f9c53bb1e8de46b1a9dfa98b499f45c16` (`perf/143-householder-recursive-panel`)",
        f"- **Control pin (full 40-hex):** `{CONTROL_SHA}` (`main`, `tlinalg 0.17.1`)",
        "- **Driver invocation source:** Derived directly from `7bbdcb7f9c53bb1e8de46b1a9dfa98b499f45c16`'s `benchmarks/issue143/README.md` and `crates/tlinalg/src/householder/issue143.rs` (`householder::issue143::benchmark`), because `evo-w12`'s report was not pasted into this job thread.",
        "- **Build isolation:** Built once in exclusive Slurm job `" + str(build_doc.get("slurm_job_id", "")) + "` (`cargo test --release -p tlinalg --lib --no-run`, `RUSTC_WRAPPER=\"\"`, `" + str(build_doc.get("rustc", "")) + "`); measurement jobs invoke the compiled test binary directly under `benchmarks/scripts/pinned.sh` (b1 boundary protocol) with zero builds on the login node or during timing.",
        "- **Host:** `evo2` (`EVO-X2`, AMD Ryzen AI MAX+ 395, 16 physical / 16 logical CPUs, SMT off, `nproc=16`, `boost=0`, `scaling_governor=performance`, `scaling_max_freq=3000000 kHz`, two L3 domains `0-7` and `8-15`).",
        "- **Raw artifacts on `evo2`:** `evo2:~/work/p217.4/`",
        "- **Cell mapping:** 4 thread counts (`1, 4, 8, 11`) × 2 approaches (`control`, `recursive`) = 8 exclusive Slurm measurement jobs (`--dependency=afterany:<prev>`), each running both the `whole` and `panel` passes (5 repeats after warmup each) in `householder::issue143::benchmark` → **16 `(approach, threads, metric)` rows** in [`rows.tsv`](rows.tsv).",
        "",
        "## Summary Table (4096x256 `c64`, 5 repeats each, medians in ms)",
        "",
        "| Revision (40-hex) | Host | nproc | Measured MHz (act med) | Threads | Dtype | Shape | Approach | Metric | Rep 1..5 (ms) | Median (ms) | Status |",
        "|---|---|---:|---:|---:|---|---|---|---|---|---:|---|",
    ]

    for metric in ("panel", "whole"):
        for t in (1, 4, 8, 11):
            for approach in ("control", "recursive"):
                r = by_key.get((metric, t, approach))
                if not r:
                    continue
                reps = ", ".join(str(r[f"rep{i}_ms"]) for i in range(1, 6))
                mhz = r["active_mhz_median"] or r["measured_mhz_median"]
                lines.append(
                    f"| `{r['revision']}` | `{r['host']}` | {r['nproc']} | {mhz} | {r['threads']} "
                    f"| `{r['dtype']}` | `{r['shape']}` | `{r['approach']}` | `{r['metric']}` "
                    f"| {reps} | **{r['median_ms']}** | `{r['status']}` |"
                )

    lines += [
        "",
        "## Control vs Recursive Speedup (median ms)",
        "",
        "| Metric | Threads | Control (ms) | Recursive (ms) | Speedup (control/recursive) | Control vs 1T | Recursive vs 1T |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for metric in ("panel", "whole"):
        c1 = float(by_key[(metric, 1, "control")]["median_ms"]) if (metric, 1, "control") in by_key else None
        r1 = float(by_key[(metric, 1, "recursive")]["median_ms"]) if (metric, 1, "recursive") in by_key else None
        for t in (1, 4, 8, 11):
            rc = by_key.get((metric, t, "control"))
            rr = by_key.get((metric, t, "recursive"))
            if not rc or not rr:
                continue
            cm = float(rc["median_ms"])
            rm = float(rr["median_ms"])
            sp = cm / rm if rm > 0 else 0.0
            cs = f"{c1 / cm:.2f}x" if c1 and cm > 0 else "-"
            rs = f"{r1 / rm:.2f}x" if r1 and rm > 0 else "-"
            lines.append(
                f"| `{metric}` | {t} | {cm:.3f} | {rm:.3f} | **{sp:.2f}x** | {cs} | {rs} |"
            )

    lines += [
        "",
        "## Accuracy & Cross-Thread Bit Determinism (`HH143_BITS`)",
        "",
        "| Approach | Threads | Residual (`‖QR-A‖/‖A‖`) | Orthogonality (`‖QᴴQ-I‖`) | `HH143_BITS` SHA-256 (16 hex) | Same bits as 1T? |",
        "|---|---:|---:|---:|---|---|",
    ]
    for approach in ("control", "recursive"):
        ref1 = bits_by_approach[approach].get(1)
        for t in (1, 4, 8, 11):
            r = by_key.get(("whole", t, approach))
            if not r:
                continue
            sha = str(r["bits_sha256"])
            same = "yes" if ref1 and sha == ref1 else ("n/a" if not ref1 else "no")
            lines.append(
                f"| `{approach}` | {t} | `{r['residual']}` | `{r['orthogonality']}` | `{sha[:16]}` | {same} |"
            )

    lines += [
        "",
        "## Slurm Job Manifest (`perf`, `--exclusive`, `--dependency=afterany:<prev>`)",
        "",
        "| Job ID | Name | Step | Approach | Threads | Measured CPUs | Observer CPUs | Dependency | Status | Reason |",
        "|---:|---|---|---|---:|---|---|---|---|---|",
    ]
    meta_by_job = {str(m["slurm_job_id"]): m for m in metas}
    for jr in jobs_rows:
        jid = jr["job_id"]
        if jr["step"] == "build":
            st = "accepted" if str(build_doc.get("slurm_job_id")) == jid else "unknown"
            rsn = "-"
        else:
            mm = meta_by_job.get(jid)
            if mm is None:
                st, rsn = "refused", "missing output directory"
            elif mm.get("accepted"):
                st, rsn = "accepted", "-"
            else:
                st, rsn = "refused", str(mm.get("refused_reason") or "unknown")
        lines.append(
            f"| `{jid}` | `{jr['job_name']}` | `{jr['step']}` | `{jr['approach']}` | {jr['threads']} "
            f"| `{jr['measured_cpus']}` | `{jr['observer_cpus']}` | `{jr['dependency']}` | `{st}` | {rsn} |"
        )
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--work-root", required=True, type=pathlib.Path, help="Local copy of evo2 ~/work/p217.4")
    ap.add_argument("--dest-dir", required=True, type=pathlib.Path, help="Destination probe dir in repo")
    args = ap.parse_args()

    build_path = args.work_root / "meta/build.json"
    build_doc = json.loads(build_path.read_text()) if build_path.exists() else {}

    jobs_rows: list[dict[str, str]] = []
    jobs_tsv = args.work_root / "meta/jobs.tsv"
    if jobs_tsv.exists():
        with jobs_tsv.open(newline="") as f:
            jobs_rows = list(csv.DictReader(f, delimiter="\t"))

    out_root = args.work_root / "out"
    cell_dirs = sorted(
        (p for p in out_root.iterdir() if p.is_dir() and re.match(r"^t\d+-(control|recursive)-job\d+$", p.name)),
        key=lambda p: (
            int(re.match(r"^t(\d+)-", p.name).group(1)),
            0 if "-control-" in p.name else 1,
            int(re.search(r"-job(\d+)$", p.name).group(1)),
        ),
    )
    if not cell_dirs:
        raise SystemExit(f"no cell directories found under {out_root}")

    metas: list[dict[str, object]] = []
    accepted_rows: list[dict[str, object]] = []
    for cd in cell_dirs:
        meta, rows = load_cell(cd)
        metas.append(meta)
        if meta.get("accepted"):
            accepted_rows.extend(rows)

    accepted_n = sum(1 for m in metas if m.get("accepted"))
    if accepted_n != 8 or len(accepted_rows) != 16:
        raise SystemExit(
            f"FAIL-CLOSED: expected 8 accepted cells (16 metric rows), got {accepted_n} accepted cells ({len(accepted_rows)} rows)"
        )

    args.dest_dir.mkdir(parents=True, exist_ok=True)
    tsv_path = args.dest_dir / "rows.tsv"
    with tsv_path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=ROW_FIELDS, delimiter="\t")
        writer.writeheader()
        writer.writerows(accepted_rows)

    (args.dest_dir / "cells.json").write_text(json.dumps({"build": build_doc, "cells": metas}, indent=2) + "\n")
    (args.dest_dir / "README.md").write_text(build_readme(build_doc, metas, accepted_rows, jobs_rows))
    print(f"wrote {len(accepted_rows)} accepted metric rows across {accepted_n}/{len(metas)} cells to {tsv_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
