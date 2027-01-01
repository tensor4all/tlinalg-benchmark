#!/usr/bin/env python3
"""Summarise the p431.1 wake cell (cells/wake.tsv).

`harvest.py` handles the QR and extra cells only; this reader handles the
`wake` rows.  Each launch emits one `launch` row and one `event` row per
captured slot of up to `MAX_SECTIONS = 8` sections.  `sec_order = 0` is the
first section after the gap sleep (the cold wake); `sec_order >= 1` are later
sections inside the same launch (already awake).

For every (threads, gap) the summary is split into two scopes:

- `first`: only `sec_order = 0` slots (the first section after the gap);
- `all`:   all captured sections/slots (8 sections per launch).

Per arm A/B (and C if present) it reports the number of sections/slots,
wake latency (`latency_ns = work - wake`, clamped at 0 by the probe), wake
order, parked share at wake, work-CPU == wake-CPU share, leader CPU before/
after the launch, the section's dispatched/fanout/pin/publishes, and
`launch_us`.  `B_over_A` is the ratio of the pooled wake-latency medians and
`rounds_B_over_A` gives the three ABBA rounds separately.

Outputs (in cwd): cells/wake_summary.tsv, summary-wake.tsv,
summary-wake.md, rounds-wake.tsv, sections-wake.tsv.
"""
import collections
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
TAG_RE = re.compile(r"^(.*)_gap(\d+)_r(\d+)s(\d+)([ab])$")
LAUNCH_RE = re.compile(
    r"leader_cpu_before=(-?\d+);leader_cpu_after=(-?\d+);sections=(\d+);"
    r"first_max_latency_ns=(\d+);full_max_latency_ns=(\d+);"
    r"first\[(.*?)\];full\[(.*?)\]"
)


def kv(s):
    d = {}
    for part in s.split(";"):
        if "=" in part:
            k, v = part.split("=", 1)
            d[k] = v
    return d


def parse_info(s):
    if s == "-":
        return {}
    return kv(s)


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


def fmt(x, nd=3):
    if x is None:
        return "-"
    if isinstance(x, int):
        return str(x)
    return f"{x:.{nd}f}"


def share(num, den):
    return f"{num / den:.4f}" if den else "-"


rows = []
with open(W / "cells" / "wake.tsv") as fh:
    for line in fh:
        line = line.rstrip("\n")
        if not line:
            continue
        parts = line.split("\t")
        if len(parts) != len(COLS):
            print(f"warning: {len(parts)} fields, expected {len(COLS)}", file=sys.stderr)
            continue
        rows.append(dict(zip(COLS, parts)))

# (threads, gap, scope) -> arm -> list of event dicts
events = collections.defaultdict(lambda: collections.defaultdict(list))
# (threads, gap, round, scope) -> arm -> [latency]
round_lat = collections.defaultdict(lambda: collections.defaultdict(list))
round_parked = collections.defaultdict(lambda: collections.defaultdict(list))
# (arm, threads, gap) -> list of launch dicts
launches = collections.defaultdict(list)
# (arm, threads, gap, sec_order) -> event dicts
sections = collections.defaultdict(list)
meta = {}
mhzs = []
hosts = set()
nprocs = set()

for r in rows:
    if r["row"] != "wake" or r["kind"] not in ("event", "launch"):
        continue
    m = TAG_RE.match(r["variant"])
    if not m:
        print(f"warning: bad variant {r['variant']}", file=sys.stderr)
        continue
    _base, gap_s, rnd_s, _slot, _arm = m.groups()
    gap = int(gap_s)
    rnd = int(rnd_s)
    threads = r["threads"]
    arm = r["arm"]
    key_meta = (threads, gap)
    meta.setdefault(key_meta, r)
    hosts.add(r["host"])
    nprocs.add(r["nproc"])
    try:
        mv = float(r["mhz"])
        if mv > 0:
            mhzs.append(mv)
    except ValueError:
        pass
    if r["kind"] == "launch":
        lm = LAUNCH_RE.match(r["extra"])
        if not lm:
            print(f"warning: bad launch extra {r['variant']} idx {r['index']}", file=sys.stderr)
            continue
        d = {
            "index": int(r["index"]),
            "round": rnd,
            "launch_us": float(r["value"]),
            "lcb": int(lm.group(1)),
            "lca": int(lm.group(2)),
            "sections": int(lm.group(3)),
            "first_max_latency_ns": int(lm.group(4)),
            "full_max_latency_ns": int(lm.group(5)),
            "first": parse_info(lm.group(6)),
            "full": parse_info(lm.group(7)),
            "launch_key": (r["variant"], threads, r["index"]),
        }
        launches[(arm, threads, gap)].append(d)
        continue
    d = kv(r["extra"])
    try:
        sec_order = int(d["sec_order"])
        lat = float(r["value"])
        wake_order = int(d["wake_order"])
        work_order = int(d["work_order"])
        parked = int(d["parked"])
        eq_cpu = int(d["work_cpu"]) == int(d["wake_cpu"])
        dispatched = int(d["sec_dispatched"])
        fanout = int(d["sec_fanout"])
        pin = int(d["sec_pin"])
        publishes = int(d["sec_publishes"])
    except (KeyError, ValueError):
        continue
    ev = {
        "index": int(r["index"]),
        "round": rnd,
        "sec_order": sec_order,
        "lat": lat,
        "wake_order": wake_order,
        "work_order": work_order,
        "parked": parked,
        "eq_cpu": eq_cpu,
        "sender": d["sender"],
        "wake_cpu": int(d["wake_cpu"]),
        "work_cpu": int(d["work_cpu"]),
        "dispatched": dispatched,
        "fanout": fanout,
        "pin": pin,
        "publishes": publishes,
        "leader_cpu_before": int(d["leader_cpu_before"]),
        "leader_cpu_after": int(d["leader_cpu_after"]),
        "launch_us": float(d["launch_us"]),
    }
    events[(threads, gap, "all")][arm].append(ev)
    if sec_order == 0:
        events[(threads, gap, "first")][arm].append(ev)
        round_lat[(threads, gap, rnd, "first")][arm].append(lat)
        round_parked[(threads, gap, rnd, "first")][arm].append(parked)
    round_lat[(threads, gap, rnd, "all")][arm].append(lat)
    round_parked[(threads, gap, rnd, "all")][arm].append(parked)
    sections[(arm, threads, gap, sec_order)].append(ev)

arm_order = {"a": 0, "b": 1, "c": 2}
thread_order = {"8": 0, "16": 1}
scope_order = {"first": 0, "all": 1}


def arm_stats(arm, threads, gap, scope):
    evs = events[(threads, gap, scope)].get(arm, [])
    lns = launches.get((arm, threads, gap), [])
    if not evs and not lns:
        return None
    lats = [e["lat"] for e in evs]
    # one value per launch (leader CPU is recorded per launch, repeated on
    # every event row of that launch; use the launch rows for launch_us/leader).
    lcb = [x["lcb"] for x in lns]
    lca = [x["lca"] for x in lns]
    lus = [x["launch_us"] for x in lns]
    def mode(vals):
        if not vals:
            return "-"
        c = collections.Counter(vals)
        return c.most_common(1)[0][0]
    sec_params = sorted({(e["dispatched"], e["fanout"], e["pin"], e["publishes"]) for e in evs})
    sec_str = ",".join(f"{a}/{b}/{c}/{d}" for a, b, c, d in sec_params) if sec_params else "-"
    first_slots = len(events[(threads, gap, "first")].get(arm, []))
    return {
        "n_launches": len({x["launch_key"] for x in lns}),
        "n_sections": sum(x["sections"] for x in lns),
        "n_slots": len(evs),
        "n_first_slots": first_slots,
        "lat_med": med(lats),
        "lat_p05": pct(lats, 5),
        "lat_p95": pct(lats, 95),
        "lat_min": min(lats) if lats else None,
        "lat_max": max(lats) if lats else None,
        "wake_order_med": med([e["wake_order"] for e in evs]),
        "wake_order_min": min((e["wake_order"] for e in evs), default=None),
        "wake_order_max": max((e["wake_order"] for e in evs), default=None),
        "parked_share": share(sum(e["parked"] for e in evs), len(evs)),
        "eq_cpu_share": share(sum(e["eq_cpu"] for e in evs), len(evs)),
        "member_sender_share": share(sum(1 for e in evs if e["sender"] != "leader"), len(evs)),
        "lcb_mode": mode(lcb),
        "lcb_off0_launches": sum(1 for x in lcb if x != 0),
        "lca_mode": mode(lca),
        "lca_off0_launches": sum(1 for x in lca if x != 0),
        "sec_params": sec_str,
        "launch_us_med": med(lus),
        "launch_us_p05": pct(lus, 5),
        "launch_us_p95": pct(lus, 95),
        "launch_us_min": min(lus) if lus else None,
        "launch_us_max": max(lus) if lus else None,
    }


# ---------------------------------------------------------------------------
# Main summary: one row per (threads, gap, scope) with A/B columns and B/A.
summary = [
    "cell\trow\tthreads\tgap_ms\tscope\tunit\t"
    "n_launches_A\tn_sections_A\tn_slots_A\tn_first_slots_A\t"
    "A_lat_med_ns\tA_lat_p05_ns\tA_lat_p95_ns\tA_lat_min_ns\tA_lat_max_ns\t"
    "A_wake_order_med\tA_wake_order_min\tA_wake_order_max\t"
    "A_parked_share\tA_work_cpu_eq_wake_cpu_share\tA_member_sender_share\t"
    "A_leader_cpu_before_mode\tA_leader_cpu_before_off0_launches\t"
    "A_leader_cpu_after_mode\tA_leader_cpu_after_off0_launches\t"
    "A_sec_dispatched_fanout_pin_publishes\t"
    "A_launch_us_med\tA_launch_us_p05\tA_launch_us_p95\tA_launch_us_min\tA_launch_us_max\t"
    "n_launches_B\tn_sections_B\tn_slots_B\tn_first_slots_B\t"
    "B_lat_med_ns\tB_lat_p05_ns\tB_lat_p95_ns\tB_lat_min_ns\tB_lat_max_ns\t"
    "B_wake_order_med\tB_wake_order_min\tB_wake_order_max\t"
    "B_parked_share\tB_work_cpu_eq_wake_cpu_share\tB_member_sender_share\t"
    "B_leader_cpu_before_mode\tB_leader_cpu_before_off0_launches\t"
    "B_leader_cpu_after_mode\tB_leader_cpu_after_off0_launches\t"
    "B_sec_dispatched_fanout_pin_publishes\t"
    "B_launch_us_med\tB_launch_us_p05\tB_launch_us_p95\tB_launch_us_min\tB_launch_us_max\t"
    "B_over_A\trounds_B_over_A\thost\tmhz\tnproc\tbin_sha_B"
]
round_rows = [
    "cell\trow\tthreads\tgap_ms\tscope\tround\tA_lat_med_ns\tB_lat_med_ns\tB_over_A\t"
    "A_n\tB_n\tA_parked_share\tB_parked_share"
]
section_rows = [
    "arm\tthreads\tgap_ms\tsec_order\tn_launches\tn_slots\tslots_per_launch\t"
    "lat_med_ns\tlat_p05_ns\tlat_p95_ns\tlat_min_ns\tlat_max_ns\t"
    "parked_share\twake_order_med\twake_order_max\tmember_sender_share\t"
    "work_cpu_eq_wake_cpu_share\tsec_dispatched\tsec_fanout\tsec_pin\tsec_publishes"
]

groups = sorted(
    {(t, g) for (t, g, _s) in events},
    key=lambda k: (int(k[1]), thread_order.get(k[0], 9)),
)
for threads, gap in groups:
    for scope in ("first", "all"):
        sa = arm_stats("a", threads, gap, scope)
        sb = arm_stats("b", threads, gap, scope)
        if sa is None and sb is None:
            continue
        sc = arm_stats("c", threads, gap, scope)
        ratio = "-"
        if sa and sb and sa["lat_med"] not in (None, 0) and sb["lat_med"] is not None:
            ratio = f"{sb['lat_med'] / sa['lat_med']:.4f}"
        per_round = []
        for rnd in sorted({k[2] for k in round_lat if k[:2] == (threads, gap) and k[3] == scope}):
            ra = med(round_lat[(threads, gap, rnd, scope)].get("a", []))
            rb = med(round_lat[(threads, gap, rnd, scope)].get("b", []))
            rr = f"{rb / ra:.4f}" if (ra not in (None, 0) and rb is not None) else "-"
            per_round.append(f"r{rnd}:{rr}")
            ap = round_parked[(threads, gap, rnd, scope)].get("a", [])
            bp = round_parked[(threads, gap, rnd, scope)].get("b", [])
            round_rows.append("\t".join([
                "wake", "wake", threads, str(gap), scope, str(rnd),
                fmt(ra), fmt(rb), rr,
                str(len(round_lat[(threads, gap, rnd, scope)].get("a", []))),
                str(len(round_lat[(threads, gap, rnd, scope)].get("b", []))),
                share(sum(ap), len(ap)), share(sum(bp), len(bp)),
            ]))
        if sa is None:
            sa = {k: None for k in arm_stats("a", threads, gap, scope) or {}}
        if sb is None:
            sb = {k: None for k in arm_stats("b", threads, gap, scope) or {}}
        m = meta[(threads, gap)]
        mhz_g = []
        for r in rows:
            if r["row"] != "wake" or r["kind"] not in ("event", "launch"):
                continue
            mm = TAG_RE.match(r["variant"])
            if not mm or r["threads"] != threads or int(mm.group(2)) != gap:
                continue
            try:
                mv = float(r["mhz"])
                if mv > 0:
                    mhz_g.append(mv)
            except ValueError:
                pass
        bin_sha_b = "-"
        for r in rows:
            if r["row"] == "wake" and r["arm"] == "b" and r["threads"] == threads:
                mm = TAG_RE.match(r["variant"])
                if mm and int(mm.group(2)) == gap:
                    bin_sha_b = r["bin_sha"]
                    break
        summary.append("\t".join([
            "wake", "wake", threads, str(gap), scope, "ns",
            str(sa.get("n_launches", "-")), str(sa.get("n_sections", "-")),
            str(sa.get("n_slots", "-")), str(sa.get("n_first_slots", "-")),
            fmt(sa.get("lat_med")), fmt(sa.get("lat_p05")), fmt(sa.get("lat_p95")),
            fmt(sa.get("lat_min")), fmt(sa.get("lat_max")),
            fmt(sa.get("wake_order_med")), fmt(sa.get("wake_order_min")),
            fmt(sa.get("wake_order_max")),
            sa.get("parked_share", "-"), sa.get("eq_cpu_share", "-"),
            sa.get("member_sender_share", "-"),
            str(sa.get("lcb_mode", "-")), str(sa.get("lcb_off0_launches", "-")),
            str(sa.get("lca_mode", "-")), str(sa.get("lca_off0_launches", "-")),
            sa.get("sec_params", "-"),
            fmt(sa.get("launch_us_med")), fmt(sa.get("launch_us_p05")),
            fmt(sa.get("launch_us_p95")), fmt(sa.get("launch_us_min")),
            fmt(sa.get("launch_us_max")),
            str(sb.get("n_launches", "-")), str(sb.get("n_sections", "-")),
            str(sb.get("n_slots", "-")), str(sb.get("n_first_slots", "-")),
            fmt(sb.get("lat_med")), fmt(sb.get("lat_p05")), fmt(sb.get("lat_p95")),
            fmt(sb.get("lat_min")), fmt(sb.get("lat_max")),
            fmt(sb.get("wake_order_med")), fmt(sb.get("wake_order_min")),
            fmt(sb.get("wake_order_max")),
            sb.get("parked_share", "-"), sb.get("eq_cpu_share", "-"),
            sb.get("member_sender_share", "-"),
            str(sb.get("lcb_mode", "-")), str(sb.get("lcb_off0_launches", "-")),
            str(sb.get("lca_mode", "-")), str(sb.get("lca_off0_launches", "-")),
            sb.get("sec_params", "-"),
            fmt(sb.get("launch_us_med")), fmt(sb.get("launch_us_p05")),
            fmt(sb.get("launch_us_p95")), fmt(sb.get("launch_us_min")),
            fmt(sb.get("launch_us_max")),
            ratio, ",".join(per_round) or "-",
            m["host"], f"{med(mhz_g):.1f}" if mhz_g else "-", m["nproc"], bin_sha_b,
        ]))

# Per-section breakdown (all sec_order values, one row per arm/group/order).
for key in sorted(sections, key=lambda k: (
        int(k[2]), thread_order.get(k[1], 9), arm_order.get(k[0], 9), k[3])):
    arm, threads, gap, sec_order = key
    evs = sections[key]
    lats = [e["lat"] for e in evs]
    launch_keys = {(e["round"], e["index"]) for e in evs}
    # n_launches: distinct (variant,threads,index) per sec_order; round+index
    # is not unique across the two arm runs in a round, so count from launches
    # by matching the same sec_order presence is not stored; use the per-arm
    # launch count (150) as n_launches for every captured sec_order.
    n_launches = len({x["launch_key"] for x in launches.get((arm, threads, gap), [])})
    sec_params = sorted({(e["dispatched"], e["fanout"], e["pin"], e["publishes"]) for e in evs})
    disp = ",".join(str(x[0]) for x in sec_params)
    fan = ",".join(str(x[1]) for x in sec_params)
    pin = ",".join(str(x[2]) for x in sec_params)
    pub = ",".join(str(x[3]) for x in sec_params)
    section_rows.append("\t".join([
        arm, threads, str(gap), str(sec_order), str(n_launches), str(len(evs)),
        f"{len(evs) / n_launches:.2f}" if n_launches else "-",
        fmt(med(lats)), fmt(pct(lats, 5)), fmt(pct(lats, 95)),
        fmt(min(lats) if lats else None), fmt(max(lats) if lats else None),
        share(sum(e["parked"] for e in evs), len(evs)),
        fmt(med([e["wake_order"] for e in evs])),
        str(max((e["wake_order"] for e in evs), default="-")),
        share(sum(1 for e in evs if e["sender"] != "leader"), len(evs)),
        share(sum(e["eq_cpu"] for e in evs), len(evs)),
        disp, fan, pin, pub,
    ]))

# Write TSV outputs.
out_dir = W / "cells"
out_dir.mkdir(exist_ok=True)
for path, lines in [
    (out_dir / "wake_summary.tsv", summary),
    (W / "summary-wake.tsv", summary),
    (W / "rounds-wake.tsv", round_rows),
    (W / "sections-wake.tsv", section_rows),
]:
    with open(path, "w") as fh:
        fh.write("\n".join(lines) + "\n")
        fh.flush()
        os.fsync(fh.fileno())

# Markdown summary.
with open(W / "summary-wake.md", "w") as fh:
    fh.write("# p431.1 wake cell summary (`cells/wake.tsv`)\n\n")
    fh.write("`latency_ns = work_ts - wake_ts` (clamped at 0 by the probe); "
             "`first` = `sec_order = 0` (the first section after the gap sleep), "
             "`all` = all captured sections (up to 8 per launch). "
             "`n_launches` per arm = 150 (25 launches x 2 arm runs per round x 3 rounds).\n\n")
    fh.write("| T | gap ms | scope | arm | launches | sections | slots | first slots | "
             "lat med ns | lat p5 | lat p95 | lat min | lat max | wake order med (min-max) | "
             "parked | work_cpu=wake_cpu | member sender | leader cpu before (off0 launches) | "
             "leader cpu after (off0) | dispatched/fanout/pin/publishes | launch_us med (p5-p95) |\n")
    fh.write("|---:|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---|---|---|---|\n")
    for line in summary[1:]:
        p = line.split("\t")
        (threads, gap, scope, unit) = p[2], p[3], p[4], p[5]
        for arm, off in (("A", 6), ("B", 31)):
            n_launches, n_sections, n_slots, n_first = p[off:off + 4]
            lat = p[off + 4:off + 9]
            wo = p[off + 9:off + 12]
            parked, eqcpu, member = p[off + 12:off + 15]
            lcb, lcb_off, lca, lca_off = p[off + 15:off + 19]
            secp = p[off + 19]
            lus = p[off + 20:off + 25]
            fh.write("| " + " | ".join([
                threads, gap, scope, arm, n_launches, n_sections, n_slots, n_first,
                lat[0], lat[1], lat[2], lat[3], lat[4],
                f"{wo[0]} ({wo[1]}-{wo[2]})",
                parked, eqcpu, member,
                f"{lcb} ({lcb_off})", f"{lca} ({lca_off})",
                secp, f"{lus[0]} ({lus[1]}-{lus[2]})",
            ]) + " |\n")
    fh.write("\n## B/A wake-latency median and ABBA round spread\n\n")
    fh.write("| T | gap ms | scope | A med ns | B med ns | B/A | rounds B/A |\n")
    fh.write("|---:|---:|---|---:|---:|---:|---|\n")
    for line in summary[1:]:
        p = line.split("\t")
        fh.write("| " + " | ".join([p[2], p[3], p[4], p[10], p[35], p[56], p[57]]) + " |\n")
    fh.write("\n## Per-section breakdown (`sections-wake.tsv`)\n\n")
    fh.write("| arm | T | gap ms | sec_order | launches | slots | slots/launch | lat med ns | "
             "lat max ns | parked | wake order med (max) | member sender | "
             "dispatched/fanout/pin/publishes |\n")
    fh.write("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|\n")
    for line in section_rows[1:]:
        p = line.split("\t")
        fh.write("| " + " | ".join([
            p[0], p[1], p[2], p[3], p[4], p[5], p[6], p[7], p[11], p[12],
            f"{p[13]} ({p[14]})", p[15],
            f"{p[17]}/{p[18]}/{p[19]}/{p[20]}",
        ]) + " |\n")

print(
    f"wrote {len(summary) - 1} summary rows to cells/wake_summary.tsv and "
    f"summary-wake.tsv/summary-wake.md, {len(round_rows) - 1} round rows to "
    f"rounds-wake.tsv, {len(section_rows) - 1} section rows to sections-wake.tsv"
)
if mhzs:
    print(
        f"hosts={sorted(hosts)} nproc={sorted(nprocs)} "
        f"mhz median={med(mhzs):.1f} p5={pct(mhzs, 5):.1f} p95={pct(mhzs, 95):.1f} n={len(mhzs)}"
    )
