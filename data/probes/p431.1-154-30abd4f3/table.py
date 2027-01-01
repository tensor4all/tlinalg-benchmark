#!/usr/bin/env python3
"""Pool per-launch raw samples per arm (or summary values when no raw rows) and emit table.tsv/table.md."""
import glob, math, os, re, statistics, sys

W = os.path.dirname(os.path.abspath(__file__))
COLS = [
    "arm","cell","row","kind","threads","variant","n","index","value","unit",
    "p05","p95","min","max","moved","bin_sha","host","mhz","nproc","extra",
]
TAG_RE = re.compile(r"^(.*)_r(\d+)s(\d+)([ab])$")
REF_RE = re.compile(r"^(.*)_refc$")
PAUSE_RE = re.compile(r"pause_ms=(\d+)")

def base_variant(v):
    m = TAG_RE.match(v)
    if m: return m.group(1)
    m = REF_RE.match(v)
    if m: return m.group(1)
    return v

def pct(vals, p):
    v = sorted(vals)
    n = len(v)
    if n == 1: return v[0]
    k = (n - 1) * p / 100.0
    f = math.floor(k); c = math.ceil(k)
    if f == c: return v[int(k)]
    return v[f] + (v[c] - v[f]) * (k - f)

def fmt(x, unit=None):
    if x is None: return "-"
    if unit in ("us","ns") or abs(x) >= 100:
        return f"{x:.1f}" if abs(x) >= 100 else f"{x:.3f}"
    return f"{x:.3f}"

rows = []
for path in sorted(glob.glob(os.path.join(W, "cells", "*.tsv"))):
    with open(path) as fh:
        for line in fh:
            line = line.rstrip("\n")
            if not line: continue
            p = line.split("\t")
            if len(p) != len(COLS):
                print("warn", path, len(p), file=sys.stderr); continue
            rows.append(dict(zip(COLS, p)))

# Build groups
groups = {}   # key -> arm -> list[float]
meta = {}
raw_cells = set()  # (cell,row,threads,base) covered by raw rows
for r in rows:
    if r["kind"] == "raw":
        raw_cells.add((r["cell"], r["row"], r["threads"], base_variant(r["variant"])))

for r in rows:
    cell, row, kind, th, var, idx = r["cell"], r["row"], r["kind"], r["threads"], r["variant"], r["index"]
    bv = base_variant(var)
    try: val = float(r["value"])
    except ValueError: continue
    extra_label = ""
    if kind == "raw":
        if cell == "issue33-w16":
            m = PAUSE_RE.search(r["extra"])
            pm = m.group(1) if m else "?"
            key = (cell, row, "raw", th, bv, f" [pause={pm}ms]")
        else:
            key = (cell, row, "raw", th, bv, "")
    else:
        # skip summary rows already covered by pooled raw samples (qr/gemm cells)
        if (cell, row, th, bv) in raw_cells:
            continue
        if row == "participant":
            key = (cell, row, kind, th, bv, "")
        else:
            key = (cell, row, kind, th, bv, "")
    groups.setdefault(key, {}).setdefault(r["arm"], []).append(val)
    meta.setdefault(key, r)

def sort_key(item):
    key = item[0]
    cell, row, kind, th, bv, extra = key
    # priority order
    if cell == "qr256-gap20":
        p1 = 0
        rorder = {"qr": 0, "qr_split8422": 1}.get(row, 9)
        torder = {"8": 0, "16": 1}.get(th, 9)
        return (p1, rorder, torder, bv, extra)
    if cell == "masks":
        # masks-8422 next: split[8,4,2,2] participant first, then mask_check, then other layouts
        if row == "participant" and bv == "split[8,4,2,2]":
            return (1, 0, 0, th, bv, extra)
        if row == "mask_check":
            return (1, 1, 0, th, bv, extra)
        return (1, 2, 0, th, bv, extra)
    cell_order = ["gemm512-2t","gemm-sweep","broadcast8","external8","entry-splits",
                  "colmat-loop","issue33-w16","count-strace"]
    co = cell_order.index(cell) if cell in cell_order else 50
    # natural order within cell
    if cell == "gemm-sweep":
        m = re.match(r"n(\d+)_", bv)
        vorder = int(m.group(1)) if m else 0
    else:
        vorder = 0
    row_order = row
    return (2 + co, vorder, row_order, th, bv, extra)

def get(arm_vals):
    if not arm_vals: return (0, None, None, None)
    return (len(arm_vals), statistics.median(arm_vals), pct(arm_vals, 5), pct(arm_vals, 95))

lines = ["\t".join([
    "cell","row","kind","threads","variant","unit",
    "n_A","med_A","p5_A","p95_A",
    "n_B","med_B","p5_B","p95_B","B_over_A",
    "n_C","med_C","p5_C","p95_C","C_over_A",
])]
md = ["| cell | row | kind | T | variant | unit | n_A | med_A | p5_A | p95_A | n_B | med_B | p5_B | p95_B | B/A | n_C | med_C | p5_C | p95_C | C/A |",
      "|---|---|---|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]

for key, arms in sorted(groups.items(), key=sort_key):
    cell, row, kind, th, bv, extra = key
    unit = meta[key]["unit"]
    nA, mA, p5A, p95A = get(arms.get("a", []))
    nB, mB, p5B, p95B = get(arms.get("b", []))
    nC, mC, p5C, p95C = get(arms.get("c", []))
    rBA = f"{mB/mA:.4f}" if (mA not in (None, 0) and mB is not None) else "-"
    rCA = f"{mC/mA:.4f}" if (mA not in (None, 0) and mC is not None) else "-"
    vlabel = bv + extra
    rec = [
        cell, row, kind, th, vlabel, unit,
        str(nA), fmt(mA, unit), fmt(p5A, unit), fmt(p95A, unit),
        str(nB), fmt(mB, unit), fmt(p5B, unit), fmt(p95B, unit), rBA,
        str(nC), fmt(mC, unit), fmt(p5C, unit), fmt(p95C, unit), rCA,
    ]
    lines.append("\t".join(rec))
    md.append("| " + " | ".join(rec) + " |")

with open(os.path.join(W, "table.tsv"), "w") as fh:
    fh.write("\n".join(lines) + "\n")
with open(os.path.join(W, "table.md"), "w") as fh:
    fh.write("\n".join(md) + "\n")

# host/mhz/nproc summary from raw+summary rows (exclude masks placeholder 2000)
mhzs = []
hosts = set(); nprocs = set()
for r in rows:
    try: m = float(r["mhz"])
    except ValueError: continue
    if r["cell"] == "masks" and m == 2000.0: continue
    if m > 0: mhzs.append(m)
    hosts.add(r["host"]); nprocs.add(r["nproc"])
print(f"table rows: {len(lines)-1}")
print("hosts:", sorted(hosts), "nproc:", sorted(nprocs))
if mhzs:
    print(f"mhz: median={statistics.median(mhzs):.1f} p5={pct(mhzs,5):.1f} p95={pct(mhzs,95):.1f} min={min(mhzs):.1f} max={max(mhzs):.1f} n={len(mhzs)}")
