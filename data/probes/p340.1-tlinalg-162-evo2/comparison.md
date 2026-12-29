# `p340.1` Before/After Comparison: `tensor4all/tlinalg-rs#162` on evo2

- Baseline revision (`before`): `4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99`
- Candidate revision (`after`): `eb4b2c14c0467be3ba7c1b97d72e302fdc245818`
- `after` contains `before` (`compare` status `ahead`, `ahead_by: 7`, `behind_by: 0`, merge base `4a5c568...`).

`householder_factor`, shape `4096x256`, dtype `c64`, threads `1`/`4`/`8`, metrics
`panel` and `whole`. `ratio = before / after` (>1 means `after` is faster).
Each value is the median of 7 samples in one exclusive `perf` job per cell.

## Per-row medians

| Revision (40-hex) | Arm | Cell | Job ID | Host | nproc --all | Measured MHz | Threads | Metric | Before (ms) | After (ms) | Ratio | Status |
|---|---|---|---:|---|---:|---:|---:|---|---:|---:|---:|---|
| `4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99` | `before` | `control-4096x256-c64-1T` | 8706 | EVO-X2 | 16 | 2978.1 | 1 | `panel` | 5.849 | 5.854 | 0.9990 | `accepted` |
| `4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99` | `before` | `control-4096x256-c64-1T` | 8706 | EVO-X2 | 16 | 2978.1 | 1 | `whole` | 32.698 | 32.449 | 1.0077 | `accepted` |
| `eb4b2c14c0467be3ba7c1b97d72e302fdc245818` | `after` | `control-4096x256-c64-1T` | 8707 | EVO-X2 | 16 | 2957.4 | 1 | `panel` | 5.849 | 5.854 | 0.9990 | `accepted` |
| `eb4b2c14c0467be3ba7c1b97d72e302fdc245818` | `after` | `control-4096x256-c64-1T` | 8707 | EVO-X2 | 16 | 2957.4 | 1 | `whole` | 32.698 | 32.449 | 1.0077 | `accepted` |
| `4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99` | `before` | `control-4096x256-c64-4T` | 8708 | EVO-X2 | 16 | 2978.6 | 4 | `panel` | 3.480 | 1.914 | 1.8181 | `accepted` |
| `4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99` | `before` | `control-4096x256-c64-4T` | 8708 | EVO-X2 | 16 | 2978.6 | 4 | `whole` | 10.989 | 9.457 | 1.1620 | `accepted` |
| `eb4b2c14c0467be3ba7c1b97d72e302fdc245818` | `after` | `control-4096x256-c64-4T` | 8709 | EVO-X2 | 16 | 2978.0 | 4 | `panel` | 3.480 | 1.914 | 1.8181 | `accepted` |
| `eb4b2c14c0467be3ba7c1b97d72e302fdc245818` | `after` | `control-4096x256-c64-4T` | 8709 | EVO-X2 | 16 | 2978.0 | 4 | `whole` | 10.989 | 9.457 | 1.1620 | `accepted` |
| `4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99` | `before` | `control-4096x256-c64-8T` | 8710 | EVO-X2 | 16 | 2995.9 | 8 | `panel` | 3.193 | 1.239 | 2.5763 | `accepted` |
| `4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99` | `before` | `control-4096x256-c64-8T` | 8710 | EVO-X2 | 16 | 2995.9 | 8 | `whole` | 7.657 | 5.891 | 1.2998 | `accepted` |
| `eb4b2c14c0467be3ba7c1b97d72e302fdc245818` | `after` | `control-4096x256-c64-8T` | 8711 | EVO-X2 | 16 | 2996.6 | 8 | `panel` | 3.193 | 1.239 | 2.5763 | `accepted` |
| `eb4b2c14c0467be3ba7c1b97d72e302fdc245818` | `after` | `control-4096x256-c64-8T` | 8711 | EVO-X2 | 16 | 2996.6 | 8 | `whole` | 7.657 | 5.891 | 1.2998 | `accepted` |

## Before/after summary

| Metric | Threads | Before (ms) | After (ms) | Speedup (before/after) |
|---|---:|---:|---:|---:|
| `panel` | 1 | 5.849 | 5.854 | 0.9990 |
| `panel` | 4 | 3.480 | 1.914 | 1.8181 |
| `panel` | 8 | 3.193 | 1.239 | 2.5763 |
| `whole` | 1 | 32.698 | 32.449 | 1.0077 |
| `whole` | 4 | 10.989 | 9.457 | 1.1620 |
| `whole` | 8 | 7.657 | 5.891 | 1.2998 |

## Bit identity and accuracy

| Revision (40-hex) | Threads | Bits sha256 | Matches own 1T | Residual | Orthogonality |
|---|---:|---|---|---|---|
| `4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99` | 1 | `e3b7b39428db44c9387658e1549a47463c55e8b87d73d2e1d0a9d53b24e9bba5` | yes | 8.65746837621935506e-16 | 4.85869911138153022e-14 |
| `eb4b2c14c0467be3ba7c1b97d72e302fdc245818` | 1 | `e3b7b39428db44c9387658e1549a47463c55e8b87d73d2e1d0a9d53b24e9bba5` | yes | 8.65746837621935506e-16 | 4.85869911138153022e-14 |
| `4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99` | 4 | `695317d6a4a542f19c0e3c7da47b60a02b3bbbbb31504f169d7b43d0a16146ab` | no | 8.81891783913404542e-16 | 4.84676412885131244e-14 |
| `eb4b2c14c0467be3ba7c1b97d72e302fdc245818` | 4 | `a08bbf9ff77a34163d38b24aabe43b376787ce061d323eca8bc867831e2e49e1` | no | 8.63906071126085815e-16 | 4.85071437084497287e-14 |
| `4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99` | 8 | `768c9e214095381fc3953f9963dc3d2c5b9f2c748c31f809d0a8fea87083292b` | no | 8.80490517107939819e-16 | 4.85024266334026996e-14 |
| `eb4b2c14c0467be3ba7c1b97d72e302fdc245818` | 8 | `6488e9b1875c6e18cdde5b152c703617c3d851d3528a496f202e749bc7e907e7` | no | 8.79810221715177226e-16 | 4.84975447996775471e-14 |

At 1T the `before` and `after` bit digests are identical (`e3b7b39428db44c9387658e1549a47463c55e8b87d73d2e1d0a9d53b24e9bba5`); at 4T and 8T the two revisions produce different bit digests and each revision's multi-thread digest differs from its own 1T digest, so bit identity across threads is not claimed. Both revisions pass the same residual/orthogonality accuracy bounds.

## Slurm jobs

| Revision | Role | Job ID | Cell | Dependency | State |
|---|---|---:|---|---|---|
| `4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99` | build | 8704 | `build` | `afterany:8687` | `COMPLETED` |
| `eb4b2c14c0467be3ba7c1b97d72e302fdc245818` | build | 8705 | `build` | `afterany:8704` | `COMPLETED` |
| `4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99` | cell | 8706 | `4096x256-c64-1T` | `afterany:8705` | `COMPLETED` |
| `eb4b2c14c0467be3ba7c1b97d72e302fdc245818` | cell | 8707 | `4096x256-c64-1T` | `afterany:8706` | `COMPLETED` |
| `4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99` | cell | 8708 | `4096x256-c64-4T` | `afterany:8707` | `COMPLETED` |
| `eb4b2c14c0467be3ba7c1b97d72e302fdc245818` | cell | 8709 | `4096x256-c64-4T` | `afterany:8708` | `COMPLETED` |
| `4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99` | cell | 8710 | `4096x256-c64-8T` | `afterany:8709` | `COMPLETED` |
| `eb4b2c14c0467be3ba7c1b97d72e302fdc245818` | cell | 8711 | `4096x256-c64-8T` | `afterany:8710` | `COMPLETED` |

## Files

- [`rows.tsv`](rows.tsv): per-arm, per-metric rows with revisions, job id, host, nproc, MHz, medians, ratio, all 7 samples, accuracy and bit digests.
- [`comparison.md`](comparison.md): this report.
- [`cells.json`](cells.json): per-cell metadata, parsed samples and summaries.
- [`jobs.tsv`](jobs.tsv): the 8 Slurm jobs (2 bench-only builds + 6 cells), dependencies and completion state.
- [`dry-run.log`](dry-run.log): per-job `sbatch --test-only` preflight (8/8 passed).
- [`extract_rows.py`](extract_rows.py): reproducible extractor for rows and report.

## Scope limits

- evo2 `perf` partition only; shape `4096x256`, dtype `c64`, threads `1`/`4`/`8` only.
- Both checkouts carry the same bench-only `#[cfg(test)]` instrumentation patch (`issue143_before.rs` / `issue143_after.rs`); `#[cfg(not(test))]` code is unchanged.
- Measured MHz is the active-sample median (>2000 MHz idle floor) of the per-CPU `scaling_cur_freq` snapshots before and after each cell; the build jobs ran on the same host with the same 16 `nproc`.
