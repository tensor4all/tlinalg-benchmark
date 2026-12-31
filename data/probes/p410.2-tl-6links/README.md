# `p410.2` tlinalg c64 `householder_factor` six-link ABBA probe on `EVO-X2`

Refs tensor4all/tlinalg-rs (v0.17.1 `5076abab` vs `08799fcc` comparison with colmat-rs#526) and tensor4all/colmat-rs#518.

## Revisions (full 40-hex)

- **Arm A (before):** tlinalg `5076ababa459e035bd5e35bde6c07a1ae0c6f977` (v0.17.1 as released)
  with colmat `fa6c7ab7f8457c4b8d12056ae8f51ac0b6e22496` (tag `v0.37.1`, `faer/Cargo.toml` version `0.37.1`).
- **Arm B (after):** tlinalg `08799fcc4eb596b53044b76cc893954756ed54a2`
  with colmat `f2080915623229efbdf1f675f59270ed54d3441a` (colmat-rs#526 head,
  `faer/Cargo.toml` version `0.37.0`) patched in exactly as the after arm of p407.1.
- Upstream faer: `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`).
- tlbench harness (`tlinalg-benchmark`): `339e80b8841042463b4876c3ffdcf0bb6d5c1d3b`.
- fbench harness (`colmat-benchmark`, `scripts/evo2/common.sh`): `0a2ce8f9a4b24de0b2d2311f3b842d6129b9c4e1`.
- Campaign toolkit: `4d1ddd57e37a5748c0761515bbd9e92e73308748`.

**Colmat 0.37.1 pin:** arm A uses the released tag `v0.37.1` = `fa6c7ab7f8457c4b8d12056ae8f51ac0b6e22496` (version `0.37.1`). It is **not** `7b9ad9af145a9ee61eff22def10fdc9453562398`, which is `chore: colmat 0.35.0 (#392)` (`faer/Cargo.toml` version `0.35.0`).

Both arms are patched via a per-arm `CARGO_HOME/config.toml` (`[patch.crates-io] colmat = { path = ... }`) and `cargo update -p colmat` once per checkout; `Cargo.lock` is marked assume-unchanged so the patched lock does not mark the measured revision dirty. The arm B lock matches the reference `tlinalg-rs-after` working-tree `Cargo.lock` diff byte-for-byte.

## Host, profile and cells

- Host: `EVO-X2` (`AMD Ryzen AI MAX+ 395`), profile `evo2-zen5-16c-smt-off`, `nproc` 16, SMT off, boost 0, governor `performance`, EPP `performance`, 3.0 GHz cap.
- Slurm: partition `perf`, `--exclusive`, `-N 1 -n 1 -c 16`, `--mem=29000M`, `nice=14500`.
- Cells (one lane, `faer-1lane`, c64, 1 thread):
  - `householder-scaling/householder_factor/4096x256/c64/-/1`
  - `householder-scaling/householder_factor/512x64/c64/-/1`
- Harness: tlbench `scripts/record_run.py`, same suite definition and arguments as job 10554:
  `--aa 2 --reps 5 --prime-ms 1250 --no-publish --allow-local-commits`; 1T measured on CPU 8 with observer CPUs 0-7 (`taskset -c 0-7`).
- Measured frequency: per-run active-frequency medians **2971.6–2986.8 MHz**; all raw samples **2970.6–3000.8 MHz**; 0/24 runs below the 2850 MHz floor.

## Link series and schedule

- Link placement varied by `P407_SHUFFLE_SEED` 1–6 through the same linker wrapper (`--shuffle-sections=*=$seed`) as job 10554.
- Six links per arm (seeds 1–6), each with a distinct binary SHA-256 within the arm and no SHA-256 shared across arms; the same six links per arm are used for both cells.
- Three 4-slot ABBA rounds per cell (seeds 1–6): `s1=A(seed 2r-1)`, `s2=B(seed 2r-1)`, `s3=B(seed 2r)`, `s4=A(seed 2r)`. Six link measurements per arm per cell, 12 process sets per arm per cell (each measurement records `run0` and `run1`), 24 run directories and 48 ok timing rows in total.
- `scripts/check_link_series.py links` (tlinalg-benchmark#78) runs on each build's 6-link manifest and on the 12-link cell preflight; measured binary SHA-256 values are asserted against the preflight per (arm, seed).

| Arm | Link | Seed | Binary SHA-256 | kb0 addr mod 64 | kb1 addr mod 64 |
|---|---:|---:|---|---:|---:|
| `a` | 1 | 1 | `fffc8047f364fcc569734cbed6c9e4b487991e32091c6ef63db229d1d864e296` | 48 | 0 |
| `a` | 2 | 2 | `87618f6c368b3888448750d0b066278efa329e890b7c731a113fdf023f8bd6a5` | 0 | 0 |
| `a` | 3 | 3 | `9f535e944adeebf7a680ccfe984c3d4c2738009724f34fc19156914dfcfd57c2` | 32 | 0 |
| `a` | 4 | 4 | `75090c589c193765be2821e1fed0f15259b4c3b95f1f528049903083d55ebd5c` | 16 | 32 |
| `a` | 5 | 5 | `e56c664ae64976c4bf29f96ef4c8e468bfc04c84fa74cfdc22d832a42b883040` | 32 | 0 |
| `a` | 6 | 6 | `e18e880a1e879480e9b188a78eb9ba3f0d0431aa7a046986433ba39514c37bbd` | 0 | 16 |
| `b` | 1 | 1 | `ab302fe1102fa7c6412d39c3e407922a4dcbcf272da4674638d6dd0d63f7e18a` | 0 | 16 |
| `b` | 2 | 2 | `91d9ac766b914a07e986a84a217dfe630ddcf92092e2e069bcce0e8f1b81a898` | 32 | 16 |
| `b` | 3 | 3 | `b813f21f03162bb9427946456b0e06dbda3b1ad9dcf8b7cd44187f94d3d005ec` | 0 | 32 |
| `b` | 4 | 4 | `00618be9ed46671f9a68c95cc27507b5e5e725e1c80c66ed3ebf3ad3431d1e1a` | 0 | 0 |
| `b` | 5 | 5 | `d4c0a8334a00d38f4e7caa07254795d7bb254d5ee6004fadc03a8393a04fceff` | 48 | 48 |
| `b` | 6 | 6 | `0a04ffba91f80a1565720e50998cf7dee6ddc15f9a03696658ec5e08b49d3259` | 32 | 48 |

## Jobs

`jobs.tsv` holds the complete manifest. The submitted chain (10590–10592) was resubmitted as 10643–10645 after fixing the submit cwd; 10638/10639 were 1-minute build/link preflight attempts.

| Job | Name | State | ExitCode | RunTime | Nice | Time limit | Purpose |
|---:|---|---|---|---:|---:|---|---|
| 10590 | `A-p410.2-tl-build-a` | `FAILED` | `1:0` | `00:00:00` | 14500 | `00:45:00` | build arm A (submit cwd bug) |
| 10591 | `A-p410.2-tl-build-b` | `FAILED` | `1:0` | `00:00:00` | 14500 | `00:45:00` | build arm B (submit cwd bug) |
| 10592 | `A-p410.2-tl-6links` | `CANCELLED` | `0:0` | `00:00:00` | 14500 | `00:45:00` | cells, cancelled after failed builds |
| 10638 | `A-p410.2-tl-linktest` | `TIMEOUT` | `0:15` | `00:01:01` | 14500 | `00:01:00` | 1-min build arm A; hit limit while compiling |
| 10639 | `A-p410.2-tl-linktest2` | `TIMEOUT` | `0:0` | `00:01:03` | 14500 | `00:01:00` | 1-min build arm A + 6-link preflight (seeds 1–6) |
| 10643 | `A-p410.2-tl-build-a` | `COMPLETED` | `0:0` | `00:00:07` | 14500 | `00:45:00` | build arm A + 6 distinct links |
| 10644 | `A-p410.2-tl-build-b` | `COMPLETED` | `0:0` | `00:03:31` | 14500 | `00:45:00` | build arm B + 6 distinct links |
| 10645 | `A-p410.2-tl-6links` | `COMPLETED` | `0:0` | `00:21:27` | 14500 | `00:45:00` | 12-link preflight + both cells (afterok 10643,10644) |

**10590/10591 failure and fix:** `submit.py` invoked `sbatch` with its working directory at the login home, so `SLURM_SUBMIT_DIR` was the home directory and the job script's relative `linker-wrapper.sh`/`bin/ld.lld` paths were missing; adding `--chdir=<work>` to `sbatch` in `submit.py` fixed it (10643–10645 completed cleanly).

## Results and criteria

Arm A is the before arm (tlinalg v0.17.1 + colmat v0.37.1); arm B is the after arm (tlinalg `08799fcc` + colmat #526 head patched as p407.1 after). The cell statistic is the median over all 12 process sets (six links × two process sets) per arm; a cell is called materially different when `|B/A - 1| > 3 %`. `B/A < 1` means arm B is faster.

| Cell | Arm A median (ms) | Arm B median (ms) | B/A | Change (B vs A) | > 3% |
|---|---:|---:|---:|---:|---|
| `4096x256/c64/1T` | 31.450026 | 31.681359 | 1.0074 | **+0.74%** | no |
| `512x64/c64/1T` | 0.395443 | 0.386968 | 0.9786 | **−2.14%** | no |

- **No cell exceeds the 3 % criterion.** The 4096x256 cell is within +0.74 %; the 512x64 cell is within −2.14 %.
- Per-round medians (two links per arm per round): 4096x256 `B/A` = 0.9993, 1.0091, 1.0094; 512x64 = 0.9504, 0.9819, 0.9805. The 512x64 round-1 ratio (−4.96 %) is driven by the arm A seed-1 link (0.413857 ms vs the 0.3954 ms arm A median over links); rounds 2–3 and the overall cell are within −2 %.
- Per-link medians and per-round tables are in [`summary_table.md`](summary_table.md); machine-readable summary in [`summary.json`](summary.json) and [`summary.tsv`](summary.tsv).
- Within-slot process-set A/A (`run1/run0`, 12 pairs per cell): 4096x256 `0.9973–1.0038` (median `1.0003`); 512x64 `0.9969–1.0070` (median `1.0003`).
- Coverage: 24 run directories, 48 ok rows (`faer-1lane`, c64, 1T; the `faer-pool` row is skipped at 1T as declared), 24/24 verification files `OK ... all comparisons within tolerance`, 0 runs below the frequency floor.

## Files

- [`rows.tsv`](rows.tsv), [`rows.csv`](rows.csv) — 48 harvested timing rows.
- [`summary.tsv`](summary.tsv), [`summary.json`](summary.json), [`summary_table.md`](summary_table.md) — summary tables and ratios.
- [`links.tsv`](links.tsv) — six distinct links per arm (SHA-256 and `kb0`/`kb1` address mod 64); raw manifests under [`links/`](links/) and [`build/`](build/).
- [`jobs.tsv`](jobs.tsv), [`jobs.attempt1.tsv`](jobs.attempt1.tsv), [`dry-runs.tsv`](dry-runs.tsv), [`dry-runs.attempt1.tsv`](dry-runs.attempt1.tsv) — job records.
- [`logs/`](logs/) — raw Slurm stdout/stderr and submit logs for 10590, 10591, 10638, 10639, 10643–10645.
- [`harness-tl/data/results/`](harness-tl/data/results/) — raw run directories (24 runs: `run.yaml`, `run*.csv`, frequency CSVs, guards, verification files, reports).
- [`placement/`](placement/), [`provenance.json`](provenance.json) — symbol placement and provenance records.
- [`run.sbatch`](run.sbatch), [`submit.py`](submit.py), [`harvest.py`](harvest.py), [`summarize.py`](summarize.py), [`placement.py`](placement.py), [`linker-wrapper.sh`](linker-wrapper.sh), [`bin/ld.lld`](bin/ld.lld), [`scripts/check_link_series.py`](scripts/check_link_series.py) — scripts.

Host absolute paths and user names are replaced by `<work>` / `<slot>` / `<rustup>` placeholders in copied logs, run metadata and script defaults; timing values and log text are otherwise verbatim. Re-running `python3 summarize.py` regenerates `links.tsv`, `summary.tsv`, `summary.json` and `summary_table.md` from `rows.tsv` and `build/links-build-*.tsv`.
