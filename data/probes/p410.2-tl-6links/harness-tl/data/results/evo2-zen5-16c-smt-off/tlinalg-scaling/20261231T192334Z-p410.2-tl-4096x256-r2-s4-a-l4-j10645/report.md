# `tlinalg-scaling` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T19:24:22.462009Z`
- tlinalg-rs commit: `5076ababa459e035bd5e35bde6c07a1ae0c6f977`, features `tlinalg-bench/link-openblas-static`
- vendor arm: none (this run measured no vendor library)
- host role: `measurement` — published dataset host

## Charts

This campaign declares no throughput chart for this run to draw; the tables below are its dataset.
The campaign's site page groups whatever charts it does have under `evo2-zen5-16c-smt-off` ([`index.html`](../../index.html)).

## Results

Each value is milliseconds: the median of the process medians ± their sample SD, and `W`
the median within-process SD. A thread budget is a column. `vs <row>` is the
rotation-averaged ratio of that engine to the first row (`R > 1`: slower). `-` is not
measured, `*` a declared row with no measurement here, `!` a between-start range over 5%, `p` a position effect over 5%, and a `·` a difference inside the band.
How each mark is decided, and what these numbers cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).

<details markdown="1">
<summary>How these numbers were verified, and what their spread means</summary>

Every timed cell matches a successful verification census, including operation variants.
Each process retains 5 chronological calls; 2 complete process sets were declared and recorded.
Spread guide (computed from this run's own rows): per-engine between-start range median 0.22%, worst 0.22% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 0 of 1 engine cells exceed 5% and carry `!`; median within-process relative SD 0.05%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>householder_factor</code>: c64</summary>

### householder_factor, householder-scaling

Threads: `1T` (CPU 8)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `householder_factor/4096x256/b1` | 31.3412 ± 0.0480606 (W 0.0164499) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_factor/4096x256`.

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- faer provider: `colmat` 0.37.1 (linked dependency of the measured provider); `colmat-traits` 0.26.0 (linked dependency of the measured provider)
- harness commit: `339e80b8841042463b4876c3ffdcf0bb6d5c1d3b`
- toolkit commit: `4d1ddd57e37a5748c0761515bbd9e92e73308748`
- measured binary SHA-256: `75090c589c193765be2821e1fed0f15259b4c3b95f1f528049903083d55ebd5c`
- timing policy: v2, median of 5 reps, priming 1250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `<slot>/harness-tl/scripts/record_run.py evo2-zen5-16c-smt-off tlinalg-scaling --checkout <slot>/tlinalg-rs-a --cells householder-scaling/householder_factor/4096x256/c64/-/1 --aa 2 --reps 5 --prime-ms 1250 --no-publish --label p410.2-tl-4096x256-r2-s4-a-l4-j10645 --job-id 10645 --allow-local-commits`
- harness environment: `FBENCH_CELL_OMIT` unset, `MKL_DYNAMIC` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/tlinalg-scaling/20261231T192334Z-p410.2-tl-4096x256-r2-s4-a-l4-j10645/`

**What was measured**

The `batched dense kernels` workload, declared in `benchmarks/suites/tlinalg-scaling.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `faer-1lane` as built in this run: `colmat` 0.37.1 (linked dependency of the measured provider)
- `faer-pool` as built in this run: `colmat` 0.37.1 (linked dependency of the measured provider)

**Hardware**

- CPU: `AMD Ryzen AI MAX+ 395`
- logical CPUs: `16`
- L3: `64 MiB (2 instances)`
- L3 domains: `0-7: 32 MiB shared; 8-15: 32 MiB shared`
- OS / arch: `Linux 7.0.0-44-generic` / `x86_64`
- hostname: `EVO-X2`
- CPU sets: 1T -> `8`
- CPU allocation: **not recorded** - the CPU sets above are the declared ones, never read back from the measured process
- CPU frequency / temperature: sampled every 1 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 1T: min 2979749 kHz, mean 2986433.333 kHz, median 2983766.5 kHz; max 37.875 °C; observer `0-7`; min_freq_khz 2850000 (2 cell(s), 6 sample(s))
</details>
