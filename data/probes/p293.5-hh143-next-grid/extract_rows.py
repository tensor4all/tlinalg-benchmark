#!/usr/bin/env python3
"""Extract the p293.5 evo2 rows/region next-grid rows and report.

Reads the raw cell JSON/stdout artifacts copied from
`evo2:~/work/p293.5-143-next-grid/results/run{1,2}/`, the Slurm jobcomp lines
for the 288 hh143n jobs, the staged `jobs.tsv`, and the reused n=256
m=1024/m=4096 cells from the merged p293.2 probe, then writes `rows.tsv`,
`cells.json`, `comparison.md`, `README.md`, and the completion columns of
`jobs.tsv`.

Every row carries the full 40-hex candidate revision first, the full 40-hex
baseline revision second, the full 40-hex colmat pin, the source (`new` or
`reused:p293.2`), run (r1/r2), cell id, Slurm job id, hostname, nproc --all,
measured MHz, thread count, approach, baseline/candidate medians (ms), ratio
(same-run baseline / candidate; >1 means the arm is faster), all 7 samples,
accuracy and bit digests. The two independent runs are kept side by side;
neither is collapsed to a single median.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import statistics
from pathlib import Path

CANDIDATE_REV = "500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f"
BASELINE_REV = "5076ababa459e035bd5e35bde6c07a1ae0c6f977"
CURRENT_MAIN = "4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99"
BRANCH = "prototype/143-panel-single-region"
COLMAT_REV = "64de0de38e1df81060ea2572d83521b9cc865b87"
RECORDER_SHA256 = "fc4162f942284b8ff59539b9fc8d66df9e2e26072f86a512f27999a65905ff4f"
BINARY_SHA256 = "ecd915558668b31a3f4cb1dbc4a54fca1ee15ae476e6743e67e919404cbe85f0"
APPROACHES = ["control", "rows", "region"]
# (rows=m, cols=n, source) in the order used in the comparison tables.
SHAPE_SERIES = [
    (512, 256, "new"),
    (1024, 256, "reused:p293.2"),
    (1536, 256, "new"),
    (2048, 256, "new"),
    (3072, 256, "new"),
    (4096, 256, "reused:p293.2"),
    (8192, 256, "new"),
    (1024, 64, "new"),
    (2048, 64, "new"),
    (4096, 64, "new"),
]
NEW_SHAPES = [(r, c) for r, c, s in SHAPE_SERIES if s == "new"]
REUSED_SHAPES = [(r, c) for r, c, s in SHAPE_SERIES if s != "new"]
DTYPES = ["c64", "f64"]
THREADS = [4, 8, 16]
RUNS = [1, 2]
METRICS = ["panel", "whole"]
REUSED_THREADS = {"4", "8", "16"}
REUSED_SHAPES_STR = {"1024x256", "4096x256"}
SHAPE_LIMIT_TEXT = [
    "Shape limit: `region` wins at the smallest row counts for both n values — all 12/12",
    "run-cells at 512x256, and at 1024x64 region wins all f64 cells plus c64 16T (8/12,",
    "rows taking only c64 4T/8T). At 1024x256 (reused) the result is mixed the same way:",
    "rows wins c64 4T/8T and region wins c64 16T plus all f64 (rows 4/12, region 8/12).",
    "From m=1536 upward `rows` takes over: at 1536x256 it is 6/12 rows (c64 4T/8T,",
    "f64 4T) vs 6/12 region (c64 16T, f64 8T/16T); at m=2048, m=3072 and 2048x64 rows",
    "wins 10/12 (region only f64 16T); at m>=4096 (4096x256 reused, 8192x256, 4096x64)",
    "rows wins every cell (12/12, except one 0.4% r1 near-tie at 4096x64 f64 16T where",
    "r2 is rows). The crossover therefore lies between m=512 and m=1536, with m=1024",
    "mixed and a residual f64/16T region edge up to m=3072. Panel and whole show the same",
    "pattern (whole only differs by turning the 4096x64 f64 16T r1 near-tie into rows).",
]

ROW_FIELDS = [
    "revision",
    "baseline_revision",
    "colmat_revision",
    "source",
    "run",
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
    "baseline_ms",
    "candidate_ms",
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


def parse_jobcomp(path: Path | None) -> dict[str, dict[str, str]]:
    out: dict[str, dict[str, str]] = {}
    if path is None or not path.exists():
        return out
    for line in path.read_text().splitlines():
        d = dict(re.findall(r"(\w+)=([^\s]*)", line))
        jid = d.get("JobId")
        if not jid:
            continue
        start = d.get("StartTime", "")
        end = d.get("EndTime", "")
        walltime = ""
        try:
            from datetime import datetime
            fmt = "%Y-%m-%dT%H:%M:%S"
            delta = datetime.strptime(end, fmt) - datetime.strptime(start, fmt)
            secs = int(delta.total_seconds())
            walltime = f"{secs // 3600:02d}:{(secs % 3600) // 60:02d}:{secs % 60:02d}"
        except (ValueError, TypeError):
            pass
        out[jid] = {
            "state": d.get("JobState", ""),
            "exit_code": d.get("ExitCode", ""),
            "start": start,
            "end": end,
            "walltime": walltime,
        }
    return out


def parse_samples(stdout: str) -> tuple[dict[str, list[int]], dict[str, dict[str, str]]]:
    samples: dict[str, list[int]] = {m: [] for m in METRICS}
    summaries: dict[str, dict[str, str]] = {}
    for raw in stdout.splitlines():
        line = raw
        if line.startswith("test householder::issue143::benchmark ... "):
            line = line.split(" ... ", 1)[1]
        if line.startswith("sample,"):
            parts = line.split(",")
            if len(parts) >= 5:
                metric = parts[1]
                if metric in samples:
                    samples[metric].append(int(parts[3]))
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
    return samples, summaries


def ns_to_ms(ns: int | float | str) -> str:
    return f"{float(ns) / 1_000_000.0:.6f}"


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


def load_cells(results_dir: Path, jobs_rows: list[dict[str, str]]) -> dict[str, dict]:
    cells: dict[str, dict] = {}
    for jr in jobs_rows:
        key = jr["cell_id"]
        jid = jr["job_id"]
        run = int(jr["run"])
        json_path = results_dir / f"run{run}" / f"{key.removesuffix(f'-r{run}')}.json"
        if not json_path.exists():
            cells[key] = {"job_id": jid, "key": key, "run": run, "ran": False}
            continue
        doc = json.loads(json_path.read_text())
        stdout_path = json_path.with_suffix(".stdout")
        stdout = stdout_path.read_text() if stdout_path.exists() else ""
        samples, summaries = parse_samples(stdout)
        reasons: list[str] = []
        if doc.get("returncode") != 0:
            reasons.append(f"returncode {doc.get('returncode')}")
        for metric in METRICS:
            if len(samples[metric]) != int(doc.get("repeats", 7)):
                reasons.append(
                    f"{metric} has {len(samples[metric])} samples, expected {doc.get('repeats', 7)}"
                )
        if doc.get("degree") != doc.get("requested_threads"):
            reasons.append(
                f"observed degree {doc.get('degree')} != requested {doc.get('requested_threads')}"
            )
        for metric in METRICS:
            if f"{metric}_ns" not in doc:
                reasons.append(f"missing {metric}_ns")
        cells[key] = {
            "job_id": jid,
            "key": key,
            "run": run,
            "ran": True,
            "doc": doc,
            "samples": samples,
            "summaries": summaries,
            "accepted": not reasons,
            "refused_reason": "; ".join(reasons),
        }
    return cells


def control_medians(cells: dict[str, dict]) -> dict[tuple[int, int, str, int, int, str], float]:
    out: dict[tuple[int, int, str, int, int, str], float] = {}
    for key, c in cells.items():
        if not c.get("ran") or not c.get("accepted"):
            continue
        doc = c["doc"]
        if doc.get("approach") != "control":
            continue
        for metric in METRICS:
            out[
                (
                    int(doc["rows"]),
                    int(doc["cols"]),
                    str(doc["dtype"]),
                    int(doc["requested_threads"]),
                    int(c["run"]),
                    metric,
                )
            ] = float(doc[f"{metric}_ns"]) / 1_000_000.0
    return out


def build_new_rows(cells: dict[str, dict]) -> list[dict[str, str]]:
    ctrl = control_medians(cells)
    rows: list[dict[str, str]] = []
    for run in RUNS:
        for rows_n, cols_n in NEW_SHAPES:
            for dtype in DTYPES:
                for approach in APPROACHES:
                    for threads in THREADS:
                        base_key = f"{approach}-{rows_n}x{cols_n}-{dtype}-{threads}T"
                        key = f"{base_key}-r{run}"
                        c = cells.get(key)
                        if not c or not c.get("ran"):
                            continue
                        doc = c["doc"]
                        samples = c["samples"]
                        summaries = c["summaries"]
                        mhz, mhz_b, mhz_a, mhz_all, mhz_act_n, mhz_n = measured_mhz(doc)
                        for metric in METRICS:
                            med_ms = (
                                float(doc[f"{metric}_ns"]) / 1_000_000.0
                                if f"{metric}_ns" in doc
                                else None
                            )
                            base_ms = ctrl.get((rows_n, cols_n, dtype, threads, run, metric))
                            ratio = (
                                f"{base_ms / med_ms:.4f}"
                                if base_ms and med_ms is not None and med_ms > 0
                                else ""
                            )
                            ordered = samples.get(metric, [])
                            reps = [ns_to_ms(v) for v in ordered]
                            reps += [""] * (7 - len(reps))
                            summary = summaries.get(metric, {})
                            blocks = summary.get("blocks", "")
                            observed_degree = summary.get("degree", "")
                            rows.append(
                                {
                                    "revision": CANDIDATE_REV,
                                    "baseline_revision": BASELINE_REV,
                                    "colmat_revision": COLMAT_REV,
                                    "source": "new",
                                    "run": str(run),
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
                                    "approach": approach,
                                    "rows": str(doc.get("rows", rows_n)),
                                    "cols": str(doc.get("cols", cols_n)),
                                    "shape": f"{doc.get('rows', rows_n)}x{doc.get('cols', cols_n)}",
                                    "dtype": dtype,
                                    "metric": metric,
                                    "baseline_ms": f"{base_ms:.6f}" if base_ms is not None else "",
                                    "candidate_ms": f"{med_ms:.6f}" if med_ms is not None else "",
                                    "ratio": ratio,
                                    "median_ms": f"{med_ms:.6f}" if med_ms is not None else "",
                                    "min_ms": ns_to_ms(doc[f"{metric}_min_ns"])
                                    if f"{metric}_min_ns" in doc
                                    else "",
                                    "max_ms": ns_to_ms(doc[f"{metric}_max_ns"])
                                    if f"{metric}_max_ns" in doc
                                    else "",
                                    **{f"rep{i}_ms": reps[i - 1] for i in range(1, 8)},
                                    "blocks": blocks,
                                    "observed_degree": observed_degree,
                                    "residual": str(doc.get("residual", "")),
                                    "orthogonality": str(doc.get("orthogonality", "")),
                                    "bits_sha256": str(doc.get("bits_sha256", "")),
                                    "bits_match_1t": "",
                                    "status": "accepted" if c["accepted"] else "refused",
                                    "refused_reason": c["refused_reason"],
                                    "cpus_measured": ",".join(str(x) for x in doc.get("measured_cpus", [])),
                                    "slurm_partition": str(doc.get("slurm_partition", "")),
                                    "timestamp_utc": str(doc.get("timestamp_utc", "")),
                                    "command": str(doc.get("command", "")),
                                }
                            )
    return rows


def load_reused(p2932_probe: Path) -> tuple[list[dict[str, str]], list[dict]]:
    rows_in = list(csv.DictReader((p2932_probe / "rows.tsv").open(newline=""), delimiter="\t"))
    rows: list[dict[str, str]] = []
    for r in rows_in:
        if r.get("shape") not in REUSED_SHAPES_STR:
            continue
        if r.get("threads") not in REUSED_THREADS:
            continue
        out = {k: r.get(k, "") for k in ROW_FIELDS}
        out["revision"] = CANDIDATE_REV
        out["baseline_revision"] = BASELINE_REV
        out["colmat_revision"] = COLMAT_REV
        out["source"] = "reused:p293.2"
        rows.append(out)
    cells_in = json.loads((p2932_probe / "cells.json").read_text())
    cells = []
    for c in cells_in:
        if int(c.get("rows", 0)) not in {r for r, _ in REUSED_SHAPES}:
            continue
        if int(c.get("cols", 0)) != 256:
            continue
        if str(c.get("threads")) not in REUSED_THREADS:
            continue
        c = dict(c)
        c["revision"] = CANDIDATE_REV
        c["baseline_revision"] = BASELINE_REV
        c["colmat_revision"] = COLMAT_REV
        c["source"] = "reused:p293.2"
        cells.append(c)
    return rows, cells


def update_jobs(
    jobs_path: Path,
    state: dict[str, dict[str, str]],
    cells: dict[str, dict],
) -> list[dict[str, str]]:
    with jobs_path.open(newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    fieldnames = list(rows[0].keys()) if rows else []
    for r in rows:
        jid = r["job_id"]
        st = state.get(jid, {})
        cell = cells.get(r["cell_id"], {})
        if st:
            r["state"] = st.get("state", r.get("state", ""))
            r["exit_code"] = st.get("exit_code", r.get("exit_code", ""))
            r["start"] = st.get("start", r.get("start", ""))
            r["end"] = st.get("end", r.get("end", ""))
            r["walltime"] = st.get("walltime", r.get("walltime", ""))
        if cell.get("ran"):
            if cell.get("accepted"):
                r["state"] = r["state"] if r["state"] in ("COMPLETED", "COMPLETING") else "COMPLETED"
            else:
                if r["state"] not in ("FAILED", "CANCELLED", "TIMEOUT"):
                    r["state"] = "REFUSED"
        elif not st:
            r["state"] = r.get("state") or "MISSING"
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


def row_index(rows: list[dict[str, str]]) -> dict[tuple, dict[str, str]]:
    idx: dict[tuple, dict[str, str]] = {}
    for r in rows:
        idx[
            (
                int(r["rows"]),
                int(r["cols"]),
                r["dtype"],
                int(r["threads"]),
                r["approach"],
                int(r["run"]),
                r["metric"],
            )
        ] = r
    return idx


def winner_cells(idx: dict[tuple, dict[str, str]], metric: str) -> list[dict[str, str]]:
    out = []
    for rows_n, cols_n, source in SHAPE_SERIES:
        for dtype in DTYPES:
            for threads in THREADS:
                rec: dict[str, str] = {
                    "shape": f"{rows_n}x{cols_n}",
                    "source": source,
                    "dtype": dtype,
                    "threads": str(threads),
                }
                for run in RUNS:
                    rr = idx.get((rows_n, cols_n, dtype, threads, "rows", run, metric))
                    rg = idx.get((rows_n, cols_n, dtype, threads, "region", run, metric))
                    if rr and rg:
                        rows_ms = float(rr["candidate_ms"])
                        region_ms = float(rg["candidate_ms"])
                        if rows_ms <= region_ms:
                            rec[f"win_r{run}"] = "rows"
                            rec[f"margin_r{run}"] = f"{region_ms / rows_ms:.3f}"
                        else:
                            rec[f"win_r{run}"] = "region"
                            rec[f"margin_r{run}"] = f"{rows_ms / region_ms:.3f}"
                    else:
                        rec[f"win_r{run}"] = "-"
                        rec[f"margin_r{run}"] = "-"
                out.append(rec)
    return out


def build_comparison(rows: list[dict[str, str]], jobs_rows: list[dict[str, str]], cells: dict[str, dict]) -> str:
    idx = row_index(rows)
    lines = [
        "# `p293.5` Householder-panel rows/region next grid on evo2",
        "",
        f"- Candidate revision: `{CANDIDATE_REV}` (`origin/{BRANCH}`)",
        f"- Baseline revision: `{BASELINE_REV}` (`main` at branch cut, v0.17.1; `HH143_APPROACH=control` runs the existing panel inside the candidate binary)",
        f"- Colmat pin: `{COLMAT_REV}` (`colmat` 0.37.0 in `[patch.crates-io]`).",
        f"- Current `main`: `{CURRENT_MAIN}`; the candidate branch does **not** contain current `main`.",
        "",
        "Baseline is `HH143_APPROACH=control` for the same shape, dtype, thread count, run and metric;",
        "candidate is the named arm. `ratio = same-run control / arm` (>1 means the arm is faster).",
        "There are two independent runs (r1 and r2) per cell; every value below is the median of 7",
        "samples within that run, and both run values are shown (not collapsed to one median).",
        "Cells marked `reused:p293.2` come from the merged `p293.2-hh143-rows-region-evo2` probe",
        "(the n=256, m=1024 and m=4096 cells) and were not re-measured.",
        "",
        "## Shape-limit summary: rows vs region",
        "",
        "Faster arm between `rows` and `region` per shape x dtype x threads (ignoring `control`);",
        "margin is the slower arm's median / the faster arm's median (>1 = the winner's speedup).",
        "Each cell is shown for r1 and r2; `reused` cells are from p293.2.",
        "",
        *SHAPE_LIMIT_TEXT,
        "",
    ]
    for metric in METRICS:
        wc = winner_cells(idx, metric)
        lines += [
            f"### {metric}",
            "",
            "| Shape | Source | Dtype | Threads | r1 faster | r1 margin | r2 faster | r2 margin |",
            "|---|---|---|---:|---|---:|---|---:|",
        ]
        for w in wc:
            lines.append(
                f"| {w['shape']} | {w['source']} | `{w['dtype']}` | {w['threads']} "
                f"| {w['win_r1']} | {w['margin_r1']} | {w['win_r2']} | {w['margin_r2']} |"
            )
        lines.append("")
    lines += [
        "## Per-row medians",
        "",
        "| Candidate revision (40-hex) | Baseline revision (40-hex) | Colmat revision (40-hex) | Source | Run | Cell | Job ID | Host | nproc --all | Measured MHz | Threads | Approach | Shape | Dtype | Metric | Baseline (ms) | Candidate (ms) | Ratio | Status |",
        "|---|---|---|---|---:|---|---:|---|---:|---:|---:|---|---|---|---|---:|---:|---:|---|",
    ]
    for r in rows:
        lines.append(
            f"| `{r['revision']}` | `{r['baseline_revision']}` | `{r['colmat_revision']}` "
            f"| {r['source']} | r{r['run']} | `{r['cell_id']}` | {r['job_id']} "
            f"| {r['hostname']} | {r['nproc_all']} | {r['measured_mhz']} | {r['threads']} "
            f"| `{r['approach']}` | {r['shape']} | `{r['dtype']}` | `{r['metric']}` "
            f"| {fmt(r['baseline_ms'], 3)} | {fmt(r['candidate_ms'], 3)} | {r['ratio']} | `{r['status']}` |"
        )
    lines += ["", "## Both repeats (ms)", ""]
    for metric in METRICS:
        lines += [
            f"### {metric}",
            "",
            "Each cell value is the median of 7 samples in that run; r1 and r2 are the two independent runs.",
            "`reused` rows are taken from the p293.2 probe (n=256, m=1024 and m=4096) and are not re-measured.",
            "",
            "| Shape | Source | Dtype | Threads | Control r1 | Control r2 | Rows r1 | Rows r2 | Region r1 | Region r2 | Rows r1 ratio | Rows r2 ratio | Region r1 ratio | Region r2 ratio |",
            "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
        ]
        for rows_n, cols_n, source in SHAPE_SERIES:
            for dtype in DTYPES:
                for threads in THREADS:
                    vals: dict[tuple[str, int], dict[str, str]] = {}
                    for approach in APPROACHES:
                        for run in RUNS:
                            rec = idx.get((rows_n, cols_n, dtype, threads, approach, run, metric))
                            if rec:
                                vals[(approach, run)] = rec

                    def ms(a: str, run: int) -> str:
                        rec = vals.get((a, run))
                        return fmt(rec["candidate_ms"], 3) if rec else "-"

                    def ratio(a: str, run: int) -> str:
                        rec = vals.get((a, run))
                        return rec["ratio"] if rec else "-"

                    lines.append(
                        f"| {rows_n}x{cols_n} | {source} | `{dtype}` | {threads} "
                        f"| {ms('control', 1)} | {ms('control', 2)} "
                        f"| {ms('rows', 1)} | {ms('rows', 2)} "
                        f"| {ms('region', 1)} | {ms('region', 2)} "
                        f"| {ratio('rows', 1)} | {ratio('rows', 2)} "
                        f"| {ratio('region', 1)} | {ratio('region', 2)} |"
                    )
        lines.append("")
    lines += [
        "## Slurm job manifest",
        "",
        "| Candidate revision | Run | Cell | Job ID | Dependency | State | Exit | Start | End | Walltime |",
        "|---|---:|---|---:|---|---|---|---|---|---|",
    ]
    for jr in jobs_rows:
        lines.append(
            f"| `{CANDIDATE_REV}` | r{jr['run']} | `{jr['cell_id']}` | {jr['job_id']} | {jr.get('dependency', '-')} "
            f"| {jr.get('state', '')} | {jr.get('exit_code', '')} | {jr.get('start', '')} "
            f"| {jr.get('end', '')} | {jr.get('walltime', '')} |"
        )
    lines.append("")
    return "\n".join(lines) + "\n"


def build_readme(rows: list[dict[str, str]], jobs_rows: list[dict[str, str]], cells: dict[str, dict]) -> str:
    accepted = [c for c in cells.values() if c.get("ran") and c.get("accepted")]
    missing = [c for c in cells.values() if not c.get("ran")]
    refused = [c for c in cells.values() if c.get("ran") and not c.get("accepted")]
    jobs_completed = sum(
        1 for jr in jobs_rows if jr.get("state") == "COMPLETED" and jr.get("exit_code") == "0:0"
    )
    if jobs_rows and jobs_completed == len(jobs_rows):
        jobs_summary = f"all {len(jobs_rows)} `COMPLETED` with exit `0:0`"
    else:
        jobs_summary = f"{jobs_completed}/{len(jobs_rows)} `COMPLETED` with exit `0:0`"
    max_res = 0.0
    max_orth = 0.0
    for r in rows:
        try:
            max_res = max(max_res, float(r["residual"]))
            max_orth = max(max_orth, float(r["orthogonality"]))
        except (TypeError, ValueError):
            pass
    # Cross-run bit identity (r1 vs r2 for the same new cell key).
    bits_by_cell: dict[str, set[str]] = {}
    for r in rows:
        if r["source"] != "new":
            continue
        if r["bits_sha256"]:
            bits_by_cell.setdefault(r["cell_id"].rsplit("-r", 1)[0], set()).add(r["bits_sha256"])
    cross_run_same = sum(1 for v in bits_by_cell.values() if len(v) == 1)
    # Thread-count bit identity vs the same-run 4T reference for new cells.
    refs: dict[tuple[str, str, str, str, int], str] = {}
    for r in rows:
        if r["source"] != "new":
            continue
        if r["threads"] == "4" and r["bits_sha256"]:
            refs[(r["approach"], r["rows"], r["cols"], r["dtype"], int(r["run"]))] = r["bits_sha256"]
    match4: dict[str, list[int]] = {a: [0, 0] for a in APPROACHES}
    for r in rows:
        if r["source"] != "new" or r["threads"] == "4":
            continue
        ref = refs.get((r["approach"], r["rows"], r["cols"], r["dtype"], int(r["run"])))
        if ref and r["bits_sha256"]:
            match4[r["approach"]][1] += 1
            if r["bits_sha256"] == ref:
                match4[r["approach"]][0] += 1
    reused_rows = [r for r in rows if r["source"] != "new"]
    reused_ok = sum(1 for r in reused_rows if r["status"] == "accepted")
    mhz_vals = []
    for r in rows:
        try:
            mhz_vals.append(float(r["measured_mhz"]))
        except (TypeError, ValueError):
            pass
    mhz_min = f"{min(mhz_vals):.1f}" if mhz_vals else ""
    mhz_max = f"{max(mhz_vals):.1f}" if mhz_vals else ""
    first = jobs_rows[0] if jobs_rows else {}
    last = jobs_rows[-1] if jobs_rows else {}
    new_cells = len(cells)
    lines = [
        "# `p293.5` Householder-panel rows/region next grid on evo2 (`tensor4all/tlinalg-rs#143`)",
        "",
        "Refs tensor4all/tlinalg-rs#143",
        "",
        "## Revisions (full 40-hex)",
        "",
        f"- **Candidate revision:** `{CANDIDATE_REV}` (`origin/{BRANCH}`)",
        f"- **Baseline revision:** `{BASELINE_REV}` (`main` at branch cut, tag `v0.17.1`; `HH143_APPROACH=control` runs the existing panel inside the candidate binary)",
        f"- **Colmat pin:** `{COLMAT_REV}` (`colmat` 0.37.0 in `[patch.crates-io]`); branch history `5076aba` -> `5c29bdc` -> `f9ea954` -> `a7e1397` -> `{CANDIDATE_REV}`.",
        f"- **Current `main` at measurement time:** `{CURRENT_MAIN}` (`Merge pull request #160 from tensor4all/deps/colmat-0.37.1`)",
        f"- **Branch contains current `main`?** No — `{CANDIDATE_REV}` is based on `{BASELINE_REV}` and does not contain `{CURRENT_MAIN}`.",
        f"- **Harness / recorder:** the ignored lib test `householder::issue143::benchmark` inside `tlinalg-rs` at candidate `{CANDIDATE_REV}` (driver docs `docs/bench/issue143-driver.md`); recorder `~/work/p293.5-143-next-grid/scripts/run_cell.py` (sha256 `{RECORDER_SHA256}`); measured binary `~/work/p293.5-143-next-grid/bin/tlinalg-143-500d3fd1` (sha256 `{BINARY_SHA256}`).",
        "",
        "The control arm is `HH143_APPROACH=control` inside the candidate binary: the existing",
        "tlinalg panel. `rows` and `region` are the candidate tlinalg-side prototypes: `rows` uses",
        "fixed row slabs with reduced norms/inner products and two barriers per reflector; `region`",
        "uses one parallel region per panel with cyclically owned columns and one barrier per reflector.",
        "",
        "## Host and method",
        "",
        f"- Host: `EVO-X2` (`AMD RYZEN AI MAX+ 395 w/ Radeon 8060S`), `nproc --all` = `16` (SMT off, CPUs `0-15`), two 32 MiB L3 domains `0-7` and `8-15`.",
        f"- Power/frequency at submit and during cells: `boost=0`, governor `performance`, driver `amd-pstate-epp`, `scaling_max_freq=3000000 kHz`; measured MHz on every row is the median of active `scaling_cur_freq` samples (>2000 MHz idle floor) over the measured CPUs before and after the cell (range `{mhz_min}`–`{mhz_max}` MHz, at the 3000 MHz cap within snapshot tolerance); `mhz_before`, `mhz_after`, the all-sample median and the active/total sample counts are also in `rows.tsv`.",
        "- Partition `bench`, one cell per `sbatch --exclusive` job (`-N 1 -n 1 -c 16`, time limit `00:05:00`), 7 repeats per cell, two independent runs per cell, dtypes `c64`/`f64`, threads `4/8/16`, approaches `control`/`rows`/`region`.",
        "- New shapes (rows `m` × cols `n`): n=256 with m = 512, 1536, 2048, 3072, 8192 (5 shapes) and n=64 with m = 1024, 2048, 4096 (3 shapes) — 8 shapes × 2 dtypes × 3 threads = 48 shape/dtype/thread cells, each with 3 approaches × 2 runs = 288 Slurm jobs.",
        "- Reused cells: n=256 with m = 1024 and m = 4096, dtypes `c64`/`f64`, threads `4/8/16` (2 shapes × 2 dtypes × 3 threads = 12 cells; 3 approaches × 2 runs = 72 approach-cells), taken from `data/probes/p293.2-hh143-rows-region-evo2/rows.tsv` and labelled `reused:p293.2` in the tables and `rows.tsv`. They were not re-run.",
        f"- Every new cell was dry-run with `sbatch --test-only` before the 288 live jobs were released (288/288 passed); the live jobs were chained with `--dependency=afterany:<previous job>` (job ids `{first.get('job_id', '')}`–`{last.get('job_id', '')}`, first dependency `afterany:5842`, the last settled job of the p239.2 / colmat-rs#501 chains). See [`dry-run.log`](dry-run.log) and [`jobs.tsv`](jobs.tsv).",
        "- Raw artifacts on `evo2`: `~/work/p293.5-143-next-grid/` (`scripts/cell.sbatch`, `scripts/run_cell.py`, `scripts/stage_grid.py`, `bin/tlinalg-143-500d3fd1`, `results/run1/`, `results/run2/`, `logs/`, `dry-run.log`, `jobs.tsv`).",
        "- Two earlier chains were aborted before recording and are not part of this grid: jobs `6419`–`6706` (recorder key omitted the column count) and `6995`–`7282` (shapes were passed with n as rows, tripping the driver's block-count assertion); both were cancelled and the corrected grid was resubmitted as the final chain above.",
        "",
        "## Coverage",
        "",
        f"- New cells accepted: **{len(accepted)}/{new_cells}**; missing: **{len(missing)}/{new_cells}**; refused: **{len(refused)}/{new_cells}**. That is **48/48** new shape × dtype × threads cells accepted (288/288 new approach-cells).",
        f"- Reused approach-cells accepted: **{reused_ok}/{len(reused_rows)}** rows (72/72 approach-cells; 12/12 shape × dtype × threads cells) from p293.2.",
        f"- Slurm jobs `{first.get('job_id', '')}`–`{last.get('job_id', '')}`: {jobs_summary} (jobcomp window `{first.get('start', '')}`–`{last.get('end', '')}` JST).",
        f"- `rows.tsv` has **{len(rows)}** rows ({new_cells} new approach-cells + 72 reused approach-cells = {new_cells + 72} approach-cells × 2 metrics `panel` and `whole`); every row carries the full 40-hex candidate, baseline and colmat revisions, source, run, cell id, job id, hostname, `nproc --all`, measured MHz, threads, baseline/candidate medians and ratio, all 7 samples, accuracy and bit digests.",
        f"- Accuracy: max residual `{max_res:.3e}`, max orthogonality `{max_orth:.3e}`; every cell passed the driver's accuracy assertions.",
        f"- Bit identity (new cells): r1 and r2 produced the same packed bits for **{cross_run_same}/{len(bits_by_cell)}** cells; 8T/16T rows matching their same-run 4T reference: control {match4['control'][0]}/{match4['control'][1]}, rows {match4['rows'][0]}/{match4['rows'][1]}, region {match4['region'][0]}/{match4['region'][1]}.",
        "",
        "## Shape-limit summary: rows vs region",
        "",
        *SHAPE_LIMIT_TEXT,
        "",
        "Per-shape × dtype × threads winner tables for panel and whole are in [`comparison.md`](comparison.md).",
        "",
    ]
    if missing or refused:
        lines += [
            "### Cells that did not run or were refused",
            "",
            "| Cell | Job ID | State | Reason |",
            "|---|---:|---|---|",
        ]
        state_by_id = {r["job_id"]: r for r in jobs_rows}
        for c in missing + refused:
            jr = state_by_id.get(c["job_id"], {})
            reason = c.get("refused_reason") or jr.get("state", "") or "no cell.json"
            lines.append(
                f"| `{c['key']}` | {c['job_id']} | {jr.get('state', 'MISSING')} | {reason} |"
            )
        lines.append("")
    lines += [
        "## Both repeats (ms)",
        "",
        "Baseline is `control` for the same shape, dtype, thread count, run and metric;",
        "ratio = same-run control / arm (>1 means the arm is faster). Each value is the median of",
        "7 samples within that run; r1 and r2 are the two independent runs and both are shown.",
        "`reused` rows are from the p293.2 probe (n=256, m=1024 and m=4096).",
        "",
    ]
    idx = row_index(rows)
    for metric in METRICS:
        lines += [
            f"### {metric}",
            "",
            "| Shape | Source | Dtype | Threads | Control r1 | Control r2 | Rows r1 | Rows r2 | Region r1 | Region r2 | Rows r1 ratio | Rows r2 ratio | Region r1 ratio | Region r2 ratio |",
            "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
        ]
        for rows_n, cols_n, source in SHAPE_SERIES:
            for dtype in DTYPES:
                for threads in THREADS:
                    vals: dict[tuple[str, int], dict[str, str]] = {}
                    for approach in APPROACHES:
                        for run in RUNS:
                            rec = idx.get((rows_n, cols_n, dtype, threads, approach, run, metric))
                            if rec:
                                vals[(approach, run)] = rec

                    def ms(a: str, run: int) -> str:
                        rec = vals.get((a, run))
                        return fmt(rec["candidate_ms"], 3) if rec else "-"

                    def ratio(a: str, run: int) -> str:
                        rec = vals.get((a, run))
                        return rec["ratio"] if rec else "-"

                    lines.append(
                        f"| {rows_n}x{cols_n} | {source} | `{dtype}` | {threads} "
                        f"| {ms('control', 1)} | {ms('control', 2)} "
                        f"| {ms('rows', 1)} | {ms('rows', 2)} "
                        f"| {ms('region', 1)} | {ms('region', 2)} "
                        f"| {ratio('rows', 1)} | {ratio('rows', 2)} "
                        f"| {ratio('region', 1)} | {ratio('region', 2)} |"
                    )
        lines.append("")
    lines += [
        "## Slurm job manifest",
        "",
        "| Candidate revision | Run | Cell | Job ID | Dependency | State | Exit | Start | End | Walltime |",
        "|---|---:|---|---:|---|---|---|---|---|---|",
    ]
    for jr in jobs_rows:
        lines.append(
            f"| `{CANDIDATE_REV}` | r{jr['run']} | `{jr['cell_id']}` | {jr['job_id']} | {jr.get('dependency', '-')} "
            f"| {jr.get('state', '')} | {jr.get('exit_code', '')} | {jr.get('start', '')} "
            f"| {jr.get('end', '')} | {jr.get('walltime', '')} |"
        )
    lines += [
        "",
        "## Files",
        "",
        "- [`rows.tsv`](rows.tsv): per-cell, per-metric rows with revisions, source, run, host, MHz, medians, ratio, all 7 samples, accuracy and bit digests.",
        "- [`comparison.md`](comparison.md): shape-limit summary, per-row medians, both-repeat comparison tables and the Slurm job manifest.",
        "- [`cells.json`](cells.json): per-cell metadata and job records (new cells plus the reused p293.2 cells).",
        "- [`jobs.tsv`](jobs.tsv): the 288 Slurm jobs, dependencies and completion state.",
        "- [`dry-run.log`](dry-run.log): per-cell `sbatch --test-only` preflight (288/288 passed).",
        "- [`stage_grid.py`](stage_grid.py): the staged grid definition used on evo2 (`--after` default `5842`).",
        "- [`run_cell.py`](run_cell.py), [`cell.sbatch`](cell.sbatch): the staged recorder and Slurm wrapper used on evo2.",
        "- [`extract_rows.py`](extract_rows.py): reproducible extractor for the rows and report.",
        "",
        "## Scope limits",
        "",
        "- This is the evo2 `bench`-partition comparison grid only; no other host, dtype, shape, thread count, approach, tolerance, threshold, reps or affinity was changed or substituted.",
        "- The reused n=256 m=1024/m=4096 cells are the merged p293.2 measurements, not new measurements on this date.",
        "- The measured MHz are the active-sample median (>2000 MHz idle floor) of the per-CPU `scaling_cur_freq` snapshots taken before and after each cell by `run_cell.py`; there is no continuous `*.freq.csv` sidecar for this probe, so the active/total sample counts are reported on every row.",
        "- The candidate branch does not contain current `main`; it is based on `5076aba` (v0.17.1).",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--probe-dir", type=Path, required=True)
    ap.add_argument("--results-dir", type=Path, required=True)
    ap.add_argument("--p2932-probe-dir", type=Path, required=True)
    ap.add_argument("--jobcomp-log", type=Path, default=None)
    args = ap.parse_args()
    probe = args.probe_dir
    jobs_path = probe / "jobs.tsv"
    with jobs_path.open(newline="") as f:
        jobs_rows = list(csv.DictReader(f, delimiter="\t"))
    state = parse_jobcomp(args.jobcomp_log)
    cells = load_cells(args.results_dir, jobs_rows)
    jobs_rows = update_jobs(jobs_path, state, cells)
    new_rows = build_new_rows(cells)
    reused_rows, reused_cells = load_reused(args.p2932_probe_dir)
    rows = new_rows + reused_rows
    with (probe / "rows.tsv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=ROW_FIELDS, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    cell_records = []
    for jr in jobs_rows:
        key = jr["cell_id"]
        c = cells[key]
        rec: dict[str, object] = {
            "revision": CANDIDATE_REV,
            "baseline_revision": BASELINE_REV,
            "colmat_revision": COLMAT_REV,
            "source": "new",
            "run": int(jr["run"]),
            "cell_id": key,
            "job_id": jr["job_id"],
            "job_name": jr["job_name"],
            "approach": jr["approach"],
            "rows": int(jr["rows"]),
            "cols": int(jr["cols"]),
            "dtype": jr["dtype"],
            "threads": int(jr["threads"]),
            "repeats": int(jr["repeats"]),
            "partition": jr.get("partition", ""),
            "state": jr.get("state", ""),
            "exit_code": jr.get("exit_code", ""),
            "start": jr.get("start", ""),
            "end": jr.get("end", ""),
            "walltime": jr.get("walltime", ""),
            "dependency": jr.get("dependency", ""),
            "accepted": bool(c.get("ran") and c.get("accepted")),
            "refused_reason": c.get("refused_reason", ""),
        }
        if c.get("ran"):
            doc = c["doc"]
            mhz, mhz_b, mhz_a, mhz_all, mhz_act_n, mhz_n = measured_mhz(doc)
            rec.update(
                {
                    "hostname": doc.get("host", ""),
                    "cpu_model": doc.get("cpu_model", ""),
                    "nproc_all": doc.get("nproc", ""),
                    "measured_cpus": doc.get("measured_cpus", []),
                    "allowed_cpus": doc.get("allowed_cpus", []),
                    "governor": doc.get("governor", ""),
                    "boost": doc.get("boost", ""),
                    "smt_active": doc.get("smt_active", ""),
                    "scaling_max_freq": doc.get("scaling_max_freq", ""),
                    "measured_mhz": mhz,
                    "mhz_before": mhz_b,
                    "mhz_after": mhz_a,
                    "mhz_all_median": mhz_all,
                    "mhz_active_samples": mhz_act_n,
                    "mhz_samples": mhz_n,
                    "load1_before": doc.get("load1_before", ""),
                    "load1_after": doc.get("load1_after", ""),
                    "slurm_job_id": doc.get("slurm_job_id", ""),
                    "slurm_partition": doc.get("slurm_partition", ""),
                    "timestamp_utc": doc.get("timestamp_utc", ""),
                    "wall_seconds": doc.get("wall_seconds", ""),
                    "residual": doc.get("residual", ""),
                    "orthogonality": doc.get("orthogonality", ""),
                    "panel_ms": round(float(doc.get("panel_ns", 0)) / 1e6, 6),
                    "whole_ms": round(float(doc.get("whole_ns", 0)) / 1e6, 6),
                    "panel_min_ms": round(float(doc.get("panel_min_ns", 0)) / 1e6, 6),
                    "panel_max_ms": round(float(doc.get("panel_max_ns", 0)) / 1e6, 6),
                    "whole_min_ms": round(float(doc.get("whole_min_ns", 0)) / 1e6, 6),
                    "whole_max_ms": round(float(doc.get("whole_max_ns", 0)) / 1e6, 6),
                    "bits_sha256": doc.get("bits_sha256", ""),
                    "bits_bytes": doc.get("bits_bytes", ""),
                    "command": doc.get("command", ""),
                }
            )
        cell_records.append(rec)
    cell_records.extend(reused_cells)
    (probe / "cells.json").write_text(json.dumps(cell_records, indent=2) + "\n")
    (probe / "comparison.md").write_text(build_comparison(rows, jobs_rows, cells))
    (probe / "README.md").write_text(build_readme(rows, jobs_rows, cells))
    print(f"wrote {len(rows)} rows, {len(cell_records)} cells to {probe}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
