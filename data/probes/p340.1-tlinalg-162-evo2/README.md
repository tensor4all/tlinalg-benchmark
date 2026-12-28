# `p340.1` Before/After Measurement: `tensor4all/tlinalg-rs#162` on `evo2`

Refs tensor4all/tlinalg-rs#162

Status: **measured** (jobs `8704`–`8711` completed; rows recorded).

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

All 6 measurement cells completed and were accepted (host `EVO-X2`, `nproc` 16; per-row measured MHz and full revisions are in `rows.tsv` and `comparison.md`).

| Metric | Threads | Before (ms) | After (ms) | Speedup (before/after) |
|---|---:|---:|---:|---:|
| `panel` | 1 | 5.849 | 5.854 | 0.9990 |
| `panel` | 4 | 3.480 | 1.914 | 1.8181 |
| `panel` | 8 | 3.193 | 1.239 | 2.5763 |
| `whole` | 1 | 32.698 | 32.449 | 1.0077 |
| `whole` | 4 | 10.989 | 9.457 | 1.1620 |
| `whole` | 8 | 7.657 | 5.891 | 1.2998 |

- `panel` speeds up 1.82x at 4T and 2.58x at 8T; `whole` speeds up 1.16x at 4T and 1.30x at 8T. At 1T the two revisions are within 1% (panel 0.999x, whole 1.008x).
- At 1T the `before` and `after` bit digests are identical; at 4T/8T the digests differ between revisions and from each revision's own 1T digest, so bit identity across threads is not claimed. Residual and orthogonality are ~1e-16 / ~5e-14 on every cell.
- Full rows, all 7 samples, per-CPU MHz and commands: [`rows.tsv`](rows.tsv) and [`comparison.md`](comparison.md).
