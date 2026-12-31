#!/usr/bin/env python3
"""Harvest p410.2 tlbench runs, links, summary and placement from the evo2 work folder."""
import csv
import json
import pathlib
import re
import statistics
import sys
import yaml

ROOT = pathlib.Path(__file__).resolve().parent
PROFILE = "evo2-zen5-16c-smt-off"
LABEL_RE = re.compile(
    r"p410\.2-tl-(?P<shape>[0-9x]+)-r(?P<round>\d+)-s(?P<slot>\d+)-"
    r"(?P<arm>[ab])-l(?P<seed>\d+)-j(?P<job>[A-Za-z0-9_.-]+)")


def read_links():
    rows = []
    for p in sorted((ROOT / "links").glob("links-*-tl-*.tsv")):
        with p.open(newline="") as fh:
            for r in csv.DictReader(fh, delimiter="\t"):
                if r.get("job_id"):
                    rows.append(r)
    return rows


def read_runs(links_by_label):
    rows = []
    root = ROOT / "harness-tl" / "data/results" / PROFILE / "tlinalg-scaling"
    if not root.is_dir():
        return rows
    for d in sorted(root.iterdir()):
        if not d.is_dir() or not (d / "run.yaml").is_file():
            continue
        m = LABEL_RE.search(d.name)
        if not m:
            continue
        meta = m.groupdict()
        y = yaml.safe_load((d / "run.yaml").read_text())
        lib = y["library"]["commit"]
        hcom = y["harness"]["commit"]
        tk = y["toolkit"]["commit"]
        label = d.name[d.name.index("p410.2-tl-"):]
        link = links_by_label.get(label, {})
        for csvp in sorted(d.glob("run*.csv")):
            if ".freq." in csvp.name:
                continue
            with csvp.open(newline="") as fh:
                for r in csv.DictReader(fh):
                    if r.get("status") != "ok":
                        continue
                    samples = [float(x) for x in r["samples_ms"].strip("[]").split(",") if x.strip()]
                    rows.append({
                        "harness": "tlbench",
                        "library_commit": lib,
                        "harness_commit": hcom,
                        "toolkit_commit": tk,
                        "colmat_rev": link.get("colmat_rev", ""),
                        "job_id": meta["job"],
                        "shape": meta["shape"],
                        "round": meta["round"],
                        "slot": meta["slot"],
                        "arm": meta["arm"],
                        "link_seed": meta["seed"],
                        "family": r.get("family", ""),
                        "regime": r.get("regime", ""),
                        "engine": r.get("row", ""),
                        "dtype": r.get("dtype", ""),
                        "threads": r.get("threads", ""),
                        "status": r.get("status", ""),
                        "median_ms": r.get("total_ms", ""),
                        "min_ms": min(samples) if samples else "",
                        "max_ms": max(samples) if samples else "",
                        "samples_ms": r.get("samples_ms", ""),
                        "binary": link.get("binary", ""),
                        "sha256": link.get("sha256", ""),
                        "kb0_addrs": link.get("kb0_addrs", ""),
                        "kb0_mods": link.get("kb0_mods", ""),
                        "kb1_addrs": link.get("kb1_addrs", ""),
                        "kb1_mods": link.get("kb1_mods", ""),
                        "label": label,
                        "run_dir": str(d.relative_to(ROOT)),
                    })
    return rows


def write_tsv(path, rows, fields):
    with path.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, delimiter="\t", extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow(r)


def main():
    links = read_links()
    if links:
        fields = list(links[0].keys())
        if "link" not in fields:
            fields.append("link")
        for r in links:
            r.setdefault("link", r.get("link_seed", ""))
        write_tsv(ROOT / "links.tsv", links, fields)
    links_by_label = {r.get("label", ""): r for r in links}
    rows = read_runs(links_by_label)
    rows.sort(key=lambda r: (r["shape"], int(r["round"]), int(r["slot"]),
                             r["arm"], r["engine"], r["run_dir"]))
    if rows:
        write_tsv(ROOT / "rows.tsv", rows, list(rows[0].keys()))
        with (ROOT / "rows.csv").open("w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), lineterminator="\n")
            w.writeheader()
            for r in rows:
                w.writerow(r)
    groups = {}
    for r in rows:
        key = (r["shape"], r["arm"], r["engine"], r["family"])
        groups.setdefault(key, []).append((float(r["median_ms"]), r))
    summary = []
    for key, vals in sorted(groups.items()):
        ms = [v[0] for v in vals]
        mods48 = sum(1 for _, r in vals if "48" in str(r["kb0_mods"]).split(","))
        summary.append({
            "harness": "tlbench", "shape": key[0], "arm": key[1], "engine": key[2], "family": key[3],
            "n": len(ms), "median_ms": statistics.median(ms), "min_ms": min(ms), "max_ms": max(ms),
            "links_kb0_48": mods48,
        })
    if summary:
        write_tsv(ROOT / "summary.tsv", summary, list(summary[0].keys()))
    placement = []
    for p in sorted((ROOT / "placement").glob("build-*.tsv")):
        placement.append(p.read_text())
    (ROOT / "placement_build.tsv").write_text("".join(placement))
    expected = set()
    for shape in ("4096x256", "512x64"):
        for round in (1, 2, 3):
            for slot, arm in ((1, "a"), (2, "b"), (3, "b"), (4, "a")):
                seed = 2 * round - 1 if slot <= 2 else 2 * round
                expected.add(f"p410.2-tl-{shape}-r{round}-s{slot}-{arm}-l{seed}")
    seen = set()
    for r in rows:
        m = LABEL_RE.search(r["label"])
        if m:
            seen.add(r["label"])
    # labels in rows include job suffix; compare prefix without -j<id>
    seen_norm = {re.sub(r"-j[^-]+$", "", l) for l in seen}
    missing = sorted(expected - seen_norm)
    (ROOT / "summary.json").write_text(json.dumps({
        "rows": len(rows), "summary": summary, "links": links, "missing": missing,
    }, indent=2) + "\n")
    print(f"harvested {len(rows)} rows, {len(summary)} summary groups, {len(links)} links, missing={missing}")


if __name__ == "__main__":
    main()
