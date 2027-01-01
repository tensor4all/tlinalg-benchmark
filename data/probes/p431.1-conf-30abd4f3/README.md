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
2027-01-01T20:09:15 JST on `EVO-X2`). The jobs queued behind the running
class-A tenferro-rs#3523 chain; the single `squeue -w EVO-X2` check right after
submit showed job 10827 `RUNNING` on `EVO-X2` and no job of ours running yet.
Both jobs ran and completed on `EVO-X2`:

| Job | Name | State | Exit | Start (JST) | End (JST) | Elapsed |
|---:|---|---|---|---|---|---|
| 10829 | `A-p431.1-conf-build` | `COMPLETED` | 0:0 | 2027-01-01T19:57:56 | 2027-01-01T20:00:35 | 00:02:39 |
| 10830 | `A-p431.1-conf-qr256-gaps` | `COMPLETED` | 0:0 | 2027-01-01T20:00:35 | 2027-01-01T20:02:11 | 00:01:36 |

The build job rebuilt all three arms on `EVO-X2` (sha256 a
`67a0a9be127d18813dd132e36733007384a531bc2d009790189b95b09ae5c701`, b
`a806cade7befbc0669c33c7a8781749c8d2d39874e3ef392b6c503077f82a194`, c
`7792f1132f1b1190509da496024415800b0048b8fed4cdc7f71efed8ac9c8d21`); power
checks before/after both jobs passed (online 0-15, boost 0, governor
`performance`, 16 CPUs). The cell ran all 6 cases with the idle gate passing
on every attempt.

## Results

`summary.md` (medians; full p5–p95 and per-round ratios are in
`summary.tsv`). `first` = `index == 0` (n_A = n_B = 6, one per arm-run × 2
arm-runs per round × 3 rounds; n_C = 1, the single reference run);
`later` = `index >= 1` (n_A = n_B = 144, n_C = 24).

| T | gap ms | phase | A med (us) | B med (us) | B/A | C med (us) | C/A | rounds B/A |
|---:|---:|---|---:|---:|---:|---:|---:|---|
| 8 | 1 | first | 726.447 | 710.342 | 0.9778 | 848.983 | 1.1687 | r1:0.9805,r2:0.9666,r3:1.0016 |
| 8 | 1 | later | 688.493 | 682.863 | 0.9918 | 693.814 | 1.0077 | r1:0.9289,r2:0.9590,r3:1.0099 |
| 16 | 1 | first | 786.140 | 785.435 | 0.9991 | 802.635 | 1.0210 | r1:0.9789,r2:1.0058,r3:0.9970 |
| 16 | 1 | later | 735.287 | 717.993 | 0.9765 | 779.961 | 1.0608 | r1:0.9177,r2:0.9845,r3:0.9841 |
| 8 | 5 | first | 720.213 | 716.077 | 0.9943 | 970.919 | 1.3481 | r1:0.9869,r2:0.9970,r3:0.9870 |
| 8 | 5 | later | 693.688 | 689.274 | 0.9936 | 694.514 | 1.0012 | r1:0.9929,r2:0.9921,r3:0.9959 |
| 16 | 5 | first | 794.230 | 786.900 | 0.9908 | 802.245 | 1.0101 | r1:0.9885,r2:0.9828,r3:0.9963 |
| 16 | 5 | later | 780.120 | 770.180 | 0.9873 | 783.415 | 1.0042 | r1:0.9854,r2:0.9918,r3:0.9864 |
| 8 | 20 | first | 1110.091 | 1186.783 | 1.0691 | 1122.794 | 1.0114 | r1:1.0725,r2:1.0468,r3:0.9766 |
| 8 | 20 | later | 1582.305 | 1659.673 | 1.0489 | 1579.660 | 0.9983 | r1:1.0570,r2:1.0410,r3:1.0490 |
| 16 | 20 | first | 1208.787 | 935.851 | 0.7742 | 1164.664 | 0.9635 | r1:0.7773,r2:0.9338,r3:0.9723 |
| 16 | 20 | later | 2244.090 | 2359.277 | 1.0513 | 2219.070 | 0.9889 | r1:1.0558,r2:1.0472,r3:1.0509 |

Observations (numbers only, no verdict):

- Gaps 1 ms and 5 ms: B/A is 0.9778–0.9991 on `first` and 0.9765–0.9936 on
  `later`, at both 8T and 16T; no B regression at these gaps.
- Gap 20 ms `later`: B/A 1.0489 at 8T (A 1582.305 → B 1659.673 us) and 1.0513
  at 16T (2244.090 → 2359.277 us), matching the p431.1 rows probe direction
  and size; C/A is 0.9983 and 0.9889. The per-round B/A ratios are consistently
  > 1 at gap 20 `later` (8T 1.0410–1.0570, 16T 1.0472–1.0558).
- `first` at gap 20 ms has wide p5–p95 (8T A 852.975–1272.452, B 884.932–
  1197.002; 16T A 916.091–1590.270, B 877.235–1539.924) with n = 6, and its
  medians do not grow with the gap (16T `first` B/A 0.7742); the `later` 20 ms
  split is the one that reproduces the regression. In this probe every launch
  (including `later`) is preceded by the configured gap, so the first/later
  field is the probe's launch index, not an un-gapped warm call.

## Harvest

Harvested on evo2 from `~/work/p431.1-conf-30abd4f3` with:

```sh
cd ~/work/p431.1-conf-30abd4f3 && python3 scripts/harvest.py
```

Produced `rows.tsv` (2,028 raw launch rows), `summary.tsv`/`summary.md`
(12 summary rows), `rounds.tsv` (36 round rows); host `EVO-X2`, nproc 16,
median mhz 2959.0 (p5 2941.7, p95 2977.5, n 2028). `summary.tsv` has one row
per `(gap, first/later, threads)` with `n`, median, p5 and p95 for A, B and C
plus `B_over_A`, `C_over_A` and per-round B/A ratios.

## Files

- `scripts/build.sbatch`, `scripts/cell.sbatch`, `scripts/submit.py` — evo2
  Slurm build + cell submission.
- `scripts/harvest.py`, `scripts/idle.py`, `scripts/power.py`,
  `scripts/fsync.py` — harvest/first-later summary, idle gate, power check,
  fsync helper.
- `sync_and_submit.sh` — stage and submit from evo.
- `probe/Cargo.toml.template`, `probe/main.rs` — probe crate template and
  source (identical to `p431.1-154-30abd4f3`).
- `dry/`, `dry-runs.tsv`, `jobs.tsv`, `logs/` — dry-run, manifest with
  states/start/end, and Slurm/cell/idle/power/submit logs (host absolute paths
  replaced by `~/work/...`).
- `rows.tsv`, `summary.tsv`, `summary.md`, `rounds.tsv`, `binaries.tsv` —
  harvested rows, first/later summary, per-round rows, and built binary
  revisions/sha256.
