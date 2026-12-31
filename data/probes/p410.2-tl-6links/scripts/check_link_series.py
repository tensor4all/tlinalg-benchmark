#!/usr/bin/env python3
"""Guard for link-series manifests and symbol placement.

Rule: a link series checks that the sha256 of the links of one arm differ
before it measures. Two links of the same arm with the same sha256 mean the
relink restored the same binary, so the series is not independent placements
and must not be measured as one.
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
CRATE_LEN_RE = re.compile(r"_(\d+)")
KERNEL_MARKER = "apply_block_householder_on_the_left_in_place_generic11ApplyOnLeft"
COMPLEX_MARKER = "11ComplexImpl"


def read_links_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        if reader.fieldnames is None:
            raise ValueError(f"{path}: empty manifest")
        missing = {"arm", "link", "sha256"} - set(reader.fieldnames)
        if missing:
            raise ValueError(f"{path}: missing column(s): {', '.join(sorted(missing))}")
        return list(reader)


def check_links(path: Path) -> int:
    try:
        rows = read_links_tsv(path)
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    by_arm: dict[str, dict[str, set[str]]] = {}
    bad = False
    for row in rows:
        arm = (row.get("arm") or "").strip()
        link = (row.get("link") or "").strip()
        sha = (row.get("sha256") or "").strip().lower()
        if not arm or not link:
            print(f"ERROR: {path}: row with empty arm or link: {row}", file=sys.stderr)
            bad = True
            continue
        if not SHA256_RE.fullmatch(sha):
            print(f"ERROR: {path}: arm {arm} link {link}: invalid sha256 {sha!r}", file=sys.stderr)
            bad = True
            continue
        by_arm.setdefault(arm, {}).setdefault(link, set()).add(sha)

    if bad:
        return 2

    refused = False
    for arm, links in sorted(by_arm.items()):
        seen: dict[str, str] = {}
        for link, shas in sorted(links.items(), key=lambda item: (len(item[0]), item[0])):
            if len(shas) > 1:
                print(
                    f"ERROR: arm {arm} link {link} has conflicting sha256 values: "
                    f"{', '.join(sorted(shas))}",
                    file=sys.stderr,
                )
                refused = True
                continue
            sha = next(iter(shas))
            if sha in seen:
                print(
                    f"REFUSED: arm {arm} links {seen[sha]} and {link} have the same "
                    f"sha256 {sha}; relinking restored the same binary, so a link "
                    f"series must check that its links differ before it measures",
                    file=sys.stderr,
                )
                refused = True
            else:
                seen[sha] = link

    if refused:
        return 1
    print(f"OK: {len(by_arm)} arm(s), {len(rows)} link row(s), all link sha256 differ per arm")
    return 0


def symbol_crate(symbol: str) -> str | None:
    matches = list(CRATE_LEN_RE.finditer(symbol))
    if not matches:
        return None
    match = matches[-1]
    length = int(match.group(1))
    return symbol[match.end():match.end() + length]


def find_symbol(path: Path, kb: str) -> int:
    try:
        lines = path.read_text().splitlines()
    except OSError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    candidates: list[tuple[str | None, int, str]] = []
    for line in lines:
        parts = line.split()
        if len(parts) < 3:
            continue
        addr_text, _kind, symbol = parts[0], parts[1], parts[2]
        if KERNEL_MARKER not in symbol or COMPLEX_MARKER not in symbol:
            continue
        if kb and kb not in symbol:
            continue
        try:
            addr = int(addr_text, 16)
        except ValueError:
            continue
        candidates.append((symbol_crate(symbol), addr, symbol))

    if not candidates:
        print(f"ERROR: {path}: no matching complex rank-one kernel symbol ({kb})", file=sys.stderr)
        return 2

    executed = [item for item in candidates if item[0] == "tlinalg"]
    chosen = executed[0] if executed else next(
        (item for item in candidates if item[0] != "tlinalg_bench"), candidates[0]
    )
    crate, addr, symbol = chosen
    print(f"0x{addr:x}\tmod64={addr % 64}\tcrate={crate or 'unknown'}\tsymbol={symbol}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check link-series manifests and symbol placement (p410.1 rule)."
    )
    sub = parser.add_subparsers(dest="command", required=True)
    links = sub.add_parser("links", help="refuse when two links of one arm share a sha256")
    links.add_argument("manifest", type=Path)
    nm = sub.add_parser("nm", help="report the executed tlinalg-crate kernel symbol address")
    nm.add_argument("nm_file", type=Path)
    nm.add_argument("--kb", default="Kb0", help="monomorphisation key (default: Kb0)")
    args = parser.parse_args(argv)

    if args.command == "links":
        return check_links(args.manifest)
    return find_symbol(args.nm_file, args.kb)


if __name__ == "__main__":
    sys.exit(main())
