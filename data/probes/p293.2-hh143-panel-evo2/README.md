# `p293.2` Householder-panel comparison on evo2 (`tensor4all/tlinalg-rs#143`)

Refs tensor4all/tlinalg-rs#143

## Revisions (full 40-hex)

- **Candidate revision:** `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` (`origin/bench/143-panel-comparison`)
- **Baseline revision:** `5076ababa459e035bd5e35bde6c07a1ae0c6f977` (`main` at branch cut, tag `v0.17.1`; the branch parent is `5c29bdc` on this base)
- **Current `main` at measurement time:** `4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99` (`Merge pull request #160 ...`)
- **Branch contains current `main`?** No — `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` is based on `5076ababa459e035bd5e35bde6c07a1ae0c6f977` and does not contain `4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99`.

The control arm is `HH143_APPROACH=control` inside the candidate binary: the existing
tlinalg panel from the baseline revision. `blocked` and `recursive` are the candidate
tlinalg-side prototypes; `coarse` is the control panel built against the locally patched
colmat (`64de0de38e1df81060ea2572d83521b9cc865b87` + `benchmarks/issue143/colmat-grain.patch`).

## Host and method

- Host: `EVO-X2` (`AMD RYZEN AI MAX+ 395 w/ Radeon 8060S`), `nproc --all` = `16` (SMT off, CPUs `0-15`), two 32 MiB L3 domains `0-7` and `8-15`.
- Power/frequency at submit and during cells: `boost=0`, governor `performance`, driver `amd-pstate-epp`, `scaling_max_freq=3000000 kHz`; measured MHz on every row is the median of active `scaling_cur_freq` samples (>2000 MHz idle floor) over the measured CPUs before and after the cell (never the 3000 MHz cap); `mhz_before`, `mhz_after`, the all-sample median and the active/total sample counts are also in `rows.tsv`.
- Partition `bench`, one cell per `sbatch --exclusive` job (`-N 1 -n 1 -c 16`, time limit `00:05:00`), 64 cells, 7 repeats per cell, shapes `4096x256` and `1024x256`, dtypes `c64`/`f64`, threads `1/4/8/16`, approaches `control`/`blocked`/`recursive`/`coarse`.
- Every cell was dry-run with `sbatch --test-only` before the 64 live jobs were released; the live jobs were chained with `--dependency=afterany:<previous job>` (job ids `4633`–`4696`). See [`dry-run.log`](dry-run.log) and [`jobs.tsv`](jobs.tsv).
- Raw artifacts on `evo2`: `~/work/143-panel/` (`scripts/cell.sbatch`, `scripts/run_cell.py`, `bin/tlinalg-143-main`, `bin/tlinalg-143-coarse`, `results/`).

## Coverage

- Cells accepted: **64/64**; missing: **0/64**; refused: **0/64**.
- Slurm jobs `4633`–`4696`: all 64 `COMPLETED` with exit `0:0` (jobcomp window `2026-12-27T05:31:14`–`2026-12-27T05:34:10` JST).
- `rows.tsv` has **128** rows (64 cells × 2 metrics `panel` and `whole`); every row carries the full 40-hex candidate and baseline revisions, cell id, job id, hostname, `nproc --all`, measured MHz, threads, baseline/candidate medians and ratio.
- Accuracy: max residual `1.137e-15`, max orthogonality `9.343e-14`; every cell passed the driver's accuracy assertions.
- Cross-thread bit identity vs the same approach's 1T cell: 1T reference cells match themselves (16/16 cells); non-1T cells matching their 1T reference: **0/96** rows (the `96/128` non-matching rows are all non-1T; thread-count reductions change the packed bits in this probe).

## Cell medians (ms)

Baseline = `control` for the same shape, dtype, thread count and metric;
ratio = baseline / candidate (>1 means the candidate is faster).

### panel

| Candidate revision | Shape | Dtype | Threads | Control | Blocked | Recursive | Coarse | Blocked ratio | Recursive ratio | Coarse ratio |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `c64` | 1 | 5.798 | 4.994 | 5.070 | 5.802 | 1.1611 | 1.1436 | 0.9993 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `c64` | 4 | 3.294 | 3.918 | 4.205 | 4.509 | 0.8408 | 0.7833 | 0.7305 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `c64` | 8 | 3.088 | 3.720 | 4.076 | 4.545 | 0.8303 | 0.7578 | 0.6796 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `c64` | 16 | 4.220 | 4.488 | 4.831 | 5.456 | 0.9404 | 0.8736 | 0.7734 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `f64` | 1 | 2.697 | 2.109 | 2.148 | 2.701 | 1.2789 | 1.2554 | 0.9986 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `f64` | 4 | 1.830 | 2.082 | 2.159 | 2.156 | 0.8791 | 0.8477 | 0.8490 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `f64` | 8 | 1.847 | 2.064 | 2.118 | 2.195 | 0.8948 | 0.8719 | 0.8414 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `f64` | 16 | 2.626 | 2.731 | 2.880 | 2.914 | 0.9615 | 0.9116 | 0.9012 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `c64` | 1 | 1.325 | 1.205 | 1.227 | 1.317 | 1.1000 | 1.0806 | 1.0061 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `c64` | 4 | 1.152 | 1.187 | 1.258 | 1.315 | 0.9705 | 0.9156 | 0.8759 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `c64` | 8 | 1.222 | 1.196 | 1.242 | 1.341 | 1.0218 | 0.9833 | 0.9110 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `c64` | 16 | 1.633 | 1.533 | 1.613 | 1.736 | 1.0648 | 1.0123 | 0.9407 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `f64` | 1 | 0.610 | 0.544 | 0.553 | 0.608 | 1.1209 | 1.1026 | 1.0026 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `f64` | 4 | 0.721 | 0.573 | 0.631 | 0.704 | 1.2584 | 1.1425 | 1.0241 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `f64` | 8 | 0.756 | 0.584 | 0.647 | 0.728 | 1.2947 | 1.1693 | 1.0387 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `f64` | 16 | 0.962 | 0.746 | 0.792 | 0.912 | 1.2894 | 1.2146 | 1.0542 |

### whole

| Candidate revision | Shape | Dtype | Threads | Control | Blocked | Recursive | Coarse | Blocked ratio | Recursive ratio | Coarse ratio |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `c64` | 1 | 32.974 | 31.975 | 32.015 | 32.505 | 1.0312 | 1.0299 | 1.0144 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `c64` | 4 | 10.822 | 11.443 | 11.725 | 12.068 | 0.9457 | 0.9229 | 0.8967 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `c64` | 8 | 7.644 | 8.172 | 8.545 | 9.125 | 0.9353 | 0.8945 | 0.8377 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `c64` | 16 | 8.692 | 8.792 | 9.172 | 9.960 | 0.9886 | 0.9477 | 0.8727 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `f64` | 1 | 10.477 | 9.723 | 9.696 | 10.124 | 1.0775 | 1.0805 | 1.0348 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `f64` | 4 | 4.233 | 4.497 | 4.496 | 4.527 | 0.9412 | 0.9414 | 0.9350 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `f64` | 8 | 3.383 | 3.597 | 3.651 | 3.945 | 0.9406 | 0.9265 | 0.8575 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 4096x256 | `f64` | 16 | 4.109 | 4.226 | 4.506 | 4.519 | 0.9722 | 0.9120 | 0.9094 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `c64` | 1 | 7.711 | 7.574 | 7.578 | 7.706 | 1.0181 | 1.0175 | 1.0007 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `c64` | 4 | 3.021 | 3.043 | 3.123 | 3.197 | 0.9928 | 0.9672 | 0.9447 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `c64` | 8 | 2.379 | 2.346 | 2.391 | 2.521 | 1.0143 | 0.9951 | 0.9439 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `c64` | 16 | 2.720 | 2.620 | 2.709 | 2.836 | 1.0382 | 1.0040 | 0.9590 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `f64` | 1 | 2.415 | 2.350 | 2.347 | 2.397 | 1.0278 | 1.0292 | 1.0079 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `f64` | 4 | 1.340 | 1.184 | 1.245 | 1.342 | 1.1318 | 1.0760 | 0.9987 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `f64` | 8 | 1.221 | 1.040 | 1.105 | 1.208 | 1.1733 | 1.1047 | 1.0105 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | 1024x256 | `f64` | 16 | 1.600 | 1.240 | 1.283 | 1.410 | 1.2902 | 1.2469 | 1.1348 |

## Slurm job manifest

| Candidate revision | Cell | Job ID | Dependency | State | Exit | Start | End | Walltime |
|---|---|---:|---|---|---|---|---|---|
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `control-4096-c64-1T` | 4633 | - | COMPLETED | 0:0 | 2026-12-27T05:31:14 | 2026-12-27T05:31:14 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `control-4096-c64-4T` | 4634 | afterany:4633 | COMPLETED | 0:0 | 2026-12-27T05:31:17 | 2026-12-27T05:31:17 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `control-4096-c64-8T` | 4635 | afterany:4634 | COMPLETED | 0:0 | 2026-12-27T05:31:20 | 2026-12-27T05:31:20 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `control-4096-c64-16T` | 4636 | afterany:4635 | COMPLETED | 0:0 | 2026-12-27T05:31:24 | 2026-12-27T05:31:24 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `blocked-4096-c64-1T` | 4637 | afterany:4636 | COMPLETED | 0:0 | 2026-12-27T05:31:26 | 2026-12-27T05:31:26 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `blocked-4096-c64-4T` | 4638 | afterany:4637 | COMPLETED | 0:0 | 2026-12-27T05:31:29 | 2026-12-27T05:31:29 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `blocked-4096-c64-8T` | 4639 | afterany:4638 | COMPLETED | 0:0 | 2026-12-27T05:31:32 | 2026-12-27T05:31:32 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `blocked-4096-c64-16T` | 4640 | afterany:4639 | COMPLETED | 0:0 | 2026-12-27T05:31:35 | 2026-12-27T05:31:35 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `recursive-4096-c64-1T` | 4641 | afterany:4640 | COMPLETED | 0:0 | 2026-12-27T05:31:37 | 2026-12-27T05:31:38 | 00:00:01 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `recursive-4096-c64-4T` | 4642 | afterany:4641 | COMPLETED | 0:0 | 2026-12-27T05:31:41 | 2026-12-27T05:31:41 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `recursive-4096-c64-8T` | 4643 | afterany:4642 | COMPLETED | 0:0 | 2026-12-27T05:31:44 | 2026-12-27T05:31:44 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `recursive-4096-c64-16T` | 4644 | afterany:4643 | COMPLETED | 0:0 | 2026-12-27T05:31:47 | 2026-12-27T05:31:47 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `coarse-4096-c64-1T` | 4645 | afterany:4644 | COMPLETED | 0:0 | 2026-12-27T05:31:50 | 2026-12-27T05:31:50 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `coarse-4096-c64-4T` | 4646 | afterany:4645 | COMPLETED | 0:0 | 2026-12-27T05:31:53 | 2026-12-27T05:31:53 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `coarse-4096-c64-8T` | 4647 | afterany:4646 | COMPLETED | 0:0 | 2026-12-27T05:31:56 | 2026-12-27T05:31:56 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `coarse-4096-c64-16T` | 4648 | afterany:4647 | COMPLETED | 0:0 | 2026-12-27T05:31:59 | 2026-12-27T05:31:59 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `control-4096-f64-1T` | 4649 | afterany:4648 | COMPLETED | 0:0 | 2026-12-27T05:32:01 | 2026-12-27T05:32:01 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `control-4096-f64-4T` | 4650 | afterany:4649 | COMPLETED | 0:0 | 2026-12-27T05:32:04 | 2026-12-27T05:32:04 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `control-4096-f64-8T` | 4651 | afterany:4650 | COMPLETED | 0:0 | 2026-12-27T05:32:07 | 2026-12-27T05:32:07 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `control-4096-f64-16T` | 4652 | afterany:4651 | COMPLETED | 0:0 | 2026-12-27T05:32:07 | 2026-12-27T05:32:08 | 00:00:01 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `blocked-4096-f64-1T` | 4653 | afterany:4652 | COMPLETED | 0:0 | 2026-12-27T05:32:10 | 2026-12-27T05:32:10 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `blocked-4096-f64-4T` | 4654 | afterany:4653 | COMPLETED | 0:0 | 2026-12-27T05:32:13 | 2026-12-27T05:32:13 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `blocked-4096-f64-8T` | 4655 | afterany:4654 | COMPLETED | 0:0 | 2026-12-27T05:32:16 | 2026-12-27T05:32:16 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `blocked-4096-f64-16T` | 4656 | afterany:4655 | COMPLETED | 0:0 | 2026-12-27T05:32:19 | 2026-12-27T05:32:19 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `recursive-4096-f64-1T` | 4657 | afterany:4656 | COMPLETED | 0:0 | 2026-12-27T05:32:22 | 2026-12-27T05:32:22 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `recursive-4096-f64-4T` | 4658 | afterany:4657 | COMPLETED | 0:0 | 2026-12-27T05:32:25 | 2026-12-27T05:32:25 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `recursive-4096-f64-8T` | 4659 | afterany:4658 | COMPLETED | 0:0 | 2026-12-27T05:32:28 | 2026-12-27T05:32:28 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `recursive-4096-f64-16T` | 4660 | afterany:4659 | COMPLETED | 0:0 | 2026-12-27T05:32:31 | 2026-12-27T05:32:31 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `coarse-4096-f64-1T` | 4661 | afterany:4660 | COMPLETED | 0:0 | 2026-12-27T05:32:34 | 2026-12-27T05:32:34 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `coarse-4096-f64-4T` | 4662 | afterany:4661 | COMPLETED | 0:0 | 2026-12-27T05:32:37 | 2026-12-27T05:32:37 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `coarse-4096-f64-8T` | 4663 | afterany:4662 | COMPLETED | 0:0 | 2026-12-27T05:32:37 | 2026-12-27T05:32:38 | 00:00:01 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `coarse-4096-f64-16T` | 4664 | afterany:4663 | COMPLETED | 0:0 | 2026-12-27T05:32:40 | 2026-12-27T05:32:40 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `control-1024-c64-1T` | 4665 | afterany:4664 | COMPLETED | 0:0 | 2026-12-27T05:32:43 | 2026-12-27T05:32:43 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `control-1024-c64-4T` | 4666 | afterany:4665 | COMPLETED | 0:0 | 2026-12-27T05:32:46 | 2026-12-27T05:32:46 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `control-1024-c64-8T` | 4667 | afterany:4666 | COMPLETED | 0:0 | 2026-12-27T05:32:49 | 2026-12-27T05:32:49 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `control-1024-c64-16T` | 4668 | afterany:4667 | COMPLETED | 0:0 | 2026-12-27T05:32:52 | 2026-12-27T05:32:52 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `blocked-1024-c64-1T` | 4669 | afterany:4668 | COMPLETED | 0:0 | 2026-12-27T05:32:55 | 2026-12-27T05:32:55 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `blocked-1024-c64-4T` | 4670 | afterany:4669 | COMPLETED | 0:0 | 2026-12-27T05:32:58 | 2026-12-27T05:32:58 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `blocked-1024-c64-8T` | 4671 | afterany:4670 | COMPLETED | 0:0 | 2026-12-27T05:33:01 | 2026-12-27T05:33:01 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `blocked-1024-c64-16T` | 4672 | afterany:4671 | COMPLETED | 0:0 | 2026-12-27T05:33:04 | 2026-12-27T05:33:04 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `recursive-1024-c64-1T` | 4673 | afterany:4672 | COMPLETED | 0:0 | 2026-12-27T05:33:07 | 2026-12-27T05:33:07 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `recursive-1024-c64-4T` | 4674 | afterany:4673 | COMPLETED | 0:0 | 2026-12-27T05:33:07 | 2026-12-27T05:33:08 | 00:00:01 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `recursive-1024-c64-8T` | 4675 | afterany:4674 | COMPLETED | 0:0 | 2026-12-27T05:33:10 | 2026-12-27T05:33:10 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `recursive-1024-c64-16T` | 4676 | afterany:4675 | COMPLETED | 0:0 | 2026-12-27T05:33:13 | 2026-12-27T05:33:13 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `coarse-1024-c64-1T` | 4677 | afterany:4676 | COMPLETED | 0:0 | 2026-12-27T05:33:16 | 2026-12-27T05:33:16 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `coarse-1024-c64-4T` | 4678 | afterany:4677 | COMPLETED | 0:0 | 2026-12-27T05:33:19 | 2026-12-27T05:33:19 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `coarse-1024-c64-8T` | 4679 | afterany:4678 | COMPLETED | 0:0 | 2026-12-27T05:33:22 | 2026-12-27T05:33:22 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `coarse-1024-c64-16T` | 4680 | afterany:4679 | COMPLETED | 0:0 | 2026-12-27T05:33:25 | 2026-12-27T05:33:25 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `control-1024-f64-1T` | 4681 | afterany:4680 | COMPLETED | 0:0 | 2026-12-27T05:33:28 | 2026-12-27T05:33:28 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `control-1024-f64-4T` | 4682 | afterany:4681 | COMPLETED | 0:0 | 2026-12-27T05:33:31 | 2026-12-27T05:33:31 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `control-1024-f64-8T` | 4683 | afterany:4682 | COMPLETED | 0:0 | 2026-12-27T05:33:34 | 2026-12-27T05:33:34 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `control-1024-f64-16T` | 4684 | afterany:4683 | COMPLETED | 0:0 | 2026-12-27T05:33:37 | 2026-12-27T05:33:38 | 00:00:01 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `blocked-1024-f64-1T` | 4685 | afterany:4684 | COMPLETED | 0:0 | 2026-12-27T05:33:40 | 2026-12-27T05:33:40 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `blocked-1024-f64-4T` | 4686 | afterany:4685 | COMPLETED | 0:0 | 2026-12-27T05:33:43 | 2026-12-27T05:33:43 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `blocked-1024-f64-8T` | 4687 | afterany:4686 | COMPLETED | 0:0 | 2026-12-27T05:33:46 | 2026-12-27T05:33:46 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `blocked-1024-f64-16T` | 4688 | afterany:4687 | COMPLETED | 0:0 | 2026-12-27T05:33:49 | 2026-12-27T05:33:49 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `recursive-1024-f64-1T` | 4689 | afterany:4688 | COMPLETED | 0:0 | 2026-12-27T05:33:52 | 2026-12-27T05:33:52 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `recursive-1024-f64-4T` | 4690 | afterany:4689 | COMPLETED | 0:0 | 2026-12-27T05:33:55 | 2026-12-27T05:33:55 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `recursive-1024-f64-8T` | 4691 | afterany:4690 | COMPLETED | 0:0 | 2026-12-27T05:33:58 | 2026-12-27T05:33:58 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `recursive-1024-f64-16T` | 4692 | afterany:4691 | COMPLETED | 0:0 | 2026-12-27T05:34:01 | 2026-12-27T05:34:01 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `coarse-1024-f64-1T` | 4693 | afterany:4692 | COMPLETED | 0:0 | 2026-12-27T05:34:04 | 2026-12-27T05:34:04 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `coarse-1024-f64-4T` | 4694 | afterany:4693 | COMPLETED | 0:0 | 2026-12-27T05:34:07 | 2026-12-27T05:34:07 | 00:00:00 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `coarse-1024-f64-8T` | 4695 | afterany:4694 | COMPLETED | 0:0 | 2026-12-27T05:34:07 | 2026-12-27T05:34:08 | 00:00:01 |
| `f9ea9541fbbe0ee5cdbf1bb32f0072481f3b55eb` | `coarse-1024-f64-16T` | 4696 | afterany:4695 | COMPLETED | 0:0 | 2026-12-27T05:34:10 | 2026-12-27T05:34:10 | 00:00:00 |

## Files

- [`rows.tsv`](rows.tsv): per-cell, per-metric rows with revisions, host, MHz, medians, ratio, repeats, accuracy and bit digests.
- [`comparison.md`](comparison.md): per-row baseline/candidate table and cell-median tables.
- [`cells.json`](cells.json): per-cell metadata and job records.
- [`jobs.tsv`](jobs.tsv): the 64 Slurm jobs, dependencies and completion state.
- [`dry-run.log`](dry-run.log): per-cell `sbatch --test-only` preflight (64/64 passed).
- [`extract_rows.py`](extract_rows.py): reproducible extractor for the rows and report.

## Scope limits

- This is the evo2 `bench`-partition comparison grid only; no other host, dtype, shape, thread count, approach, tolerance, threshold, reps or affinity was changed or substituted.
- The measured MHz are the active-sample median (>2000 MHz idle floor) of the per-CPU `scaling_cur_freq` snapshots taken before and after each cell by `run_cell.py`; there is no continuous `*.freq.csv` sidecar for this probe, so the active/total sample counts are reported on every row.
- The candidate branch does not contain current `main`; it is based on `5076aba` (v0.17.1).
