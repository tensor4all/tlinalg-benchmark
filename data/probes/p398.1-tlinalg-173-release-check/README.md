# `p398.1` Release check: `tensor4all/tlinalg-rs#173` (`householder::compact_factor*`, #162) on `evo2`

Refs tensor4all/tlinalg-rs#173

Status: **in progress** (measurement submitted; rows pending).

## Revisions (full 40-hex)

- **BEFORE (tag `v0.17.1`):** `5076ababa459e035bd5e35bde6c07a1ae0c6f977`
- **AFTER (`tensor4all/tlinalg-rs#173` head):** `08799fcc4eb596b53044b76cc893954756ed54a2`

## Host and method

- Host: `EVO-X2` (`AMD Ryzen AI MAX+ 395`, `nproc` 16, SMT off, exclusive Slurm jobs).
- Functions: `householder::compact_factor*`, dtypes `f64`/`c64`, shapes `4096x256`, `1024x1024`, `512x64`, `64x64`, threads `1`, `4`, `8`, `16`, process order ABBA over 3 rounds.
- Harness: `scripts/record_run.py` (`evo2-zen5-16c-smt-off`, `tlinalg-scaling` suite, `householder-scaling/householder_factor`), campaign-toolkit.

Rows, summary and job manifest are added when the chain has ended.
