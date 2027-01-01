# Timing policy, version 2

Recorded in every `run.yaml` as `timing_policy`; every manifest recorded under
`data/results/` carries version 2. A run carries the version in force when it was
taken; do not compare ratios across versions (a comparison needs both runs under
the same policy), and do not use an earlier version's numbers to assess a later
library revision.

## What is timed

Steady-state kernel execution. Inputs, layouts, output buffers and the recycling
LAPACK workspace are prepared before the clock starts. The clock stops after the
provider call returns, with outputs still alive. Restoring a mutated input
between iterations happens **outside** the clock: this is the boundary the
campaign declares, and it is deliberately not the boundary of the Criterion rows
in `crates/tlinalg-bench/benches/kernels.rs`, which restore inputs inside the timed
closure. Compare across the two only after accounting for that.

Tensor construction, dtype dispatch, session entry and pool checkout are
tenferro's work and are not in any number here.

## Priming

250 ms of untimed, time-based priming per row (`timing.prime_ms: 250` in
`benchmarks/campaign.yaml`, recorded in every manifest as
`minimum_untimed_priming_ms: 250`), and the same amount of time on every row. A
fixed call count is not equivalent: after an idle gate this host reads low for the
first second or two of sustained work, which is easily mistaken for a kernel
defect. The reference harness in `tprims-rs` records
`minimum_untimed_priming_ms: 500` while its timer performs a single warm-up call
(`benchmarks/benchmarks/tcbench/engines/mod.rs`); `tlbench` measures the priming
time instead, and the recorder records the value it was asked for.

## Thread budget

`--threads N` is required for a campaign row and is enforced at both levels: the
harness's own pool (`pool_threads` in the CSV; a Rayon pool of `N` workers for the
faer rows) and the vendor library's own thread count for the LAPACK rows
(`vendor_threads`), set from the row's thread count and read back before each
measurement — OpenBLAS with `openblas_set_num_threads` and
`openblas_get_num_threads`, MKL by pinning its interface and threading layers
before the first call. A mismatch is an error, not a warning, because a row
labelled `1T` whose vendor library ran on 24 threads is a lie with a number
attached. The ambient vendor and runtime thread variables (the `vendor_env` list
in `benchmarks/campaign.yaml`, including `OPENBLAS_NUM_THREADS`,
`MKL_NUM_THREADS`, `OMP_NUM_THREADS` and `RAYON_NUM_THREADS`) are removed from the
measured process and their absence is recorded.

## Statistic and repetitions

Each cell is the **median of process medians**. The harness makes 5 timed
repetitions per engine row and case (`repetitions: 5` in every manifest, `reps:
5` in `benchmarks/campaign.yaml`), records the chronological calls in
`samples_ms`, and reports the median of those samples per process row
(`statistic: median`, not the legacy minimum). A complete set is one process per
declared population and thread budget; complete sets are repeated for A/A (`--aa
2`, the minimum the v2 validator requires, and `aa: 2` in
`benchmarks/campaign.yaml`), and the report takes each cell's median of the
process medians ± the sample SD of those medians and prints the A/A spread.

Engine order is rotated per process start (`row_rotation_step: 1` in every
manifest): start *k* runs the declared engine order rotated by *k*, and v2
requires complete rotation cycles, which is what makes the rotation-averaged
ratios and the between-start spread position-balanced. The verification census
(`verify-*.csv`: one row per declared cell, including declared skips, with
`status` and `note`) is retained alongside the raw samples, and every timed cell
must match a successful census row within its arm. A single scan flags suspects;
only a complete paired run makes a performance claim.

**Measured noise floor, and what it costs the pooled row.** Two complete sets of
the *same* revision recorded under the earlier timing policy (the small regime, 1T
and 8T, 360 cells per row) give the ratios below, which must be 1.0 if a row
reproduces. They do not, for the pooled rows:

| threads | row | median | p10-p90 | cells off by more than 15% |
|---|---|---|---|---|
| 1T | `faer-1lane` | 1.002 | 0.972-1.029 | 1.1% |
| 1T | `lapack-openblas` | 1.000 | 0.985-1.018 | 0.0% |
| 8T | `faer-1lane` | 1.005 | 0.983-1.038 | 1.1% |
| 8T | `faer-pool` | 1.007 | 0.771-1.463 | **28.9%** |
| 8T | `lapack-openblas` | 0.998 | 0.972-1.030 | 5.3% |

A per-cell claim is therefore made on the **1T rows**, where a complete set
reproduces to about 3%; the pooled rows move by up to 2.5x between complete sets
of identical code, so a pooled number is a distribution rather than a value unless
several complete sets are taken, and the vendor's threaded rows sit in between. A
comparison that reports pooled cells without their spread is reporting machine
state. With the toolkit currently pinned here (`requirements.txt`,
campaign-toolkit `6ec2184`, before campaign-toolkit#219)
`scripts/compare_runs.py` refuses timing-policy v2 runs, as `docs/results.md`
notes; a pin that includes campaign-toolkit#219 prints the per-cell ratios and
the A/A spread for exactly this reason.

## Guarding the host

Every measurement runs through `benchmarks/scripts/pinned.sh` of the measured
checkout: `taskset` to the declared CPU set, a 3-second `/proc/stat` idle window
covering those CPUs **and their SMT siblings**, at most 5% busy before and after,
3 attempts. A spoiled run is discarded, not published. The recorder holds one
campaign-level lock across build, verify and timing, so no second recorder builds
another revision while a measurement runs; unrelated workloads remain an
operator precondition.

## What a report may and may not claim

A report states the revision, the host, the vendor and its kernel, the coverage
and the guards, and it is a claim about *that* cell. It is not evidence about a
population the run did not contain: a grid whose large regime has unit batch
extent says nothing about per-batch-element cost at that size, and the index's
`coverage` column plus `run_spec.populations[].skipped` are the mechanisms that
keep that visible.
