#!/usr/bin/env python3
"""Concatenate cells/*.tsv into rows.tsv and build the summaries.

QR rows (cells qr256-gaps and extra): the probe emits one `raw` row per QR
launch with `index` = launch number (0..launches-1).  We reuse that field:
`first` = index 0 (the first launch after the warm-up and after sleeping the
configured gap; gap 0 means back-to-back launches), `later` = index >= 1.
Pooling raw samples across the ABBA rounds gives medians, p5/p95 and B/A per
(gap, phase, threads, arm).

Extra cell summary rows (broadcast kept, external_only, external_sleep_fork)
and sched_setaffinity count rows are summarised across the ABBA arm runs with
median, p5/p95, min and max for spread.
"""
import glob
import math
import os
import pathlib
import re
import statistics
import sys

W = pathlib.Path.cwd()
COLS = [
    "arm", "cell", "row", "kind", "threads", "variant", "n", "index", "value",
    "unit", "p05", "p95", "min", "max", "moved", "bin_sha", "host", "mhz",
    "nproc", "extra",
]
TAG_RE = re.compile(r"^(.*)_r(\d+)s(\d+)([ab])$")
REF_RE = re.compile(r"^(.*)_refc$")
GAP_RE = re.compile(r"_gap(\d+)$")
OPS_RE = re.compile(r"(?:^|;)ops=(\d+)")


def parse_variant(v):
    m = TAG_RE.match(v)
    if m:
        return m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)
    m = REF_RE.match(v)
    if m:
        return m.group(1), None, None, None
    return v, None, None, None


def pct(vals, p):
    v = sorted(vals)
    n = len(v)
    if n == 0:
        return None
    if n == 1:
        return v[0]
    k = (n - 1) * p / 100.0
    f = math.floor(k)
    c = math.ceil(k)
    if f == c:
        return v[int(k)]
    return v[f] + (v[c] - v[f]) * (k - f)


def med(vals):
    vals = [v for v in vals if v is not None]
    return statistics.median(vals) if vals else None


def fmt(x):
    return "-" if x is None else f"{x:.3f}"


rows = []
for path in sorted(glob.glob(str(W / "cells" / "*.tsv"))):
    with open(path) as fh:
        for line in fh:
            line = line.rstrip("\n")
            if not line:
                continue
            parts = line.split("\t")
            if len(parts) != len(COLS):
                print(f"warning: {path}: {len(parts)} fields, expected {len(COLS)}", file=sys.stderr)
                continue
            rows.append(dict(zip(COLS, parts)))

with open(W / "rows.tsv", "w") as fh:
    fh.write("\t".join(COLS) + "\n")
    for r in rows:
        fh.write("\t".join(r[c] for c in COLS) + "\n")
    fh.flush()
    os.fsync(fh.fileno())

# ---------------------------------------------------------------------------
# QR raw launches, pooled across rounds, split into first (index 0) / later.
groups = {}       # (cell, threads, gap, phase) -> arm -> [value]
round_groups = {}  # (cell, threads, gap, phase, round) -> arm -> [value]
meta = {}
key_mhzs = {}
mhzs = []
hosts = set()
nprocs = set()

for r in rows:
    try:
        m = float(r["mhz"])
        if m > 0:
            mhzs.append(m)
    except ValueError:
        pass
    hosts.add(r["host"])
    nprocs.add(r["nproc"])
    if r["cell"] not in ("qr256-gaps", "extra") or r["row"] != "qr" or r["kind"] != "raw":
        continue
    base, rnd, _slot, _arm = parse_variant(r["variant"])
    gm = GAP_RE.search(base)
    if not gm:
        print(f"warning: no gap in variant {r['variant']}", file=sys.stderr)
        continue
    gap = int(gm.group(1))
    try:
        idx = int(r["index"])
        val = float(r["value"])
    except (TypeError, ValueError):
        continue
    phase = "first" if idx == 0 else "later"
    key = (r["cell"], r["threads"], gap, phase)
    groups.setdefault(key, {}).setdefault(r["arm"], []).append(val)
    meta.setdefault(key, {}).setdefault(r["arm"], r)
    try:
        mv = float(r["mhz"])
        if mv > 0:
            key_mhzs.setdefault(key, []).append(mv)
    except ValueError:
        pass
    if rnd is not None:
        round_groups.setdefault(key + (rnd,), {}).setdefault(r["arm"], []).append(val)

summary = [
    "cell\trow\tthreads\tgap_ms\tphase\tunit\tn_A\tA_med\tA_p05\tA_p95\tn_B\tB_med\tB_p05\tB_p95\t"
    "B_over_A\tn_C\tC_med\tC_p05\tC_p95\tC_over_A\trounds_B_over_A\thost\tmhz\tnproc\tbin_sha_B"
]
round_rows = ["cell\trow\tthreads\tgap_ms\tphase\tround\tA\tB\tB_over_A\tA_n\tB_n"]

phase_order = {"first": 0, "later": 1}
thread_order = {"8": 0, "16": 1}
cell_order = {"qr256-gaps": 0, "extra": 1}
for key in sorted(groups, key=lambda k: (cell_order.get(k[0], 9), int(k[2]), thread_order.get(k[1], 9), phase_order.get(k[3], 9))):
    cell, threads, gap, phase = key
    g = groups[key]
    a_vals = g.get("a", [])
    b_vals = g.get("b", [])
    c_vals = g.get("c", [])
    a, b, c = med(a_vals), med(b_vals), med(c_vals)
    ratio_b = f"{b / a:.4f}" if (a not in (None, 0) and b is not None) else "-"
    ratio_c = f"{c / a:.4f}" if (a not in (None, 0) and c is not None) else "-"
    per_round = []
    for rnd in sorted({k[-1] for k in round_groups if k[:-1] == key}):
        rg = round_groups[key + (rnd,)]
        ra, rb = med(rg.get("a", [])), med(rg.get("b", []))
        rr = f"{rb / ra:.4f}" if (ra not in (None, 0) and rb is not None) else "-"
        per_round.append(f"r{rnd}:{rr}")
        round_rows.append("\t".join([
            cell, "qr", threads, str(gap), phase, str(rnd),
            fmt(ra), fmt(rb), rr,
            str(len(rg.get("a", []))), str(len(rg.get("b", []))),
        ]))
    ma = meta[key].get("b") or meta[key].get("a")
    host = ma["host"]
    nproc = ma["nproc"]
    gmhz = key_mhzs.get(key, [])
    mhz = f"{med(gmhz):.1f}" if gmhz else "-"
    bin_sha_b = meta[key]["b"]["bin_sha"] if "b" in meta[key] else "-"
    summary.append("\t".join([
        cell, "qr", threads, str(gap), phase, "us",
        str(len(a_vals)), fmt(a), fmt(pct(a_vals, 5)), fmt(pct(a_vals, 95)),
        str(len(b_vals)), fmt(b), fmt(pct(b_vals, 5)), fmt(pct(b_vals, 95)),
        ratio_b,
        str(len(c_vals)), fmt(c), fmt(pct(c_vals, 5)), fmt(pct(c_vals, 95)),
        ratio_c,
        ",".join(per_round) or "-",
        host, mhz, nproc, bin_sha_b,
    ]))

with open(W / "summary.tsv", "w") as fh:
    fh.write("\n".join(summary) + "\n")
    fh.flush()
    os.fsync(fh.fileno())

with open(W / "summary.md", "w") as fh:
    fh.write("| cell | threads | gap ms | phase | n_A | A med | A p5 | A p95 | n_B | B med | B p5 | B p95 | "
             "B/A | n_C | C med | C p5 | C p95 | C/A | rounds B/A |\n")
    fh.write("|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|\n")
    for line in summary[1:]:
        p = line.split("\t")
        cols = [p[0], p[2], p[3], p[4], p[6], p[7], p[8], p[9], p[10], p[11], p[12], p[13],
                p[14], p[15], p[16], p[17], p[18], p[19], p[20]]
        fh.write("| " + " | ".join(cols) + " |\n")
    fh.flush()
    os.fsync(fh.fileno())

with open(W / "rounds.tsv", "w") as fh:
    fh.write("\n".join(round_rows) + "\n")
    fh.flush()
    os.fsync(fh.fileno())

# ---------------------------------------------------------------------------
# Extra cell: broadcast/external run medians and sched_setaffinity counts.
extra_groups = {}   # (cell, row, kind, threads, base, index) -> arm -> [value]
extra_rounds = {}   # (cell, row, kind, threads, base, index, round) -> arm -> [value]
extra_meta = {}

for r in rows:
    if r["cell"] != "extra":
        continue
    is_timing = r["row"] in ("broadcast", "external") and r["kind"] == "summary"
    is_count = r["row"] == "sched_setaffinity" and r["kind"] == "count"
    if not (is_timing or is_count):
        continue
    base, rnd, _slot, _arm = parse_variant(r["variant"])
    try:
        val = float(r["value"])
    except (TypeError, ValueError):
        continue
    if is_count:
        om = OPS_RE.search(r["extra"])
        ops = int(om.group(1)) if om else 0
        if ops <= 0:
            continue
        val = val / ops  # calls per op
    key = (r["cell"], r["row"], r["kind"], r["threads"], base, r["index"])
    extra_groups.setdefault(key, {}).setdefault(r["arm"], []).append(val)
    extra_meta.setdefault(key, {}).setdefault(r["arm"], r)
    if rnd is not None:
        extra_rounds.setdefault(key + (rnd,), {}).setdefault(r["arm"], []).append(val)

extra_summary = [
    "cell\trow\tkind\tthreads\tvariant\tunit\tn_A\tA_med\tA_p05\tA_p95\tA_min\tA_max\t"
    "n_B\tB_med\tB_p05\tB_p95\tB_min\tB_max\tB_over_A\t"
    "n_C\tC_med\tC_p05\tC_p95\tC_min\tC_max\tC_over_A\trounds_B_over_A\t"
    "samples_per_run\thost\tmhz\tnproc\tbin_sha_B\tA_extra\tB_extra\tC_extra"
]
extra_round_rows = ["cell\trow\tkind\tthreads\tvariant\tround\tA\tB\tB_over_A\tA_n\tB_n"]

for key in sorted(extra_groups, key=lambda k: (k[1], k[3], k[4], k[5] or "-")):
    cell, row, kind, threads, base, index = key
    g = extra_groups[key]
    unit = "calls/op" if kind == "count" else (extra_meta[key].get("b") or extra_meta[key].get("a"))["unit"]
    vals = {arm: g.get(arm, []) for arm in ("a", "b", "c")}
    stats = {}
    for arm in ("a", "b", "c"):
        v = vals[arm]
        stats[arm] = (
            len(v), med(v), pct(v, 5), pct(v, 95),
            min(v) if v else None, max(v) if v else None,
        )
    a_med = stats["a"][1]
    b_med = stats["b"][1]
    c_med = stats["c"][1]
    ratio_b = f"{b_med / a_med:.4f}" if (a_med not in (None, 0) and b_med is not None) else "-"
    ratio_c = f"{c_med / a_med:.4f}" if (a_med not in (None, 0) and c_med is not None) else "-"
    per_round = []
    for rnd in sorted({k[-1] for k in extra_rounds if k[:-1] == key}):
        rg = extra_rounds[key + (rnd,)]
        ra, rb = med(rg.get("a", [])), med(rg.get("b", []))
        rr = f"{rb / ra:.4f}" if (ra not in (None, 0) and rb is not None) else "-"
        per_round.append(f"r{rnd}:{rr}")
        extra_round_rows.append("\t".join([
            cell, row, kind, threads, base, str(rnd),
            fmt(ra), fmt(rb), rr,
            str(len(rg.get("a", []))), str(len(rg.get("b", []))),
        ]))
    rep = (extra_meta[key].get("b") or extra_meta[key].get("a") or {})
    host = rep.get("host", "-")
    nproc = rep.get("nproc", "-")
    mhzs_k = []
    for r in rows:
        if r["cell"] != "extra":
            continue
        b2, _, _, _ = parse_variant(r["variant"])
        if (r["row"], r["kind"], r["threads"], b2, r["index"]) == (row, kind, threads, base, index):
            try:
                m = float(r["mhz"])
                if m > 0:
                    mhzs_k.append(m)
            except ValueError:
                pass
    mhz = f"{med(mhzs_k):.1f}" if mhzs_k else "-"
    bin_sha_b = (extra_meta[key].get("b") or {}).get("bin_sha", "-")
    s = stats
    extra_summary.append("\t".join([
        cell, row, kind, threads, base, unit,
        str(s["a"][0]), fmt(s["a"][1]), fmt(s["a"][2]), fmt(s["a"][3]), fmt(s["a"][4]), fmt(s["a"][5]),
        str(s["b"][0]), fmt(s["b"][1]), fmt(s["b"][2]), fmt(s["b"][3]), fmt(s["b"][4]), fmt(s["b"][5]),
        ratio_b,
        str(s["c"][0]), fmt(s["c"][1]), fmt(s["c"][2]), fmt(s["c"][3]), fmt(s["c"][4]), fmt(s["c"][5]),
        ratio_c,
        ",".join(per_round) or "-",
        rep.get("n", "-"), host, mhz, nproc, bin_sha_b,
        (extra_meta[key].get("a") or {}).get("extra", "-"),
        (extra_meta[key].get("b") or {}).get("extra", "-"),
        (extra_meta[key].get("c") or {}).get("extra", "-"),
    ]))

with open(W / "summary-extra.tsv", "w") as fh:
    fh.write("\n".join(extra_summary) + "\n")
    fh.flush()
    os.fsync(fh.fileno())

with open(W / "summary-extra.md", "w") as fh:
    fh.write("| row | kind | T | variant | unit | n_A | A med | A min | A max | n_B | B med | B min | B max | "
             "B/A | n_C | C med | C min | C max | C/A | rounds B/A |\n")
    fh.write("|---|---|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|\n")
    for line in extra_summary[1:]:
        p = line.split("\t")
        cols = [p[1], p[2], p[3], p[4], p[5], p[6], p[7], p[10], p[11], p[12], p[13], p[16], p[17],
                p[18], p[19], p[20], p[23], p[24], p[25], p[26]]
        fh.write("| " + " | ".join(cols) + " |\n")
    fh.flush()
    os.fsync(fh.fileno())

with open(W / "rounds-extra.tsv", "w") as fh:
    fh.write("\n".join(extra_round_rows) + "\n")
    fh.flush()
    os.fsync(fh.fileno())

print(
    f"harvested {len(rows)} rows into rows.tsv, {len(summary) - 1} summary rows into "
    f"summary.tsv/summary.md, {len(round_rows) - 1} round rows into rounds.tsv, "
    f"{len(extra_summary) - 1} extra summary rows into summary-extra.tsv/summary-extra.md"
)
if mhzs:
    print(
        f"hosts={sorted(hosts)} nproc={sorted(nprocs)} "
        f"mhz median={med(mhzs):.1f} p5={pct(mhzs, 5):.1f} p95={pct(mhzs, 95):.1f} n={len(mhzs)}"
    )
