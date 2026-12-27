# `p293.2` Householder-panel rows/region grid on evo2 (`tensor4all/tlinalg-rs#143`)

Refs tensor4all/tlinalg-rs#143

## Revisions (full 40-hex)

- **Candidate revision:** `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` (`origin/prototype/143-panel-single-region`)
- **Baseline revision:** `5076ababa459e035bd5e35bde6c07a1ae0c6f977` (`main` at branch cut, tag `v0.17.1`; `HH143_APPROACH=control` runs the existing panel inside the candidate binary)
- **Current `main` at measurement time:** `4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99` (`Merge pull request #160 from tensor4all/deps/colmat-0.37.1`)
- **Branch contains current `main`?** No — `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` is based on `5076ababa459e035bd5e35bde6c07a1ae0c6f977` and does not contain `4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99`.
- **Colmat pin:** `64de0de38e1df81060ea2572d83521b9cc865b87` (`colmat` 0.37.0 in `[patch.crates-io]`); branch history `5076aba` -> `5c29bdc` -> `f9ea954` -> `a7e1397` -> `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f`.
- **Harness / recorder:** the ignored lib test `householder::issue143::benchmark` inside `tlinalg-rs` at candidate `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` (driver docs `docs/bench/issue143-driver.md`); recorder `~/work/p293.2-143-grid/scripts/run_cell.py` (sha256 `531636604a495e87aeccd3936a02f927c73e7b99e4f262848d13d1b7fb12a11c`); measured binary `~/work/p293.2-143-grid/bin/tlinalg-143-500d3fd1` (sha256 `ecd915558668b31a3f4cb1dbc4a54fca1ee15ae476e6743e67e919404cbe85f0`).

The control arm is `HH143_APPROACH=control` inside the candidate binary: the existing
tlinalg panel. `rows` and `region` are the candidate tlinalg-side prototypes: `rows` uses
fixed row slabs with reduced norms/inner products and two barriers per reflector; `region`
uses one parallel region per panel with cyclically owned columns and one barrier per reflector.

## Host and method

- Host: `EVO-X2` (`AMD RYZEN AI MAX+ 395 w/ Radeon 8060S`), `nproc --all` = `16` (SMT off, CPUs `0-15`), two 32 MiB L3 domains `0-7` and `8-15`.
- Power/frequency at submit and during cells: `boost=0`, governor `performance`, driver `amd-pstate-epp`, `scaling_max_freq=3000000 kHz`; measured MHz on every row is the median of active `scaling_cur_freq` samples (>2000 MHz idle floor) over the measured CPUs before and after the cell (range `2953.1`–`3001.5` MHz, never the 3000 MHz cap); `mhz_before`, `mhz_after`, the all-sample median and the active/total sample counts are also in `rows.tsv`.
- Partition `bench`, one cell per `sbatch --exclusive` job (`-N 1 -n 1 -c 16`, time limit `00:05:00`), 48 cells × 2 independent runs = 96 jobs, 7 repeats per cell, shapes `4096x256` and `1024x256`, dtypes `c64`/`f64`, threads `1/4/8/16`, approaches `control`/`rows`/`region`.
- Every cell was dry-run with `sbatch --test-only` before the 96 live jobs were released (96/96 passed); the live jobs were chained with `--dependency=afterany:<previous job>` (job ids `5663`–`5758`, first dependency `afterany:5470`). See [`dry-run.log`](dry-run.log) and [`jobs.tsv`](jobs.tsv).
- Raw artifacts on `evo2`: `~/work/p293.2-143-grid/` (`scripts/cell.sbatch`, `scripts/run_cell.py`, `scripts/stage_grid.py`, `bin/tlinalg-143-500d3fd1`, `results/run1/`, `results/run2/`, `logs/`, `dry-run.log`, `jobs.tsv`).

## Coverage

- Cells accepted: **96/96**; missing: **0/96**; refused: **0/96**.
- Slurm jobs `5663`–`5758`: all 96 `COMPLETED` with exit `0:0` (jobcomp window `2026-12-27T17:02:19`–`2026-12-27T17:06:37` JST).
- `rows.tsv` has **192** rows (96 cells × 2 metrics `panel` and `whole`); every row carries the full 40-hex candidate and baseline revisions, run, cell id, job id, hostname, `nproc --all`, measured MHz, threads, baseline/candidate medians and ratio, all 7 samples, accuracy and bit digests.
- Accuracy: max residual `1.194e-15`, max orthogonality `9.351e-14`; every cell passed the driver's accuracy assertions.
- Bit identity: r1 and r2 produced the same packed bits for **48/48** cells; 1T reference cells match themselves (24/24 cells); non-1T cells matching their same-run 1T reference: **0/144** rows (thread-count reductions change the packed bits in this probe).

## Both repeats (ms)

Baseline is `control` for the same shape, dtype, thread count, run and metric;
ratio = same-run control / arm (>1 means the arm is faster). Each value is the median of
7 samples within that run; r1 and r2 are the two independent runs and both are shown.

### panel

| Shape | Dtype | Threads | Control r1 | Control r2 | Rows r1 | Rows r2 | Region r1 | Region r2 | Rows r1 ratio | Rows r2 ratio | Region r1 ratio | Region r2 ratio |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4096x256 | `c64` | 1 | 5.791 | 5.781 | 5.800 | 5.820 | 5.796 | 5.862 | 0.9986 | 0.9932 | 0.9993 | 0.9861 |
| 4096x256 | `c64` | 4 | 3.319 | 3.301 | 1.920 | 1.921 | 2.895 | 2.902 | 1.7291 | 1.7186 | 1.1467 | 1.1374 |
| 4096x256 | `c64` | 8 | 3.095 | 3.112 | 1.230 | 1.230 | 2.528 | 2.526 | 2.5171 | 2.5297 | 1.2244 | 1.2319 |
| 4096x256 | `c64` | 16 | 4.266 | 4.316 | 1.978 | 1.933 | 2.796 | 2.791 | 2.1566 | 2.2329 | 1.5257 | 1.5465 |
| 4096x256 | `f64` | 1 | 2.719 | 2.717 | 2.717 | 2.716 | 2.711 | 2.719 | 1.0006 | 1.0005 | 1.0031 | 0.9994 |
| 4096x256 | `f64` | 4 | 1.821 | 1.808 | 0.983 | 0.977 | 1.454 | 1.455 | 1.8522 | 1.8507 | 1.2523 | 1.2424 |
| 4096x256 | `f64` | 8 | 1.878 | 1.868 | 0.763 | 0.764 | 1.321 | 1.313 | 2.4622 | 2.4448 | 1.4211 | 1.4223 |
| 4096x256 | `f64` | 16 | 2.649 | 2.639 | 1.415 | 1.424 | 1.561 | 1.557 | 1.8717 | 1.8531 | 1.6969 | 1.6946 |
| 1024x256 | `c64` | 1 | 1.305 | 1.304 | 1.315 | 1.312 | 1.305 | 1.319 | 0.9926 | 0.9944 | 1.0001 | 0.9886 |
| 1024x256 | `c64` | 4 | 1.152 | 1.162 | 0.654 | 0.653 | 0.765 | 0.762 | 1.7621 | 1.7799 | 1.5052 | 1.5253 |
| 1024x256 | `c64` | 8 | 1.222 | 1.230 | 0.641 | 0.634 | 0.701 | 0.699 | 1.9076 | 1.9390 | 1.7425 | 1.7602 |
| 1024x256 | `c64` | 16 | 1.620 | 1.617 | 1.205 | 1.208 | 0.941 | 0.939 | 1.3445 | 1.3384 | 1.7217 | 1.7219 |
| 1024x256 | `f64` | 1 | 0.617 | 0.616 | 0.615 | 0.618 | 0.615 | 0.615 | 1.0020 | 0.9978 | 1.0029 | 1.0014 |
| 1024x256 | `f64` | 4 | 0.728 | 0.731 | 0.468 | 0.473 | 0.373 | 0.375 | 1.5543 | 1.5443 | 1.9502 | 1.9498 |
| 1024x256 | `f64` | 8 | 0.769 | 0.767 | 0.553 | 0.544 | 0.353 | 0.351 | 1.3909 | 1.4094 | 2.1801 | 2.1828 |
| 1024x256 | `f64` | 16 | 0.962 | 0.958 | 1.013 | 1.039 | 0.534 | 0.533 | 0.9496 | 0.9219 | 1.8029 | 1.7978 |

### whole

| Shape | Dtype | Threads | Control r1 | Control r2 | Rows r1 | Rows r2 | Region r1 | Region r2 | Rows r1 ratio | Rows r2 ratio | Region r1 ratio | Region r2 ratio |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4096x256 | `c64` | 1 | 32.374 | 32.293 | 32.465 | 32.389 | 32.346 | 32.729 | 0.9972 | 0.9970 | 1.0009 | 0.9867 |
| 4096x256 | `c64` | 4 | 10.792 | 10.724 | 9.465 | 9.526 | 10.339 | 10.513 | 1.1402 | 1.1258 | 1.0438 | 1.0201 |
| 4096x256 | `c64` | 8 | 7.525 | 8.118 | 5.832 | 6.034 | 6.958 | 6.997 | 1.2903 | 1.3454 | 1.0815 | 1.1603 |
| 4096x256 | `c64` | 16 | 8.481 | 8.470 | 6.246 | 6.204 | 7.483 | 7.501 | 1.3577 | 1.3653 | 1.1332 | 1.1293 |
| 4096x256 | `f64` | 1 | 10.223 | 10.218 | 10.255 | 10.268 | 10.241 | 10.291 | 0.9969 | 0.9951 | 0.9983 | 0.9928 |
| 4096x256 | `f64` | 4 | 4.168 | 4.155 | 3.381 | 3.369 | 3.840 | 3.802 | 1.2328 | 1.2335 | 1.0855 | 1.0929 |
| 4096x256 | `f64` | 8 | 3.403 | 3.415 | 2.401 | 2.386 | 2.865 | 2.881 | 1.4177 | 1.4313 | 1.1878 | 1.1852 |
| 4096x256 | `f64` | 16 | 4.142 | 4.135 | 3.266 | 3.452 | 3.595 | 3.603 | 1.2681 | 1.1977 | 1.1523 | 1.1475 |
| 1024x256 | `c64` | 1 | 7.658 | 7.688 | 7.664 | 7.674 | 7.668 | 7.673 | 0.9991 | 1.0018 | 0.9987 | 1.0019 |
| 1024x256 | `c64` | 4 | 3.015 | 3.018 | 2.545 | 2.543 | 2.621 | 2.627 | 1.1843 | 1.1869 | 1.1502 | 1.1491 |
| 1024x256 | `c64` | 8 | 2.387 | 2.394 | 1.832 | 1.821 | 1.864 | 1.860 | 1.3031 | 1.3147 | 1.2805 | 1.2872 |
| 1024x256 | `c64` | 16 | 2.704 | 2.707 | 2.485 | 2.486 | 2.243 | 2.238 | 1.0882 | 1.0889 | 1.2055 | 1.2093 |
| 1024x256 | `f64` | 1 | 2.403 | 2.401 | 2.407 | 2.410 | 2.410 | 2.402 | 0.9982 | 0.9962 | 0.9970 | 0.9994 |
| 1024x256 | `f64` | 4 | 1.348 | 1.356 | 1.100 | 1.101 | 0.989 | 0.992 | 1.2249 | 1.2315 | 1.3632 | 1.3670 |
| 1024x256 | `f64` | 8 | 1.238 | 1.238 | 1.007 | 0.997 | 0.812 | 0.815 | 1.2295 | 1.2417 | 1.5248 | 1.5191 |
| 1024x256 | `f64` | 16 | 1.456 | 1.445 | 1.657 | 1.681 | 1.152 | 1.149 | 0.8789 | 0.8597 | 1.2643 | 1.2582 |

## Slurm job manifest

| Candidate revision | Run | Cell | Job ID | Dependency | State | Exit | Start | End | Walltime |
|---|---:|---|---:|---|---|---|---|---|---|
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-4096-c64-1T-r1` | 5663 | afterany:5470 | COMPLETED | 0:0 | 2026-12-27T17:02:19 | 2026-12-27T17:02:19 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-4096-c64-4T-r1` | 5664 | afterany:5663 | COMPLETED | 0:0 | 2026-12-27T17:02:21 | 2026-12-27T17:02:21 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-4096-c64-8T-r1` | 5665 | afterany:5664 | COMPLETED | 0:0 | 2026-12-27T17:02:24 | 2026-12-27T17:02:24 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-4096-c64-16T-r1` | 5666 | afterany:5665 | COMPLETED | 0:0 | 2026-12-27T17:02:27 | 2026-12-27T17:02:27 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-4096-c64-1T-r1` | 5667 | afterany:5666 | COMPLETED | 0:0 | 2026-12-27T17:02:30 | 2026-12-27T17:02:30 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-4096-c64-4T-r1` | 5668 | afterany:5667 | COMPLETED | 0:0 | 2026-12-27T17:02:33 | 2026-12-27T17:02:33 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-4096-c64-8T-r1` | 5669 | afterany:5668 | COMPLETED | 0:0 | 2026-12-27T17:02:36 | 2026-12-27T17:02:36 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-4096-c64-16T-r1` | 5670 | afterany:5669 | COMPLETED | 0:0 | 2026-12-27T17:02:39 | 2026-12-27T17:02:39 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-4096-c64-1T-r1` | 5671 | afterany:5670 | COMPLETED | 0:0 | 2026-12-27T17:02:40 | 2026-12-27T17:02:41 | 00:00:01 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-4096-c64-4T-r1` | 5672 | afterany:5671 | COMPLETED | 0:0 | 2026-12-27T17:02:42 | 2026-12-27T17:02:42 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-4096-c64-8T-r1` | 5673 | afterany:5672 | COMPLETED | 0:0 | 2026-12-27T17:02:45 | 2026-12-27T17:02:45 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-4096-c64-16T-r1` | 5674 | afterany:5673 | COMPLETED | 0:0 | 2026-12-27T17:02:48 | 2026-12-27T17:02:48 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-4096-f64-1T-r1` | 5675 | afterany:5674 | COMPLETED | 0:0 | 2026-12-27T17:02:51 | 2026-12-27T17:02:51 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-4096-f64-4T-r1` | 5676 | afterany:5675 | COMPLETED | 0:0 | 2026-12-27T17:02:54 | 2026-12-27T17:02:54 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-4096-f64-8T-r1` | 5677 | afterany:5676 | COMPLETED | 0:0 | 2026-12-27T17:02:57 | 2026-12-27T17:02:57 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-4096-f64-16T-r1` | 5678 | afterany:5677 | COMPLETED | 0:0 | 2026-12-27T17:03:00 | 2026-12-27T17:03:00 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-4096-f64-1T-r1` | 5679 | afterany:5678 | COMPLETED | 0:0 | 2026-12-27T17:03:03 | 2026-12-27T17:03:03 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-4096-f64-4T-r1` | 5680 | afterany:5679 | COMPLETED | 0:0 | 2026-12-27T17:03:04 | 2026-12-27T17:03:04 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-4096-f64-8T-r1` | 5681 | afterany:5680 | COMPLETED | 0:0 | 2026-12-27T17:03:07 | 2026-12-27T17:03:07 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-4096-f64-16T-r1` | 5682 | afterany:5681 | COMPLETED | 0:0 | 2026-12-27T17:03:10 | 2026-12-27T17:03:10 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-4096-f64-1T-r1` | 5683 | afterany:5682 | COMPLETED | 0:0 | 2026-12-27T17:03:10 | 2026-12-27T17:03:11 | 00:00:01 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-4096-f64-4T-r1` | 5684 | afterany:5683 | COMPLETED | 0:0 | 2026-12-27T17:03:13 | 2026-12-27T17:03:13 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-4096-f64-8T-r1` | 5685 | afterany:5684 | COMPLETED | 0:0 | 2026-12-27T17:03:16 | 2026-12-27T17:03:16 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-4096-f64-16T-r1` | 5686 | afterany:5685 | COMPLETED | 0:0 | 2026-12-27T17:03:19 | 2026-12-27T17:03:19 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-1024-c64-1T-r1` | 5687 | afterany:5686 | COMPLETED | 0:0 | 2026-12-27T17:03:22 | 2026-12-27T17:03:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-1024-c64-4T-r1` | 5688 | afterany:5687 | COMPLETED | 0:0 | 2026-12-27T17:03:25 | 2026-12-27T17:03:25 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-1024-c64-8T-r1` | 5689 | afterany:5688 | COMPLETED | 0:0 | 2026-12-27T17:03:28 | 2026-12-27T17:03:28 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-1024-c64-16T-r1` | 5690 | afterany:5689 | COMPLETED | 0:0 | 2026-12-27T17:03:31 | 2026-12-27T17:03:31 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-1024-c64-1T-r1` | 5691 | afterany:5690 | COMPLETED | 0:0 | 2026-12-27T17:03:34 | 2026-12-27T17:03:34 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-1024-c64-4T-r1` | 5692 | afterany:5691 | COMPLETED | 0:0 | 2026-12-27T17:03:37 | 2026-12-27T17:03:37 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-1024-c64-8T-r1` | 5693 | afterany:5692 | COMPLETED | 0:0 | 2026-12-27T17:03:40 | 2026-12-27T17:03:40 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-1024-c64-16T-r1` | 5694 | afterany:5693 | COMPLETED | 0:0 | 2026-12-27T17:03:40 | 2026-12-27T17:03:41 | 00:00:01 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-1024-c64-1T-r1` | 5695 | afterany:5694 | COMPLETED | 0:0 | 2026-12-27T17:03:43 | 2026-12-27T17:03:43 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-1024-c64-4T-r1` | 5696 | afterany:5695 | COMPLETED | 0:0 | 2026-12-27T17:03:46 | 2026-12-27T17:03:46 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-1024-c64-8T-r1` | 5697 | afterany:5696 | COMPLETED | 0:0 | 2026-12-27T17:03:49 | 2026-12-27T17:03:49 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-1024-c64-16T-r1` | 5698 | afterany:5697 | COMPLETED | 0:0 | 2026-12-27T17:03:52 | 2026-12-27T17:03:52 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-1024-f64-1T-r1` | 5699 | afterany:5698 | COMPLETED | 0:0 | 2026-12-27T17:03:55 | 2026-12-27T17:03:55 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-1024-f64-4T-r1` | 5700 | afterany:5699 | COMPLETED | 0:0 | 2026-12-27T17:03:58 | 2026-12-27T17:03:58 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-1024-f64-8T-r1` | 5701 | afterany:5700 | COMPLETED | 0:0 | 2026-12-27T17:04:01 | 2026-12-27T17:04:01 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-1024-f64-16T-r1` | 5702 | afterany:5701 | COMPLETED | 0:0 | 2026-12-27T17:04:04 | 2026-12-27T17:04:04 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-1024-f64-1T-r1` | 5703 | afterany:5702 | COMPLETED | 0:0 | 2026-12-27T17:04:07 | 2026-12-27T17:04:07 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-1024-f64-4T-r1` | 5704 | afterany:5703 | COMPLETED | 0:0 | 2026-12-27T17:04:10 | 2026-12-27T17:04:10 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-1024-f64-8T-r1` | 5705 | afterany:5704 | COMPLETED | 0:0 | 2026-12-27T17:04:10 | 2026-12-27T17:04:11 | 00:00:01 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-1024-f64-16T-r1` | 5706 | afterany:5705 | COMPLETED | 0:0 | 2026-12-27T17:04:13 | 2026-12-27T17:04:13 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-1024-f64-1T-r1` | 5707 | afterany:5706 | COMPLETED | 0:0 | 2026-12-27T17:04:16 | 2026-12-27T17:04:16 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-1024-f64-4T-r1` | 5708 | afterany:5707 | COMPLETED | 0:0 | 2026-12-27T17:04:19 | 2026-12-27T17:04:19 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-1024-f64-8T-r1` | 5709 | afterany:5708 | COMPLETED | 0:0 | 2026-12-27T17:04:22 | 2026-12-27T17:04:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-1024-f64-16T-r1` | 5710 | afterany:5709 | COMPLETED | 0:0 | 2026-12-27T17:04:25 | 2026-12-27T17:04:25 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-4096-c64-1T-r2` | 5711 | afterany:5710 | COMPLETED | 0:0 | 2026-12-27T17:04:28 | 2026-12-27T17:04:28 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-4096-c64-4T-r2` | 5712 | afterany:5711 | COMPLETED | 0:0 | 2026-12-27T17:04:31 | 2026-12-27T17:04:31 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-4096-c64-8T-r2` | 5713 | afterany:5712 | COMPLETED | 0:0 | 2026-12-27T17:04:34 | 2026-12-27T17:04:34 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-4096-c64-16T-r2` | 5714 | afterany:5713 | COMPLETED | 0:0 | 2026-12-27T17:04:37 | 2026-12-27T17:04:37 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-4096-c64-1T-r2` | 5715 | afterany:5714 | COMPLETED | 0:0 | 2026-12-27T17:04:40 | 2026-12-27T17:04:40 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-4096-c64-4T-r2` | 5716 | afterany:5715 | COMPLETED | 0:0 | 2026-12-27T17:04:40 | 2026-12-27T17:04:41 | 00:00:01 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-4096-c64-8T-r2` | 5717 | afterany:5716 | COMPLETED | 0:0 | 2026-12-27T17:04:43 | 2026-12-27T17:04:43 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-4096-c64-16T-r2` | 5718 | afterany:5717 | COMPLETED | 0:0 | 2026-12-27T17:04:46 | 2026-12-27T17:04:46 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-4096-c64-1T-r2` | 5719 | afterany:5718 | COMPLETED | 0:0 | 2026-12-27T17:04:49 | 2026-12-27T17:04:49 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-4096-c64-4T-r2` | 5720 | afterany:5719 | COMPLETED | 0:0 | 2026-12-27T17:04:52 | 2026-12-27T17:04:52 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-4096-c64-8T-r2` | 5721 | afterany:5720 | COMPLETED | 0:0 | 2026-12-27T17:04:55 | 2026-12-27T17:04:55 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-4096-c64-16T-r2` | 5722 | afterany:5721 | COMPLETED | 0:0 | 2026-12-27T17:04:58 | 2026-12-27T17:04:58 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-4096-f64-1T-r2` | 5723 | afterany:5722 | COMPLETED | 0:0 | 2026-12-27T17:05:01 | 2026-12-27T17:05:01 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-4096-f64-4T-r2` | 5724 | afterany:5723 | COMPLETED | 0:0 | 2026-12-27T17:05:04 | 2026-12-27T17:05:04 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-4096-f64-8T-r2` | 5725 | afterany:5724 | COMPLETED | 0:0 | 2026-12-27T17:05:07 | 2026-12-27T17:05:07 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-4096-f64-16T-r2` | 5726 | afterany:5725 | COMPLETED | 0:0 | 2026-12-27T17:05:10 | 2026-12-27T17:05:10 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-4096-f64-1T-r2` | 5727 | afterany:5726 | COMPLETED | 0:0 | 2026-12-27T17:05:10 | 2026-12-27T17:05:11 | 00:00:01 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-4096-f64-4T-r2` | 5728 | afterany:5727 | COMPLETED | 0:0 | 2026-12-27T17:05:13 | 2026-12-27T17:05:13 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-4096-f64-8T-r2` | 5729 | afterany:5728 | COMPLETED | 0:0 | 2026-12-27T17:05:16 | 2026-12-27T17:05:16 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-4096-f64-16T-r2` | 5730 | afterany:5729 | COMPLETED | 0:0 | 2026-12-27T17:05:19 | 2026-12-27T17:05:19 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-4096-f64-1T-r2` | 5731 | afterany:5730 | COMPLETED | 0:0 | 2026-12-27T17:05:22 | 2026-12-27T17:05:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-4096-f64-4T-r2` | 5732 | afterany:5731 | COMPLETED | 0:0 | 2026-12-27T17:05:25 | 2026-12-27T17:05:25 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-4096-f64-8T-r2` | 5733 | afterany:5732 | COMPLETED | 0:0 | 2026-12-27T17:05:28 | 2026-12-27T17:05:28 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-4096-f64-16T-r2` | 5734 | afterany:5733 | COMPLETED | 0:0 | 2026-12-27T17:05:31 | 2026-12-27T17:05:31 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-1024-c64-1T-r2` | 5735 | afterany:5734 | COMPLETED | 0:0 | 2026-12-27T17:05:34 | 2026-12-27T17:05:34 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-1024-c64-4T-r2` | 5736 | afterany:5735 | COMPLETED | 0:0 | 2026-12-27T17:05:37 | 2026-12-27T17:05:37 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-1024-c64-8T-r2` | 5737 | afterany:5736 | COMPLETED | 0:0 | 2026-12-27T17:05:40 | 2026-12-27T17:05:40 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-1024-c64-16T-r2` | 5738 | afterany:5737 | COMPLETED | 0:0 | 2026-12-27T17:05:40 | 2026-12-27T17:05:41 | 00:00:01 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-1024-c64-1T-r2` | 5739 | afterany:5738 | COMPLETED | 0:0 | 2026-12-27T17:05:43 | 2026-12-27T17:05:43 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-1024-c64-4T-r2` | 5740 | afterany:5739 | COMPLETED | 0:0 | 2026-12-27T17:05:46 | 2026-12-27T17:05:46 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-1024-c64-8T-r2` | 5741 | afterany:5740 | COMPLETED | 0:0 | 2026-12-27T17:05:49 | 2026-12-27T17:05:49 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-1024-c64-16T-r2` | 5742 | afterany:5741 | COMPLETED | 0:0 | 2026-12-27T17:05:52 | 2026-12-27T17:05:52 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-1024-c64-1T-r2` | 5743 | afterany:5742 | COMPLETED | 0:0 | 2026-12-27T17:05:55 | 2026-12-27T17:05:55 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-1024-c64-4T-r2` | 5744 | afterany:5743 | COMPLETED | 0:0 | 2026-12-27T17:05:58 | 2026-12-27T17:05:58 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-1024-c64-8T-r2` | 5745 | afterany:5744 | COMPLETED | 0:0 | 2026-12-27T17:06:01 | 2026-12-27T17:06:01 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-1024-c64-16T-r2` | 5746 | afterany:5745 | COMPLETED | 0:0 | 2026-12-27T17:06:04 | 2026-12-27T17:06:04 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-1024-f64-1T-r2` | 5747 | afterany:5746 | COMPLETED | 0:0 | 2026-12-27T17:06:07 | 2026-12-27T17:06:07 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-1024-f64-4T-r2` | 5748 | afterany:5747 | COMPLETED | 0:0 | 2026-12-27T17:06:10 | 2026-12-27T17:06:10 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-1024-f64-8T-r2` | 5749 | afterany:5748 | COMPLETED | 0:0 | 2026-12-27T17:06:10 | 2026-12-27T17:06:11 | 00:00:01 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-1024-f64-16T-r2` | 5750 | afterany:5749 | COMPLETED | 0:0 | 2026-12-27T17:06:13 | 2026-12-27T17:06:13 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-1024-f64-1T-r2` | 5751 | afterany:5750 | COMPLETED | 0:0 | 2026-12-27T17:06:16 | 2026-12-27T17:06:16 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-1024-f64-4T-r2` | 5752 | afterany:5751 | COMPLETED | 0:0 | 2026-12-27T17:06:19 | 2026-12-27T17:06:19 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-1024-f64-8T-r2` | 5753 | afterany:5752 | COMPLETED | 0:0 | 2026-12-27T17:06:22 | 2026-12-27T17:06:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-1024-f64-16T-r2` | 5754 | afterany:5753 | COMPLETED | 0:0 | 2026-12-27T17:06:25 | 2026-12-27T17:06:25 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-1024-f64-1T-r2` | 5755 | afterany:5754 | COMPLETED | 0:0 | 2026-12-27T17:06:28 | 2026-12-27T17:06:28 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-1024-f64-4T-r2` | 5756 | afterany:5755 | COMPLETED | 0:0 | 2026-12-27T17:06:31 | 2026-12-27T17:06:31 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-1024-f64-8T-r2` | 5757 | afterany:5756 | COMPLETED | 0:0 | 2026-12-27T17:06:34 | 2026-12-27T17:06:34 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-1024-f64-16T-r2` | 5758 | afterany:5757 | COMPLETED | 0:0 | 2026-12-27T17:06:37 | 2026-12-27T17:06:37 | 00:00:00 |

## Files

- [`rows.tsv`](rows.tsv): per-cell, per-metric rows with revisions, run, host, MHz, medians, ratio, all 7 samples, accuracy and bit digests.
- [`comparison.md`](comparison.md): per-row medians, both-repeat comparison tables and the Slurm job manifest.
- [`cells.json`](cells.json): per-cell metadata and job records.
- [`jobs.tsv`](jobs.tsv): the 96 Slurm jobs, dependencies and completion state.
- [`dry-run.log`](dry-run.log): per-cell `sbatch --test-only` preflight (96/96 passed).
- [`stage_grid.py`](stage_grid.py): the staged grid definition used on evo2.
- [`extract_rows.py`](extract_rows.py): reproducible extractor for the rows and report.

## Scope limits

- This is the evo2 `bench`-partition comparison grid only; no other host, dtype, shape, thread count, approach, tolerance, threshold, reps or affinity was changed or substituted.
- The measured MHz are the active-sample median (>2000 MHz idle floor) of the per-CPU `scaling_cur_freq` snapshots taken before and after each cell by `run_cell.py`; there is no continuous `*.freq.csv` sidecar for this probe, so the active/total sample counts are reported on every row.
- The candidate branch does not contain current `main`; it is based on `5076aba` (v0.17.1).
