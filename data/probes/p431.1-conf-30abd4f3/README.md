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
existing `data/probes/p431.1-154-30abd4f3/probe/src/main.rs` plus two
sched_setaffinity count operations (`external_only`, `external_sleep_fork`)
added for the extra cell below (`probe/main.rs`, copied into the three build
crates). The timing code paths are unchanged from the p431.1 probe.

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

## Extra cell `A-p431.1-conf-extra` (owner item 1)

Added in the same campaign folder and run by one additional class-A cell job
`A-p431.1-conf-extra` on evo2 after the QR gap confirmation (`afterany:10830`).
Because the probe gained the `external_only` / `external_sleep_fork` count
operations, a new build job `A-p431.1-conf-extra-build` (`afterany:10830`)
rebuilds the three binaries from the same three revisions; the extra cell
depends `afterok:<extra-build>,afterany:10830`. Nice = `10000 + 100 × minutes`
(build 30 min → 13000, cell 15 min → 11500); total 45 min ≤ 60 min.

Cells in `scripts/cell.sbatch extra` (all at 8T unless noted):

- **QR gap 0 ms:** the same `qr` probe with `gap_ms = 0` at 8T and 16T (full),
  3 ABBA rounds plus one C reference run, `LAUNCH_QR = 25`. The probe sleeps
  `gap_ms` before every launch when `gap_ms > 0`, so gap 0 runs launches
  back-to-back. `first` / `later` are the same fields as above: `first` =
  `index == 0`, `later` = `index >= 1`.
- **broadcast kept:** `broadcast 8 kept` (a kept `Exec` token from a plain
  pool), 5 ABBA rounds (10 arm runs per arm) plus one C reference run, with
  the probe's own 201 samples × 200 calls per run. (p431.1 had 3 ABBA rounds;
  the extra cell uses 5 because the cell is cheap.)
- **external_only:** `external 8 external_only`, 5 ABBA rounds plus C.
- **external_sleep_fork:** `external 8 external_sleep_fork`
  (`external(|_| sleep(200 µs))` followed by `fork`), 5 ABBA rounds plus C.
- **count-strace:** `strace -f -c -e trace=sched_setaffinity` on `count 8` for
  `broadcast_kept` (100 ops), `external_only` (100 ops) and
  `external_sleep_fork` (33 ops), once per arm a/b/c; `scripts/strace_row.py`
  records the call count and `harvest.py` reports calls/op.

### Affinity-call split of `external_sleep_fork`

The probe has **no stage timestamps** inside `external_sleep_fork`: it times
one closure `team.exec(threads).external(|_| sleep(200 µs))` followed by
`team.exec(threads).fork(...)` with `time_fn_k` and emits only the per-run
summary statistics (median/p05/p95/min/max). Therefore this campaign reports
(a) the total per-call time from the probe and (b) the `sched_setaffinity`
call count per operation from `strace`. It **cannot** split the total (the
845 µs row from p431.1) into the time spent inside the restore/pin
`sched_setaffinity` calls versus the 200 µs sleep and wake/dispatch overhead;
what could not be split is the syscall time against the sleep/wake time and
the per-thread vs leader contributions. The count evidence is in
`summary-extra.tsv` (calls/op); the p431.1 count-strace row for `external`
was A 82 / B 478 calls over 33 ops (including team setup).

Code-reading note (not a measurement) on whether the restore could wait until
the next team section, from `src/threadteam-proto/src/{exec,pin,awake}.rs` vs
`src/threadteam-main/src/{exec,pin,awake}.rs`:

- In arm B (`30abd4f3`), `Exec::external` on a team token lends the reserved
  members (`LendGuard`); each member's `SavedMask::lend` widens the member back
  to its saved mask (one `sched_setaffinity` per member) so the foreign work
  can use all CPUs, and at `LentEnd` `member_loop` calls `resume_member` →
  `SavedMask::resume` immediately to pin the member back on its team CPU
  before it waits for or runs a team section.
- In arm A (`main`), the members also restore their own mask when lent, but
  the member loop does not re-pin at `LentEnd`; the doc on `Exec::external`
  says both re-pin at the next pin section, i.e. at the next root team scope.
- Thus the pre-external widen (restore of the caller's/team's wide mask) is
  needed before the external call; the post-external re-pin (restore to the
  team's one-CPU placement) **could wait until the next team section** — arm A
  already defers it that way, while arm B pays it eagerly at the end of every
  `external` call.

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

Extra cell rehearsal on evo (2027-01-01T20:24 JST, slot affinity CPUs 4-11,
`nproc` 8, boost on): rebuilt the three binaries in slot scratch with the
extra count operations (sha256 a `291d0fae…`, b `d46158f4…`, c `f3753e30…`) and
ran `SLURM_SUBMIT_DIR=$PWD P431_REHEARSE=1 bash scripts/cell.sbatch extra` in
`~/work/p431.1-conf-30abd4f3/rehearsal-extra/`. All cells (QR gap 0 at 4T/16T,
broadcast kept, external_only, external_sleep_fork, count-strace for
broadcast_kept / external_only / external_sleep_fork) ran to
`rehearsal-extra/cells/extra.tsv` (54 rows); the extended `harvest.py`
produced 16 QR summary rows (12 from the copied `qr256-gaps` rehearsal cell +
4 gap-0 rows) and 6 extra summary rows (3 timing + 3 count), exercising the
extra path. Rehearsal numbers are not results.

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

### Extra job chain (submitted 2027-01-01T20:24 JST)

| Job | Name | Dependency | Time limit | Nice | Submitted (JST) |
|---:|---|---|---|---:|---|
| 10837 | `A-p431.1-conf-extra-build` | `afterany:10830` | 00:30:00 | 13000 | 2027-01-01T20:24 |
| 10838 | `A-p431.1-conf-extra` | `afterok:10837,afterany:10830` | 00:15:00 | 11500 | 2027-01-01T20:24 |

Dry run (`scripts/submit_extra.py dry`, `sbatch --test-only` for both jobs):
PASS (predicted jobs 10835/10836 to start 2027-01-01T20:24:43 on `EVO-X2`).
The single `squeue -w EVO-X2` check right after submit showed 10837
`RUNNING` on `EVO-X2` (0:02) and 10838 pending; 10837's log showed the power
check `ok` (online 0-15, boost 0, governor `performance`) and cargo compiling
the three arms. Expected end: build ~20:27 JST, extra cell ~20:30 JST.

Both extra jobs ran to completion on `EVO-X2` (the squeue was checked once;
the outcome below is from their logs, since Slurm accounting is disabled):

- 10837 `A-p431.1-conf-extra-build`: finished ~20:27 JST, built all three
  arms (sha256 a `457f69abc5e2b257cb961267fd521e995fc8699fa554201d2a13a902477095df`,
  b `6f74f39d8c590947660418bfdda4892bff000cfb531c0c681c308c2a72e0e74c`, c
  `25ba2604a91d8ab186a23335321bc1f1b26c4df8f67112c1375325d7490da7f5`); the
  build-before and build-after power checks were `ok`.
- 10838 `A-p431.1-conf-extra`: finished 2027-01-01T20:29:16 JST, wrote
  `cells/extra.tsv` with all extra cells (QR gap 0 at 8T/16T, broadcast
  kept, external_only, external_sleep_fork, count-strace for all three
  operations) and `strace-extra-*.log`; the cell-after power check was `ok`.

## Follow-up wake cell `A-p431.1-wake` (owner item 2)

The owner's follow-up (core 20:27): the slow QR appears only after a 20 ms
sleep (1.049 at 8T, 1.051 at 16T); after 1 and 5 ms the new version is equal
or faster (0.98–0.995), and between 5 and 20 ms the workers stop sleeping /
spinning (300000 polls). The follow-up instrumented probe captures the first
section after that sleep: who wakes whom, on which CPU the leader sends the
wake, and the wake-to-first-work latency.

Instrumentation (`wake/instrument.py` + `wake/wake_log.rs`) is applied to all
three threadteam source trees (main, proto, rel) and to the probe:

- `wake_log.rs` is gated by one relaxed `ACTIVE` load; when no capture is
  armed the publish/member paths do nothing. The probe arms a capture right
  before the first QR launch after the configured gap (`gap_ms`) and disarms
  after it. Up to `MAX_SECTIONS = 8` sections created while armed are kept,
  keyed by a `wake_seq` assigned in `Section::new`.
- `awake.rs` records, immediately before `Parker::wake`, the wake-send
  timestamp, the sender CPU (`sched_getcpu`), the sender (leader or member
  slot) and whether the target was parked; the member loop records its first
  work timestamp/CPU in the section. The leader records its own CPU before
  and after sending the wakes. The timing code path of the existing cells is
  unchanged.
- Probe mode `wake` (row `kind = wake`, `event` rows plus a `launch` summary)
  emits per slot: `sec_order`, `slot`, `sender`, `wake_cpu`, `work_cpu`,
  `parked`, `wake_order`, `work_order`, `wake_ts_ns`, `work_ts_ns`,
  `latency_ns` (work − wake), `leader_cpu_before`, `leader_cpu_after`, and
  `launch_us`. This is a separate cell kind; the existing QR timing rows are
  unchanged.

Cell `scripts/cell.sbatch wake`: arms A (main `7294fd08`) and B (`30abd4f3`)
only (no C), ABBA rounds, QR 256 at 8T and 16T for gap 20 ms and gap 5 ms for
contrast (production: `LAUNCH_QR = 25`, `ROUNDS = 3`).

Rehearsal on evo (`shinaoka-EVO-X1Pro`, slot affinity CPUs 4-11, `nproc` 8,
boost on; 2027-01-01T20:57 JST, binaries rebuilt with the wake instrumentation,
sha256 a `bf609523…`, b `4bd03ec4…`): `P431_REHEARSE=1 bash scripts/cell.sbatch wake`
ran to `~/work/p431.1-conf-30abd4f3/rehearsal-wake/cells/wake.tsv` (112 lines:
4 arm runs × 28 event rows, covering 8T gap 20 ms, 2 launches per run);
`latency_ns`, `wake_cpu`, `work_cpu`, `wake_order`, `leader_cpu_*` are all
populated. Rehearsal numbers are not results.

Submitted from `~/work/p431.1-conf-30abd4f3` on evo2 after
dry-run PASS (`scripts/submit_wake.py dry`: job 10847 build, 10848 cell):

| Job | Name | Dependency | Time limit | Nice | Submitted (JST) |
|---:|---|---|---|---:|---|
| 10849 | `A-p431.1-wake-build` | - | 00:30:00 | 13000 | 2027-01-01T20:57:35 |
| 10850 | `A-p431.1-wake` | `afterok:10849` | 00:15:00 | 11500 | 2027-01-01T20:57:35 |

The single `squeue` check after submit showed both jobs pending behind a
running class-A job on `EVO-X2`.

Both jobs ran and completed on `EVO-X2` (jobcomp: `COMPLETED`, exit `0:0`):

| Job | Name | State | Exit | Start (JST) | End (JST) | Elapsed |
|---:|---|---|---|---|---|---|
| 10849 | `A-p431.1-wake-build` | `COMPLETED` | 0:0 | 2027-01-01T21:15:13 | 2027-01-01T21:17:51 | 00:02:38 |
| 10850 | `A-p431.1-wake` | `COMPLETED` | 0:0 | 2027-01-01T21:17:51 | 2027-01-01T21:18:47 | 00:00:56 |

The build job rebuilt all three arms with the wake instrumentation (sha256 a
`7a68309ca54b2bf0086aec6863a940c83454d8f362721298e200001fc1d76e67`, b
`26e774027ee10073a4d5a6d67241e99b1242ebbb4aab8d7baf54fb5330378f4c`, c
`fbefee7114e3d9cf899c252e896e4ac04257d58132d37a24770014615da9bbd8`). Power
checks `build-before`, `build-after`, `cell-wake-before` and `cell-wake-after`
were all `ok` (`online=0-15`, `boost=0`, `governors=['performance']`,
`maxfreq_khz=3000000-3000000`, `ncpu=16`), and the idle gate passed before
every ABBA round. Job 10850 wrote `cells/wake.tsv` with 19,200 rows: 1,200
`launch` rows (150 launches per arm × 4 groups) and 18,000 `event` rows. Host
`EVO-X2`, `nproc=16`, median MHz 2960.3 (p5 2945.3, p95 2976.5, n=19,200).

### Wake cell results (job 10850)

`scripts/wake_summary.py` reads `cells/wake.tsv` and writes
`summary-wake.tsv`/`summary-wake.md` (per arm × threads × gap, scopes `first`
= `sec_order = 0` and `all` = all captured sections), `rounds-wake.tsv`
(per-round medians) and `sections-wake.tsv` (per `sec_order` breakdown).
`latency_ns = work_ts - wake_ts` (the probe clamps it to 0 when
`work_ts <= wake_ts`). Each arm has 150 launches per group (25 launches × 2
arm runs per round × 3 ABBA rounds); every launch captured 8 sections (the
probe cap `MAX_SECTIONS = 8`).

First section after the gap (`sec_order = 0`, the cold wake):

| T | gap ms | arm | launches | sections | first slots | lat med ns | p5 | p95 | min | max | wake order med (min-max) | parked | work_cpu=wake_cpu | member sender | leader cpu before off0 launches | dispatched/fanout/pin/publishes | launch_us med (p5-p95) |
|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---|---|
| 8 | 5 | A | 150 | 1200 | 1050 | 0.000 | 0.000 | 130.000 | 0.000 | 3600.000 | 4 (1-7) | 0.0000 | 0.0000 | 0.0000 | 0 | 7/0/1/1 | 698.303 (692.563-711.800) |
| 8 | 5 | B | 150 | 1200 | 150 | 140.000 | 64.500 | 250.000 | 20.000 | 420.000 | 1 (1-1) | 0.0000 | 0.0000 | 0.0000 | 0 | 1/0/0/1 | 692.043 (653.492-706.567) |
| 16 | 5 | A | 150 | 1200 | 2250 | 0.000 | 0.000 | 190.000 | 0.000 | 19410.000 | 8 (1-15) | 0.0000 | 0.0000 | 0.8000 | 0 | 15/3/1/4 | 781.380 (772.402-793.803) |
| 16 | 5 | B | 150 | 1200 | 150 | 130.000 | 54.500 | 242.000 | 10.000 | 430.000 | 1 (1-1) | 0.0000 | 0.0000 | 0.0000 | 0 | 1/0/0/1 | 760.621 (754.231-768.073) |
| 8 | 20 | A | 150 | 1200 | 1050 | 50883.500 | 33879.000 | 69513.500 | 6690.000 | 93317.000 | 4 (1-7) | 1.0000 | 0.0000 | 0.0000 | 2 | 7/0/1/1 | 1562.701 (1081.833-1669.372) |
| 8 | 20 | B | 150 | 1200 | 150 | 56214.000 | 29958.000 | 75785.500 | 11719.000 | 79357.000 | 1 (1-1) | 1.0000 | 0.0000 | 0.0000 | 0 | 1/0/0/1 | 1649.098 (1142.938-1685.904) |
| 16 | 20 | A | 150 | 1200 | 2250 | 69342.500 | 17988.550 | 560386.050 | 4660.000 | 7568862.000 | 8 (1-15) | 0.9987 | 0.0000 | 0.0000 | 1 | 15/0/1/1 | 2221.780 (1466.716-2667.624) |
| 16 | 20 | B | 150 | 1200 | 150 | 57148.000 | 36143.500 | 78808.950 | 19340.000 | 108786.000 | 1 (1-1) | 1.0000 | 0.0000 | 0.0000 | 0 | 1/0/0/1 | 2338.867 (1489.983-2545.363) |

B/A of the first-section wake-latency median and the three ABBA rounds
(per-round medians in `rounds-wake.tsv`):

| T | gap ms | A med ns | B med ns | B/A | rounds B/A | round medians A (r1/r2/r3) | round medians B (r1/r2/r3) |
|---:|---:|---:|---:|---:|---|---|---|
| 8 | 5 | 0.000 | 140.000 | - | r1:-,r2:-,r3:- | 0/0/0 | 160/130/140 |
| 16 | 5 | 0.000 | 130.000 | - | r1:-,r2:-,r3:- | 0/0/0 | 110/125/160 |
| 8 | 20 | 50883.500 | 56214.000 | 1.1048 | r1:1.1684,r2:1.0311,r3:1.1024 | 50848/51019/50778 | 59413/52608/55978 |
| 16 | 20 | 69342.500 | 57148.000 | 0.8241 | r1:0.9710,r2:0.8349,r3:0.4523 | 68038/68308/124486.5 | 66063/57028.5/56303 |

Observations and structure (numbers only, no verdict):

- Gap 20 ms: the first section is parked in both arms (A 7/15 slots,
  parked share 1.0000/0.9987; B 1 slot, parked 1.0000) and the median wake
  latency is 50.9/69.3 us (A) vs 56.2/57.1 us (B) at 8T/16T. B/A is 1.1048 at
  8T (rounds 1.0311–1.1684) and 0.8241 at 16T (rounds 0.4523–0.9710); the 16T
  A round 3 median is 124.5 us because of a 7.57 ms outlier (A max
  7,568,862 ns, p95 560,386 ns), while B max is 108,786 ns.
- Gap 5 ms: the first section is not parked in either arm (parked 0.0000) and
  A's clamped median is 0 ns; B's single-slot median is 140/130 ns (rounds
  130–160 / 110–160 ns). The ratio is undefined because A's median is 0.
- Wake order: in A's first section the rank spans 1–7 (8T) / 1–15 (16T) with
  median 4 / 8; in B the first section has one slot (rank 1), and the later
  captured section with 3 slots has ranks 1–3. Sender is the leader for every
  captured event except A 16T gap 5 ms, where `fanout=3`, `publishes=4` and
  0.8000 of the wake sends come from member heads (A 8T gap 5/20 ms and A 16T
  gap 20 ms have `fanout=0`, `publishes=1`, leader sender only).
- `work_cpu == wake_cpu` share is 0.0000 in every group/arm/scope.
  `leader_cpu_before` is 0 in all launches except 2 launches of A 8T gap 20 ms
  (values 1 and 5) and 1 launch of A 16T gap 20 ms (value 6);
  `leader_cpu_after` is 0 in every launch.
- All captured sections (`scope=all`): every launch has 8 sections, with 16
  slots per launch for A 8T, 24 for A 16T and 10 for B at both widths. The
  all-section medians at gap 20 ms are 130 ns (A 8T), 50,253 ns (A 16T),
  130 ns (B both), because A's first section contributes 7/16 (8T) or 15/24
  (16T) of the slots while B's first section contributes 1/10. B/A on the
  all-section median is 1.0000 at 8T (rounds 0.9286–1.0833) and 0.0026 at 16T
  (rounds 0.0026–0.0030); this mixes cold and already-awake sections.
- B's `sec_order = 0` section has `dispatched=1`, `pin=0`; its
  `sec_order = 1` section also wakes one parked slot at gap 20 ms (median
  41,338.5 ns at 8T, 48,853.5 ns at 16T) and `sec_order = 3` has 3 slots per
  launch with one parked slot in every launch (parked share 0.3333, max
  56,908 ns at 8T / 50,358 ns at 16T). No captured B section has
  `dispatched == width - 1`, so the probe's `full[...]` field is `-` for B.

Limits — what this instrumentation cannot see:

- `latency_ns` is clamped to 0 when the member's first-work timestamp is not
  after the wake-send timestamp; at gap 5 ms members are spinning rather than
  parked, so the 0 ns A median is a clamp, not a wake-up cost, and B/A is
  undefined there.
- The capture records only sections created while armed, at most
  `MAX_SECTIONS = 8` per launch, and only the first wake-send and first-work
  timestamps per `(section, slot)`; it cannot see sections after the eighth,
  repeated wakes to the same slot, or the member work after its first work.
- The first captured section has a different shape in the two arms: A's
  `sec_order = 0` wakes 7 (8T) / 15 (16T) slots at once, while B's
  `sec_order = 0` has `dispatched=1` (one slot) and B has no captured section
  with `dispatched == width - 1`. B's first-section latency is therefore a
  single-slot wake and is not a like-for-like full-team wake against A; the
  instrumentation cannot tell whether B's full-team wake occurs outside the
  8-section window or is not represented by a `dispatched = width - 1`
  section.
- Timestamps bracket `Parker::wake` (send) and the member's first work only:
  the probe cannot see the futex syscall/return, kernel runqueue wait,
  interrupt/preemption, cache/IPI cost, or the wake-send-to-wake-complete
  interval. `wake_cpu` is `sched_getcpu` at the sender and `work_cpu` at the
  member's first work; they were never equal, so CPU migration/handoff cannot
  be separated from scheduler latency.
- `leader_cpu_before/after` are taken around the whole QR launch, not around
  each wake send; `launch_us` is the whole QR launch wall time, not the
  wake-to-first-work latency. The probe arms the capture immediately before
  the first QR launch after the gap; each arm run has 25 launches and only
  the wake cell's first section per launch is represented by `sec_order=0`.
- The wake cell has no C reference arm (A/B only), and the armed hooks add a
  relaxed `ACTIVE` load on the normal path plus atomic stores and
  `sched_getcpu` calls on captured wakes; that instrumentation overhead is not
  measured separately.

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

### Extra cell results (job 10838)

QR gap 0 ms (same `first` = `index == 0`, `later` = `index >= 1`; 3 ABBA
rounds plus one C reference run):

| T | phase | n_A | A med (us) | A p5 | A p95 | n_B | B med (us) | B p5 | B p95 | B/A | C med (us) | C/A | rounds B/A |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 8 | first | 6 | 689.908 | 683.361 | 696.316 | 6 | 687.014 | 678.087 | 695.770 | 0.9958 | 678.469 | 0.9834 | r1:0.9947,r2:0.9893,r3:1.0036 |
| 8 | later | 144 | 640.690 | 633.708 | 657.414 | 144 | 638.860 | 630.983 | 654.445 | 0.9971 | 636.590 | 0.9936 | r1:1.0008,r2:0.9921,r3:0.9974 |
| 16 | first | 6 | 766.741 | 759.466 | 771.441 | 6 | 754.472 | 747.934 | 770.696 | 0.9840 | 771.096 | 1.0057 | r1:0.9850,r2:0.9840,r3:0.9943 |
| 16 | later | 144 | 724.573 | 716.290 | 736.510 | 144 | 716.938 | 707.701 | 729.180 | 0.9895 | 722.757 | 0.9975 | r1:0.9859,r2:0.9930,r3:0.9828 |

Broadcast kept and external cells at 8T (5 ABBA rounds; n_A = n_B = 10 run
medians, n_C = 1; min–max is the spread across the 10 arm-run medians):

| cell | variant | n/run | A med (ns) | A min–max (ns) | B med (ns) | B min–max (ns) | B/A | C med (ns) | C/A | rounds B/A |
|---|---|---:|---:|---|---:|---|---:|---:|---:|---|
| broadcast | kept | 200 | 4469.760 | 4106.920–8308.890 | 4643.577 | 4136.070–8398.735 | 1.0389 | 4567.710 | 1.0219 | r1:0.9764,r2:1.3383,r3:1.0337,r4:0.6038,r5:1.0219 |
| external | external_only | 200 | 2414.075 | 2316.930–2703.515 | 3356.870 | 3173.100–3468.590 | 1.3905 | 2646.765 | 1.0964 | r1:1.3141,r2:1.3855,r3:1.3912,r4:1.4388,r5:1.2513 |
| external | external_sleep_fork | 21 | 2295957.150 | 1318992.700–3510858.100 | 1053265.550 | 559717.500–1872286.400 | 0.4587 | 276917.300 | 0.1206 | r1:0.4968,r2:0.4471,r3:0.4526,r4:0.4559,r5:0.5270 |

sched_setaffinity calls per operation (one strace pass per arm):

| op | ops | A calls/op (total) | B calls/op (total) | C calls/op (total) | B/A |
|---|---:|---:|---:|---:|---:|
| broadcast_kept | 100 | 0.000 (0) | 0.000 (0) | 0.000 (0) | - |
| external_only | 100 | 0.160 (16) | 12.000 (1200) | 0.160 (16) | 75.0000 |
| external_sleep_fork | 33 | 2.485 (82) | 14.485 (478) | 2.485 (82) | 5.8293 |

Extra-cell observations (numbers only, no verdict):

- QR gap 0 ms (back-to-back launches): B/A is 0.9958/0.9971 at 8T and
  0.9840/0.9895 at 16T on `first`/`later`; C/A is 0.9834–1.0057. No B
  regression at gap 0.
- `broadcast` `kept`: B/A 1.0389, with wide per-round spread (0.6038–1.3383)
  and run spread A 4106.9–8308.9 ns, B 4136.1–8398.7 ns; C/A 1.0219. All
  three arms make 0 sched_setaffinity calls for 100 ops.
- `external_only`: B/A 1.3905 (A 2414.1 → B 3356.9 ns, C 2646.8 ns), stable
  across rounds (1.2513–1.4388). Affinity calls: B 12.000 calls/op (1,200
  calls over 100 ops) vs A/C 0.160 calls/op (16 calls over 100 ops), B/A
  75×.
- `external_sleep_fork`: this run gives B/A 0.4587 (A 2296.0 → B 1053.3 us,
  C 276.9 us; rounds 0.4471–0.5270), with very wide spread (A 1319.0–3510.9
  us, B 559.7–1872.3 us). The direction differs from the p431.1 rows probe
  (A 556.3, B 844.8 us, B/A 1.5185), so this cell did not reproduce that
  direction and remains noisy. Affinity calls: B 14.485 calls/op (478 calls
  over 33 ops) vs A/C 2.485 calls/op (82 calls over 33 ops), the same totals
  as the p431.1 `external` count-strace row. As stated above, the probe has
  no stage timestamps, so the time cannot be split into the restore/pin
  sched_setaffinity calls versus sleep/wake; only the call counts and the
  total are available.

## Harvest

Harvested on evo2 from `~/work/p431.1-conf-30abd4f3` with:

```sh
cd ~/work/p431.1-conf-30abd4f3 && python3 scripts/harvest.py
```

For both cells this produced `rows.tsv` (2,776 raw launch rows),
`summary.tsv`/`summary.md` (16 summary rows: the 12 QR gap 1/5/20 rows plus
4 QR gap 0 rows), `rounds.tsv` (48 round rows), `summary-extra.tsv`/
`summary-extra.md` (6 extra summary rows) and `rounds-extra.tsv` (15 round
rows); host `EVO-X2`, nproc 16, median mhz 2959.9 (p5 2942.6, p95 2976.5,
n 2776).
`summary.tsv` has one row per `(cell, gap, first/later, threads)` with `n`,
median, p5 and p95 for A, B and C plus `B_over_A`, `C_over_A` and per-round
B/A ratios. The extended `harvest.py` also reads the extra cell
(`cells/extra.tsv`) and writes `summary-extra.tsv`/`summary-extra.md` (run
medians and spread min/max/p5/p95 across ABBA runs for broadcast kept,
external_only and external_sleep_fork, plus sched_setaffinity calls/op) and
`rounds-extra.tsv`; QR gap 0 rows appear in `summary.tsv` with cell `extra`.
The extra cell's `cells/extra.tsv` (recorded by job 10838) is on evo2;
re-running the same harvest command reads it together with `qr256-gaps.tsv`.

## Files

- `scripts/build.sbatch`, `scripts/cell.sbatch`, `scripts/submit.py` — evo2
  Slurm build + cell submission.
- `scripts/harvest.py`, `scripts/idle.py`, `scripts/power.py`,
  `scripts/fsync.py`, `scripts/strace_row.py` — harvest/first-later and extra
  summary, idle gate, power check, fsync and strace count parser.
- `scripts/submit_extra.py` — dry-run and submit the extra build + cell chain.
- `scripts/submit_wake.py` — dry-run and submit the wake build + cell chain.
- `scripts/wake_summary.py` — reader for `cells/wake.tsv` (per arm × threads ×
  gap wake summary, round spread and per-section breakdown).
- `wake/instrument.py`, `wake/wake_log.rs` — wake instrumentation applied to
  the three threadteam trees and the probe (`wake` mode in `probe/main.rs`).
- `sync_and_submit.sh` — stage and submit from evo.
- `probe/Cargo.toml.template`, `probe/main.rs` — probe crate template and
  source (p431.1-154 probe plus the two extra count operations).
- `dry/`, `dry-extra/`, `dry-wake/`, `dry-runs.tsv`, `dry-runs-extra.tsv`,
  `dry-runs-wake.tsv`, `jobs.tsv`, `jobs-extra.tsv`, `jobs-wake.tsv`, `logs/`
  — dry-run, manifest with states/start/end, and
  Slurm/cell/idle/power/submit logs (host absolute paths replaced by
  `~/work/...`).
- `rows.tsv`, `summary.tsv`, `summary.md`, `rounds.tsv`,
  `summary-extra.tsv`, `summary-extra.md`, `rounds-extra.tsv` — harvested
  rows, first/later QR summary, per-round rows, and extra-cell timing/count
  summary.
- `summary-wake.tsv`, `summary-wake.md`, `rounds-wake.tsv`,
  `sections-wake.tsv` — wake-cell summary (per arm × threads × gap, scopes
  `first`/`all`), per-round spread and per-`sec_order` breakdown. The raw
  `cells/wake.tsv` (19,200 rows) stays on evo2; `cells/wake_summary.tsv` is
  the script's copy of `summary-wake.tsv` in the work folder.
- `binaries.tsv`, `binaries-extra.tsv`, `binaries-wake.tsv` — built binary
  revisions/sha256 from jobs 10829, 10837 and 10849 respectively.
