# `p242.1` Before/After Measurement: `tensor4all/tlinalg-rs#156` on `evo2`

Refs tensor4all/tlinalg-rs#156

## Pinned Revisions (full 40-hex SHAs)

| Arm | Full 40-hex Revision | Role |
|---|---|---|
| `before` | `4500603c5754f4925418c9f31630efd056b4131d` | First parent of `tensor4all/tlinalg-rs#156` merge commit (`Merge pull request #154`) |
| `after` | `6474e64553929b3d8299e84f449d81c3bcf17dd4` | Merge commit of `tensor4all/tlinalg-rs#156` (`perf(qr): form the thin Q with the structured kernel (#155)`) |

- PR head commit (second parent of merge commit, for provenance only): `1074dd797eded92e4deba8d6d1f0f192359840b6`
- `campaign-toolkit` pin: `5b95e98c89d13ab5e2de2727aa7e2cd5c916af78`
- Target profile: `evo2-zen5-16c-smt-off` (`EVO-X2`, AMD Ryzen AI MAX+ 395, 16 physical / 16 logical cores, SMT off, `nproc=16`)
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

## Status

Pending evo2 dry-run and Slurm submission (queued last in line behind existing measurements).
Job IDs, partition, walltime, node-hours, measured MHz, `rows.tsv`, and before/after comparisons
will be recorded here.
