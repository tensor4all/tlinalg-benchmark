#!/usr/bin/env python3
"""Concatenate cells/*.tsv into rows.tsv and build the first/later summary.

The probe emits one `raw` row per QR launch with `index` = launch number
(0..launches-1).  We reuse that field: `first` = index 0 (the first launch
after the warm-up and after sleeping the configured gap), `later` = index >= 1
(the remaining launches of the same loop).  Pooling raw samples across the 3
ABBA rounds gives medians, p5/p95 and B/A per (gap, phase, threads, arm).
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

# Raw QR launches, pooled across rounds, split into first (index 0) / later.
groups = {}       # (threads, gap, phase) -> arm -> [value]
round_groups = {}  # (threads, gap, phase, round) -> arm -> [value]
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
    if r["cell"] != "qr256-gaps" or r["row"] != "qr" or r["kind"] != "raw":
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
    key = (r["threads"], gap, phase)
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
for key in sorted(groups, key=lambda k: (int(k[1]), thread_order.get(k[0], 9), phase_order.get(k[2], 9))):
    threads, gap, phase = key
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
            "qr256-gaps", "qr", threads, str(gap), phase, str(rnd),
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
        "qr256-gaps", "qr", threads, str(gap), phase, "us",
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
    fh.write("| threads | gap ms | phase | n_A | A med | A p5 | A p95 | n_B | B med | B p5 | B p95 | "
             "B/A | n_C | C med | C p5 | C p95 | C/A | rounds B/A |\n")
    fh.write("|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|\n")
    for line in summary[1:]:
        p = line.split("\t")
        cols = [p[2], p[3], p[4], p[6], p[7], p[8], p[9], p[10], p[11], p[12], p[13],
                p[14], p[15], p[16], p[17], p[18], p[19], p[20]]
        fh.write("| " + " | ".join(cols) + " |\n")
    fh.flush()
    os.fsync(fh.fileno())

with open(W / "rounds.tsv", "w") as fh:
    fh.write("\n".join(round_rows) + "\n")
    fh.flush()
    os.fsync(fh.fileno())

print(
    f"harvested {len(rows)} rows into rows.tsv, {len(summary) - 1} summary rows into "
    f"summary.tsv/summary.md, {len(round_rows) - 1} round rows into rounds.tsv"
)
if mhzs:
    print(
        f"hosts={sorted(hosts)} nproc={sorted(nprocs)} "
        f"mhz median={med(mhzs):.1f} p5={pct(mhzs, 5):.1f} p95={pct(mhzs, 95):.1f} n={len(mhzs)}"
    )
