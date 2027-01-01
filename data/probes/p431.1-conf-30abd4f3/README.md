# `p431.1` confirmation — threadteam-rs#154 QR 256 gap sweep on `EVO-X2`

Confirmation run for the QR 256 regression seen in the p431.1 rows probe
(`data/probes/p431.1-154-30abd4f3/`): arm B (`pin once per Team`) was
1.0547× arm A at 8T and 1.0467× at 16T at gap 20 ms, while released 0.7.6 (C)
matched A. Core asked for a single confirmation run at QR 256 with gaps of
1, 5 and 20 ms, separating the first call after the gap from later calls.

## Revisions (full 40-hex)

The heads and the probe source are unchanged from `p431.1-154-30abd4f3`; the
evo2 build job verifies `src/*/REV` and rebuilds the three binaries.

- **Arm A (before, `main`):** threadteam `7294fd08e38dab26550a93fb16a0b3babcc1497b`
- **Arm B (after, prototype `opus/154-pin-once-per-team`):**
  threadteam `30abd4f3c4cc482331fb029672fb7591d11e9d4e`
- **Arm C (reference, released 0.7.6):**
  threadteam `39c5970636c13d28d8250f6b2f3a9340935d3de1`

The probe crate is `tt154-probe` with colmat `=0.37.2`
(`default-features = false`, `features = ["std", "threadteam"]`) and
`[patch.crates-io] threadteam` pointed at the arm's source tree. Source is the
existing `data/probes/p431.1-154-30abd4f3/probe/src/main.rs` (copied unchanged
into the campaign folder as `probe/main.rs`).

## First vs later: existing probe field, no new definition

The probe already separates launches by its `index` field. In `qr_cell`
(`data/probes/p431.1-154-30abd4f3/probe/src/main.rs`), one warm-up QR runs
before the launch loop; the loop then runs `LAUNCH_QR = 25` launches and emits
each launch as a `raw` row with `index = 0..24`.

- **first** = `index == 0`: the first measured launch after the warm-up and
  after sleeping the configured gap (`gap_ms`).
- **later** = `index >= 1`: the remaining launches of the same loop. In this
  probe the same `gap_ms` sleep precedes every launch, so later launches are
  also gap-preceded; the split is the probe's own launch-index field, reused
  unchanged.

`scripts/harvest.py` groups raw rows by `(gap, phase, threads)` with
`phase = first` for `index == 0` and `phase = later` for `index >= 1`, and
pools the three ABBA rounds plus the C reference run.

## Host, cells and method

- Host: `EVO-X2` (`AMD Ryzen AI MAX+ 395`), `nproc` 16, SMT off, boost 0,
  governor `performance`, through Slurm only: partition `perf`, `--exclusive`,
  `-N 1 -n 1 -c 16`, `--mem=29000M`.
- Class A: quiet-host idle gate before every ABBA round and before the C run
  (worst CPU busy <= 0.05 over 3 s); `power.py` records governor/boost before
  and after the cell; fsync after every cell write.
- One cell job `A-p431.1-conf-qr256-gaps` runs all six cases in order:
  - 8T (`-c 16` allocation, width 8, full): gaps 1, 5, 20 ms
  - 16T (width 16, full): gaps 1, 5, 20 ms
  Each case is 3 ABBA rounds (`A, B, B, A`) plus one C reference run, with
  `LAUNCH_QR = 25` launches per arm run.
- Build job `A-p431.1-conf-build` gates the cell job with `afterok`; there is
  one cell job so no `afterany` edge is needed. Nice = `10000 + 100 × minutes`
  of the time limit (build 30 min → 13000; cell 15 min → 11500); total time
  limits 45 min ≤ 60 min.
- Scripts start with `cd "$SLURM_SUBMIT_DIR"`; submit from the work folder.
- The jobs are submitted to evo2's `perf` partition and queue behind the
  running class-A tenferro-rs#3523 chain (jobs 10824–10827).

## Rehearsal on evo (shared host, not authoritative)

Run before staging, on `shinaoka-EVO-X1Pro` (slot affinity, `nproc` 8, boost
on): `P431_REHEARSE=1 bash scripts/cell.sbatch qr256-gaps` with the
locally-built evo binaries (sha256 a `67549978…`, b `3f900eb9…`,
c `d5771bc3…`). Rehearsal mode uses width 4/16, `LAUNCH_QR = 2`, 1 ABBA round,
no idle gate and no power check. All six cases ran to the record file
`~/work/p431.1-conf-30abd4f3/rehearsal/cells/qr256-gaps.tsv` (90 rows), and
`harvest.py` produced 12 summary rows (6 cases × first/later), exercising both
phases. Rehearsal numbers are not results.

## Work folders and submit

- Local staging on evo: `~/work/p431.1-conf-30abd4f3`
- Campaign folder on evo2: `~/work/p431.1-conf-30abd4f3`
- `sync_and_submit.sh` tar-copies the clean folder (excluding `rehearsal`,
  `target*`, `bin`, `cells`, `logs`, `dry`, `jobs.tsv`, `dry-runs.tsv`,
  `rows.tsv`, `summary*`, `rounds.tsv`, `table*`) to evo2 and runs
  `python3 scripts/submit.py dry && python3 scripts/submit.py submit`.

## Jobs

| Job | Name | Dependency | Time limit | Nice | Submitted (JST) |
|---:|---|---|---|---:|---|
| 10829 | `A-p431.1-conf-build` | - | 00:30:00 | 13000 | 2027-01-01T19:54:58 |
| 10830 | `A-p431.1-conf-qr256-gaps` | `afterok:10829` | 00:15:00 | 11500 | 2027-01-01T19:54:58 |

Dry run: `sbatch --test-only` PASS (job 10828, predicted start
2027-01-01T20:09:15 JST on `EVO-X2`). The jobs queue behind the running
class-A tenferro-rs#3523 chain; the single `squeue -w EVO-X2` check right after
submit showed job 10827 `RUNNING` on `EVO-X2` and no job of ours running yet
(10829/10830 pending, not yet node-assigned). Expected end ~20:15 JST (build
~3 min + cell ~3 min after the queue clears); worst case 45 min of time limits.
`jobs.tsv` is the manifest; the harvest turn fills state/exit/start/end.

## Harvest (after the jobs finish, on evo2)

```sh
cd ~/work/p431.1-conf-30abd4f3 && python3 scripts/harvest.py
```

Writes `rows.tsv`, `summary.tsv`, `summary.md`, `rounds.tsv`. `summary.tsv`
has one row per `(gap, first/later, threads)` with `n`, median, p5 and p95 for
A, B and C plus `B_over_A`, `C_over_A` and per-round B/A ratios.

## Files

- `scripts/build.sbatch`, `scripts/cell.sbatch`, `scripts/submit.py` — evo2
  Slurm build + cell submission.
- `scripts/harvest.py`, `scripts/idle.py`, `scripts/power.py`,
  `scripts/fsync.py` — harvest/first-later summary, idle gate, power check,
  fsync helper.
- `sync_and_submit.sh` — stage and submit from evo.
- `dry/`, `dry-runs.tsv`, `jobs.tsv`, `logs/` — dry-run, manifest and submit
  logs (logs sanitized: host absolute paths replaced by `~/work/...`).
- `rows.tsv`, `summary.tsv`, `summary.md`, `rounds.tsv` — filled by the
  harvest turn, not yet present.
