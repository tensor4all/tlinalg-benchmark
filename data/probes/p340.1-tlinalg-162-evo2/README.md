# `p340.1` Before/After Measurement: `tensor4all/tlinalg-rs#162` on `evo2`

Refs tensor4all/tlinalg-rs#162

Status: **submitted, rows pending** (queued on evo2 behind job `8687`).

## Revisions (full 40-hex SHAs)

- **Baseline main (`before`):** `4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99`
- **PR head (`after`):** `eb4b2c14c0467be3ba7c1b97d72e302fdc245818`

`eb4b2c14c0467be3ba7c1b97d72e302fdc245818` contains baseline main
`4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99` (`compare` status `ahead`, `ahead_by: 7`,
`behind_by: 0`, merge base `4a5c568...`).

## Harness and driver

- Harness: `tensor4all/tlinalg-benchmark#67` driver (`householder::issue143::benchmark`,
  panel + whole timing, 7 repeats) and `#69` population definition.
- The PR head removed the branch-only issue143 driver. Both checkouts therefore carry the same
  bench-only `#[cfg(test)]` instrumentation patch (`issue143_before.rs` / `issue143_after.rs`,
  applied by `patch_repo.py`): it wraps the panel call in `compact_factor_item` with a timer and
  leaves `#[cfg(not(test))]` code unchanged. Driver file sha256:
  - before: `ac545d78ac51fe4e886bbbf90349266dcdd4984afdb94b37f6a5b6c7a8677b12`
  - after: `46df682bc62aeb56b52d6bd958cf0edc22924600cece9ad2d2f3659093571fef`
  - `patch_repo.py`: `5c83296d3d8269fbc2b61da65bf890e3c47cd7c3c3084fe8785e8fe942c384ba`
- Recorder: `run_cell.py` (same recorder as the merged `p293.5` probe; sha256
  `fc4162f942284b8ff59539b9fc8d66df9e2e26072f86a512f27999a65905ff4f`).
- Work directory on evo2: `~/work/p340.1-tlinalg-162-evo2/`.

## Scope

`householder_factor`, shape `4096x256`, dtype `c64`, threads `1`, `4`, `8`; metrics `panel`
and `whole`. One cell per `sbatch --exclusive` `perf` job, chained with `afterany` behind
job `8687`. Two bench-only build jobs precede the six measurement cells.

## Dry run and submitted jobs

Dry run: 8/8 `sbatch --test-only` passed (`dry-run.log`).

| Revision | Role | Job ID | Cell | Dependency |
|---|---|---:|---|---|
| `4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99` | build | `8704` | build before | `afterany:8687` |
| `eb4b2c14c0467be3ba7c1b97d72e302fdc245818` | build | `8705` | build after | `afterany:8704` |
| `4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99` | cell | `8706` | `4096x256-c64-1T` | `afterany:8705` |
| `eb4b2c14c0467be3ba7c1b97d72e302fdc245818` | cell | `8707` | `4096x256-c64-1T` | `afterany:8706` |
| `4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99` | cell | `8708` | `4096x256-c64-4T` | `afterany:8707` |
| `eb4b2c14c0467be3ba7c1b97d72e302fdc245818` | cell | `8709` | `4096x256-c64-4T` | `afterany:8708` |
| `4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99` | cell | `8710` | `4096x256-c64-8T` | `afterany:8709` |
| `eb4b2c14c0467be3ba7c1b97d72e302fdc245818` | cell | `8711` | `4096x256-c64-8T` | `afterany:8710` |

## Results

Pending: `rows.tsv`, `cells.json`, `comparison.md` and each row's host, measured MHz and
`nproc` will be extracted after jobs `8704`–`8711` finish.
