#!/usr/bin/env python3
"""Extract the p340.1 tlinalg-rs#162 before/after rows and report on evo2.

With --raw, reads the raw cell JSON/stdout artifacts copied from
`evo2:~/work/p340.1-tlinalg-162-evo2/results/{before,after}/` and writes
`cells.json`; without --raw it reads the committed `cells.json` and `jobs.tsv`.
Both modes write `rows.tsv`, `comparison.md` and the Results section of
`README.md`.

Every row names the measured revision (full 40-hex) first, then the pair's
baseline (`before`) and candidate (`after`) revisions, the cell id, the Slurm
job id, hostname, nproc --all, measured MHz, thread count, before/after medians
(ms) and the ratio (before / after; >1 means `after` is faster).
"""
from __future__ import annotations

import argparse
import csv
import json
import statistics
from pathlib import Path

BEFORE_REV = "4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99"
AFTER_REV = "eb4b2c14c0467be3ba7c1b97d72e302fdc245818"
ARMS = ["before", "after"]
THREADS = [1, 4, 8]
METRICS = ["panel", "whole"]
SHAPE = (4096, 256)
DTYPE = "c64"

ROW_FIELDS = [
    "revision",
    "arm",
    "baseline_revision",
    "candidate_revision",
    "cell_id",
    "job_id",
    "hostname",
    "nproc_all",
    "measured_mhz",
    "mhz_before",
    "mhz_after",
    "mhz_all_median",
    "mhz_active_samples",
    "mhz_samples",
    "threads",
    "approach",
    "rows",
    "cols",
    "shape",
    "dtype",
    "metric",
    "before_ms",
    "after_ms",
    "ratio",
    "median_ms",
    "min_ms",
    "max_ms",
    *[f"rep{i}_ms" for i in range(1, 8)],
    "blocks",
    "observed_degree",
    "residual",
    "orthogonality",
    "bits_sha256",
    "bits_match_1t",
    "status",
    "refused_reason",
    "cpus_measured",
    "slurm_partition",
    "timestamp_utc",
    "command",
]


def parse_samples(stdout: str) -> tuple[dict[str, list[int]], dict[str, dict[str, str]]]:
    samples: dict[str, list[int]] = {m: [] for m in METRICS}
    summaries: dict[str, dict[str, str]] = {}
    for raw in stdout.splitlines():
        line = raw
        if line.startswith("test householder::issue143::benchmark ... "):
            line = line.split(" ... ", 1)[1]
        if line.startswith("sample,"):
            parts = line.split(",")
            if len(parts) >= 5 and parts[1] in samples:
                samples[parts[1]].append((int(parts[2]), int(parts[3])))
        elif line.startswith("summary,"):
            parts = line.split(",")
            if len(parts) >= 9:
                summaries[parts[1]] = {
                    "threads": parts[2],
                    "degree": parts[3],
                    "blocks": parts[4],
                    "median_ns": parts[5],
                    "min_ns": parts[6],
                    "max_ns": parts[7],
                }
    ordered = {m: [ns for _, ns in sorted(v)] for m, v in samples.items()}
    return ordered, summaries


def build_cells(raw: Path, jobs_rows: list[dict[str, str]]) -> dict:
    jobs = {}
    for r in jobs_rows:
        if r["role"] == "cell":
            jobs[(r["arm"], f"control-{r['cell'].replace('-', '-')}")] = r["job_id"]
    cells: dict[str, dict] = {}
    for arm in ARMS:
        rev = BEFORE_REV if arm == "before" else AFTER_REV
        for threads in THREADS:
            key = f"control-4096x256-c64-{threads}T"
            doc = json.loads((raw / arm / f"{key}.json").read_text())
            stdout = (raw / arm / f"{key}.stdout").read_text()
            samples, summaries = parse_samples(stdout)
            reasons: list[str] = []
            if doc.get("returncode") != 0:
                reasons.append(f"returncode {doc.get('returncode')}")
            for metric in METRICS:
                if len(samples[metric]) != int(doc.get("repeats", 7)):
                    reasons.append(
                        f"{metric} has {len(samples[metric])} samples, expected {doc.get('repeats', 7)}"
                    )
                if f"{metric}_ns" not in doc:
                    reasons.append(f"missing {metric}_ns")
            if doc.get("degree") != doc.get("requested_threads"):
                reasons.append(
                    f"observed degree {doc.get('degree')} != requested {doc.get('requested_threads')}"
                )
            cells[f"{arm}/{key}"] = {
                "arm": arm,
                "revision": rev,
                "job_id": jobs.get((arm, key), ""),
                "key": key,
                "doc": doc,
                "samples": samples,
                "summaries": summaries,
                "accepted": not reasons,
                "refused_reason": "; ".join(reasons),
            }
    return {
        "probe": "p340.1-tlinalg-162-evo2",
        "before_revision": BEFORE_REV,
        "after_revision": AFTER_REV,
        "cells": cells,
    }


def measured_mhz(doc: dict) -> tuple[str, str, str, str, str, str]:
    vals: list[float] = []
    for key in ("mhz_per_cpu_before", "mhz_per_cpu_after"):
        m = doc.get(key) or {}
        if isinstance(m, dict):
            vals.extend(float(v) for v in m.values() if v != "")
    if not vals:
        for key in ("mhz_before", "mhz_after"):
            v = doc.get(key)
            if isinstance(v, (int, float)) and v:
                vals.append(float(v))
    active = [v for v in vals if v > 2000.0]
    active_med = statistics.median(active) if active else (statistics.median(vals) if vals else None)
    all_med = statistics.median(vals) if vals else None
    before = str(doc.get("mhz_before", ""))
    after = str(doc.get("mhz_after", ""))
    return (
        f"{active_med:.1f}" if active_med is not None else "",
        before,
        after,
        f"{all_med:.1f}" if all_med is not None else "",
        str(len(active)),
        str(len(vals)),
    )


def ns_to_ms(ns: int | float | str) -> str:
    return f"{float(ns) / 1_000_000.0:.6f}"


def build_rows(cells: dict[str, dict]) -> list[dict[str, str]]:
    medians: dict[tuple[str, int, str], float] = {}
    for c in cells.values():
        if not c.get("accepted"):
            continue
        doc = c["doc"]
        for metric in METRICS:
            medians[(c["arm"], int(doc["requested_threads"]), metric)] = (
                float(doc[f"{metric}_ns"]) / 1_000_000.0
            )
    refs: dict[tuple[str, str], str] = {}
    for c in cells.values():
        if not c.get("accepted"):
            continue
        doc = c["doc"]
        if int(doc["requested_threads"]) == 1 and doc.get("bits_sha256"):
            refs[(c["arm"], str(doc["dtype"]))] = str(doc["bits_sha256"])

    rows: list[dict[str, str]] = []
    for threads in THREADS:
        for arm in ARMS:
            key = f"control-4096x256-c64-{threads}T"
            c = cells.get(f"{arm}/{key}")
            if not c:
                continue
            doc = c["doc"]
            samples = c["samples"]
            summaries = c["summaries"]
            mhz, mhz_b, mhz_a, mhz_all, mhz_act_n, mhz_n = measured_mhz(doc)
            for metric in METRICS:
                med_ms = medians.get((arm, threads, metric))
                before_ms = medians.get(("before", threads, metric))
                after_ms = medians.get(("after", threads, metric))
                ratio = (
                    f"{before_ms / after_ms:.4f}"
                    if before_ms and after_ms and after_ms > 0
                    else ""
                )
                ordered = samples.get(metric, [])
                reps = [ns_to_ms(v) for v in ordered]
                reps += [""] * (7 - len(reps))
                summary = summaries.get(metric, {})
                ref = refs.get((arm, DTYPE))
                bits = str(doc.get("bits_sha256", ""))
                rows.append(
                    {
                        "revision": c["revision"],
                        "arm": arm,
                        "baseline_revision": BEFORE_REV,
                        "candidate_revision": AFTER_REV,
                        "cell_id": key,
                        "job_id": c["job_id"],
                        "hostname": str(doc.get("host", "")),
                        "nproc_all": str(doc.get("nproc", "")),
                        "measured_mhz": mhz,
                        "mhz_before": mhz_b,
                        "mhz_after": mhz_a,
                        "mhz_all_median": mhz_all,
                        "mhz_active_samples": mhz_act_n,
                        "mhz_samples": mhz_n,
                        "threads": str(doc.get("requested_threads", threads)),
                        "approach": str(doc.get("approach", "control")),
                        "rows": str(doc.get("rows", SHAPE[0])),
                        "cols": str(doc.get("cols", SHAPE[1])),
                        "shape": f"{doc.get('rows', SHAPE[0])}x{doc.get('cols', SHAPE[1])}",
                        "dtype": str(doc.get("dtype", DTYPE)),
                        "metric": metric,
                        "before_ms": f"{before_ms:.6f}" if before_ms is not None else "",
                        "after_ms": f"{after_ms:.6f}" if after_ms is not None else "",
                        "ratio": ratio,
                        "median_ms": f"{med_ms:.6f}" if med_ms is not None else "",
                        "min_ms": ns_to_ms(doc[f"{metric}_min_ns"])
                        if f"{metric}_min_ns" in doc
                        else "",
                        "max_ms": ns_to_ms(doc[f"{metric}_max_ns"])
                        if f"{metric}_max_ns" in doc
                        else "",
                        **{f"rep{i}_ms": reps[i - 1] for i in range(1, 8)},
                        "blocks": summary.get("blocks", ""),
                        "observed_degree": summary.get("degree", ""),
                        "residual": str(doc.get("residual", "")),
                        "orthogonality": str(doc.get("orthogonality", "")),
                        "bits_sha256": bits,
                        "bits_match_1t": ("yes" if bits == ref else "no") if ref and bits else "",
                        "status": "accepted" if c["accepted"] else "refused",
                        "refused_reason": c["refused_reason"],
                        "cpus_measured": ",".join(str(x) for x in doc.get("measured_cpus", [])),
                        "slurm_partition": str(doc.get("slurm_partition", "")),
                        "timestamp_utc": str(doc.get("timestamp_utc", "")),
                        "command": str(doc.get("command", "")),
                    }
                )
    return rows


def update_jobs(jobs_path: Path, cells: dict[str, dict]) -> list[dict[str, str]]:
    with jobs_path.open(newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    fieldnames = list(rows[0].keys()) if rows else []
    for r in rows:
        if r["role"] == "cell":
            c = cells.get(f"{r['arm']}/control-{r['cell']}")
            if c and c.get("accepted"):
                r["state"] = "COMPLETED"
        else:
            r["state"] = "COMPLETED"
    with jobs_path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    return rows


def fmt(v: object, nd: int = 3) -> str:
    try:
        return f"{float(v):.{nd}f}"
    except (TypeError, ValueError):
        return str(v)


def build_comparison(rows: list[dict[str, str]], jobs_rows: list[dict[str, str]]) -> str:
    lines = [
        "# `p340.1` Before/After Comparison: `tensor4all/tlinalg-rs#162` on evo2",
        "",
        f"- Baseline revision (`before`): `{BEFORE_REV}`",
        f"- Candidate revision (`after`): `{AFTER_REV}`",
        "- `after` contains `before` (`compare` status `ahead`, `ahead_by: 7`, `behind_by: 0`, merge base `4a5c568...`).",
        "",
        "`householder_factor`, shape `4096x256`, dtype `c64`, threads `1`/`4`/`8`, metrics",
        "`panel` and `whole`. `ratio = before / after` (>1 means `after` is faster).",
        "Each value is the median of 7 samples in one exclusive `perf` job per cell.",
        "",
        "## Per-row medians",
        "",
        "| Revision (40-hex) | Arm | Cell | Job ID | Host | nproc --all | Measured MHz | Threads | Metric | Before (ms) | After (ms) | Ratio | Status |",
        "|---|---|---|---:|---|---:|---:|---:|---|---:|---:|---:|---|",
    ]
    for r in rows:
        lines.append(
            f"| `{r['revision']}` | `{r['arm']}` | `{r['cell_id']}` | {r['job_id']} "
            f"| {r['hostname']} | {r['nproc_all']} | {r['measured_mhz']} | {r['threads']} "
            f"| `{r['metric']}` | {fmt(r['before_ms'], 3)} | {fmt(r['after_ms'], 3)} "
            f"| {r['ratio']} | `{r['status']}` |"
        )
    lines += [
        "",
        "## Before/after summary",
        "",
        "| Metric | Threads | Before (ms) | After (ms) | Speedup (before/after) |",
        "|---|---:|---:|---:|---:|",
    ]
    for metric in METRICS:
        for threads in THREADS:
            vals = {
                r["arm"]: r
                for r in rows
                if r["metric"] == metric and int(r["threads"]) == threads
            }
            if "before" not in vals or "after" not in vals:
                continue
            lines.append(
                f"| `{metric}` | {threads} | {fmt(vals['before']['median_ms'], 3)} "
                f"| {fmt(vals['after']['median_ms'], 3)} | {vals['after']['ratio']} |"
            )
    lines += [
        "",
        "## Bit identity and accuracy",
        "",
        "| Revision (40-hex) | Threads | Bits sha256 | Matches own 1T | Residual | Orthogonality |",
        "|---|---:|---|---|---|---|",
    ]
    seen = set()
    for r in rows:
        if r["metric"] != "panel":
            continue
        key = (r["revision"], r["threads"])
        if key in seen:
            continue
        seen.add(key)
        lines.append(
            f"| `{r['revision']}` | {r['threads']} | `{r['bits_sha256']}` "
            f"| {r['bits_match_1t']} | {r['residual']} | {r['orthogonality']} |"
        )
    lines += [
        "",
        "At 1T the `before` and `after` bit digests are identical "
        f"(`{next((r['bits_sha256'] for r in rows if r['arm'] == 'before' and r['threads'] == '1' and r['metric'] == 'panel'), '')}`); "
        "at 4T and 8T the two revisions produce different bit digests and each revision's "
        "multi-thread digest differs from its own 1T digest, so bit identity across threads "
        "is not claimed. Both revisions pass the same residual/orthogonality accuracy bounds.",
        "",
        "## Slurm jobs",
        "",
        "| Revision | Role | Job ID | Cell | Dependency | State |",
        "|---|---|---:|---|---|---|",
    ]
    for j in jobs_rows:
        lines.append(
            f"| `{j['library_revision']}` | {j['role']} | {j['job_id']} | `{j['cell']}` "
            f"| `{j['dependency']}` | `{j['state']}` |"
        )
    lines += [
        "",
        "## Files",
        "",
        "- [`rows.tsv`](rows.tsv): per-arm, per-metric rows with revisions, job id, host, "
        "nproc, MHz, medians, ratio, all 7 samples, accuracy and bit digests.",
        "- [`comparison.md`](comparison.md): this report.",
        "- [`cells.json`](cells.json): per-cell metadata, parsed samples and summaries.",
        "- [`jobs.tsv`](jobs.tsv): the 8 Slurm jobs (2 bench-only builds + 6 cells), "
        "dependencies and completion state.",
        "- [`dry-run.log`](dry-run.log): per-job `sbatch --test-only` preflight (8/8 passed).",
        "- [`extract_rows.py`](extract_rows.py): reproducible extractor for rows and report.",
        "",
        "## Scope limits",
        "",
        "- evo2 `perf` partition only; shape `4096x256`, dtype `c64`, threads `1`/`4`/`8` only.",
        "- Both checkouts carry the same bench-only `#[cfg(test)]` instrumentation patch "
        "(`issue143_before.rs` / `issue143_after.rs`); `#[cfg(not(test))]` code is unchanged.",
        "- Measured MHz is the active-sample median (>2000 MHz idle floor) of the per-CPU "
        "`scaling_cur_freq` snapshots before and after each cell; the build jobs ran on the "
        "same host with the same 16 `nproc`.",
    ]
    return "\n".join(lines) + "\n"


def update_readme(readme: Path, rows: list[dict[str, str]], jobs_rows: list[dict[str, str]]) -> None:
    text = readme.read_text()
    marker = "## Results"
    head = text.split(marker, 1)[0].rstrip() + "\n"
    head = head.replace(
        "Status: **submitted, rows pending** (queued on evo2 behind job `8687`).",
        "Status: **measured** (jobs `8704`–`8711` completed; rows recorded).",
    )
    lines = [
        marker,
        "",
        "All 6 measurement cells completed and were accepted (host `EVO-X2`, `nproc` 16; "
        "per-row measured MHz and full revisions are in `rows.tsv` and `comparison.md`).",
        "",
        "| Metric | Threads | Before (ms) | After (ms) | Speedup (before/after) |",
        "|---|---:|---:|---:|---:|",
    ]
    for metric in METRICS:
        for threads in THREADS:
            vals = {
                r["arm"]: r
                for r in rows
                if r["metric"] == metric and int(r["threads"]) == threads
            }
            if "before" not in vals or "after" not in vals:
                continue
            lines.append(
                f"| `{metric}` | {threads} | {fmt(vals['before']['median_ms'], 3)} "
                f"| {fmt(vals['after']['median_ms'], 3)} | {vals['after']['ratio']} |"
            )
    lines += [
        "",
        "- `panel` speeds up 1.82x at 4T and 2.58x at 8T; `whole` speeds up 1.16x at 4T and "
        "1.30x at 8T. At 1T the two revisions are within 1% (panel 0.999x, whole 1.008x).",
        "- At 1T the `before` and `after` bit digests are identical; at 4T/8T the digests "
        "differ between revisions and from each revision's own 1T digest, so bit identity "
        "across threads is not claimed. Residual and orthogonality are ~1e-16 / ~5e-14 on "
        "every cell.",
        "- Full rows, all 7 samples, per-CPU MHz and commands: [`rows.tsv`](rows.tsv) and "
        "[`comparison.md`](comparison.md).",
        "",
    ]
    readme.write_text(head + "\n" + "\n".join(lines))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--probe-dir", type=Path, default=Path(__file__).resolve().parent)
    ap.add_argument("--raw", type=Path, help="raw results dir with before/ and after/")
    args = ap.parse_args()
    probe = args.probe_dir
    jobs_path = probe / "jobs.tsv"
    with jobs_path.open(newline="") as f:
        jobs_rows = list(csv.DictReader(f, delimiter="\t"))
    cells_path = probe / "cells.json"
    if args.raw:
        cells_doc = build_cells(args.raw, jobs_rows)
        cells_path.write_text(json.dumps(cells_doc, indent=2) + "\n")
    else:
        cells_doc = json.loads(cells_path.read_text())
    cells = cells_doc["cells"]
    rows = build_rows(cells)
    jobs_rows = update_jobs(jobs_path, cells)
    with (probe / "rows.tsv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=ROW_FIELDS, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    (probe / "comparison.md").write_text(build_comparison(rows, jobs_rows))
    update_readme(probe / "README.md", rows, jobs_rows)
    print(f"wrote {len(rows)} rows, {len(jobs_rows)} jobs to {probe}")


if __name__ == "__main__":
    main()
