#!/usr/bin/env python3
"""Record nm % 64 placement of the colmat complex rank-one kernel symbols (p410.2)."""
import argparse
import hashlib
import pathlib
import subprocess
import sys


def collect(binary):
    out = subprocess.check_output(["nm", binary], text=True)
    rows = []
    for line in out.splitlines():
        parts = line.split()
        if len(parts) < 3:
            continue
        addr, typ, name = parts[0], parts[1], parts[2]
        if "6colmat6linalg11householder" not in name:
            continue
        if "ApplyOnLeft" not in name:
            continue
        if "ComplexImpldE" not in name:
            continue
        if "Kb0_" in name:
            kind = "kb0"
        elif "Kb1_" in name:
            kind = "kb1"
        else:
            kind = "other"
        rows.append((kind, addr, int(addr, 16) % 64, name))
    return rows


def sha256(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


def summarize(binary):
    rows = collect(binary)

    def pick(kind):
        suffix = ("fbench", "tlinalg_bench")
        cand = [r for r in rows if r[0] == kind and r[3].endswith(suffix)]
        if not cand:
            cand = [r for r in rows if r[0] == kind]
        return cand

    def fmt(cand):
        addrs = ",".join(r[1] for r in cand)
        mods = ",".join(str(r[2]) for r in cand)
        return addrs, mods

    kb0_addrs, kb0_mods = fmt(pick("kb0"))
    kb1_addrs, kb1_mods = fmt(pick("kb1"))
    return kb0_addrs, kb0_mods, kb1_addrs, kb1_mods


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=None)
    ap.add_argument("--summary", default=None)
    ap.add_argument("--fields", default=None)
    ap.add_argument("pairs", nargs="*")
    args = ap.parse_args()
    if args.summary:
        print("\t".join(summarize(args.summary)))
        return
    if args.fields:
        print("\t".join(summarize(args.fields)))
        return
    lines = ["label\tbinary\tsha256\tkind\taddr\taddr_mod64\tsymbol"]
    for item in args.pairs:
        label, binary = item.split(":", 1)
        sha = sha256(binary)
        for kind, addr, mod, name in collect(binary):
            lines.append(f"{label}\t{binary}\t{sha}\t{kind}\t{addr}\t{mod}\t{name}")
    text = "\n".join(lines) + "\n"
    if args.out:
        pathlib.Path(args.out).write_text(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
