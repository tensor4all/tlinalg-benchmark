# `p293.5` Householder-panel rows/region next grid on evo2 (`tensor4all/tlinalg-rs#143`)

Refs tensor4all/tlinalg-rs#143

## Revisions (full 40-hex)

- **Candidate revision:** `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` (`origin/prototype/143-panel-single-region`)
- **Baseline revision:** `5076ababa459e035bd5e35bde6c07a1ae0c6f977` (`main` at branch cut, tag `v0.17.1`; `HH143_APPROACH=control` runs the existing panel inside the candidate binary)
- **Colmat pin:** `64de0de38e1df81060ea2572d83521b9cc865b87` (`colmat` 0.37.0 in `[patch.crates-io]`); branch history `5076aba` -> `5c29bdc` -> `f9ea954` -> `a7e1397` -> `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f`.
- **Current `main` at measurement time:** `4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99` (`Merge pull request #160 from tensor4all/deps/colmat-0.37.1`)
- **Branch contains current `main`?** No — `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` is based on `5076ababa459e035bd5e35bde6c07a1ae0c6f977` and does not contain `4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99`.
- **Harness / recorder:** the ignored lib test `householder::issue143::benchmark` inside `tlinalg-rs` at candidate `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` (driver docs `docs/bench/issue143-driver.md`); recorder `~/work/p293.5-143-next-grid/scripts/run_cell.py` (sha256 `fc4162f942284b8ff59539b9fc8d66df9e2e26072f86a512f27999a65905ff4f`); measured binary `~/work/p293.5-143-next-grid/bin/tlinalg-143-500d3fd1` (sha256 `ecd915558668b31a3f4cb1dbc4a54fca1ee15ae476e6743e67e919404cbe85f0`).

The control arm is `HH143_APPROACH=control` inside the candidate binary: the existing
tlinalg panel. `rows` and `region` are the candidate tlinalg-side prototypes: `rows` uses
fixed row slabs with reduced norms/inner products and two barriers per reflector; `region`
uses one parallel region per panel with cyclically owned columns and one barrier per reflector.

## Host and method

- Host: `EVO-X2` (`AMD RYZEN AI MAX+ 395 w/ Radeon 8060S`), `nproc --all` = `16` (SMT off, CPUs `0-15`), two 32 MiB L3 domains `0-7` and `8-15`.
- Power/frequency at submit and during cells: `boost=0`, governor `performance`, driver `amd-pstate-epp`, `scaling_max_freq=3000000 kHz`; measured MHz on every row is the median of active `scaling_cur_freq` samples (>2000 MHz idle floor) over the measured CPUs before and after the cell (range `2953.1`–`3003.2` MHz, at the 3000 MHz cap within snapshot tolerance); `mhz_before`, `mhz_after`, the all-sample median and the active/total sample counts are also in `rows.tsv`.
- Partition `bench`, one cell per `sbatch --exclusive` job (`-N 1 -n 1 -c 16`, time limit `00:05:00`), 7 repeats per cell, two independent runs per cell, dtypes `c64`/`f64`, threads `4/8/16`, approaches `control`/`rows`/`region`.
- New shapes (rows `m` × cols `n`): n=256 with m = 512, 1536, 2048, 3072, 8192 (5 shapes) and n=64 with m = 1024, 2048, 4096 (3 shapes) — 8 shapes × 2 dtypes × 3 threads = 48 shape/dtype/thread cells, each with 3 approaches × 2 runs = 288 Slurm jobs.
- Reused cells: n=256 with m = 1024 and m = 4096, dtypes `c64`/`f64`, threads `4/8/16` (2 shapes × 2 dtypes × 3 threads = 12 cells; 3 approaches × 2 runs = 72 approach-cells), taken from `data/probes/p293.2-hh143-rows-region-evo2/rows.tsv` and labelled `reused:p293.2` in the tables and `rows.tsv`. They were not re-run.
- Every new cell was dry-run with `sbatch --test-only` before the 288 live jobs were released (288/288 passed); the live jobs were chained with `--dependency=afterany:<previous job>` (job ids `7571`–`7858`, first dependency `afterany:5842`, the last settled job of the p239.2 / colmat-rs#501 chains). See [`dry-run.log`](dry-run.log) and [`jobs.tsv`](jobs.tsv).
- Raw artifacts on `evo2`: `~/work/p293.5-143-next-grid/` (`scripts/cell.sbatch`, `scripts/run_cell.py`, `scripts/stage_grid.py`, `bin/tlinalg-143-500d3fd1`, `results/run1/`, `results/run2/`, `logs/`, `dry-run.log`, `jobs.tsv`).
- Two earlier chains were aborted before recording and are not part of this grid: jobs `6419`–`6706` (recorder key omitted the column count) and `6995`–`7282` (shapes were passed with n as rows, tripping the driver's block-count assertion); both were cancelled and the corrected grid was resubmitted as the final chain above.

## Coverage

- New cells accepted: **288/288**; missing: **0/288**; refused: **0/288**. That is **48/48** new shape × dtype × threads cells accepted (288/288 new approach-cells).
- Reused approach-cells accepted: **144/144** rows (72/72 approach-cells; 12/12 shape × dtype × threads cells) from p293.2.
- Slurm jobs `7571`–`7858`: all 288 `COMPLETED` with exit `0:0` (jobcomp window `2026-12-27T18:03:47`–`2026-12-27T18:16:52` JST).
- `rows.tsv` has **720** rows (288 new approach-cells + 72 reused approach-cells = 360 approach-cells × 2 metrics `panel` and `whole`); every row carries the full 40-hex candidate, baseline and colmat revisions, source, run, cell id, job id, hostname, `nproc --all`, measured MHz, threads, baseline/candidate medians and ratio, all 7 samples, accuracy and bit digests.
- Accuracy: max residual `2.640e-15`, max orthogonality `9.351e-14`; every cell passed the driver's accuracy assertions.
- Bit identity (new cells): r1 and r2 produced the same packed bits for **144/144** cells; 8T/16T rows matching their same-run 4T reference: control 0/128, rows 0/128, region 0/128.

## Shape-limit summary: rows vs region

Shape limit: `region` wins at the smallest row counts for both n values — all 12/12
run-cells at 512x256, and at 1024x64 region wins all f64 cells plus c64 16T (8/12,
rows taking only c64 4T/8T). At 1024x256 (reused) the result is mixed the same way:
rows wins c64 4T/8T and region wins c64 16T plus all f64 (rows 4/12, region 8/12).
From m=1536 upward `rows` takes over: at 1536x256 it is 6/12 rows (c64 4T/8T,
f64 4T) vs 6/12 region (c64 16T, f64 8T/16T); at m=2048, m=3072 and 2048x64 rows
wins 10/12 (region only f64 16T); at m>=4096 (4096x256 reused, 8192x256, 4096x64)
rows wins every cell (12/12, except one 0.4% r1 near-tie at 4096x64 f64 16T where
r2 is rows). The crossover therefore lies between m=512 and m=1536, with m=1024
mixed and a residual f64/16T region edge up to m=3072. Panel and whole show the same
pattern (whole only differs by turning the 4096x64 f64 16T r1 near-tie into rows).

Per-shape × dtype × threads winner tables for panel and whole are in [`comparison.md`](comparison.md).

## Both repeats (ms)

Baseline is `control` for the same shape, dtype, thread count, run and metric;
ratio = same-run control / arm (>1 means the arm is faster). Each value is the median of
7 samples within that run; r1 and r2 are the two independent runs and both are shown.
`reused` rows are from the p293.2 probe (n=256, m=1024 and m=4096).

### panel

| Shape | Source | Dtype | Threads | Control r1 | Control r2 | Rows r1 | Rows r2 | Region r1 | Region r2 | Rows r1 ratio | Rows r2 ratio | Region r1 ratio | Region r2 ratio |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 512x256 | new | `c64` | 4 | 0.709 | 0.701 | 0.476 | 0.473 | 0.374 | 0.371 | 1.4907 | 1.4802 | 1.8948 | 1.8866 |
| 512x256 | new | `c64` | 8 | 0.738 | 0.744 | 0.514 | 0.518 | 0.345 | 0.344 | 1.4357 | 1.4380 | 2.1395 | 2.1634 |
| 512x256 | new | `c64` | 16 | 0.947 | 0.942 | 0.973 | 0.977 | 0.694 | 0.683 | 0.9730 | 0.9642 | 1.3643 | 1.3790 |
| 512x256 | new | `f64` | 4 | 0.404 | 0.403 | 0.376 | 0.378 | 0.212 | 0.212 | 1.0754 | 1.0655 | 1.9022 | 1.9006 |
| 512x256 | new | `f64` | 8 | 0.422 | 0.421 | 0.447 | 0.482 | 0.212 | 0.215 | 0.9435 | 0.8745 | 1.9894 | 1.9592 |
| 512x256 | new | `f64` | 16 | 0.521 | 0.518 | 0.743 | 0.723 | 0.408 | 0.405 | 0.7015 | 0.7158 | 1.2792 | 1.2791 |
| 1024x256 | reused:p293.2 | `c64` | 4 | 1.152 | 1.162 | 0.654 | 0.653 | 0.765 | 0.762 | 1.7621 | 1.7799 | 1.5052 | 1.5253 |
| 1024x256 | reused:p293.2 | `c64` | 8 | 1.222 | 1.230 | 0.641 | 0.634 | 0.701 | 0.699 | 1.9076 | 1.9390 | 1.7425 | 1.7602 |
| 1024x256 | reused:p293.2 | `c64` | 16 | 1.620 | 1.617 | 1.205 | 1.208 | 0.941 | 0.939 | 1.3445 | 1.3384 | 1.7217 | 1.7219 |
| 1024x256 | reused:p293.2 | `f64` | 4 | 0.728 | 0.731 | 0.468 | 0.473 | 0.373 | 0.375 | 1.5543 | 1.5443 | 1.9502 | 1.9498 |
| 1024x256 | reused:p293.2 | `f64` | 8 | 0.769 | 0.767 | 0.553 | 0.544 | 0.353 | 0.351 | 1.3909 | 1.4094 | 2.1801 | 2.1828 |
| 1024x256 | reused:p293.2 | `f64` | 16 | 0.962 | 0.958 | 1.013 | 1.039 | 0.534 | 0.533 | 0.9496 | 0.9219 | 1.8029 | 1.7978 |
| 1536x256 | new | `c64` | 4 | 1.542 | 1.541 | 0.894 | 0.908 | 1.140 | 1.140 | 1.7250 | 1.6980 | 1.3531 | 1.3524 |
| 1536x256 | new | `c64` | 8 | 1.577 | 1.590 | 0.722 | 0.710 | 1.035 | 1.037 | 2.1855 | 2.2401 | 1.5239 | 1.5333 |
| 1536x256 | new | `c64` | 16 | 2.117 | 2.157 | 1.342 | 1.357 | 1.245 | 1.249 | 1.5767 | 1.5894 | 1.7006 | 1.7276 |
| 1536x256 | new | `f64` | 4 | 0.936 | 0.934 | 0.548 | 0.546 | 0.570 | 0.567 | 1.7087 | 1.7117 | 1.6432 | 1.6487 |
| 1536x256 | new | `f64` | 8 | 0.997 | 1.000 | 0.590 | 0.586 | 0.532 | 0.534 | 1.6913 | 1.7069 | 1.8751 | 1.8731 |
| 1536x256 | new | `f64` | 16 | 1.237 | 1.243 | 1.119 | 1.114 | 0.702 | 0.712 | 1.1054 | 1.1155 | 1.7616 | 1.7452 |
| 2048x256 | new | `c64` | 4 | 1.891 | 1.903 | 1.071 | 1.073 | 1.496 | 1.503 | 1.7657 | 1.7735 | 1.2643 | 1.2663 |
| 2048x256 | new | `c64` | 8 | 1.908 | 1.917 | 0.812 | 0.801 | 1.342 | 1.350 | 2.3491 | 2.3931 | 1.4218 | 1.4196 |
| 2048x256 | new | `c64` | 16 | 2.689 | 2.689 | 1.462 | 1.458 | 1.605 | 1.604 | 1.8386 | 1.8441 | 1.6753 | 1.6764 |
| 2048x256 | new | `f64` | 4 | 1.155 | 1.149 | 0.626 | 0.630 | 0.774 | 0.772 | 1.8449 | 1.8237 | 1.4919 | 1.4875 |
| 2048x256 | new | `f64` | 8 | 1.220 | 1.217 | 0.611 | 0.599 | 0.727 | 0.731 | 1.9949 | 2.0308 | 1.6773 | 1.6657 |
| 2048x256 | new | `f64` | 16 | 1.609 | 1.602 | 1.204 | 1.210 | 0.958 | 0.956 | 1.3364 | 1.3242 | 1.6807 | 1.6748 |
| 3072x256 | new | `c64` | 4 | 2.579 | 2.577 | 1.486 | 1.483 | 2.195 | 2.194 | 1.7354 | 1.7379 | 1.1749 | 1.1743 |
| 3072x256 | new | `c64` | 8 | 2.485 | 2.485 | 1.047 | 1.047 | 1.928 | 1.945 | 2.3728 | 2.3744 | 1.2886 | 1.2777 |
| 3072x256 | new | `c64` | 16 | 3.600 | 3.603 | 1.646 | 1.642 | 2.223 | 2.437 | 2.1875 | 2.1939 | 1.6197 | 1.4789 |
| 3072x256 | new | `f64` | 4 | 1.490 | 1.477 | 0.797 | 0.798 | 1.125 | 1.136 | 1.8697 | 1.8507 | 1.3251 | 1.3000 |
| 3072x256 | new | `f64` | 8 | 1.557 | 1.562 | 0.673 | 0.673 | 1.030 | 1.029 | 2.3141 | 2.3189 | 1.5110 | 1.5170 |
| 3072x256 | new | `f64` | 16 | 1.998 | 2.035 | 1.273 | 1.350 | 1.181 | 1.191 | 1.5701 | 1.5067 | 1.6919 | 1.7084 |
| 4096x256 | reused:p293.2 | `c64` | 4 | 3.319 | 3.301 | 1.920 | 1.921 | 2.895 | 2.902 | 1.7291 | 1.7186 | 1.1467 | 1.1374 |
| 4096x256 | reused:p293.2 | `c64` | 8 | 3.095 | 3.112 | 1.230 | 1.230 | 2.528 | 2.526 | 2.5171 | 2.5297 | 1.2244 | 1.2319 |
| 4096x256 | reused:p293.2 | `c64` | 16 | 4.266 | 4.316 | 1.978 | 1.933 | 2.796 | 2.791 | 2.1566 | 2.2329 | 1.5257 | 1.5465 |
| 4096x256 | reused:p293.2 | `f64` | 4 | 1.821 | 1.808 | 0.983 | 0.977 | 1.454 | 1.455 | 1.8522 | 1.8507 | 1.2523 | 1.2424 |
| 4096x256 | reused:p293.2 | `f64` | 8 | 1.878 | 1.868 | 0.763 | 0.764 | 1.321 | 1.313 | 2.4622 | 2.4448 | 1.4211 | 1.4223 |
| 4096x256 | reused:p293.2 | `f64` | 16 | 2.649 | 2.639 | 1.415 | 1.424 | 1.561 | 1.557 | 1.8717 | 1.8531 | 1.6969 | 1.6946 |
| 8192x256 | new | `c64` | 4 | 6.477 | 6.446 | 3.693 | 3.635 | 5.726 | 5.710 | 1.7539 | 1.7733 | 1.1310 | 1.1289 |
| 8192x256 | new | `c64` | 8 | 5.861 | 5.853 | 2.112 | 2.083 | 4.941 | 4.943 | 2.7748 | 2.8103 | 1.1863 | 1.1842 |
| 8192x256 | new | `c64` | 16 | 6.917 | 6.917 | 2.133 | 2.182 | 4.580 | 4.543 | 3.2424 | 3.1705 | 1.5101 | 1.5225 |
| 8192x256 | new | `f64` | 4 | 3.120 | 3.120 | 1.745 | 1.748 | 2.717 | 2.711 | 1.7882 | 1.7845 | 1.1481 | 1.1507 |
| 8192x256 | new | `f64` | 8 | 2.956 | 2.959 | 1.097 | 1.095 | 2.376 | 2.383 | 2.6936 | 2.7008 | 1.2443 | 1.2415 |
| 8192x256 | new | `f64` | 16 | 3.823 | 3.897 | 1.887 | 1.861 | 2.621 | 2.620 | 2.0255 | 2.0936 | 1.4588 | 1.4874 |
| 1024x64 | new | `c64` | 4 | 0.315 | 0.315 | 0.171 | 0.172 | 0.213 | 0.213 | 1.8397 | 1.8311 | 1.4766 | 1.4751 |
| 1024x64 | new | `c64` | 8 | 0.333 | 0.332 | 0.164 | 0.163 | 0.197 | 0.197 | 2.0366 | 2.0359 | 1.6908 | 1.6848 |
| 1024x64 | new | `c64` | 16 | 0.412 | 0.414 | 0.323 | 0.331 | 0.256 | 0.255 | 1.2727 | 1.2503 | 1.6107 | 1.6192 |
| 1024x64 | new | `f64` | 4 | 0.197 | 0.197 | 0.124 | 0.123 | 0.111 | 0.111 | 1.5886 | 1.6052 | 1.7691 | 1.7741 |
| 1024x64 | new | `f64` | 8 | 0.209 | 0.209 | 0.139 | 0.142 | 0.106 | 0.105 | 1.5070 | 1.4715 | 1.9785 | 1.9892 |
| 1024x64 | new | `f64` | 16 | 0.240 | 0.237 | 0.274 | 0.270 | 0.166 | 0.171 | 0.8753 | 0.8786 | 1.4423 | 1.3883 |
| 2048x64 | new | `c64` | 4 | 0.497 | 0.501 | 0.281 | 0.281 | 0.407 | 0.409 | 1.7679 | 1.7807 | 1.2210 | 1.2259 |
| 2048x64 | new | `c64` | 8 | 0.505 | 0.503 | 0.206 | 0.207 | 0.362 | 0.361 | 2.4508 | 2.4304 | 1.3943 | 1.3926 |
| 2048x64 | new | `c64` | 16 | 0.648 | 0.645 | 0.398 | 0.401 | 0.408 | 0.408 | 1.6305 | 1.6107 | 1.5874 | 1.5827 |
| 2048x64 | new | `f64` | 4 | 0.298 | 0.300 | 0.161 | 0.162 | 0.200 | 0.200 | 1.8512 | 1.8562 | 1.4927 | 1.5040 |
| 2048x64 | new | `f64` | 8 | 0.323 | 0.321 | 0.156 | 0.156 | 0.189 | 0.186 | 2.0683 | 2.0581 | 1.7104 | 1.7203 |
| 2048x64 | new | `f64` | 16 | 0.388 | 0.388 | 0.332 | 0.336 | 0.244 | 0.248 | 1.1692 | 1.1531 | 1.5919 | 1.5622 |
| 4096x64 | new | `c64` | 4 | 0.854 | 0.849 | 0.491 | 0.491 | 0.753 | 0.757 | 1.7393 | 1.7288 | 1.1351 | 1.1226 |
| 4096x64 | new | `c64` | 8 | 0.795 | 0.796 | 0.311 | 0.312 | 0.660 | 0.662 | 2.5573 | 2.5513 | 1.2057 | 1.2024 |
| 4096x64 | new | `c64` | 16 | 1.035 | 1.031 | 0.475 | 0.470 | 0.665 | 0.669 | 2.1793 | 2.1929 | 1.5555 | 1.5408 |
| 4096x64 | new | `f64` | 4 | 0.471 | 0.467 | 0.250 | 0.250 | 0.382 | 0.383 | 1.8796 | 1.8636 | 1.2317 | 1.2199 |
| 4096x64 | new | `f64` | 8 | 0.479 | 0.478 | 0.194 | 0.196 | 0.343 | 0.343 | 2.4645 | 2.4429 | 1.3969 | 1.3956 |
| 4096x64 | new | `f64` | 16 | 0.601 | 0.603 | 0.388 | 0.384 | 0.386 | 0.393 | 1.5507 | 1.5723 | 1.5563 | 1.5355 |

### whole

| Shape | Source | Dtype | Threads | Control r1 | Control r2 | Rows r1 | Rows r2 | Region r1 | Region r2 | Rows r1 ratio | Rows r2 ratio | Region r1 ratio | Region r2 ratio |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 512x256 | new | `c64` | 4 | 1.658 | 1.636 | 1.428 | 1.420 | 1.309 | 1.309 | 1.1612 | 1.1525 | 1.2660 | 1.2504 |
| 512x256 | new | `c64` | 8 | 1.373 | 1.376 | 1.163 | 1.149 | 0.976 | 0.979 | 1.1802 | 1.1974 | 1.4069 | 1.4051 |
| 512x256 | new | `c64` | 16 | 1.554 | 1.536 | 1.642 | 1.659 | 1.369 | 1.355 | 0.9465 | 0.9258 | 1.1354 | 1.1335 |
| 512x256 | new | `f64` | 4 | 0.756 | 0.768 | 0.731 | 0.731 | 0.564 | 0.562 | 1.0349 | 1.0498 | 1.3423 | 1.3664 |
| 512x256 | new | `f64` | 8 | 0.719 | 0.711 | 0.733 | 0.762 | 0.500 | 0.502 | 0.9801 | 0.9338 | 1.4373 | 1.4175 |
| 512x256 | new | `f64` | 16 | 0.857 | 0.854 | 1.095 | 1.084 | 0.790 | 0.781 | 0.7829 | 0.7876 | 1.0851 | 1.0930 |
| 1024x256 | reused:p293.2 | `c64` | 4 | 3.015 | 3.018 | 2.545 | 2.543 | 2.621 | 2.627 | 1.1843 | 1.1869 | 1.1502 | 1.1491 |
| 1024x256 | reused:p293.2 | `c64` | 8 | 2.387 | 2.394 | 1.832 | 1.821 | 1.864 | 1.860 | 1.3031 | 1.3147 | 1.2805 | 1.2872 |
| 1024x256 | reused:p293.2 | `c64` | 16 | 2.704 | 2.707 | 2.485 | 2.486 | 2.243 | 2.238 | 1.0882 | 1.0889 | 1.2055 | 1.2093 |
| 1024x256 | reused:p293.2 | `f64` | 4 | 1.348 | 1.356 | 1.100 | 1.101 | 0.989 | 0.992 | 1.2249 | 1.2315 | 1.3632 | 1.3670 |
| 1024x256 | reused:p293.2 | `f64` | 8 | 1.238 | 1.238 | 1.007 | 0.997 | 0.812 | 0.815 | 1.2295 | 1.2417 | 1.5248 | 1.5191 |
| 1024x256 | reused:p293.2 | `f64` | 16 | 1.456 | 1.445 | 1.657 | 1.681 | 1.152 | 1.149 | 0.8789 | 0.8597 | 1.2643 | 1.2582 |
| 1536x256 | new | `c64` | 4 | 4.335 | 4.333 | 3.724 | 3.745 | 3.919 | 3.939 | 1.1640 | 1.1569 | 1.1063 | 1.1001 |
| 1536x256 | new | `c64` | 8 | 3.269 | 3.272 | 2.478 | 2.450 | 2.732 | 2.723 | 1.3193 | 1.3351 | 1.1965 | 1.2013 |
| 1536x256 | new | `c64` | 16 | 3.671 | 3.568 | 3.241 | 3.186 | 3.185 | 3.023 | 1.1325 | 1.1201 | 1.1525 | 1.1802 |
| 1536x256 | new | `f64` | 4 | 1.820 | 1.826 | 1.454 | 1.453 | 1.457 | 1.461 | 1.2517 | 1.2571 | 1.2489 | 1.2496 |
| 1536x256 | new | `f64` | 8 | 1.628 | 1.641 | 1.227 | 1.223 | 1.156 | 1.162 | 1.3267 | 1.3425 | 1.4087 | 1.4121 |
| 1536x256 | new | `f64` | 16 | 1.875 | 1.883 | 1.956 | 1.925 | 1.497 | 1.520 | 0.9586 | 0.9783 | 1.2523 | 1.2393 |
| 2048x256 | new | `c64` | 4 | 5.614 | 5.616 | 4.862 | 4.843 | 5.222 | 5.221 | 1.1547 | 1.1596 | 1.0749 | 1.0755 |
| 2048x256 | new | `c64` | 8 | 4.260 | 4.146 | 3.163 | 3.131 | 3.629 | 3.600 | 1.3470 | 1.3242 | 1.1741 | 1.1517 |
| 2048x256 | new | `c64` | 16 | 4.721 | 4.750 | 3.931 | 3.952 | 4.106 | 4.064 | 1.2009 | 1.2018 | 1.1496 | 1.1687 |
| 2048x256 | new | `f64` | 4 | 2.340 | 2.331 | 1.845 | 1.875 | 1.980 | 1.950 | 1.2682 | 1.2429 | 1.1817 | 1.1954 |
| 2048x256 | new | `f64` | 8 | 2.032 | 2.024 | 1.459 | 1.449 | 1.561 | 1.543 | 1.3931 | 1.3970 | 1.3021 | 1.3118 |
| 2048x256 | new | `f64` | 16 | 2.453 | 2.447 | 2.303 | 2.295 | 2.057 | 2.051 | 1.0651 | 1.0663 | 1.1926 | 1.1932 |
| 3072x256 | new | `c64` | 4 | 8.181 | 8.183 | 7.145 | 7.138 | 7.778 | 7.771 | 1.1450 | 1.1464 | 1.0518 | 1.0530 |
| 3072x256 | new | `c64` | 8 | 5.833 | 5.826 | 4.528 | 4.534 | 5.284 | 5.307 | 1.2880 | 1.2851 | 1.1039 | 1.0978 |
| 3072x256 | new | `c64` | 16 | 6.664 | 6.706 | 5.006 | 4.952 | 5.798 | 5.748 | 1.3314 | 1.3543 | 1.1493 | 1.1668 |
| 3072x256 | new | `f64` | 4 | 3.274 | 3.230 | 2.716 | 2.683 | 2.898 | 2.900 | 1.2055 | 1.2039 | 1.1297 | 1.1140 |
| 3072x256 | new | `f64` | 8 | 2.717 | 2.706 | 1.897 | 1.901 | 2.207 | 2.196 | 1.4320 | 1.4234 | 1.2312 | 1.2326 |
| 3072x256 | new | `f64` | 16 | 3.091 | 3.127 | 2.761 | 2.775 | 2.617 | 2.669 | 1.1196 | 1.1269 | 1.1812 | 1.1717 |
| 4096x256 | reused:p293.2 | `c64` | 4 | 10.792 | 10.724 | 9.465 | 9.526 | 10.339 | 10.513 | 1.1402 | 1.1258 | 1.0438 | 1.0201 |
| 4096x256 | reused:p293.2 | `c64` | 8 | 7.525 | 8.118 | 5.832 | 6.034 | 6.958 | 6.997 | 1.2903 | 1.3454 | 1.0815 | 1.1603 |
| 4096x256 | reused:p293.2 | `c64` | 16 | 8.481 | 8.470 | 6.246 | 6.204 | 7.483 | 7.501 | 1.3577 | 1.3653 | 1.1332 | 1.1293 |
| 4096x256 | reused:p293.2 | `f64` | 4 | 4.168 | 4.155 | 3.381 | 3.369 | 3.840 | 3.802 | 1.2328 | 1.2335 | 1.0855 | 1.0929 |
| 4096x256 | reused:p293.2 | `f64` | 8 | 3.403 | 3.415 | 2.401 | 2.386 | 2.865 | 2.881 | 1.4177 | 1.4313 | 1.1878 | 1.1852 |
| 4096x256 | reused:p293.2 | `f64` | 16 | 4.142 | 4.135 | 3.266 | 3.452 | 3.595 | 3.603 | 1.2681 | 1.1977 | 1.1523 | 1.1475 |
| 8192x256 | new | `c64` | 4 | 20.783 | 21.265 | 18.295 | 17.886 | 20.217 | 20.436 | 1.1360 | 1.1889 | 1.0280 | 1.0406 |
| 8192x256 | new | `c64` | 8 | 13.579 | 13.609 | 9.850 | 9.748 | 12.907 | 12.748 | 1.3785 | 1.3961 | 1.0520 | 1.0675 |
| 8192x256 | new | `c64` | 16 | 11.949 | 11.938 | 6.783 | 6.903 | 9.738 | 9.475 | 1.7615 | 1.7294 | 1.2270 | 1.2599 |
| 8192x256 | new | `f64` | 4 | 8.527 | 7.936 | 6.470 | 6.453 | 7.503 | 7.384 | 1.3180 | 1.2297 | 1.1366 | 1.0748 |
| 8192x256 | new | `f64` | 8 | 6.038 | 5.977 | 4.289 | 4.264 | 5.878 | 5.431 | 1.4075 | 1.4018 | 1.0271 | 1.1006 |
| 8192x256 | new | `f64` | 16 | 7.235 | 7.144 | 5.732 | 5.577 | 6.536 | 6.459 | 1.2623 | 1.2810 | 1.1070 | 1.1061 |
| 1024x64 | new | `c64` | 4 | 0.482 | 0.481 | 0.341 | 0.342 | 0.375 | 0.375 | 1.4111 | 1.4073 | 1.2832 | 1.2828 |
| 1024x64 | new | `c64` | 8 | 0.462 | 0.460 | 0.298 | 0.300 | 0.324 | 0.322 | 1.5512 | 1.5316 | 1.4256 | 1.4278 |
| 1024x64 | new | `c64` | 16 | 0.573 | 0.575 | 0.489 | 0.493 | 0.425 | 0.427 | 1.1713 | 1.1655 | 1.3478 | 1.3447 |
| 1024x64 | new | `f64` | 4 | 0.265 | 0.264 | 0.195 | 0.193 | 0.179 | 0.179 | 1.3599 | 1.3656 | 1.4745 | 1.4719 |
| 1024x64 | new | `f64` | 8 | 0.273 | 0.273 | 0.206 | 0.206 | 0.170 | 0.169 | 1.3286 | 1.3239 | 1.6078 | 1.6155 |
| 1024x64 | new | `f64` | 16 | 0.317 | 0.315 | 0.364 | 0.361 | 0.258 | 0.251 | 0.8698 | 0.8721 | 1.2307 | 1.2543 |
| 2048x64 | new | `c64` | 4 | 0.806 | 0.806 | 0.596 | 0.598 | 0.713 | 0.710 | 1.3524 | 1.3477 | 1.1307 | 1.1343 |
| 2048x64 | new | `c64` | 8 | 0.728 | 0.720 | 0.450 | 0.448 | 0.586 | 0.588 | 1.6178 | 1.6078 | 1.2422 | 1.2247 |
| 2048x64 | new | `c64` | 16 | 0.914 | 0.909 | 0.669 | 0.663 | 0.714 | 0.719 | 1.3672 | 1.3699 | 1.2808 | 1.2646 |
| 2048x64 | new | `f64` | 4 | 0.417 | 0.415 | 0.286 | 0.287 | 0.315 | 0.316 | 1.4569 | 1.4483 | 1.3236 | 1.3122 |
| 2048x64 | new | `f64` | 8 | 0.422 | 0.420 | 0.266 | 0.265 | 0.284 | 0.286 | 1.5892 | 1.5852 | 1.4840 | 1.4681 |
| 2048x64 | new | `f64` | 16 | 0.507 | 0.508 | 0.473 | 0.474 | 0.385 | 0.390 | 1.0738 | 1.0724 | 1.3165 | 1.3036 |
| 4096x64 | new | `c64` | 4 | 1.402 | 1.402 | 1.051 | 1.047 | 1.303 | 1.307 | 1.3344 | 1.3385 | 1.0757 | 1.0726 |
| 4096x64 | new | `c64` | 8 | 1.169 | 1.168 | 0.715 | 0.711 | 1.036 | 1.043 | 1.6337 | 1.6435 | 1.1280 | 1.1198 |
| 4096x64 | new | `c64` | 16 | 1.430 | 1.420 | 0.906 | 0.918 | 1.139 | 1.136 | 1.5786 | 1.5470 | 1.2560 | 1.2496 |
| 4096x64 | new | `f64` | 4 | 0.689 | 0.683 | 0.478 | 0.479 | 0.597 | 0.596 | 1.4410 | 1.4259 | 1.1550 | 1.1459 |
| 4096x64 | new | `f64` | 8 | 0.647 | 0.650 | 0.383 | 0.385 | 0.516 | 0.520 | 1.6889 | 1.6867 | 1.2546 | 1.2510 |
| 4096x64 | new | `f64` | 16 | 0.810 | 0.811 | 0.618 | 0.626 | 0.650 | 0.636 | 1.3097 | 1.2960 | 1.2462 | 1.2753 |

## Slurm job manifest

| Candidate revision | Run | Cell | Job ID | Dependency | State | Exit | Start | End | Walltime |
|---|---:|---|---:|---|---|---|---|---|---|
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-512x256-c64-4T-r1` | 7571 | afterany:5842 | COMPLETED | 0:0 | 2026-12-27T18:03:47 | 2026-12-27T18:03:47 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-512x256-c64-8T-r1` | 7572 | afterany:7571 | COMPLETED | 0:0 | 2026-12-27T18:03:49 | 2026-12-27T18:03:49 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-512x256-c64-16T-r1` | 7573 | afterany:7572 | COMPLETED | 0:0 | 2026-12-27T18:03:52 | 2026-12-27T18:03:52 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-512x256-c64-4T-r1` | 7574 | afterany:7573 | COMPLETED | 0:0 | 2026-12-27T18:03:52 | 2026-12-27T18:03:52 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-512x256-c64-8T-r1` | 7575 | afterany:7574 | COMPLETED | 0:0 | 2026-12-27T18:03:55 | 2026-12-27T18:03:55 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-512x256-c64-16T-r1` | 7576 | afterany:7575 | COMPLETED | 0:0 | 2026-12-27T18:03:58 | 2026-12-27T18:03:58 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-512x256-c64-4T-r1` | 7577 | afterany:7576 | COMPLETED | 0:0 | 2026-12-27T18:04:01 | 2026-12-27T18:04:01 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-512x256-c64-8T-r1` | 7578 | afterany:7577 | COMPLETED | 0:0 | 2026-12-27T18:04:04 | 2026-12-27T18:04:04 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-512x256-c64-16T-r1` | 7579 | afterany:7578 | COMPLETED | 0:0 | 2026-12-27T18:04:07 | 2026-12-27T18:04:07 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-512x256-f64-4T-r1` | 7580 | afterany:7579 | COMPLETED | 0:0 | 2026-12-27T18:04:10 | 2026-12-27T18:04:10 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-512x256-f64-8T-r1` | 7581 | afterany:7580 | COMPLETED | 0:0 | 2026-12-27T18:04:13 | 2026-12-27T18:04:13 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-512x256-f64-16T-r1` | 7582 | afterany:7581 | COMPLETED | 0:0 | 2026-12-27T18:04:16 | 2026-12-27T18:04:16 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-512x256-f64-4T-r1` | 7583 | afterany:7582 | COMPLETED | 0:0 | 2026-12-27T18:04:19 | 2026-12-27T18:04:19 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-512x256-f64-8T-r1` | 7584 | afterany:7583 | COMPLETED | 0:0 | 2026-12-27T18:04:22 | 2026-12-27T18:04:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-512x256-f64-16T-r1` | 7585 | afterany:7584 | COMPLETED | 0:0 | 2026-12-27T18:04:22 | 2026-12-27T18:04:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-512x256-f64-4T-r1` | 7586 | afterany:7585 | COMPLETED | 0:0 | 2026-12-27T18:04:25 | 2026-12-27T18:04:25 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-512x256-f64-8T-r1` | 7587 | afterany:7586 | COMPLETED | 0:0 | 2026-12-27T18:04:28 | 2026-12-27T18:04:28 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-512x256-f64-16T-r1` | 7588 | afterany:7587 | COMPLETED | 0:0 | 2026-12-27T18:04:31 | 2026-12-27T18:04:31 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-1536x256-c64-4T-r1` | 7589 | afterany:7588 | COMPLETED | 0:0 | 2026-12-27T18:04:34 | 2026-12-27T18:04:34 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-1536x256-c64-8T-r1` | 7590 | afterany:7589 | COMPLETED | 0:0 | 2026-12-27T18:04:37 | 2026-12-27T18:04:37 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-1536x256-c64-16T-r1` | 7591 | afterany:7590 | COMPLETED | 0:0 | 2026-12-27T18:04:40 | 2026-12-27T18:04:40 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-1536x256-c64-4T-r1` | 7592 | afterany:7591 | COMPLETED | 0:0 | 2026-12-27T18:04:43 | 2026-12-27T18:04:43 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-1536x256-c64-8T-r1` | 7593 | afterany:7592 | COMPLETED | 0:0 | 2026-12-27T18:04:46 | 2026-12-27T18:04:46 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-1536x256-c64-16T-r1` | 7594 | afterany:7593 | COMPLETED | 0:0 | 2026-12-27T18:04:49 | 2026-12-27T18:04:49 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-1536x256-c64-4T-r1` | 7595 | afterany:7594 | COMPLETED | 0:0 | 2026-12-27T18:04:52 | 2026-12-27T18:04:52 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-1536x256-c64-8T-r1` | 7596 | afterany:7595 | COMPLETED | 0:0 | 2026-12-27T18:04:52 | 2026-12-27T18:04:52 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-1536x256-c64-16T-r1` | 7597 | afterany:7596 | COMPLETED | 0:0 | 2026-12-27T18:04:55 | 2026-12-27T18:04:55 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-1536x256-f64-4T-r1` | 7598 | afterany:7597 | COMPLETED | 0:0 | 2026-12-27T18:04:58 | 2026-12-27T18:04:58 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-1536x256-f64-8T-r1` | 7599 | afterany:7598 | COMPLETED | 0:0 | 2026-12-27T18:05:01 | 2026-12-27T18:05:01 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-1536x256-f64-16T-r1` | 7600 | afterany:7599 | COMPLETED | 0:0 | 2026-12-27T18:05:04 | 2026-12-27T18:05:04 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-1536x256-f64-4T-r1` | 7601 | afterany:7600 | COMPLETED | 0:0 | 2026-12-27T18:05:07 | 2026-12-27T18:05:07 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-1536x256-f64-8T-r1` | 7602 | afterany:7601 | COMPLETED | 0:0 | 2026-12-27T18:05:10 | 2026-12-27T18:05:10 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-1536x256-f64-16T-r1` | 7603 | afterany:7602 | COMPLETED | 0:0 | 2026-12-27T18:05:13 | 2026-12-27T18:05:13 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-1536x256-f64-4T-r1` | 7604 | afterany:7603 | COMPLETED | 0:0 | 2026-12-27T18:05:16 | 2026-12-27T18:05:16 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-1536x256-f64-8T-r1` | 7605 | afterany:7604 | COMPLETED | 0:0 | 2026-12-27T18:05:19 | 2026-12-27T18:05:19 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-1536x256-f64-16T-r1` | 7606 | afterany:7605 | COMPLETED | 0:0 | 2026-12-27T18:05:22 | 2026-12-27T18:05:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-2048x256-c64-4T-r1` | 7607 | afterany:7606 | COMPLETED | 0:0 | 2026-12-27T18:05:22 | 2026-12-27T18:05:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-2048x256-c64-8T-r1` | 7608 | afterany:7607 | COMPLETED | 0:0 | 2026-12-27T18:05:25 | 2026-12-27T18:05:25 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-2048x256-c64-16T-r1` | 7609 | afterany:7608 | COMPLETED | 0:0 | 2026-12-27T18:05:28 | 2026-12-27T18:05:28 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-2048x256-c64-4T-r1` | 7610 | afterany:7609 | COMPLETED | 0:0 | 2026-12-27T18:05:31 | 2026-12-27T18:05:31 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-2048x256-c64-8T-r1` | 7611 | afterany:7610 | COMPLETED | 0:0 | 2026-12-27T18:05:34 | 2026-12-27T18:05:34 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-2048x256-c64-16T-r1` | 7612 | afterany:7611 | COMPLETED | 0:0 | 2026-12-27T18:05:37 | 2026-12-27T18:05:37 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-2048x256-c64-4T-r1` | 7613 | afterany:7612 | COMPLETED | 0:0 | 2026-12-27T18:05:40 | 2026-12-27T18:05:40 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-2048x256-c64-8T-r1` | 7614 | afterany:7613 | COMPLETED | 0:0 | 2026-12-27T18:05:43 | 2026-12-27T18:05:43 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-2048x256-c64-16T-r1` | 7615 | afterany:7614 | COMPLETED | 0:0 | 2026-12-27T18:05:46 | 2026-12-27T18:05:46 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-2048x256-f64-4T-r1` | 7616 | afterany:7615 | COMPLETED | 0:0 | 2026-12-27T18:05:49 | 2026-12-27T18:05:49 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-2048x256-f64-8T-r1` | 7617 | afterany:7616 | COMPLETED | 0:0 | 2026-12-27T18:05:52 | 2026-12-27T18:05:52 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-2048x256-f64-16T-r1` | 7618 | afterany:7617 | COMPLETED | 0:0 | 2026-12-27T18:05:52 | 2026-12-27T18:05:52 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-2048x256-f64-4T-r1` | 7619 | afterany:7618 | COMPLETED | 0:0 | 2026-12-27T18:05:55 | 2026-12-27T18:05:55 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-2048x256-f64-8T-r1` | 7620 | afterany:7619 | COMPLETED | 0:0 | 2026-12-27T18:05:58 | 2026-12-27T18:05:59 | 00:00:01 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-2048x256-f64-16T-r1` | 7621 | afterany:7620 | COMPLETED | 0:0 | 2026-12-27T18:06:01 | 2026-12-27T18:06:01 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-2048x256-f64-4T-r1` | 7622 | afterany:7621 | COMPLETED | 0:0 | 2026-12-27T18:06:04 | 2026-12-27T18:06:04 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-2048x256-f64-8T-r1` | 7623 | afterany:7622 | COMPLETED | 0:0 | 2026-12-27T18:06:07 | 2026-12-27T18:06:07 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-2048x256-f64-16T-r1` | 7624 | afterany:7623 | COMPLETED | 0:0 | 2026-12-27T18:06:10 | 2026-12-27T18:06:10 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-3072x256-c64-4T-r1` | 7625 | afterany:7624 | COMPLETED | 0:0 | 2026-12-27T18:06:13 | 2026-12-27T18:06:13 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-3072x256-c64-8T-r1` | 7626 | afterany:7625 | COMPLETED | 0:0 | 2026-12-27T18:06:16 | 2026-12-27T18:06:16 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-3072x256-c64-16T-r1` | 7627 | afterany:7626 | COMPLETED | 0:0 | 2026-12-27T18:06:19 | 2026-12-27T18:06:19 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-3072x256-c64-4T-r1` | 7628 | afterany:7627 | COMPLETED | 0:0 | 2026-12-27T18:06:22 | 2026-12-27T18:06:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-3072x256-c64-8T-r1` | 7629 | afterany:7628 | COMPLETED | 0:0 | 2026-12-27T18:06:22 | 2026-12-27T18:06:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-3072x256-c64-16T-r1` | 7630 | afterany:7629 | COMPLETED | 0:0 | 2026-12-27T18:06:25 | 2026-12-27T18:06:25 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-3072x256-c64-4T-r1` | 7631 | afterany:7630 | COMPLETED | 0:0 | 2026-12-27T18:06:28 | 2026-12-27T18:06:28 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-3072x256-c64-8T-r1` | 7632 | afterany:7631 | COMPLETED | 0:0 | 2026-12-27T18:06:31 | 2026-12-27T18:06:31 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-3072x256-c64-16T-r1` | 7633 | afterany:7632 | COMPLETED | 0:0 | 2026-12-27T18:06:34 | 2026-12-27T18:06:34 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-3072x256-f64-4T-r1` | 7634 | afterany:7633 | COMPLETED | 0:0 | 2026-12-27T18:06:37 | 2026-12-27T18:06:37 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-3072x256-f64-8T-r1` | 7635 | afterany:7634 | COMPLETED | 0:0 | 2026-12-27T18:06:40 | 2026-12-27T18:06:40 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-3072x256-f64-16T-r1` | 7636 | afterany:7635 | COMPLETED | 0:0 | 2026-12-27T18:06:43 | 2026-12-27T18:06:43 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-3072x256-f64-4T-r1` | 7637 | afterany:7636 | COMPLETED | 0:0 | 2026-12-27T18:06:46 | 2026-12-27T18:06:46 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-3072x256-f64-8T-r1` | 7638 | afterany:7637 | COMPLETED | 0:0 | 2026-12-27T18:06:49 | 2026-12-27T18:06:49 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-3072x256-f64-16T-r1` | 7639 | afterany:7638 | COMPLETED | 0:0 | 2026-12-27T18:06:52 | 2026-12-27T18:06:52 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-3072x256-f64-4T-r1` | 7640 | afterany:7639 | COMPLETED | 0:0 | 2026-12-27T18:06:52 | 2026-12-27T18:06:52 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-3072x256-f64-8T-r1` | 7641 | afterany:7640 | COMPLETED | 0:0 | 2026-12-27T18:06:55 | 2026-12-27T18:06:55 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-3072x256-f64-16T-r1` | 7642 | afterany:7641 | COMPLETED | 0:0 | 2026-12-27T18:06:58 | 2026-12-27T18:06:58 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-8192x256-c64-4T-r1` | 7643 | afterany:7642 | COMPLETED | 0:0 | 2026-12-27T18:07:01 | 2026-12-27T18:07:01 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-8192x256-c64-8T-r1` | 7644 | afterany:7643 | COMPLETED | 0:0 | 2026-12-27T18:07:04 | 2026-12-27T18:07:04 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-8192x256-c64-16T-r1` | 7645 | afterany:7644 | COMPLETED | 0:0 | 2026-12-27T18:07:07 | 2026-12-27T18:07:07 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-8192x256-c64-4T-r1` | 7646 | afterany:7645 | COMPLETED | 0:0 | 2026-12-27T18:07:10 | 2026-12-27T18:07:10 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-8192x256-c64-8T-r1` | 7647 | afterany:7646 | COMPLETED | 0:0 | 2026-12-27T18:07:13 | 2026-12-27T18:07:13 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-8192x256-c64-16T-r1` | 7648 | afterany:7647 | COMPLETED | 0:0 | 2026-12-27T18:07:16 | 2026-12-27T18:07:16 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-8192x256-c64-4T-r1` | 7649 | afterany:7648 | COMPLETED | 0:0 | 2026-12-27T18:07:19 | 2026-12-27T18:07:19 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-8192x256-c64-8T-r1` | 7650 | afterany:7649 | COMPLETED | 0:0 | 2026-12-27T18:07:22 | 2026-12-27T18:07:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-8192x256-c64-16T-r1` | 7651 | afterany:7650 | COMPLETED | 0:0 | 2026-12-27T18:07:25 | 2026-12-27T18:07:25 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-8192x256-f64-4T-r1` | 7652 | afterany:7651 | COMPLETED | 0:0 | 2026-12-27T18:07:28 | 2026-12-27T18:07:28 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-8192x256-f64-8T-r1` | 7653 | afterany:7652 | COMPLETED | 0:0 | 2026-12-27T18:07:31 | 2026-12-27T18:07:31 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-8192x256-f64-16T-r1` | 7654 | afterany:7653 | COMPLETED | 0:0 | 2026-12-27T18:07:34 | 2026-12-27T18:07:34 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-8192x256-f64-4T-r1` | 7655 | afterany:7654 | COMPLETED | 0:0 | 2026-12-27T18:07:37 | 2026-12-27T18:07:37 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-8192x256-f64-8T-r1` | 7656 | afterany:7655 | COMPLETED | 0:0 | 2026-12-27T18:07:40 | 2026-12-27T18:07:40 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-8192x256-f64-16T-r1` | 7657 | afterany:7656 | COMPLETED | 0:0 | 2026-12-27T18:07:43 | 2026-12-27T18:07:43 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-8192x256-f64-4T-r1` | 7658 | afterany:7657 | COMPLETED | 0:0 | 2026-12-27T18:07:46 | 2026-12-27T18:07:46 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-8192x256-f64-8T-r1` | 7659 | afterany:7658 | COMPLETED | 0:0 | 2026-12-27T18:07:49 | 2026-12-27T18:07:49 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-8192x256-f64-16T-r1` | 7660 | afterany:7659 | COMPLETED | 0:0 | 2026-12-27T18:07:52 | 2026-12-27T18:07:52 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-1024x64-c64-4T-r1` | 7661 | afterany:7660 | COMPLETED | 0:0 | 2026-12-27T18:07:52 | 2026-12-27T18:07:52 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-1024x64-c64-8T-r1` | 7662 | afterany:7661 | COMPLETED | 0:0 | 2026-12-27T18:07:55 | 2026-12-27T18:07:55 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-1024x64-c64-16T-r1` | 7663 | afterany:7662 | COMPLETED | 0:0 | 2026-12-27T18:07:58 | 2026-12-27T18:07:58 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-1024x64-c64-4T-r1` | 7664 | afterany:7663 | COMPLETED | 0:0 | 2026-12-27T18:08:01 | 2026-12-27T18:08:01 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-1024x64-c64-8T-r1` | 7665 | afterany:7664 | COMPLETED | 0:0 | 2026-12-27T18:08:04 | 2026-12-27T18:08:04 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-1024x64-c64-16T-r1` | 7666 | afterany:7665 | COMPLETED | 0:0 | 2026-12-27T18:08:07 | 2026-12-27T18:08:07 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-1024x64-c64-4T-r1` | 7667 | afterany:7666 | COMPLETED | 0:0 | 2026-12-27T18:08:10 | 2026-12-27T18:08:10 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-1024x64-c64-8T-r1` | 7668 | afterany:7667 | COMPLETED | 0:0 | 2026-12-27T18:08:13 | 2026-12-27T18:08:13 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-1024x64-c64-16T-r1` | 7669 | afterany:7668 | COMPLETED | 0:0 | 2026-12-27T18:08:16 | 2026-12-27T18:08:16 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-1024x64-f64-4T-r1` | 7670 | afterany:7669 | COMPLETED | 0:0 | 2026-12-27T18:08:19 | 2026-12-27T18:08:19 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-1024x64-f64-8T-r1` | 7671 | afterany:7670 | COMPLETED | 0:0 | 2026-12-27T18:08:22 | 2026-12-27T18:08:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-1024x64-f64-16T-r1` | 7672 | afterany:7671 | COMPLETED | 0:0 | 2026-12-27T18:08:22 | 2026-12-27T18:08:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-1024x64-f64-4T-r1` | 7673 | afterany:7672 | COMPLETED | 0:0 | 2026-12-27T18:08:25 | 2026-12-27T18:08:25 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-1024x64-f64-8T-r1` | 7674 | afterany:7673 | COMPLETED | 0:0 | 2026-12-27T18:08:28 | 2026-12-27T18:08:28 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-1024x64-f64-16T-r1` | 7675 | afterany:7674 | COMPLETED | 0:0 | 2026-12-27T18:08:31 | 2026-12-27T18:08:31 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-1024x64-f64-4T-r1` | 7676 | afterany:7675 | COMPLETED | 0:0 | 2026-12-27T18:08:34 | 2026-12-27T18:08:34 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-1024x64-f64-8T-r1` | 7677 | afterany:7676 | COMPLETED | 0:0 | 2026-12-27T18:08:37 | 2026-12-27T18:08:37 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-1024x64-f64-16T-r1` | 7678 | afterany:7677 | COMPLETED | 0:0 | 2026-12-27T18:08:40 | 2026-12-27T18:08:40 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-2048x64-c64-4T-r1` | 7679 | afterany:7678 | COMPLETED | 0:0 | 2026-12-27T18:08:43 | 2026-12-27T18:08:43 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-2048x64-c64-8T-r1` | 7680 | afterany:7679 | COMPLETED | 0:0 | 2026-12-27T18:08:46 | 2026-12-27T18:08:46 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-2048x64-c64-16T-r1` | 7681 | afterany:7680 | COMPLETED | 0:0 | 2026-12-27T18:08:49 | 2026-12-27T18:08:49 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-2048x64-c64-4T-r1` | 7682 | afterany:7681 | COMPLETED | 0:0 | 2026-12-27T18:08:52 | 2026-12-27T18:08:52 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-2048x64-c64-8T-r1` | 7683 | afterany:7682 | COMPLETED | 0:0 | 2026-12-27T18:08:52 | 2026-12-27T18:08:52 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-2048x64-c64-16T-r1` | 7684 | afterany:7683 | COMPLETED | 0:0 | 2026-12-27T18:08:55 | 2026-12-27T18:08:55 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-2048x64-c64-4T-r1` | 7685 | afterany:7684 | COMPLETED | 0:0 | 2026-12-27T18:08:58 | 2026-12-27T18:08:58 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-2048x64-c64-8T-r1` | 7686 | afterany:7685 | COMPLETED | 0:0 | 2026-12-27T18:09:01 | 2026-12-27T18:09:01 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-2048x64-c64-16T-r1` | 7687 | afterany:7686 | COMPLETED | 0:0 | 2026-12-27T18:09:04 | 2026-12-27T18:09:04 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-2048x64-f64-4T-r1` | 7688 | afterany:7687 | COMPLETED | 0:0 | 2026-12-27T18:09:07 | 2026-12-27T18:09:07 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-2048x64-f64-8T-r1` | 7689 | afterany:7688 | COMPLETED | 0:0 | 2026-12-27T18:09:10 | 2026-12-27T18:09:10 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-2048x64-f64-16T-r1` | 7690 | afterany:7689 | COMPLETED | 0:0 | 2026-12-27T18:09:13 | 2026-12-27T18:09:13 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-2048x64-f64-4T-r1` | 7691 | afterany:7690 | COMPLETED | 0:0 | 2026-12-27T18:09:16 | 2026-12-27T18:09:16 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-2048x64-f64-8T-r1` | 7692 | afterany:7691 | COMPLETED | 0:0 | 2026-12-27T18:09:19 | 2026-12-27T18:09:19 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-2048x64-f64-16T-r1` | 7693 | afterany:7692 | COMPLETED | 0:0 | 2026-12-27T18:09:22 | 2026-12-27T18:09:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-2048x64-f64-4T-r1` | 7694 | afterany:7693 | COMPLETED | 0:0 | 2026-12-27T18:09:22 | 2026-12-27T18:09:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-2048x64-f64-8T-r1` | 7695 | afterany:7694 | COMPLETED | 0:0 | 2026-12-27T18:09:25 | 2026-12-27T18:09:25 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-2048x64-f64-16T-r1` | 7696 | afterany:7695 | COMPLETED | 0:0 | 2026-12-27T18:09:28 | 2026-12-27T18:09:28 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-4096x64-c64-4T-r1` | 7697 | afterany:7696 | COMPLETED | 0:0 | 2026-12-27T18:09:31 | 2026-12-27T18:09:31 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-4096x64-c64-8T-r1` | 7698 | afterany:7697 | COMPLETED | 0:0 | 2026-12-27T18:09:34 | 2026-12-27T18:09:34 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-4096x64-c64-16T-r1` | 7699 | afterany:7698 | COMPLETED | 0:0 | 2026-12-27T18:09:37 | 2026-12-27T18:09:37 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-4096x64-c64-4T-r1` | 7700 | afterany:7699 | COMPLETED | 0:0 | 2026-12-27T18:09:40 | 2026-12-27T18:09:40 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-4096x64-c64-8T-r1` | 7701 | afterany:7700 | COMPLETED | 0:0 | 2026-12-27T18:09:43 | 2026-12-27T18:09:43 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-4096x64-c64-16T-r1` | 7702 | afterany:7701 | COMPLETED | 0:0 | 2026-12-27T18:09:46 | 2026-12-27T18:09:46 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-4096x64-c64-4T-r1` | 7703 | afterany:7702 | COMPLETED | 0:0 | 2026-12-27T18:09:49 | 2026-12-27T18:09:49 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-4096x64-c64-8T-r1` | 7704 | afterany:7703 | COMPLETED | 0:0 | 2026-12-27T18:09:52 | 2026-12-27T18:09:52 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-4096x64-c64-16T-r1` | 7705 | afterany:7704 | COMPLETED | 0:0 | 2026-12-27T18:09:52 | 2026-12-27T18:09:52 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-4096x64-f64-4T-r1` | 7706 | afterany:7705 | COMPLETED | 0:0 | 2026-12-27T18:09:55 | 2026-12-27T18:09:55 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-4096x64-f64-8T-r1` | 7707 | afterany:7706 | COMPLETED | 0:0 | 2026-12-27T18:09:58 | 2026-12-27T18:09:58 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `control-4096x64-f64-16T-r1` | 7708 | afterany:7707 | COMPLETED | 0:0 | 2026-12-27T18:10:01 | 2026-12-27T18:10:01 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-4096x64-f64-4T-r1` | 7709 | afterany:7708 | COMPLETED | 0:0 | 2026-12-27T18:10:04 | 2026-12-27T18:10:04 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-4096x64-f64-8T-r1` | 7710 | afterany:7709 | COMPLETED | 0:0 | 2026-12-27T18:10:07 | 2026-12-27T18:10:07 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `rows-4096x64-f64-16T-r1` | 7711 | afterany:7710 | COMPLETED | 0:0 | 2026-12-27T18:10:10 | 2026-12-27T18:10:10 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-4096x64-f64-4T-r1` | 7712 | afterany:7711 | COMPLETED | 0:0 | 2026-12-27T18:10:13 | 2026-12-27T18:10:13 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-4096x64-f64-8T-r1` | 7713 | afterany:7712 | COMPLETED | 0:0 | 2026-12-27T18:10:16 | 2026-12-27T18:10:16 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r1 | `region-4096x64-f64-16T-r1` | 7714 | afterany:7713 | COMPLETED | 0:0 | 2026-12-27T18:10:19 | 2026-12-27T18:10:19 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-512x256-c64-4T-r2` | 7715 | afterany:7714 | COMPLETED | 0:0 | 2026-12-27T18:10:22 | 2026-12-27T18:10:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-512x256-c64-8T-r2` | 7716 | afterany:7715 | COMPLETED | 0:0 | 2026-12-27T18:10:22 | 2026-12-27T18:10:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-512x256-c64-16T-r2` | 7717 | afterany:7716 | COMPLETED | 0:0 | 2026-12-27T18:10:25 | 2026-12-27T18:10:25 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-512x256-c64-4T-r2` | 7718 | afterany:7717 | COMPLETED | 0:0 | 2026-12-27T18:10:28 | 2026-12-27T18:10:28 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-512x256-c64-8T-r2` | 7719 | afterany:7718 | COMPLETED | 0:0 | 2026-12-27T18:10:31 | 2026-12-27T18:10:31 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-512x256-c64-16T-r2` | 7720 | afterany:7719 | COMPLETED | 0:0 | 2026-12-27T18:10:34 | 2026-12-27T18:10:34 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-512x256-c64-4T-r2` | 7721 | afterany:7720 | COMPLETED | 0:0 | 2026-12-27T18:10:37 | 2026-12-27T18:10:37 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-512x256-c64-8T-r2` | 7722 | afterany:7721 | COMPLETED | 0:0 | 2026-12-27T18:10:41 | 2026-12-27T18:10:41 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-512x256-c64-16T-r2` | 7723 | afterany:7722 | COMPLETED | 0:0 | 2026-12-27T18:10:44 | 2026-12-27T18:10:44 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-512x256-f64-4T-r2` | 7724 | afterany:7723 | COMPLETED | 0:0 | 2026-12-27T18:10:47 | 2026-12-27T18:10:47 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-512x256-f64-8T-r2` | 7725 | afterany:7724 | COMPLETED | 0:0 | 2026-12-27T18:10:50 | 2026-12-27T18:10:50 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-512x256-f64-16T-r2` | 7726 | afterany:7725 | COMPLETED | 0:0 | 2026-12-27T18:10:52 | 2026-12-27T18:10:52 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-512x256-f64-4T-r2` | 7727 | afterany:7726 | COMPLETED | 0:0 | 2026-12-27T18:10:53 | 2026-12-27T18:10:53 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-512x256-f64-8T-r2` | 7728 | afterany:7727 | COMPLETED | 0:0 | 2026-12-27T18:10:56 | 2026-12-27T18:10:56 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-512x256-f64-16T-r2` | 7729 | afterany:7728 | COMPLETED | 0:0 | 2026-12-27T18:10:59 | 2026-12-27T18:10:59 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-512x256-f64-4T-r2` | 7730 | afterany:7729 | COMPLETED | 0:0 | 2026-12-27T18:11:02 | 2026-12-27T18:11:02 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-512x256-f64-8T-r2` | 7731 | afterany:7730 | COMPLETED | 0:0 | 2026-12-27T18:11:04 | 2026-12-27T18:11:04 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-512x256-f64-16T-r2` | 7732 | afterany:7731 | COMPLETED | 0:0 | 2026-12-27T18:11:07 | 2026-12-27T18:11:07 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-1536x256-c64-4T-r2` | 7733 | afterany:7732 | COMPLETED | 0:0 | 2026-12-27T18:11:10 | 2026-12-27T18:11:10 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-1536x256-c64-8T-r2` | 7734 | afterany:7733 | COMPLETED | 0:0 | 2026-12-27T18:11:13 | 2026-12-27T18:11:13 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-1536x256-c64-16T-r2` | 7735 | afterany:7734 | COMPLETED | 0:0 | 2026-12-27T18:11:16 | 2026-12-27T18:11:16 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-1536x256-c64-4T-r2` | 7736 | afterany:7735 | COMPLETED | 0:0 | 2026-12-27T18:11:19 | 2026-12-27T18:11:19 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-1536x256-c64-8T-r2` | 7737 | afterany:7736 | COMPLETED | 0:0 | 2026-12-27T18:11:22 | 2026-12-27T18:11:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-1536x256-c64-16T-r2` | 7738 | afterany:7737 | COMPLETED | 0:0 | 2026-12-27T18:11:22 | 2026-12-27T18:11:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-1536x256-c64-4T-r2` | 7739 | afterany:7738 | COMPLETED | 0:0 | 2026-12-27T18:11:25 | 2026-12-27T18:11:25 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-1536x256-c64-8T-r2` | 7740 | afterany:7739 | COMPLETED | 0:0 | 2026-12-27T18:11:28 | 2026-12-27T18:11:28 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-1536x256-c64-16T-r2` | 7741 | afterany:7740 | COMPLETED | 0:0 | 2026-12-27T18:11:31 | 2026-12-27T18:11:31 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-1536x256-f64-4T-r2` | 7742 | afterany:7741 | COMPLETED | 0:0 | 2026-12-27T18:11:34 | 2026-12-27T18:11:34 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-1536x256-f64-8T-r2` | 7743 | afterany:7742 | COMPLETED | 0:0 | 2026-12-27T18:11:37 | 2026-12-27T18:11:37 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-1536x256-f64-16T-r2` | 7744 | afterany:7743 | COMPLETED | 0:0 | 2026-12-27T18:11:40 | 2026-12-27T18:11:40 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-1536x256-f64-4T-r2` | 7745 | afterany:7744 | COMPLETED | 0:0 | 2026-12-27T18:11:43 | 2026-12-27T18:11:43 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-1536x256-f64-8T-r2` | 7746 | afterany:7745 | COMPLETED | 0:0 | 2026-12-27T18:11:46 | 2026-12-27T18:11:46 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-1536x256-f64-16T-r2` | 7747 | afterany:7746 | COMPLETED | 0:0 | 2026-12-27T18:11:49 | 2026-12-27T18:11:49 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-1536x256-f64-4T-r2` | 7748 | afterany:7747 | COMPLETED | 0:0 | 2026-12-27T18:11:52 | 2026-12-27T18:11:52 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-1536x256-f64-8T-r2` | 7749 | afterany:7748 | COMPLETED | 0:0 | 2026-12-27T18:11:52 | 2026-12-27T18:11:52 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-1536x256-f64-16T-r2` | 7750 | afterany:7749 | COMPLETED | 0:0 | 2026-12-27T18:11:55 | 2026-12-27T18:11:55 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-2048x256-c64-4T-r2` | 7751 | afterany:7750 | COMPLETED | 0:0 | 2026-12-27T18:11:58 | 2026-12-27T18:11:58 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-2048x256-c64-8T-r2` | 7752 | afterany:7751 | COMPLETED | 0:0 | 2026-12-27T18:12:01 | 2026-12-27T18:12:01 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-2048x256-c64-16T-r2` | 7753 | afterany:7752 | COMPLETED | 0:0 | 2026-12-27T18:12:04 | 2026-12-27T18:12:04 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-2048x256-c64-4T-r2` | 7754 | afterany:7753 | COMPLETED | 0:0 | 2026-12-27T18:12:08 | 2026-12-27T18:12:08 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-2048x256-c64-8T-r2` | 7755 | afterany:7754 | COMPLETED | 0:0 | 2026-12-27T18:12:11 | 2026-12-27T18:12:11 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-2048x256-c64-16T-r2` | 7756 | afterany:7755 | COMPLETED | 0:0 | 2026-12-27T18:12:14 | 2026-12-27T18:12:14 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-2048x256-c64-4T-r2` | 7757 | afterany:7756 | COMPLETED | 0:0 | 2026-12-27T18:12:17 | 2026-12-27T18:12:17 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-2048x256-c64-8T-r2` | 7758 | afterany:7757 | COMPLETED | 0:0 | 2026-12-27T18:12:20 | 2026-12-27T18:12:20 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-2048x256-c64-16T-r2` | 7759 | afterany:7758 | COMPLETED | 0:0 | 2026-12-27T18:12:22 | 2026-12-27T18:12:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-2048x256-f64-4T-r2` | 7760 | afterany:7759 | COMPLETED | 0:0 | 2026-12-27T18:12:23 | 2026-12-27T18:12:23 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-2048x256-f64-8T-r2` | 7761 | afterany:7760 | COMPLETED | 0:0 | 2026-12-27T18:12:26 | 2026-12-27T18:12:26 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-2048x256-f64-16T-r2` | 7762 | afterany:7761 | COMPLETED | 0:0 | 2026-12-27T18:12:29 | 2026-12-27T18:12:29 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-2048x256-f64-4T-r2` | 7763 | afterany:7762 | COMPLETED | 0:0 | 2026-12-27T18:12:32 | 2026-12-27T18:12:32 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-2048x256-f64-8T-r2` | 7764 | afterany:7763 | COMPLETED | 0:0 | 2026-12-27T18:12:35 | 2026-12-27T18:12:35 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-2048x256-f64-16T-r2` | 7765 | afterany:7764 | COMPLETED | 0:0 | 2026-12-27T18:12:38 | 2026-12-27T18:12:38 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-2048x256-f64-4T-r2` | 7766 | afterany:7765 | COMPLETED | 0:0 | 2026-12-27T18:12:41 | 2026-12-27T18:12:41 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-2048x256-f64-8T-r2` | 7767 | afterany:7766 | COMPLETED | 0:0 | 2026-12-27T18:12:44 | 2026-12-27T18:12:44 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-2048x256-f64-16T-r2` | 7768 | afterany:7767 | COMPLETED | 0:0 | 2026-12-27T18:12:47 | 2026-12-27T18:12:47 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-3072x256-c64-4T-r2` | 7769 | afterany:7768 | COMPLETED | 0:0 | 2026-12-27T18:12:50 | 2026-12-27T18:12:50 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-3072x256-c64-8T-r2` | 7770 | afterany:7769 | COMPLETED | 0:0 | 2026-12-27T18:12:52 | 2026-12-27T18:12:53 | 00:00:01 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-3072x256-c64-16T-r2` | 7771 | afterany:7770 | COMPLETED | 0:0 | 2026-12-27T18:12:56 | 2026-12-27T18:12:56 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-3072x256-c64-4T-r2` | 7772 | afterany:7771 | COMPLETED | 0:0 | 2026-12-27T18:12:59 | 2026-12-27T18:12:59 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-3072x256-c64-8T-r2` | 7773 | afterany:7772 | COMPLETED | 0:0 | 2026-12-27T18:13:02 | 2026-12-27T18:13:02 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-3072x256-c64-16T-r2` | 7774 | afterany:7773 | COMPLETED | 0:0 | 2026-12-27T18:13:04 | 2026-12-27T18:13:04 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-3072x256-c64-4T-r2` | 7775 | afterany:7774 | COMPLETED | 0:0 | 2026-12-27T18:13:07 | 2026-12-27T18:13:07 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-3072x256-c64-8T-r2` | 7776 | afterany:7775 | COMPLETED | 0:0 | 2026-12-27T18:13:10 | 2026-12-27T18:13:10 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-3072x256-c64-16T-r2` | 7777 | afterany:7776 | COMPLETED | 0:0 | 2026-12-27T18:13:13 | 2026-12-27T18:13:13 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-3072x256-f64-4T-r2` | 7778 | afterany:7777 | COMPLETED | 0:0 | 2026-12-27T18:13:16 | 2026-12-27T18:13:16 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-3072x256-f64-8T-r2` | 7779 | afterany:7778 | COMPLETED | 0:0 | 2026-12-27T18:13:19 | 2026-12-27T18:13:19 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-3072x256-f64-16T-r2` | 7780 | afterany:7779 | COMPLETED | 0:0 | 2026-12-27T18:13:22 | 2026-12-27T18:13:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-3072x256-f64-4T-r2` | 7781 | afterany:7780 | COMPLETED | 0:0 | 2026-12-27T18:13:22 | 2026-12-27T18:13:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-3072x256-f64-8T-r2` | 7782 | afterany:7781 | COMPLETED | 0:0 | 2026-12-27T18:13:25 | 2026-12-27T18:13:25 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-3072x256-f64-16T-r2` | 7783 | afterany:7782 | COMPLETED | 0:0 | 2026-12-27T18:13:28 | 2026-12-27T18:13:28 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-3072x256-f64-4T-r2` | 7784 | afterany:7783 | COMPLETED | 0:0 | 2026-12-27T18:13:31 | 2026-12-27T18:13:31 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-3072x256-f64-8T-r2` | 7785 | afterany:7784 | COMPLETED | 0:0 | 2026-12-27T18:13:34 | 2026-12-27T18:13:34 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-3072x256-f64-16T-r2` | 7786 | afterany:7785 | COMPLETED | 0:0 | 2026-12-27T18:13:37 | 2026-12-27T18:13:37 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-8192x256-c64-4T-r2` | 7787 | afterany:7786 | COMPLETED | 0:0 | 2026-12-27T18:13:40 | 2026-12-27T18:13:40 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-8192x256-c64-8T-r2` | 7788 | afterany:7787 | COMPLETED | 0:0 | 2026-12-27T18:13:43 | 2026-12-27T18:13:43 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-8192x256-c64-16T-r2` | 7789 | afterany:7788 | COMPLETED | 0:0 | 2026-12-27T18:13:46 | 2026-12-27T18:13:46 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-8192x256-c64-4T-r2` | 7790 | afterany:7789 | COMPLETED | 0:0 | 2026-12-27T18:13:49 | 2026-12-27T18:13:49 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-8192x256-c64-8T-r2` | 7791 | afterany:7790 | COMPLETED | 0:0 | 2026-12-27T18:13:52 | 2026-12-27T18:13:52 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-8192x256-c64-16T-r2` | 7792 | afterany:7791 | COMPLETED | 0:0 | 2026-12-27T18:13:52 | 2026-12-27T18:13:53 | 00:00:01 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-8192x256-c64-4T-r2` | 7793 | afterany:7792 | COMPLETED | 0:0 | 2026-12-27T18:13:55 | 2026-12-27T18:13:55 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-8192x256-c64-8T-r2` | 7794 | afterany:7793 | COMPLETED | 0:0 | 2026-12-27T18:13:58 | 2026-12-27T18:13:58 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-8192x256-c64-16T-r2` | 7795 | afterany:7794 | COMPLETED | 0:0 | 2026-12-27T18:14:01 | 2026-12-27T18:14:01 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-8192x256-f64-4T-r2` | 7796 | afterany:7795 | COMPLETED | 0:0 | 2026-12-27T18:14:04 | 2026-12-27T18:14:04 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-8192x256-f64-8T-r2` | 7797 | afterany:7796 | COMPLETED | 0:0 | 2026-12-27T18:14:07 | 2026-12-27T18:14:07 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-8192x256-f64-16T-r2` | 7798 | afterany:7797 | COMPLETED | 0:0 | 2026-12-27T18:14:10 | 2026-12-27T18:14:10 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-8192x256-f64-4T-r2` | 7799 | afterany:7798 | COMPLETED | 0:0 | 2026-12-27T18:14:13 | 2026-12-27T18:14:13 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-8192x256-f64-8T-r2` | 7800 | afterany:7799 | COMPLETED | 0:0 | 2026-12-27T18:14:16 | 2026-12-27T18:14:16 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-8192x256-f64-16T-r2` | 7801 | afterany:7800 | COMPLETED | 0:0 | 2026-12-27T18:14:19 | 2026-12-27T18:14:19 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-8192x256-f64-4T-r2` | 7802 | afterany:7801 | COMPLETED | 0:0 | 2026-12-27T18:14:22 | 2026-12-27T18:14:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-8192x256-f64-8T-r2` | 7803 | afterany:7802 | COMPLETED | 0:0 | 2026-12-27T18:14:22 | 2026-12-27T18:14:23 | 00:00:01 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-8192x256-f64-16T-r2` | 7804 | afterany:7803 | COMPLETED | 0:0 | 2026-12-27T18:14:25 | 2026-12-27T18:14:25 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-1024x64-c64-4T-r2` | 7805 | afterany:7804 | COMPLETED | 0:0 | 2026-12-27T18:14:28 | 2026-12-27T18:14:28 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-1024x64-c64-8T-r2` | 7806 | afterany:7805 | COMPLETED | 0:0 | 2026-12-27T18:14:31 | 2026-12-27T18:14:31 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-1024x64-c64-16T-r2` | 7807 | afterany:7806 | COMPLETED | 0:0 | 2026-12-27T18:14:34 | 2026-12-27T18:14:34 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-1024x64-c64-4T-r2` | 7808 | afterany:7807 | COMPLETED | 0:0 | 2026-12-27T18:14:37 | 2026-12-27T18:14:37 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-1024x64-c64-8T-r2` | 7809 | afterany:7808 | COMPLETED | 0:0 | 2026-12-27T18:14:40 | 2026-12-27T18:14:40 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-1024x64-c64-16T-r2` | 7810 | afterany:7809 | COMPLETED | 0:0 | 2026-12-27T18:14:43 | 2026-12-27T18:14:43 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-1024x64-c64-4T-r2` | 7811 | afterany:7810 | COMPLETED | 0:0 | 2026-12-27T18:14:46 | 2026-12-27T18:14:46 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-1024x64-c64-8T-r2` | 7812 | afterany:7811 | COMPLETED | 0:0 | 2026-12-27T18:14:49 | 2026-12-27T18:14:49 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-1024x64-c64-16T-r2` | 7813 | afterany:7812 | COMPLETED | 0:0 | 2026-12-27T18:14:52 | 2026-12-27T18:14:52 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-1024x64-f64-4T-r2` | 7814 | afterany:7813 | COMPLETED | 0:0 | 2026-12-27T18:14:52 | 2026-12-27T18:14:52 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-1024x64-f64-8T-r2` | 7815 | afterany:7814 | COMPLETED | 0:0 | 2026-12-27T18:14:55 | 2026-12-27T18:14:55 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-1024x64-f64-16T-r2` | 7816 | afterany:7815 | COMPLETED | 0:0 | 2026-12-27T18:14:58 | 2026-12-27T18:14:58 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-1024x64-f64-4T-r2` | 7817 | afterany:7816 | COMPLETED | 0:0 | 2026-12-27T18:15:01 | 2026-12-27T18:15:01 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-1024x64-f64-8T-r2` | 7818 | afterany:7817 | COMPLETED | 0:0 | 2026-12-27T18:15:04 | 2026-12-27T18:15:04 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-1024x64-f64-16T-r2` | 7819 | afterany:7818 | COMPLETED | 0:0 | 2026-12-27T18:15:07 | 2026-12-27T18:15:07 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-1024x64-f64-4T-r2` | 7820 | afterany:7819 | COMPLETED | 0:0 | 2026-12-27T18:15:10 | 2026-12-27T18:15:10 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-1024x64-f64-8T-r2` | 7821 | afterany:7820 | COMPLETED | 0:0 | 2026-12-27T18:15:13 | 2026-12-27T18:15:13 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-1024x64-f64-16T-r2` | 7822 | afterany:7821 | COMPLETED | 0:0 | 2026-12-27T18:15:16 | 2026-12-27T18:15:16 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-2048x64-c64-4T-r2` | 7823 | afterany:7822 | COMPLETED | 0:0 | 2026-12-27T18:15:19 | 2026-12-27T18:15:19 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-2048x64-c64-8T-r2` | 7824 | afterany:7823 | COMPLETED | 0:0 | 2026-12-27T18:15:22 | 2026-12-27T18:15:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-2048x64-c64-16T-r2` | 7825 | afterany:7824 | COMPLETED | 0:0 | 2026-12-27T18:15:22 | 2026-12-27T18:15:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-2048x64-c64-4T-r2` | 7826 | afterany:7825 | COMPLETED | 0:0 | 2026-12-27T18:15:25 | 2026-12-27T18:15:25 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-2048x64-c64-8T-r2` | 7827 | afterany:7826 | COMPLETED | 0:0 | 2026-12-27T18:15:28 | 2026-12-27T18:15:28 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-2048x64-c64-16T-r2` | 7828 | afterany:7827 | COMPLETED | 0:0 | 2026-12-27T18:15:31 | 2026-12-27T18:15:31 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-2048x64-c64-4T-r2` | 7829 | afterany:7828 | COMPLETED | 0:0 | 2026-12-27T18:15:34 | 2026-12-27T18:15:34 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-2048x64-c64-8T-r2` | 7830 | afterany:7829 | COMPLETED | 0:0 | 2026-12-27T18:15:37 | 2026-12-27T18:15:37 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-2048x64-c64-16T-r2` | 7831 | afterany:7830 | COMPLETED | 0:0 | 2026-12-27T18:15:40 | 2026-12-27T18:15:40 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-2048x64-f64-4T-r2` | 7832 | afterany:7831 | COMPLETED | 0:0 | 2026-12-27T18:15:43 | 2026-12-27T18:15:43 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-2048x64-f64-8T-r2` | 7833 | afterany:7832 | COMPLETED | 0:0 | 2026-12-27T18:15:46 | 2026-12-27T18:15:46 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-2048x64-f64-16T-r2` | 7834 | afterany:7833 | COMPLETED | 0:0 | 2026-12-27T18:15:49 | 2026-12-27T18:15:49 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-2048x64-f64-4T-r2` | 7835 | afterany:7834 | COMPLETED | 0:0 | 2026-12-27T18:15:52 | 2026-12-27T18:15:52 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-2048x64-f64-8T-r2` | 7836 | afterany:7835 | COMPLETED | 0:0 | 2026-12-27T18:15:52 | 2026-12-27T18:15:52 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-2048x64-f64-16T-r2` | 7837 | afterany:7836 | COMPLETED | 0:0 | 2026-12-27T18:15:55 | 2026-12-27T18:15:55 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-2048x64-f64-4T-r2` | 7838 | afterany:7837 | COMPLETED | 0:0 | 2026-12-27T18:15:58 | 2026-12-27T18:15:58 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-2048x64-f64-8T-r2` | 7839 | afterany:7838 | COMPLETED | 0:0 | 2026-12-27T18:16:01 | 2026-12-27T18:16:01 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-2048x64-f64-16T-r2` | 7840 | afterany:7839 | COMPLETED | 0:0 | 2026-12-27T18:16:04 | 2026-12-27T18:16:04 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-4096x64-c64-4T-r2` | 7841 | afterany:7840 | COMPLETED | 0:0 | 2026-12-27T18:16:07 | 2026-12-27T18:16:07 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-4096x64-c64-8T-r2` | 7842 | afterany:7841 | COMPLETED | 0:0 | 2026-12-27T18:16:10 | 2026-12-27T18:16:10 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-4096x64-c64-16T-r2` | 7843 | afterany:7842 | COMPLETED | 0:0 | 2026-12-27T18:16:13 | 2026-12-27T18:16:13 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-4096x64-c64-4T-r2` | 7844 | afterany:7843 | COMPLETED | 0:0 | 2026-12-27T18:16:16 | 2026-12-27T18:16:16 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-4096x64-c64-8T-r2` | 7845 | afterany:7844 | COMPLETED | 0:0 | 2026-12-27T18:16:19 | 2026-12-27T18:16:19 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-4096x64-c64-16T-r2` | 7846 | afterany:7845 | COMPLETED | 0:0 | 2026-12-27T18:16:22 | 2026-12-27T18:16:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-4096x64-c64-4T-r2` | 7847 | afterany:7846 | COMPLETED | 0:0 | 2026-12-27T18:16:22 | 2026-12-27T18:16:22 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-4096x64-c64-8T-r2` | 7848 | afterany:7847 | COMPLETED | 0:0 | 2026-12-27T18:16:25 | 2026-12-27T18:16:25 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-4096x64-c64-16T-r2` | 7849 | afterany:7848 | COMPLETED | 0:0 | 2026-12-27T18:16:28 | 2026-12-27T18:16:28 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-4096x64-f64-4T-r2` | 7850 | afterany:7849 | COMPLETED | 0:0 | 2026-12-27T18:16:31 | 2026-12-27T18:16:31 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-4096x64-f64-8T-r2` | 7851 | afterany:7850 | COMPLETED | 0:0 | 2026-12-27T18:16:34 | 2026-12-27T18:16:34 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `control-4096x64-f64-16T-r2` | 7852 | afterany:7851 | COMPLETED | 0:0 | 2026-12-27T18:16:37 | 2026-12-27T18:16:37 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-4096x64-f64-4T-r2` | 7853 | afterany:7852 | COMPLETED | 0:0 | 2026-12-27T18:16:40 | 2026-12-27T18:16:40 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-4096x64-f64-8T-r2` | 7854 | afterany:7853 | COMPLETED | 0:0 | 2026-12-27T18:16:43 | 2026-12-27T18:16:43 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `rows-4096x64-f64-16T-r2` | 7855 | afterany:7854 | COMPLETED | 0:0 | 2026-12-27T18:16:46 | 2026-12-27T18:16:46 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-4096x64-f64-4T-r2` | 7856 | afterany:7855 | COMPLETED | 0:0 | 2026-12-27T18:16:49 | 2026-12-27T18:16:49 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-4096x64-f64-8T-r2` | 7857 | afterany:7856 | COMPLETED | 0:0 | 2026-12-27T18:16:52 | 2026-12-27T18:16:52 | 00:00:00 |
| `500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f` | r2 | `region-4096x64-f64-16T-r2` | 7858 | afterany:7857 | COMPLETED | 0:0 | 2026-12-27T18:16:52 | 2026-12-27T18:16:52 | 00:00:00 |

## Files

- [`rows.tsv`](rows.tsv): per-cell, per-metric rows with revisions, source, run, host, MHz, medians, ratio, all 7 samples, accuracy and bit digests.
- [`comparison.md`](comparison.md): shape-limit summary, per-row medians, both-repeat comparison tables and the Slurm job manifest.
- [`cells.json`](cells.json): per-cell metadata and job records (new cells plus the reused p293.2 cells).
- [`jobs.tsv`](jobs.tsv): the 288 Slurm jobs, dependencies and completion state.
- [`dry-run.log`](dry-run.log): per-cell `sbatch --test-only` preflight (288/288 passed).
- [`stage_grid.py`](stage_grid.py): the staged grid definition used on evo2 (`--after` default `5842`).
- [`run_cell.py`](run_cell.py), [`cell.sbatch`](cell.sbatch): the staged recorder and Slurm wrapper used on evo2.
- [`extract_rows.py`](extract_rows.py): reproducible extractor for the rows and report.

## Scope limits

- This is the evo2 `bench`-partition comparison grid only; no other host, dtype, shape, thread count, approach, tolerance, threshold, reps or affinity was changed or substituted.
- The reused n=256 m=1024/m=4096 cells are the merged p293.2 measurements, not new measurements on this date.
- The measured MHz are the active-sample median (>2000 MHz idle floor) of the per-CPU `scaling_cur_freq` snapshots taken before and after each cell by `run_cell.py`; there is no continuous `*.freq.csv` sidecar for this probe, so the active/total sample counts are reported on every row.
- The candidate branch does not contain current `main`; it is based on `5076aba` (v0.17.1).
