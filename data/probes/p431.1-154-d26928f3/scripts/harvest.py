#!/usr/bin/env python3
"""Concatenate cells/*.tsv into rows.tsv and build summary.tsv / summary.md."""
import glob
import os
import pathlib
import sys

W = pathlib.Path.cwd()
COLS = [
    "arm", "cell", "row", "kind", "threads", "variant", "n", "index", "value",
    "unit", "p05", "p95", "min", "max", "moved", "bin_sha", "host", "mhz",
    "nproc", "extra",
]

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

# pivot summaries by (cell, row, threads, variant)
groups = {}
for r in rows:
    if r["kind"] not in ("summary", "serial", "count", "mask"):
        continue
    key = (r["cell"], r["row"], r["threads"], r["variant"], r["kind"])
    groups.setdefault(key, {})[r["arm"]] = r

out = [
    "cell\trow\tkind\tthreads\tvariant\tn\tunit\tA\tB\tC\tB_over_A\tC_over_A\tmoved_B\tbin_sha_B\thost\tmhz\tnproc"
]
for key in sorted(groups):
    cell, row, threads, variant, kind = key
    g = groups[key]
    def val(arm):
        r = g.get(arm)
        if not r:
            return None
        return float(r["value"])
    a, b, c = val("a"), val("b"), val("c")
    ratio_b = f"{b / a:.4f}" if (a and b and a != 0) else "-"
    ratio_c = f"{c / a:.4f}" if (a and c and a != 0) else "-"
    rb = g.get("b") or g.get("a") or {}
    fmt = lambda x: "-" if x is None else f"{x:.3f}"
    out.append("\t".join([
        cell, row, kind, threads, variant,
        str((g.get("a") or g.get("b") or {}).get("n", "-")),
        (g.get("a") or g.get("b") or {}).get("unit", "-"),
        fmt(a), fmt(b), fmt(c), ratio_b, ratio_c,
        (g.get("b") or {}).get("moved", "-"),
        (g.get("b") or {}).get("bin_sha", "-"),
        rb.get("host", "-"), rb.get("mhz", "-"), rb.get("nproc", "-"),
    ]))

with open(W / "summary.tsv", "w") as fh:
    fh.write("\n".join(out) + "\n")
    fh.flush()
    os.fsync(fh.fileno())
with open(W / "summary.md", "w") as fh:
    fh.write("| cell | row | kind | T | variant | n | unit | A | B | C | B/A | C/A | moved B |\n")
    fh.write("|---|---|---|---:|---|---:|---|---:|---:|---:|---:|---:|---:|\n")
    for line in out[1:]:
        p = line.split("\t")
        fh.write("| " + " | ".join(p[:13]) + " |\n")
    fh.flush()
    os.fsync(fh.fileno())
print(f"harvested {len(rows)} rows into rows.tsv, {len(out) - 1} summary rows into summary.tsv/summary.md")
