# `p242.1` Before/After Measurement: `tensor4all/tlinalg-rs#156` on `evo2`

Refs tensor4all/tlinalg-rs#156

## Revisions (full 40-hex SHAs)

- **Baseline main:** `4500603c5754f4925418c9f31630efd056b4131d`
- **PR head:** `1074dd797eded92e4deba8d6d1f0f192359840b6`
- **Measured `after` (PR #156 merge commit):** `6474e64553929b3d8299e84f449d81c3bcf17dd4`

`1074dd797eded92e4deba8d6d1f0f192359840b6` contains baseline main
`4500603c5754f4925418c9f31630efd056b4131d` (`git merge-base --is-ancestor` true; the PR head tree is
identical to the measured merge commit `6474e64553929b3d8299e84f449d81c3bcf17dd4`).

| Arm | Full 40-hex Revision | Role |
|---|---|---|
| `before` | `4500603c5754f4925418c9f31630efd056b4131d` | Baseline main / first parent of `tensor4all/tlinalg-rs#156` merge commit (`Merge pull request #154`) |
| `after` | `6474e64553929b3d8299e84f449d81c3bcf17dd4` | Merge commit of `tensor4all/tlinalg-rs#156` (`perf(qr): form the thin Q with the structured kernel (#155)`) |

- PR head commit (second parent of merge commit): `1074dd797eded92e4deba8d6d1f0f192359840b6`
- Harness commit recorded in jobs: `492e41f5f5a02cfd9fe47c8ab918afe2a23abf3d`
- `campaign-toolkit` pin: `5b95e98c89d13ab5e2de2727aa7e2cd5c916af78`
- Target profile: `evo2-zen5-16c-smt-off` (`EVO-X2`, AMD Ryzen AI MAX+ 395, 16 physical / 16 logical cores, SMT off, `nproc=16`)
- Host preflight at submit: `boost=0`, `scaling_governor=performance`, `scaling_max_freq=3000000 kHz`, `smt/active=0`, `cpu0 scaling_cur_freq=2978.493 MHz`; per-cell measured MHz from `*.freq.csv` is recorded on every row of [`rows.tsv`](rows.tsv) and in [`cells.json`](cells.json), never the 3000 MHz cap
- Campaign work directory on `evo2`: `~/work/p242.1-tlinalg-156-evo2/`
- Timing policy: `scripts/record_run.py` (`--aa 2 --reps 5 --prime-ms 250 --no-publish`, timing v2, `pinned.sh` b1 boundary protocol, `taskset -c 8-15` observer, measured cores `0-7` on disjoint L3)
- Frequency evidence: per-cell measured frequencies sampled during active b1 windows (`*.freq.csv` sidecars via `campaign_toolkit.frequency`; never the 3000 MHz cap)

## Scope & Cell Matrix

`tensor4all/tlinalg-rs#156` replaces the full-sequence Householder apply on the thin identity in
`QrScratch::form_q` and `form_q_positive` with colmat's structured `qr::no_pivoting::unitary::unitary`
formation, affecting `qr`, `qr_positive`, and `rank_revealing_qr` while leaving `householder_factor`
and `householder_apply` unchanged.

Each cell runs the exact same suite, regimes, families, shapes, dtypes, and thread budget on `before`
(`4500603c5754f4925418c9f31630efd056b4131d`) and `after` (`6474e64553929b3d8299e84f449d81c3bcf17dd4`),
paired back-to-back in the same Slurm window on `EVO-X2`, with **1 cell = 1 `sbatch --exclusive` job**:

- Families: `qr`, `rank_revealing_qr` (targets), `householder_factor` (unchanged control/guard)
- Regimes:
  - `batch-small`: `n = 4, 8, 16, 32, 64`, `batch = 1024`, `dtypes = [f64, c64]`, `8T` (`0-7`)
  - `canary-decompose`: `n = 512`, `batch = 1`, `dtypes = [f64, c64]`, `8T` (`0-7`)
  - `canary-rectangular`: `n = 4096x256`, `batch = 1`, `dtypes = [f64, c64]`, `8T` (`0-7`)
- Cells (3 per revision, 6 measurement jobs total + 2 build jobs):
  1. `scaling-before` / `scaling-after`: `tlinalg-scaling` (`faer-1lane`, `faer-pool`)
  2. `competition-openblas-before` / `competition-openblas-after`: `tlinalg-competition --vendor openblas` (`faer-pool`, `lapack-openblas`)
  3. `competition-mkl-before` / `competition-mkl-after`: `tlinalg-competition --vendor mkl` (`MKL_DYNAMIC=FALSE`, `faer-pool`, `lapack-mkl`)

## Dry-Run Preflight

Passed before any real `sbatch` submission (recorded in [`dry-run.log`](dry-run.log)):
- Verified `after^1 == before` (`6474e64553929b3d8299e84f449d81c3bcf17dd4^1 == 4500603c5754f4925418c9f31630efd056b4131d`) and clean trees on all checkouts.
- Verified `# boundary-protocol: b1` in both checkouts' `benchmarks/scripts/pinned.sh` and `colmat` in `Cargo.lock`.
- Verified `require_commits_on_remote`, `campaign_toolkit.declarations`, `link_preflight --validate`, `bash -n`, CPU set resolution (`8T -> 0-7`), and regime/family population selection for both suites.
- Passed `sbatch --test-only` on `EVO-X2` (`perf`, `-N 1 -n 1 -c 16 --exclusive`) for all 2 build + 6 measurement jobs.

## Completed Slurm Jobs (`perf` partition, `--exclusive`, 1 cell per job)

Queued strictly **last in line** behind existing `bench` jobs `1776` (running) and `1777` (pending, `afterok:1776`).
Manifest saved in [`jobs.tsv`](jobs.tsv). All eight jobs finished `COMPLETED` with exit code `0:0`
(recorded in `/var/log/slurm/jobcomp.log`; per-job logs end with the `=== BUILD ... COMPLETE ===` /
`=== CELL ... COMPLETE ===` marker, and every pre/post host guard passed). Saved in-job `scontrol.txt`
snapshots under `out/*-job*/` and `meta/build-*-scontrol.txt` show `JobState=RUNNING` because they were
captured before the job exited. `scontrol show job 1810`–`1817` on `evo2` now returns
`slurm_load_jobs error: Invalid job id specified` because `MinJobAge=86400` has purged the controller
records; the completion columns in [`jobs.tsv`](jobs.tsv) (`state`, `exit_code`, `start`, `end`,
`walltime`) therefore come from `/var/log/slurm/jobcomp.log` (`JobState`, `ExitCode`, `StartTime`,
`EndTime`), with `walltime` derived as `EndTime - StartTime` rather than read from a live `scontrol`
field. [`cells.json`](cells.json) carries `runtime` only for the six cell jobs `1812`–`1817`.

| Full 40-hex Revision | Job ID | Name | Step | Cell | Arm | State | Exit | Start (JST) | End (JST) | Walltime | Node-hours |
|---|---:|---|---|---|---|---|---|---|---|---:|---:|
| `4500603c5754f4925418c9f31630efd056b4131d` | `1810` | `p242-build-before` | build | `build` | `before` | `COMPLETED` | `0:0` | `2026-12-24T17:05:21` | `2026-12-24T17:09:42` | `00:04:21` | 0.0725 |
| `6474e64553929b3d8299e84f449d81c3bcf17dd4` | `1811` | `p242-build-after` | build | `build` | `after` | `COMPLETED` | `0:0` | `2026-12-24T17:09:42` | `2026-12-24T17:14:03` | `00:04:21` | 0.0725 |
| `4500603c5754f4925418c9f31630efd056b4131d` | `1812` | `p242-scaling-before` | cell | `scaling` | `before` | `COMPLETED` | `0:0` | `2026-12-24T17:14:03` | `2026-12-24T17:16:48` | `00:02:45` | 0.0458 |
| `6474e64553929b3d8299e84f449d81c3bcf17dd4` | `1813` | `p242-scaling-after` | cell | `scaling` | `after` | `COMPLETED` | `0:0` | `2026-12-24T17:16:51` | `2026-12-24T17:19:33` | `00:02:42` | 0.0450 |
| `4500603c5754f4925418c9f31630efd056b4131d` | `1814` | `p242-competition-openblas-before` | cell | `competition-openblas` | `before` | `COMPLETED` | `0:0` | `2026-12-24T17:19:33` | `2026-12-24T17:22:18` | `00:02:45` | 0.0458 |
| `6474e64553929b3d8299e84f449d81c3bcf17dd4` | `1815` | `p242-competition-openblas-after` | cell | `competition-openblas` | `after` | `COMPLETED` | `0:0` | `2026-12-24T17:22:19` | `2026-12-24T17:25:01` | `00:02:42` | 0.0450 |
| `4500603c5754f4925418c9f31630efd056b4131d` | `1816` | `p242-competition-mkl-before` | cell | `competition-mkl` | `before` | `COMPLETED` | `0:0` | `2026-12-24T17:25:02` | `2026-12-24T17:27:48` | `00:02:46` | 0.0461 |
| `6474e64553929b3d8299e84f449d81c3bcf17dd4` | `1817` | `p242-competition-mkl-after` | cell | `competition-mkl` | `after` | `COMPLETED` | `0:0` | `2026-12-24T17:27:51` | `2026-12-24T17:30:35` | `00:02:44` | 0.0456 |

- Reserved time-limit ceiling: 3.83 node-hours (`2 × 25m + 6 × 30m`); actual total walltime 25.1 min = **0.4183 node-hours** (6.69 CPU-hours at 16 CPUs/job).
- Extracted with `extract_rows.py --out-root ~/work/p242.1-tlinalg-156-evo2/out --dest-dir data/probes/p242.1-tlinalg-156-evo2`: [`rows.tsv`](rows.tsv) (1008 rows; every row carries full 40-hex revision first, plus `host`, `nproc`, and measured MHz from `*.freq.csv`), [`cells.json`](cells.json), and [`comparison.md`](comparison.md) (full per-row before/after medians).

## Results

Cell summaries below are medians over all `ok` timing rows in each arm (ms; ratio = `before` / `after`, >1 means faster after):

| Cell | Scope | Rows/arm | `before` median (ms) | `after` median (ms) | Ratio |
|---|---|---:|---:|---:|---:|
| `scaling` | all (`faer-1lane`, `faer-pool`) | 168 | 3.61487 | 3.30640 | 1.093x |
| `competition-openblas` | all (`faer-pool`, `lapack-openblas`) | 168 | 4.48550 | 3.86253 | 1.161x |
| `competition-openblas` | `faer-pool` only | 84 | 1.75330 | 1.48853 | 1.178x |
| `competition-openblas` | `lapack-openblas` only (control) | 84 | 10.50903 | 10.58146 | 0.993x |
| `competition-mkl` | all (`faer-pool`, `lapack-mkl`) | 168 | 3.52248 | 3.45604 | 1.019x |
| `competition-mkl` | `faer-pool` only | 84 | 1.76109 | 1.51451 | 1.163x |
| `competition-mkl` | `lapack-mkl` only (control) | 84 | 7.02621 | 7.00402 | 1.003x |

By family on the affected `faer` provider rows. The median columns are the median of per-shape medians (`before` / `after`, ms); every `Ratio` value is the median of the per-shape `before` / `after` ratios, NOT `median(before) / median(after)` (>1 means faster after):

| Cell | Family | `before` median (ms) | `after` median (ms) | Ratio |
|---|---|---:|---:|---:|
| `scaling` | `qr` | 4.905885 | 4.031788 | 1.240x |
| `scaling` | `rank_revealing_qr` | 6.754502 | 5.849875 | 1.145x |
| `scaling` | `householder_factor` (control) | 2.622017 | 2.663416 | 0.997x |
| `competition-openblas` | `qr` (`faer-pool`) | 2.2899 | 1.6911 | 1.258x |
| `competition-openblas` | `rank_revealing_qr` (`faer-pool`) | 3.5737 | 3.0140 | 1.162x |
| `competition-openblas` | `householder_factor` (`faer-pool`, control) | 1.1422 | 1.1282 | 1.001x |
| `competition-mkl` | `qr` (`faer-pool`) | 2.3367 | 1.7179 | 1.269x |
| `competition-mkl` | `rank_revealing_qr` (`faer-pool`) | 3.4488 | 2.8301 | 1.157x |
| `competition-mkl` | `householder_factor` (`faer-pool`, control) | 1.1156 | 1.1246 | 0.997x |

The `householder_factor` control is unchanged (`0.997x`–`1.001x` across the family table); the speedup claim covers only `qr` and `rank_revealing_qr`.

Per-cell measured MHz from `*.freq.csv` (active samples >2000 MHz; min/median/max):

| Cell | Arm | Job ID | Measured MHz median | Active MHz min / median / max |
|---|---|---:|---:|---|
| `scaling` | `before` | `1812` | 2000.00 | 2939.87 / 2974.01 / 3002.31 |
| `scaling` | `after` | `1813` | 2957.23 | 2861.69 / 2972.35 / 3004.13 |
| `competition-openblas` | `before` | `1814` | 2000.00 | 2938.62 / 2965.56 / 3008.65 |
| `competition-openblas` | `after` | `1815` | 2955.91 | 2822.21 / 2969.79 / 3001.82 |
| `competition-mkl` | `before` | `1816` | 2963.85 | 2891.83 / 2970.73 / 3006.57 |
| `competition-mkl` | `after` | `1817` | 2961.78 | 2952.16 / 2968.80 / 3002.17 |

## Not measured / Scope limits

- **Thread counts:** only `8T` (measured CPUs `0-7`, observer `8-15`) was measured; there is no `1T`, `4T`, or `16T` data here.
- **`scaling` engine split:** the `scaling` summary tables pool `faer-1lane` and `faer-pool`. Recomputing the median of per-shape `before` / `after` ratios from [`rows.tsv`](rows.tsv) gives `faer-1lane`: `qr` 1.240x / `rank_revealing_qr` 1.145x / `householder_factor` 1.000x; `faer-pool`: `qr` 1.241x / `rank_revealing_qr` 1.144x / `householder_factor` 0.995x.
- **Not measured here:** `qr_positive` (listed as affected in Scope above), `householder_apply`, other kernel families, `canary-factor`, the `torch` arm, other hardware profiles, and published `result/` pages (`--no-publish`).
