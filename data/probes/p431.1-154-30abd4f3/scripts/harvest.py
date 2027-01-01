#!/usr/bin/env python3
"""Concatenate cells/*.tsv into rows.tsv and build summary.tsv / summary.md / rounds.tsv."""
import glob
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


def parse_variant(v):
    m = TAG_RE.match(v)
    if m:
        return m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)
    m = REF_RE.match(v)
    if m:
        return m.group(1), None, None, None
    return v, None, None, None


def fmt(x):
    return "-" if x is None else f"{x:.3f}"


def med(vals):
    vals = [v for v in vals if v is not None]
    return statistics.median(vals) if vals else None


def num(s):
    try:
        return float(s)
    except (TypeError, ValueError):
        return None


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

# Group rows for summary/round tables.
groups = {}
round_groups = {}
for r in rows:
    if r["kind"] not in ("summary", "serial", "count", "mask"):
        continue
    base, rnd, slot, _ = parse_variant(r["variant"])
    key = (r["cell"], r["row"], r["kind"], r["threads"], base, r["index"])
    v = num(r["value"])
    if v is None:
        continue
    groups.setdefault(key, {}).setdefault(r["arm"], []).append(r)
    if rnd is not None:
        rkey = key + (rnd,)
        round_groups.setdefault(rkey, {}).setdefault(r["arm"], []).append(v)

summary = [
    "cell\trow\tkind\tthreads\tvariant\tindex\tn\tunit\tA\tB\tC\tB_over_A\tC_over_A\t"
    "moved_B\tbin_sha_B\thost\tmhz\tnproc\tA_n\tB_n\tC_n\trounds_B_over_A\tA_extra\tB_extra\tC_extra"
]
round_rows = ["cell\trow\tkind\tthreads\tvariant\tindex\tround\tA\tB\tB_over_A\tA_n\tB_n"]

for key in sorted(groups):
    cell, row, kind, threads, base, index = key
    g = groups[key]
    vals = {arm: [num(x["value"]) for x in rs] for arm, rs in g.items()}
    a = med(vals.get("a", []))
    b = med(vals.get("b", []))
    c = med(vals.get("c", []))
    ratio_b = f"{b / a:.4f}" if (a not in (None, 0) and b is not None) else "-"
    ratio_c = f"{c / a:.4f}" if (a not in (None, 0) and c is not None) else "-"

    # Per-round medians and ratios.
    per_round = []
    for rnd in sorted({k[-1] for k in round_groups if k[:-1] == key}):
        rg = round_groups[key + (rnd,)]
        ra = med(rg.get("a", []))
        rb = med(rg.get("b", []))
        rr = f"{rb / ra:.4f}" if (ra not in (None, 0) and rb is not None) else "-"
        per_round.append(f"r{rnd}:{rr}")
        round_rows.append("\t".join([
            cell, row, kind, threads, base, index, str(rnd),
            fmt(ra), fmt(rb), rr,
            str(len(rg.get("a", []))), str(len(rg.get("b", []))),
        ]))

    def first(arm, col):
        rs = g.get(arm) or []
        return rs[0][col] if rs else "-"

    def moved_sum(arm):
        rs = g.get(arm) or []
        mv = [int(x["moved"]) for x in rs if x["moved"].lstrip("-").isdigit()]
        return str(sum(mv)) if mv else "-"

    b_rows = g.get("b") or g.get("a") or []
    host = b_rows[0]["host"] if b_rows else "-"
    nproc = b_rows[0]["nproc"] if b_rows else "-"
    mhzs = [num(x["mhz"]) for x in b_rows if num(x["mhz"]) is not None]
    mhz = f"{med(mhzs):.1f}" if mhzs else "-"
    n = (g.get("b") or g.get("a") or [{}])[0].get("n", "-")
    unit = (g.get("b") or g.get("a") or [{}])[0].get("unit", "-")

    summary.append("\t".join([
        cell, row, kind, threads, base, index, n, unit,
        fmt(a), fmt(b), fmt(c), ratio_b, ratio_c,
        moved_sum("b"), first("b", "bin_sha"), host, mhz, nproc,
        str(len(vals.get("a", []))), str(len(vals.get("b", []))), str(len(vals.get("c", []))),
        ",".join(per_round) or "-",
        first("a", "extra"), first("b", "extra"), first("c", "extra"),
    ]))

with open(W / "summary.tsv", "w") as fh:
    fh.write("\n".join(summary) + "\n")
    fh.flush()
    os.fsync(fh.fileno())

with open(W / "summary.md", "w") as fh:
    fh.write("| cell | row | kind | T | variant | idx | n | unit | A | B | C | B/A | C/A | A_n | B_n | C_n | rounds B/A |\n")
    fh.write("|---|---|---|---:|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|\n")
    for line in summary[1:]:
        p = line.split("\t")
        cols = [p[0], p[1], p[2], p[3], p[4], p[5], p[6], p[7], p[8], p[9], p[10],
                p[11], p[12], p[18], p[19], p[20], p[21]]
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
