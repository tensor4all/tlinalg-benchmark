#!/usr/bin/env python3
"""Summarize the p410.2 tlbench six-link ABBA probe.

Reads rows.tsv and the per-arm build link manifests (build/links-build-*.tsv),
writes links.tsv (six distinct links per arm), summary.tsv, summary.json and
summary_table.md in this directory. All medians are milliseconds.

Arm A = before (tlinalg v0.17.1 + colmat v0.37.1).
Arm B = after  (tlinalg 08799fcc + colmat #526 head patched as p407.1 after).
Criterion: a cell differs materially when |B/A - 1| > 3 %.
"""
from __future__ import annotations

import csv
import json
import pathlib
import statistics

ROOT = pathlib.Path(__file__).resolve().parent
SHAPES = ("4096x256", "512x64")
ARMS = ("a", "b")
ENGINE = "faer-1lane"
FAMILY = "householder_factor"
THRESHOLD = 0.03


def read_tsv(path):
    with path.open(newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def write_tsv(path, rows, fields):
    with path.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, delimiter="\t", lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in fields})


def read_build_links():
    rows = []
    for arm in ARMS:
        for r in read_tsv(ROOT / "build" / f"links-build-{arm}.tsv"):
            rows.append({
                "arm": r["arm"],
                "link": r["link"],
                "link_seed": r["link_seed"],
                "sha256": r["sha256"],
                "kb0_addrs": r["kb0_addrs"],
                "kb0_mods": r["kb0_mods"],
                "kb1_addrs": r["kb1_addrs"],
                "kb1_mods": r["kb1_mods"],
                "binary": r["binary"],
            })
    return rows


def freq_stats():
    try:
        import yaml
    except Exception:
        return None
    root = ROOT / "harness-tl" / "data" / "results" / "evo2-zen5-16c-smt-off" / "tlinalg-scaling"
    if not root.is_dir():
        return None
    run_mins, run_meds, raw_min, raw_max = [], [], 10**12, 0
    below = 0
    for d in sorted(root.iterdir()):
        if not d.is_dir() or not (d / "run.yaml").is_file():
            continue
        y = yaml.safe_load((d / "run.yaml").read_text())
        f = y["threads"]["frequency"]
        fk = f["freq_khz"]
        run_mins.append(fk["min"])
        run_meds.append(fk["median"])
        below += int(bool(f.get("frequency_below_floor")))
        for p in d.glob("*.freq.csv"):
            with p.open(newline="") as fh:
                for r in csv.DictReader(fh):
                    v = int(r["freq_khz"])
                    raw_min = min(raw_min, v)
                    raw_max = max(raw_max, v)
    return {
        "runs": len(run_meds),
        "run_median_min_mhz": min(run_meds) / 1000.0,
        "run_median_max_mhz": max(run_meds) / 1000.0,
        "run_min_mhz": min(run_mins) / 1000.0,
        "raw_sample_min_mhz": raw_min / 1000.0,
        "raw_sample_max_mhz": raw_max / 1000.0,
        "runs_below_floor": below,
        "floor_mhz": 2850.0,
    }


def main():
    rows = read_tsv(ROOT / "rows.tsv")
    links = read_build_links()

    # Link-series checks.
    shas = {}
    for arm in ARMS:
        arm_links = [r for r in links if r["arm"] == arm]
        assert len(arm_links) == 6, (arm, len(arm_links))
        assert sorted(int(r["link"]) for r in arm_links) == [1, 2, 3, 4, 5, 6]
        shas[arm] = {r["sha256"] for r in arm_links}
        assert len(shas[arm]) == 6, f"arm {arm}: duplicate link sha256"
        for r in arm_links:
            assert r["link"] == r["link_seed"]
    assert not (shas["a"] & shas["b"]), "arm A and arm B share a link sha256"
    # Every measured row's (arm, link_seed) sha must match the link manifest.
    manifest = {(r["arm"], r["link_seed"]): r["sha256"] for r in links}
    for r in rows:
        assert r["sha256"] == manifest[(r["arm"], r["link_seed"])], r["label"]
        assert r["status"] == "ok" and r["engine"] == ENGINE and r["threads"] == "1"

    write_tsv(ROOT / "links.tsv", links, [
        "arm", "link", "link_seed", "sha256", "kb0_addrs", "kb0_mods",
        "kb1_addrs", "kb1_mods", "binary",
    ])

    summary = []
    cells = []
    for shape in SHAPES:
        srows = [r for r in rows if r["shape"] == shape]
        arm_stats = {}
        for arm in ARMS:
            ar = [r for r in srows if r["arm"] == arm]
            ms = [float(r["median_ms"]) for r in ar]
            slots = {}
            for r in ar:
                slots.setdefault((int(r["round"]), int(r["slot"]), r["link_seed"]), []).append(
                    float(r["median_ms"]))
            slot_meds = {k: statistics.median(v) for k, v in slots.items()}
            link_meds = {}
            for (rnd, slot, seed), med in slot_meds.items():
                link_meds[int(seed)] = med
            arm_stats[arm] = {
                "n_rows": len(ms),
                "n_links": len(link_meds),
                "median_ms": statistics.median(ms),
                "median_link_ms": statistics.median(link_meds.values()),
                "min_ms": min(ms),
                "max_ms": max(ms),
                "link_medians_ms": link_meds,
                "slot_medians": slot_meds,
                "links_kb0_48": sum(1 for r in ar if "48" in str(r["kb0_mods"]).split(",")),
            }
            summary.append({
                "harness": "tlbench", "shape": shape, "arm": arm, "engine": ENGINE,
                "family": FAMILY, "n": len(ms), "median_ms": statistics.median(ms),
                "min_ms": min(ms), "max_ms": max(ms),
                "links_kb0_48": arm_stats[arm]["links_kb0_48"],
            })
        a = arm_stats["a"]
        b = arm_stats["b"]
        ratio = b["median_ms"] / a["median_ms"]
        ratio_link = b["median_link_ms"] / a["median_link_ms"]
        rounds = []
        for rnd in (1, 2, 3):
            rm = {}
            for arm in ARMS:
                vals = [v for (r, s, seed), v in arm_stats[arm]["slot_medians"].items() if r == rnd]
                rm[arm] = statistics.median(vals)
            rounds.append({
                "round": rnd,
                "a_ms": rm["a"], "b_ms": rm["b"],
                "b_over_a": rm["b"] / rm["a"],
                "pct": (rm["b"] / rm["a"] - 1.0) * 100.0,
            })
        per_link = []
        for seed in range(1, 7):
            av = a["link_medians_ms"][seed]
            bv = b["link_medians_ms"][seed]
            per_link.append({
                "link_seed": seed,
                "a_ms": av, "b_ms": bv,
                "b_over_a": bv / av,
                "pct": (bv / av - 1.0) * 100.0,
            })
        # Within-slot process-set A/A (run1/run0), rows.tsv keeps run0 then run1.
        by_label = {}
        for r in srows:
            by_label.setdefault(r["label"], []).append(float(r["median_ms"]))
        aa = []
        for label, vals in sorted(by_label.items()):
            assert len(vals) == 2, (label, vals)
            aa.append(vals[1] / vals[0])
        cells.append({
            "shape": shape,
            "a": {k: v for k, v in a.items() if k not in ("slot_medians", "link_medians_ms")},
            "b": {k: v for k, v in b.items() if k not in ("slot_medians", "link_medians_ms")},
            "b_over_a": ratio,
            "pct_change_b_vs_a": (ratio - 1.0) * 100.0,
            "b_over_a_link_medians": ratio_link,
            "exceeds_3pct": abs(ratio - 1.0) > THRESHOLD,
            "per_round": rounds,
            "per_link": per_link,
            "aa_run1_over_run0": {
                "n": len(aa), "min": min(aa),
                "median": statistics.median(aa), "max": max(aa),
            },
        })

    write_tsv(ROOT / "summary.tsv", summary, [
        "harness", "shape", "arm", "engine", "family", "n", "median_ms",
        "min_ms", "max_ms", "links_kb0_48",
    ])

    freq = freq_stats()
    out = {
        "step": "p410.2",
        "host": "EVO-X2",
        "nproc": 16,
        "profile": "evo2-zen5-16c-smt-off",
        "cells": list(SHAPES),
        "criteria": "cell median over 6 links (12 process sets) per arm; flag |B/A - 1| > 3 %",
        "arms": {
            "a": {"role": "before", "tlinalg": "5076ababa459e035bd5e35bde6c07a1ae0c6f977",
                  "tlinalg_version": "v0.17.1",
                  "colmat": "fa6c7ab7f8457c4b8d12056ae8f51ac0b6e22496",
                  "colmat_version": "0.37.1"},
            "b": {"role": "after", "tlinalg": "08799fcc4eb596b53044b76cc893954756ed54a2",
                  "colmat": "f2080915623229efbdf1f675f59270ed54d3441a",
                  "colmat_version": "0.37.0 (#526 head patched as p407.1 after)"},
        },
        "upstream_faer": "0539947ffb757a739d7e703a7d2fa0c792a909c1",
        "harness_tlbench": "339e80b8841042463b4876c3ffdcf0bb6d5c1d3b",
        "harness_fbench": "0a2ce8f9a4b24de0b2d2311f3b842d6129b9c4e1",
        "toolkit": "4d1ddd57e37a5748c0761515bbd9e92e73308748",
        "coverage": {"rows": len(rows), "run_dirs": len({r["run_dir"] for r in rows})},
        "link_checks": {
            "links_per_arm": 6,
            "distinct_sha256_per_arm": {arm: len(shas[arm]) for arm in ARMS},
            "sha256_overlap_across_arms": len(shas["a"] & shas["b"]),
            "measured_sha256_match_manifest": True,
        },
        "links": links,
        "results": cells,
        "frequency": freq,
    }
    (ROOT / "summary.json").write_text(json.dumps(out, indent=2) + "\n")

    # Markdown tables.
    lines = []
    lines.append("# p410.2 summary tables")
    lines.append("")
    lines.append("Arm A = before (`5076abab`, v0.17.1 + colmat `fa6c7ab7`, v0.37.1). "
                 "Arm B = after (`08799fcc` + colmat `f2080915`, #526 head patched as p407.1 after). "
                 "Medians in milliseconds; criterion: cell median over 6 links (12 process sets) per arm, "
                 "material difference when |B/A - 1| > 3 %.")
    lines.append("")
    lines.append("## Cell summary")
    lines.append("")
    lines.append("| Shape | Links/arm | A (before) ms | B (after) ms | B/A | Change | >3% |")
    lines.append("|---|---:|---:|---:|---:|---:|---|")
    for c in cells:
        lines.append(
            f"| `{c['shape']}` | {c['a']['n_links']} | {c['a']['median_ms']:.6f} | "
            f"{c['b']['median_ms']:.6f} | {c['b_over_a']:.4f} | "
            f"{c['pct_change_b_vs_a']:+.2f}% | {'YES' if c['exceeds_3pct'] else 'no'} |")
    lines.append("")
    lines.append("## Per-round medians (two links per arm per round)")
    lines.append("")
    lines.append("| Shape | Round | A ms | B ms | B/A | Change |")
    lines.append("|---|---:|---:|---:|---:|---:|")
    for c in cells:
        for r in c["per_round"]:
            lines.append(
                f"| `{c['shape']}` | {r['round']} | {r['a_ms']:.6f} | {r['b_ms']:.6f} | "
                f"{r['b_over_a']:.4f} | {r['pct']:+.2f}% |")
    lines.append("")
    lines.append("## Per-link medians (median of two process sets per link)")
    lines.append("")
    lines.append("| Shape | Link seed | A ms | B ms | B/A | Change |")
    lines.append("|---|---:|---:|---:|---:|---:|")
    for c in cells:
        for l in c["per_link"]:
            lines.append(
                f"| `{c['shape']}` | {l['link_seed']} | {l['a_ms']:.6f} | {l['b_ms']:.6f} | "
                f"{l['b_over_a']:.4f} | {l['pct']:+.2f}% |")
    lines.append("")
    lines.append("## Within-slot process-set A/A (`run1/run0`)")
    lines.append("")
    lines.append("| Shape | Pairs | Min | Median | Max |")
    lines.append("|---|---:|---:|---:|---:|")
    for c in cells:
        aa = c["aa_run1_over_run0"]
        lines.append(
            f"| `{c['shape']}` | {aa['n']} | {aa['min']:.4f} | {aa['median']:.4f} | {aa['max']:.4f} |")
    if freq:
        lines.append("")
        lines.append("## Frequency and coverage")
        lines.append("")
        lines.append(
            f"- Runs: {freq['runs']}; measured MHz medians per run: "
            f"{freq['run_median_min_mhz']:.1f}–{freq['run_median_max_mhz']:.1f} MHz; "
            f"raw samples: {freq['raw_sample_min_mhz']:.1f}–{freq['raw_sample_max_mhz']:.1f} MHz; "
            f"runs below {freq['floor_mhz']:.0f} MHz floor: {freq['runs_below_floor']}.")
    lines.append("")
    lines.append("## Links (six distinct SHA-256 per arm)")
    lines.append("")
    lines.append("| Arm | Link | Seed | SHA-256 | kb0 addr mod 64 | kb1 addr mod 64 |")
    lines.append("|---|---:|---:|---|---:|---:|")
    for l in links:
        lines.append(
            f"| `{l['arm']}` | {l['link']} | {l['link_seed']} | `{l['sha256']}` | "
            f"{l['kb0_mods']} | {l['kb1_mods']} |")
    lines.append("")
    (ROOT / "summary_table.md").write_text("\n".join(lines))

    print(f"summarized {len(rows)} rows, {len(links)} links, {len(cells)} cells")


if __name__ == "__main__":
    main()
