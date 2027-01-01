# `p431.1` threadteam-rs#154 evo2 rows (probe, prepared; not yet submitted)

Probe for tensor4all/threadteam-rs#154 (pin every participant once per Team,
prototype branch `opus/154-pin-once-per-team`, head `d26928f374fb90ab102dd7ba0ea83928b96303b5`)
against `main` `7294fd08e38dab26550a93fb16a0b3babcc1497b` and the released 0.7.6
(`39c5970636c13d28d8250f6b2f3a9340935d3de1`), on the quiet, boost-off evo2 host
(class A, exclusive 16-CPU Slurm jobs).

## Status (2027-01-01 ~18:05 JST)

The probe, build/cell/submit/harvest scripts were prepared and rehearsed on
evo (one cell of each kind wrote its record file).  Staging and submission to
evo2 were NOT done in this turn: the single queue check found
`A-p429.1-t8 RUNNING` on evo2, so the evo2 rule stopped the turn before any
ssh work or submission.  No evo2 jobs were submitted for p431.1.

## Arms

| arm | threadteam revision | role |
|---|---|---|
| `a` | `7294fd08e38dab26550a93fb16a0b3babcc1497b` | `main` (before) |
| `b` | `d26928f374fb90ab102dd7ba0ea83928b96303b5` | prototype `opus/154-pin-once-per-team` (after) |
| `c` | `39c5970636c13d28d8250f6b2f3a9340935d3de1` | released 0.7.6 (reference, if cheap) |

Colmat is crates.io `colmat = "=0.37.2"` (`default-features = false`,
`features = ["std", "threadteam"]`), with `[patch.crates-io] threadteam` pointed
at the arm's source tree.  The probe uses only API that 0.7.6 has, plus `libc`
for `sched_getaffinity`/`sched_getcpu`.

## Rows

The probe prints 19-column TSV rows:

```
arm cell row kind threads variant n index value unit p05 p95 min max moved bin_sha host mhz nproc extra
```

`kind` is `summary`, `raw`, `mask`, `serial` or `count`.  `extra` carries
`key=value;...` fields (`cpu_before`, `cpu_after`, `woke_offhome`,
`ended_offhome`, masks, `gemm_n`/`qr_n`/`svd_n`, `wall_median_us`, etc.).
`mhz` is the current frequency of the CPU the probe runs on (falling back to
the maximum `/proc/cpuinfo` MHz); `nproc` is `available_parallelism()`.

Cells (short-first, each an sbatch job chained `afterok` build and `afterany`
previous cell):

1. `qr256-gap20` — colmat QR 256x256 f64 with a fresh token + whole-team scope
   per call and a 20 ms sleep before each call; widths 8 and 16, plus the
   `[8,4,2,2]` split at width 16 (four concurrent QR 256s); 25 launches.
2. `gemm512-2t` — blocked f64 GEMM 512x512 (the kernel from
   `benches/pin_once.rs`), fresh token per call, 2 threads, 70 launches at gap
   0 ms and 70 launches at gap 20 ms; spread comes from the raw rows.
3. `broadcast8` — plain 8-wide token `Exec::broadcast` loop (empty callback),
   fresh token, kept token, and Team token; ns/call.
4. `external8` — `Exec::external` at width 8: empty callback only, empty
   callback + fork, and 200 us sleep callback + fork; ns/call.
5. `entry-splits` — empty `fork`/`team` entry costs (kept/new token) and the
   `[2,2,2,2]`, `[4,4]`, `[4,2,1,1]`, `[8]` / `[4,4,4,4]`, `[8,8]`, `[8,4,2,2]`,
   `[16]` split layouts at widths 8 and 16.
6. `masks` — participant CPU masks and CPUs at width 8 and width 16 (full and
   the four 16-wide layouts), plus the caller's mask before Team, after
   `into_team`, and after drop.
7. `colmat-loop` — colmat GEMM 256, QR 256 and SVD 128 loop with a fresh token
   and team scope per operation, 15 iterations, at widths 8 and 16.
8. `issue33-w16` — the threadteam-rs#33 reproducer at the widest width this
   host allows (16): start flat/tree (8 calls, pauses 0/50/0/0/50/1/5/0 ms) and
   the serial compute/memory kernels pre/hot/cold; 3 fresh processes per row.
9. `count-strace` — `strace -f -c -e trace=sched_setaffinity` counts for
   plain kept/new, Team new, whole-team scope, broadcast kept/new, external and
   Team creation at width 8; evidence for zero steady-state affinity writes.

Full GEMM 64..2048 grid (2/4/8 threads, gaps 0/20 ms) is deferred until the
short rows show a >3 % difference after repeat.  Width 96 is skipped on evo2
(16 CPUs, oversubscribed).

## Rehearsal

On evo (shared host, boost on, slot mask 4-11): each cell kind was run with
`P431_REHEARSE=1 SLURM_SUBMIT_DIR=$PWD bash scripts/cell.sbatch <cell>` and
wrote `cells/<cell>.tsv`; `scripts/harvest.py` produced `rows.tsv`,
`summary.tsv` and `summary.md`.  Rehearsal timings are not evidence.

## evo2 workflow (next turn)

The work folder on evo2 is `~/work/p431.1-154-d26928f3/` with `src/`,
`build-crate-{a,b,c}/`, `vendor/` (cargo vendor, offline), `scripts/`, `bin/`,
`cells/`, `logs/`, `dry/`.  `scripts/build.sbatch` builds the three arms into
`bin/probe-{a,b,c}` and records `build/binaries.tsv`; `scripts/cell.sbatch
<cell>` runs one cell (power check + idle gate + all three arms, fsyncing each
arm); `scripts/submit.py dry` does one `sbatch --test-only` pass and
`scripts/submit.py submit` submits build + nine cells (build 30 min nice 13000,
cells 15 min nice 11500, `A-p431.1-154-*`); `scripts/harvest.py` builds
`rows.tsv`/`summary.tsv`/`summary.md` from `cells/*.tsv`.
