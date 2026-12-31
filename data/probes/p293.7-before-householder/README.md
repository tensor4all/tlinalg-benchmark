# `p293.7` Before Householder-factor rows on evo2 (`tensor4all/tlinalg-rs` main)

Refs tensor4all/tlinalg-rs#143

## Revisions (full 40-hex)

- **BEFORE (measured `tlinalg-rs` main):** `4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99`
- **Harness (`tlinalg-benchmark`):** `8a8ad78878e74ffddc8195fcb42c7146723324a4`
- **Toolkit (`campaign-toolkit`):** `d4db467287723bd0de8e34dab96d68c92d7b14ff`
- Measured features: `tlinalg-bench/link-openblas-static`; binary SHA-256 `79f9d474c92e86ec98c51cb38d94dd48f501559b6df1359dfa06d666a51648d6` (same for all 32 cells).
- Linked providers: `colmat` 0.37.1, `colmat-traits` 0.26.0.
- Rejected attempt: the earlier chain `7929`–`7960` (attempt1) is not part of this record.

## Host and method

- Host `EVO-X2` (`AMD Ryzen AI MAX+ 395`, `nproc --all` = 16, SMT off, CPUs `0-15`, two 32 MiB L3 domains `0-7` and `8-15`, Linux 7.0.0-44-generic x86_64).
- Boost off (`cpufreq/boost` 0), governor `performance`, EPP `performance`, `scaling_max_freq` 3000000 kHz; profile floor `min_freq_khz` 2850000 kHz.
- One cell per `sbatch --exclusive` job on partition `bench` (time limit `00:45:00`), job ids `8025`–`8056` chained with `afterany`; all 32 cells completed. See [`jobs.tsv`](jobs.tsv) and [`summary.tsv`](summary.tsv).
- 32 cells: shapes `512x256`, `1024x256`, `2048x256`, `4096x256` × dtypes `f64`, `c64` × thread counts `1`, `4`, `8`, `16` (4 shapes × 2 dtypes × 4 thread counts).
- Recorder: `scripts/record_run.py evo2-zen5-16c-smt-off tlinalg-scaling --cells householder-scaling/householder_factor/<shape>/<dtype>/-/<threads> --aa 2 --reps 5 --prime-ms 1250 --no-publish --label p293.7-before-<cell>-job<job_id>`.
- Timing policy v2: median of 5 chronological samples per process, time-based priming at least 1250 ms on every row, 2 complete process sets (`--aa 2`), rotating engine order; guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts. CPU sets per thread count: 1T `8`, 4T `0-3`, 8T `0-7`, 16T `0-15`.
- Raw run directories on evo2: `~/work/p293.7-before-householder/repo/data/results/evo2-zen5-16c-smt-off/tlinalg-scaling/<timestamp>-p293.7-before-<cell>-job<job_id>/`. Each contains `run.yaml`, `report.md`, two timing CSVs, two frequency CSVs, guard logs and verification files. The raw `run.yaml` files are not committed here: this probe record keeps `README.md`, `rows.tsv`, `summary.tsv` and `jobs.tsv`, and the raw manifests' provenance fields contain absolute host work-tree paths.

## Coverage and data quality

- Cells: **32/32** completed. Timing CSV rows: **128** (32 cells × 2 process sets × 2 engines): **112 `ok`** and **16 `skipped`**. The skipped rows are `faer-pool` at 1T (8 cells × 2 process sets), with note `a 1-thread run does not measure the pool row`.
- Below-floor frequency: **24/32** cells are flagged below the 2.85 GHz floor (`min_freq_khz` 2850000) — all 4/8/16T cells; the 8 1T cells are not flagged. In every flagged cell the flag comes from a 2000.0 MHz idle-frequency sample in each process set, while active (per-sample minimum) samples are 2947.4–2987.7 MHz (per-cell active medians 2957.7–2982.6 MHz). 22 flagged cells have 2 below-floor samples and 2 cells (jobs 8032 and 8054) have 3.
- Frequency sample counts per cell: 4 samples (2 per process set) for the 8 1T cells; 6 samples (3 per process set) for 21 of the 4/8/16T cells; 8 samples (4 per process set) for the 3 `4096x256` `c64` cells at 4T/8T/16T (jobs 8054–8056).
- `jobs.tsv` is the staged submission manifest from the work directory; its `state` column reads `PENDING` because it was written at submit time. All 32 jobs completed, as shown by the 32 completed run directories and `summary.tsv`.
- Verification: every run's verification census is clean (`run.yaml` `verification.status: clean`; `faer-1lane` `ok`, `faer-pool` `skipped` at 1T).

## Cell medians (ms)

Each value is the median of the two process-set medians (5 samples per process set); the individual process-set medians and all samples are in [`summary.tsv`](summary.tsv) and [`rows.tsv`](rows.tsv). The run report labels the engines `tlinalg-1lane` and `tlinalg-pool`; the CSV engine names are `faer-1lane` and `faer-pool`. At 1T the `faer-pool` row is declared skipped.

| Shape | Dtype | Threads | Job ID | faer-1lane (ms) | faer-pool (ms) | Freq samples | Below 2.85 GHz floor |
|---|---|---:|---:|---:|---:|---:|---|
| 512x256 | `f64` | 1 | 8025 | 1.109990 | - (skipped) | 4 | no |
| 512x256 | `f64` | 4 | 8026 | 1.106176 | 0.703453 | 6 | yes |
| 512x256 | `f64` | 8 | 8027 | 1.063996 | 0.644089 | 6 | yes |
| 512x256 | `f64` | 16 | 8028 | 1.112060 | 0.799564 | 6 | yes |
| 512x256 | `c64` | 1 | 8029 | 3.623122 | - (skipped) | 4 | no |
| 512x256 | `c64` | 4 | 8030 | 3.642448 | 1.563670 | 6 | yes |
| 512x256 | `c64` | 8 | 8031 | 3.630781 | 1.285484 | 6 | yes |
| 512x256 | `c64` | 16 | 8032 | 3.642132 | 1.467119 | 6 | yes |
| 1024x256 | `f64` | 1 | 8033 | 2.394462 | - (skipped) | 4 | no |
| 1024x256 | `f64` | 4 | 8034 | 2.395796 | 1.263211 | 6 | yes |
| 1024x256 | `f64` | 8 | 8035 | 2.390518 | 1.142363 | 6 | yes |
| 1024x256 | `f64` | 16 | 8036 | 2.392926 | 1.358993 | 6 | yes |
| 1024x256 | `c64` | 1 | 8037 | 7.687653 | - (skipped) | 4 | no |
| 1024x256 | `c64` | 4 | 8038 | 7.673480 | 2.940384 | 6 | yes |
| 1024x256 | `c64` | 8 | 8039 | 7.683326 | 2.270504 | 6 | yes |
| 1024x256 | `c64` | 16 | 8040 | 7.679776 | 2.582794 | 6 | yes |
| 2048x256 | `f64` | 1 | 8041 | 4.912337 | - (skipped) | 4 | no |
| 2048x256 | `f64` | 4 | 8042 | 4.925741 | 2.240120 | 6 | yes |
| 2048x256 | `f64` | 8 | 8043 | 4.918479 | 1.896232 | 6 | yes |
| 2048x256 | `f64` | 16 | 8044 | 4.918409 | 2.232206 | 6 | yes |
| 2048x256 | `c64` | 1 | 8045 | 15.974466 | - (skipped) | 4 | no |
| 2048x256 | `c64` | 4 | 8046 | 15.943409 | 5.545217 | 6 | yes |
| 2048x256 | `c64` | 8 | 8047 | 15.876253 | 4.012261 | 6 | yes |
| 2048x256 | `c64` | 16 | 8048 | 15.960829 | 4.551619 | 6 | yes |
| 4096x256 | `f64` | 1 | 8049 | 10.157324 | - (skipped) | 4 | no |
| 4096x256 | `f64` | 4 | 8050 | 10.211758 | 4.058644 | 6 | yes |
| 4096x256 | `f64` | 8 | 8051 | 10.120721 | 3.230490 | 6 | yes |
| 4096x256 | `f64` | 16 | 8052 | 10.198533 | 3.762298 | 6 | yes |
| 4096x256 | `c64` | 1 | 8053 | 32.254166 | - (skipped) | 4 | no |
| 4096x256 | `c64` | 4 | 8054 | 32.417761 | 10.763490 | 8 | yes |
| 4096x256 | `c64` | 8 | 8055 | 32.469539 | 7.471398 | 8 | yes |
| 4096x256 | `c64` | 16 | 8056 | 32.466845 | 11.854996 | 8 | yes |

## Files

- [`rows.tsv`](rows.tsv) — 128 timing rows (one per engine per process set per cell) with the full revisions, job/cell ids, host, nproc, thread count, status/note, `total_ms`, `per_item_us`, all 5 `samples_ms`, frequency sample count, below-floor flag/count, per-cell MHz summary, run directory basename and recorder command. No absolute host paths.
- [`summary.tsv`](summary.tsv) — 32 cell summaries with the sanitized provenance fields (library revision, harness, toolkit, host, nproc, `prime_ms`, repetitions, `aa`, frequency stats, both engines' process-set medians and the median of them) and the run directory basename.
- [`jobs.tsv`](jobs.tsv) — 32 Slurm job rows (jobs `8025`–`8056`) with dependencies, partition, time limit and submission time.
