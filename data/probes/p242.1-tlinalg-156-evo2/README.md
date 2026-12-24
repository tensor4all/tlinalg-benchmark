# `p242.1` Before/After Measurement: `tensor4all/tlinalg-rs#156` on `evo2`

Refs tensor4all/tlinalg-rs#156

## Pinned Revisions (full 40-hex SHAs)

| Arm | Full 40-hex Revision | Role |
|---|---|---|
| `before` | `4500603c5754f4925418c9f31630efd056b4131d` | First parent of `tensor4all/tlinalg-rs#156` merge commit (`Merge pull request #154`) |
| `after` | `6474e64553929b3d8299e84f449d81c3bcf17dd4` | Merge commit of `tensor4all/tlinalg-rs#156` (`perf(qr): form the thin Q with the structured kernel (#155)`) |

- PR head commit (second parent of merge commit, for provenance only): `1074dd797eded92e4deba8d6d1f0f192359840b6`
- Harness commit recorded in jobs: `492e41f5f5a02cfd9fe47c8ab918afe2a23abf3d`
- `campaign-toolkit` pin: `5b95e98c89d13ab5e2de2727aa7e2cd5c916af78`
- Target profile: `evo2-zen5-16c-smt-off` (`EVO-X2`, AMD Ryzen AI MAX+ 395, 16 physical / 16 logical cores, SMT off, `nproc=16`)
- Host preflight at submit: `boost=0`, `scaling_governor=performance`, `scaling_max_freq=3000000 kHz`, `smt/active=0`, `cpu0 scaling_cur_freq=2978.493 MHz` (per-cell measured MHz from `*.freq.csv` will be recorded on completion, never the 3000 MHz cap)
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

## Queued Slurm Jobs (`perf` partition, `--exclusive`, 1 cell per job)

Queued strictly **last in line** behind existing `bench` jobs `1776` (running) and `1777` (pending, `afterok:1776`).
Manifest saved in [`jobs.tsv`](jobs.tsv).

| Full 40-hex Revision | Job ID | Name | Step | Cell | Arm | Partition | Time Limit | Dependency | Walltime | Node-hours |
|---|---:|---|---|---|---|---|---|---|---|---|
| `4500603c5754f4925418c9f31630efd056b4131d` | `1810` | `p242-build-before` | build | `build` | `before` | `perf` | `00:25:00` | `afterany:1777` | pending | pending |
| `6474e64553929b3d8299e84f449d81c3bcf17dd4` | `1811` | `p242-build-after` | build | `build` | `after` | `perf` | `00:25:00` | `afterany:1810` | pending | pending |
| `4500603c5754f4925418c9f31630efd056b4131d` | `1812` | `p242-scaling-before` | cell | `scaling` | `before` | `perf` | `00:30:00` | `afterok:1810,afterany:1811` | pending | pending |
| `6474e64553929b3d8299e84f449d81c3bcf17dd4` | `1813` | `p242-scaling-after` | cell | `scaling` | `after` | `perf` | `00:30:00` | `afterok:1811,afterany:1812` | pending | pending |
| `4500603c5754f4925418c9f31630efd056b4131d` | `1814` | `p242-competition-openblas-before` | cell | `competition-openblas` | `before` | `perf` | `00:30:00` | `afterok:1810,afterany:1813` | pending | pending |
| `6474e64553929b3d8299e84f449d81c3bcf17dd4` | `1815` | `p242-competition-openblas-after` | cell | `competition-openblas` | `after` | `perf` | `00:30:00` | `afterok:1811,afterany:1814` | pending | pending |
| `4500603c5754f4925418c9f31630efd056b4131d` | `1816` | `p242-competition-mkl-before` | cell | `competition-mkl` | `before` | `perf` | `00:30:00` | `afterok:1810,afterany:1815` | pending | pending |
| `6474e64553929b3d8299e84f449d81c3bcf17dd4` | `1817` | `p242-competition-mkl-after` | cell | `competition-mkl` | `after` | `perf` | `00:30:00` | `afterok:1811,afterany:1816` | pending | pending |

- Reserved time-limit ceiling: 3.83 node-hours (`2 × 25m + 6 × 30m`); actual walltime and node-hours will be populated from each job's `scontrol.txt` on completion.
- Once jobs `1810`–`1817` complete, run `extract_rows.py --out-root ~/work/p242.1-tlinalg-156-evo2/out --dest-dir data/probes/p242.1-tlinalg-156-evo2` (plus `scripts/compare_runs.py` on each before/after pair) to commit `rows.tsv`, `cells.json`, `comparison.md`, and final walltime/node-hour/measured-MHz tables here.
