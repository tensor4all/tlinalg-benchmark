<!-- generated from data/results/evo2-zen5-16c-smt-off/tlinalg-scaling/20261229T051754Z-p261-68d84a80-20261229-scaling-job9065/report.md by scripts/publish_report.py; the report below is the source of truth -->

# `tlinalg-scaling` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-29T05:40:20.709468Z`
- tlinalg-rs commit: `68d84a80f7aad8f35bf326b7b29e79b778db2a58`, features `tlinalg-bench/link-openblas-static`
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

Verification was narrowed (`verification.grid`): only the shapes n = 4, 8, 16 were verified. Cells at the other declared shapes of those populations were timed and had to succeed, but no verification checked them; a population the grid does not name was verified at every shape.

<details markdown="1">
<summary>How these numbers were verified, and what their spread means</summary>

Every verified cell matches a successful verification census, including operation variants.
Each process retains 5 chronological calls; 2 complete process sets were declared and recorded.
Spread guide (computed from this run's own rows): per-engine between-start range median 0.52%, worst 19.53% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 13 of 560 engine cells exceed 5% and carry `!`; median within-process relative SD 0.18%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu_factor</code>: f64</summary>

### lu_factor, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu_factor/n16/b1024` | - | - |  |  | - | - |  |  | 1.00332 ± 0.0119289 (W 0.0063241) | 0.139181 ± 0.000388909 (W 0.00118793) | 🔴 tlinalg-1lane 7.21× slower than `tlinalg-pool` |  | - | - |  |  |
| `lu_factor/n32/b1024` | - | - |  |  | - | - |  |  | 3.19822 ± 0.0291462 (W 0.00443293) | 0.413876 ± 0.000918532 (W 0.00241703) | 🔴 tlinalg-1lane 7.73× slower than `tlinalg-pool` |  | - | - |  |  |
| `lu_factor/n4/b1024` | - | - |  |  | - | - |  |  | 0.150295 ± 0.00039598 (W 0.00170155) | 0.152645 ± 0.000989949 (W 0.000867813) | · |  | - | - |  |  |
| `lu_factor/n64/b1024` | - | - |  |  | - | - |  |  | 13.4472 ± 0.140816 (W 0.021694) | 1.76095 ± 0.0112006 (W 0.00700638) | 🔴 tlinalg-1lane 7.64× slower than `tlinalg-pool` |  | - | - |  |  |
| `lu_factor/n8/b1024` | - | - |  |  | - | - |  |  | 0.336004 ± 0.00236881 (W 0.00133024) | 0.055378 ± 0.000183848 (W 0.000777349) | 🔴 tlinalg-1lane 6.07× slower than `tlinalg-pool` |  | - | - |  |  |

### lu_factor, canary-factor

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu_factor/n128/b1` | - | - |  |  | - | - |  |  | 0.0489135 ± 0.000119501 (W 0.000158643) | 0.048194 ± 4.94975e-05 (W 0.000538641) | · |  | - | - |  |  |

</details>

<details open markdown="1">
<summary><code>lu_solve_prepared</code>: f64</summary>

### lu_solve_prepared, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu_solve_prepared/n16/b1024` | - | - |  |  | - | - |  |  | 0.451805 ± 0.00128764 (W 0.00187422) | 0.072173 ± 0.000516188 (W 0.000614959) | 🔴 tlinalg-1lane 6.26× slower than `tlinalg-pool` |  | - | - |  |  |
| `lu_solve_prepared/n32/b1024` | - | - |  |  | - | - |  |  | 1.09218 ± 0.000177484 (W 0.00194355) | 0.158149 ± 0.000204354 (W 0.000623042) | 🔴 tlinalg-1lane 6.91× slower than `tlinalg-pool` |  | - | - |  |  |
| `lu_solve_prepared/n4/b1024` | - | - |  |  | - | - |  |  | 0.055058 ± 0.000537401 (W 0.000496588) | 0.0178295 ± 7.07107e-07 (W 9.10001e-05) | 🔴 tlinalg-1lane 3.09× slower than `tlinalg-pool` |  | - | - |  |  |
| `lu_solve_prepared/n64/b1024` | - | - |  |  | - | - |  |  | 6.1174 ± 0.0517376 (W 0.0127626) | 0.723082 ± 0.017952 (W 0.00516417) | 🔴 tlinalg-1lane 8.46× slower than `tlinalg-pool` |  | - | - |  |  |
| `lu_solve_prepared/n8/b1024` | - | - |  |  | - | - |  |  | 0.197769 ± 0.001562 (W 0.000732187) | 0.0373235 ± 0.000147785 (W 0.000216115) | 🔴 tlinalg-1lane 5.30× slower than `tlinalg-pool` |  | - | - |  |  |

### lu_solve_prepared, canary-factor

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu_solve_prepared/n128/b1` | - | - |  |  | - | - |  |  | 0.00634 ± 0 (W 7.81536e-05) | 0.009835 ± 2.12132e-05 (W 0.00010835) | 🔵 tlinalg-1lane 1.55× faster than `tlinalg-pool` | dispatch-dominated (row under 20 us) | - | - |  |  |

</details>

<details open markdown="1">
<summary><code>lu_factor_solve</code>: f64</summary>

### lu_factor_solve, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu_factor_solve/n16/b1024` | - | - |  |  | - | - |  |  | 1.48568 ± 0.0503877 (W 0.00272527) | 0.196239 ± 0.0040093 (W 0.00144598) | 🔴 tlinalg-1lane 7.57× slower than `tlinalg-pool` |  | - | - |  |  |
| `lu_factor_solve/n32/b1024` | - | - |  |  | - | - |  |  | 4.22785 ± 0.0280856 (W 0.00728078) | 0.541878 ± 0.00296348 (W 0.00182415) | 🔴 tlinalg-1lane 7.80× slower than `tlinalg-pool` |  | - | - |  |  |
| `lu_factor_solve/n4/b1024` | - | - |  |  | - | - |  |  | 0.210023 ± 0.0290048 (W 0.0021589) | 0.042089 ± 0.00123037 (W 0.000402396) | 🔴 tlinalg-1lane 4.99× slower than `tlinalg-pool` | `!` between-start range over 5%; `p` position effect over 5% | - | - |  |  |
| `lu_factor_solve/n64/b1024` | - | - |  |  | - | - |  |  | 16.5971 ± 0.0115117 (W 0.0296252) | 2.11494 ± 0.00956715 (W 0.00405292) | 🔴 tlinalg-1lane 7.85× slower than `tlinalg-pool` |  | - | - |  |  |
| `lu_factor_solve/n8/b1024` | - | - |  |  | - | - |  |  | 0.544902 ± 0.0226126 (W 0.00211674) | 0.078418 ± 0.00295571 (W 0.000399401) | 🔴 tlinalg-1lane 6.95× slower than `tlinalg-pool` | `!` between-start range over 5% | - | - |  |  |

### lu_factor_solve, canary-factor

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu_factor_solve/n128/b1` | - | - |  |  | - | - |  |  | 0.0545235 ± 2.05061e-05 (W 0.000102574) | 0.0540485 ± 5.72756e-05 (W 0.000309423) | · |  | - | - |  |  |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64</summary>

### solve, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n16/b1024` | - | - |  |  | - | - |  |  | 1.64203 ± 0.00359988 (W 0.00263987) | 0.214543 ± 0.00130178 (W 0.000880442) | 🔴 tlinalg-1lane 7.65× slower than `tlinalg-pool` |  | - | - |  |  |
| `solve/n32/b1024` | - | - |  |  | - | - |  |  | 4.58518 ± 0.0073327 (W 0.00363125) | 0.586941 ± 0.00159806 (W 0.00100919) | 🔴 tlinalg-1lane 7.81× slower than `tlinalg-pool` |  | - | - |  |  |
| `solve/n4/b1024` | - | - |  |  | - | - |  |  | 0.254007 ± 0.0010253 (W 0.00129207) | 0.037789 ± 0.000268701 (W 0.000200104) | 🔴 tlinalg-1lane 6.72× slower than `tlinalg-pool` |  | - | - |  |  |
| `solve/n64/b1024` | - | - |  |  | - | - |  |  | 16.1383 ± 0.0524447 (W 0.0114103) | 2.0692 ± 0.00721956 (W 0.010738) | 🔴 tlinalg-1lane 7.80× slower than `tlinalg-pool` |  | - | - |  |  |
| `solve/n8/b1024` | - | - |  |  | - | - |  |  | 0.595976 ± 0.000205061 (W 0.00146005) | 0.0832175 ± 0.000226981 (W 0.000852935) | 🔴 tlinalg-1lane 7.16× slower than `tlinalg-pool` |  | - | - |  |  |

### solve, canary-factor

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n128/b1` | - | - |  |  | - | - |  |  | 0.060738 ± 0.000325269 (W 0.00041142) | 0.064688 ± 0.000353553 (W 0.000681113) | 🔵 tlinalg-1lane 1.07× faster than `tlinalg-pool` |  | - | - |  |  |

</details>

<details open markdown="1">
<summary><code>lu</code>: f64</summary>

### lu, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n16/b1024` | - | - |  |  | - | - |  |  | 1.62401 ± 0.00802637 (W 0.0051319) | 0.218153 ± 0.00179605 (W 0.00135304) | 🔴 tlinalg-1lane 7.44× slower than `tlinalg-pool` |  | - | - |  |  |
| `lu/n32/b1024` | - | - |  |  | - | - |  |  | 6.25898 ± 0.061432 (W 0.0124276) | 0.776636 ± 0.00148422 (W 0.00751536) | 🔴 tlinalg-1lane 8.06× slower than `tlinalg-pool` |  | - | - |  |  |
| `lu/n4/b1024` | - | - |  |  | - | - |  |  | 0.203939 ± 0.00400859 (W 0.00156091) | 0.206343 ± 0.00366281 (W 0.00134365) | · |  | - | - |  |  |
| `lu/n64/b1024` | - | - |  |  | - | - |  |  | 24.4971 ± 0.393577 (W 0.0439871) | 3.2662 ± 0.0276747 (W 0.00796172) | 🔴 tlinalg-1lane 7.50× slower than `tlinalg-pool` |  | - | - |  |  |
| `lu/n8/b1024` | - | - |  |  | - | - |  |  | 0.525798 ± 0.00214253 (W 0.00256322) | 0.083422 ± 0.00126572 (W 0.000664316) | 🔴 tlinalg-1lane 6.30× slower than `tlinalg-pool` |  | - | - |  |  |

### lu, canary-factor

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n128/b1` | - | - |  |  | - | - |  |  | 0.088312 ± 0.00033234 (W 0.000228815) | 0.093022 ± 0.000388909 (W 0.00101696) | 🔵 tlinalg-1lane 1.05× faster than `tlinalg-pool` |  | - | - |  |  |

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64</summary>

### cholesky, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n16/b1024` | - | - |  |  | - | - |  |  | 0.592976 ± 0.0033729 (W 0.00243975) | 0.078262 ± 0.00137886 (W 0.000139276) | 🔴 tlinalg-1lane 7.58× slower than `tlinalg-pool` |  | - | - |  |  |
| `cholesky/n32/b1024` | - | - |  |  | - | - |  |  | 2.08237 ± 0.11449 (W 0.00309691) | 0.279246 ± 3.53553e-05 (W 0.000685589) | 🔴 tlinalg-1lane 7.46× slower than `tlinalg-pool` | `!` between-start range over 5% | - | - |  |  |
| `cholesky/n4/b1024` | - | - |  |  | - | - |  |  | 0.139581 ± 0.00259508 (W 0.00137199) | 0.139956 ± 0.00142765 (W 0.000531342) | · |  | - | - |  |  |
| `cholesky/n64/b1024` | - | - |  |  | - | - |  |  | 9.6141 ± 0.0241116 (W 0.00908972) | 1.36094 ± 0.00647003 (W 0.0195937) | 🔴 tlinalg-1lane 7.06× slower than `tlinalg-pool` |  | - | - |  |  |
| `cholesky/n8/b1024` | - | - |  |  | - | - |  |  | 0.259917 ± 0.00350018 (W 0.00129054) | 0.0368835 ± 0.000416486 (W 0.000100822) | 🔴 tlinalg-1lane 7.05× slower than `tlinalg-pool` |  | - | - |  |  |

### cholesky, canary-factor

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | - | - |  |  | - | - |  |  | 0.031859 ± 7.07107e-05 (W 0.000410313) | 0.036214 ± 0.000247487 (W 0.00021662) | 🔵 tlinalg-1lane 1.14× faster than `tlinalg-pool` |  | - | - |  |  |

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64</summary>

### triangular_solve, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n16/b1024` | - | - |  |  | - | - |  |  | 0.363853 ± 0.000148492 (W 0.00120726) | 0.0509935 ± 0.000458912 (W 0.00028801) | 🔴 tlinalg-1lane 7.14× slower than `tlinalg-pool` |  | - | - |  |  |
| `triangular_solve/n32/b1024` | - | - |  |  | - | - |  |  | 0.818105 ± 0.00632083 (W 0.00111609) | 0.108847 ± 0.000113137 (W 0.000786016) | 🔴 tlinalg-1lane 7.52× slower than `tlinalg-pool` |  | - | - |  |  |
| `triangular_solve/n4/b1024` | - | - |  |  | - | - |  |  | 0.069333 ± 0.000247487 (W 0.000805977) | 0.013264 ± 7.77817e-05 (W 9.22489e-05) | 🔴 tlinalg-1lane 5.23× slower than `tlinalg-pool` |  | - | - |  |  |
| `triangular_solve/n64/b1024` | - | - |  |  | - | - |  |  | 3.62226 ± 0.0490435 (W 0.0410824) | 0.396532 ± 9.12168e-05 (W 0.00207937) | 🔴 tlinalg-1lane 9.13× slower than `tlinalg-pool` |  | - | - |  |  |
| `triangular_solve/n8/b1024` | - | - |  |  | - | - |  |  | 0.174364 ± 0.00118794 (W 0.00307789) | 0.026299 ± 4.24264e-05 (W 6.24154e-05) | 🔴 tlinalg-1lane 6.63× slower than `tlinalg-pool` |  | - | - |  |  |

### triangular_solve, canary-factor

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | - | - |  |  | - | - |  |  | 0.004405 ± 2.12132e-05 (W 6.03712e-05) | 0.0079545 ± 6.43467e-05 (W 9.16069e-05) | 🔵 tlinalg-1lane 1.81× faster than `tlinalg-pool` | dispatch-dominated (row under 20 us) | - | - |  |  |

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64</summary>

### svd_values, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n16/b1024` | - | - |  |  | - | - |  |  | 14.7454 ± 0.0287015 (W 0.0550815) | 1.86511 ± 0.00683772 (W 0.00176823) | 🔴 tlinalg-1lane 7.91× slower than `tlinalg-pool` |  | - | - |  |  |
| `svd_values/n32/b1024` | - | - |  |  | - | - |  |  | 46.2449 ± 0.15884 (W 0.0315357) | 5.79097 ± 0.0111143 (W 0.00798377) | 🔴 tlinalg-1lane 7.99× slower than `tlinalg-pool` |  | - | - |  |  |
| `svd_values/n4/b1024` | - | - |  |  | - | - |  |  | 1.93546 ± 0.00159099 (W 0.00139442) | 0.248427 ± 9.19239e-05 (W 0.00129086) | 🔴 tlinalg-1lane 7.79× slower than `tlinalg-pool` |  | - | - |  |  |
| `svd_values/n64/b1024` | - | - |  |  | - | - |  |  | 153.779 ± 0.280139 (W 0.064227) | 19.4487 ± 0.0485698 (W 0.00929569) | 🔴 tlinalg-1lane 7.91× slower than `tlinalg-pool` |  | - | - |  |  |
| `svd_values/n8/b1024` | - | - |  |  | - | - |  |  | 5.38687 ± 0.00843508 (W 0.0229245) | 0.688894 ± 0.00813809 (W 0.00187261) | 🔴 tlinalg-1lane 7.82× slower than `tlinalg-pool` |  | - | - |  |  |

### svd_values, canary-factor

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | - | - |  |  | - | - |  |  | 0.62423 ± 0.00244588 (W 0.00145075) | 0.623556 ± 0.00272165 (W 0.00142939) | · |  | - | - |  |  |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64</summary>

### qr, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n16/b1024` | - | - |  |  | - | - |  |  | 4.20991 ± 0.00437699 (W 0.0023475) | 0.540468 ± 0.0010253 (W 0.00381791) | 🔴 tlinalg-1lane 7.79× slower than `tlinalg-pool` |  | - | - |  |  |
| `qr/n32/b1024` | - | - |  |  | - | - |  |  | 14.5397 ± 0.00263044 (W 0.0106607) | 1.84989 ± 0.00470155 (W 0.00422886) | 🔴 tlinalg-1lane 7.86× slower than `tlinalg-pool` |  | - | - |  |  |
| `qr/n4/b1024` | - | - |  |  | - | - |  |  | 0.540963 ± 0.0162627 (W 0.00298769) | 0.0771275 ± 9.82878e-05 (W 0.000339392) | 🔴 tlinalg-1lane 7.01× slower than `tlinalg-pool` |  | - | - |  |  |
| `qr/n64/b1024` | - | - |  |  | - | - |  |  | 58.2774 ± 0.226437 (W 0.0260533) | 7.4855 ± 0.00363453 (W 0.0103304) | 🔴 tlinalg-1lane 7.79× slower than `tlinalg-pool` |  | - | - |  |  |
| `qr/n8/b1024` | - | - |  |  | - | - |  |  | 1.44444 ± 0.00757311 (W 0.00520504) | 0.189679 ± 0.000190919 (W 0.000666214) | 🔴 tlinalg-1lane 7.62× slower than `tlinalg-pool` |  | - | - |  |  |

### qr, canary-decompose

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n512/b1` | - | - |  |  | - | - |  |  | 8.22504 ± 0.0275701 (W 0.00633461) | 2.69939 ± 0.0182349 (W 0.00727709) | 🔴 tlinalg-1lane 3.05× slower than `tlinalg-pool` |  | - | - |  |  |

### qr, canary-rectangular

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/4096x256/b1` | - | - |  |  | - | - |  |  | 27.1829 ± 0.0866962 (W 0.0279071) | 9.00567 ± 0.00711844 (W 0.0116176) | 🔴 tlinalg-1lane 3.02× slower than `tlinalg-pool` |  | - | - |  |  |

</details>

<details open markdown="1">
<summary><code>rank_revealing_qr</code>: f64</summary>

### rank_revealing_qr, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `rank_revealing_qr/n16/b1024` | - | - |  |  | - | - |  |  | 5.73071 ± 0.0541842 (W 0.00286513) | 0.732781 ± 0.00304692 (W 0.00221192) | 🔴 tlinalg-1lane 7.82× slower than `tlinalg-pool` |  | - | - |  |  |
| `rank_revealing_qr/n32/b1024` | - | - |  |  | - | - |  |  | 21.7763 ± 0.49498 (W 0.0106479) | 2.7338 ± 0.0112423 (W 0.00240807) | 🔴 tlinalg-1lane 7.97× slower than `tlinalg-pool` |  | - | - |  |  |
| `rank_revealing_qr/n4/b1024` | - | - |  |  | - | - |  |  | 0.855918 ± 0.000304056 (W 0.00190157) | 0.114106 ± 0.00113137 (W 0.00076087) | 🔴 tlinalg-1lane 7.50× slower than `tlinalg-pool` |  | - | - |  |  |
| `rank_revealing_qr/n64/b1024` | - | - |  |  | - | - |  |  | 79.4511 ± 0.638257 (W 0.0309882) | 10.3396 ± 0.0743431 (W 0.0108992) | 🔴 tlinalg-1lane 7.68× slower than `tlinalg-pool` |  | - | - |  |  |
| `rank_revealing_qr/n8/b1024` | - | - |  |  | - | - |  |  | 2.08586 ± 0.00482176 (W 0.00259013) | 0.267937 ± 9.19239e-05 (W 0.00121336) | 🔴 tlinalg-1lane 7.78× slower than `tlinalg-pool` |  | - | - |  |  |

### rank_revealing_qr, canary-decompose

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `rank_revealing_qr/n512/b1` | - | - |  |  | - | - |  |  | 16.9231 ± 0.029946 (W 0.0208455) | 4.44736 ± 0.0231429 (W 0.00513871) | 🔴 tlinalg-1lane 3.81× slower than `tlinalg-pool` |  | - | - |  |  |

### rank_revealing_qr, canary-rectangular

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `rank_revealing_qr/4096x256/b1` | - | - |  |  | - | - |  |  | 54.7303 ± 0.258649 (W 0.0621331) | 11.4591 ± 0.0691791 (W 0.0134728) | 🔴 tlinalg-1lane 4.78× slower than `tlinalg-pool` |  | - | - |  |  |

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64</summary>

### svd_thin, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n16/b1024` | - | - |  |  | - | - |  |  | 26.5756 ± 0.0661223 (W 0.0589668) | 3.70363 ± 0.381585 (W 0.00464411) | 🔴 tlinalg-1lane 7.18× slower than `tlinalg-pool` | `!` between-start range over 5%; `p` position effect over 5% | - | - |  |  |
| `svd_thin/n32/b1024` | - | - |  |  | - | - |  |  | 104.91 ± 0.419013 (W 0.0672039) | 13.372 ± 0.172439 (W 0.0202633) | 🔴 tlinalg-1lane 7.85× slower than `tlinalg-pool` |  | - | - |  |  |
| `svd_thin/n4/b1024` | - | - |  |  | - | - |  |  | 2.60903 ± 0.00887348 (W 0.00121245) | 0.348824 ± 0.0204552 (W 0.000635258) | 🔴 tlinalg-1lane 7.48× slower than `tlinalg-pool` | `!` between-start range over 5% | - | - |  |  |
| `svd_thin/n64/b1024` | - | - |  |  | - | - |  |  | 397.006 ± 1.42194 (W 0.452242) | 50.574 ± 0.490199 (W 0.0294375) | 🔴 tlinalg-1lane 7.85× slower than `tlinalg-pool` |  | - | - |  |  |
| `svd_thin/n8/b1024` | - | - |  |  | - | - |  |  | 7.99476 ± 0.0112621 (W 0.0590045) | 1.03588 ± 0.0096018 (W 0.00161223) | 🔴 tlinalg-1lane 7.72× slower than `tlinalg-pool` |  | - | - |  |  |

### svd_thin, canary-decompose

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n512/b1` | - | - |  |  | - | - |  |  | 50.5597 ± 2.25644 (W 0.985693) | 19.115 ± 0.0635293 (W 0.297909) | 🔴 tlinalg-1lane 2.65× slower than `tlinalg-pool` | `!` between-start range over 5% | - | - |  |  |

### svd_thin, canary-rectangular

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/4096x256/b1` | - | - |  |  | - | - |  |  | 42.0357 ± 0.0881182 (W 0.0621723) | 14.8317 ± 0.016308 (W 0.0384006) | 🔴 tlinalg-1lane 2.83× slower than `tlinalg-pool` |  | - | - |  |  |

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64</summary>

### eigh, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n16/b1024` | - | - |  |  | - | - |  |  | 17.564 ± 0.0890255 (W 0.00833002) | 2.22058 ± 0.014425 (W 0.00294723) | 🔴 tlinalg-1lane 7.91× slower than `tlinalg-pool` |  | - | - |  |  |
| `eigh/n32/b1024` | - | - |  |  | - | - |  |  | 55.83 ± 0.0912493 (W 0.0139351) | 7.04595 ± 0.0227321 (W 0.00504531) | 🔴 tlinalg-1lane 7.92× slower than `tlinalg-pool` |  | - | - |  |  |
| `eigh/n4/b1024` | - | - |  |  | - | - |  |  | 1.70217 ± 0.0140424 (W 0.00149678) | 0.219958 ± 9.19239e-05 (W 0.000863244) | 🔴 tlinalg-1lane 7.74× slower than `tlinalg-pool` |  | - | - |  |  |
| `eigh/n64/b1024` | - | - |  |  | - | - |  |  | 177.996 ± 0.125655 (W 0.0434919) | 22.5252 ± 0.0761123 (W 0.0188439) | 🔴 tlinalg-1lane 7.90× slower than `tlinalg-pool` |  | - | - |  |  |
| `eigh/n8/b1024` | - | - |  |  | - | - |  |  | 5.42415 ± 0.0164975 (W 0.00241931) | 0.690618 ± 0.00383252 (W 0.00111222) | 🔴 tlinalg-1lane 7.85× slower than `tlinalg-pool` |  | - | - |  |  |

### eigh, canary-decompose

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n512/b1` | - | - |  |  | - | - |  |  | 16.9061 ± 0.0186096 (W 0.015135) | 4.93161 ± 0.0229152 (W 0.00411933) | 🔴 tlinalg-1lane 3.43× slower than `tlinalg-pool` |  | - | - |  |  |

</details>

<details open markdown="1">
<summary><code>eigvalsh</code>: f64</summary>

### eigvalsh, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigvalsh/n16/b1024` | - | - |  |  | - | - |  |  | 10.3826 ± 0.0200083 (W 0.0102423) | 1.31649 ± 0.00497803 (W 0.00364641) | 🔴 tlinalg-1lane 7.89× slower than `tlinalg-pool` |  | - | - |  |  |
| `eigvalsh/n32/b1024` | - | - |  |  | - | - |  |  | 36.7594 ± 0.0318248 (W 0.0179878) | 4.62928 ± 0.0055416 (W 0.00466137) | 🔴 tlinalg-1lane 7.94× slower than `tlinalg-pool` |  | - | - |  |  |
| `eigvalsh/n4/b1024` | - | - |  |  | - | - |  |  | 1.25099 ± 0.00550836 (W 0.00152382) | 0.16311 ± 0.00168999 (W 0.000818992) | 🔴 tlinalg-1lane 7.67× slower than `tlinalg-pool` |  | - | - |  |  |
| `eigvalsh/n64/b1024` | - | - |  |  | - | - |  |  | 130.833 ± 0.334858 (W 0.0487522) | 16.441 ± 0.0235219 (W 0.00758782) | 🔴 tlinalg-1lane 7.96× slower than `tlinalg-pool` |  | - | - |  |  |
| `eigvalsh/n8/b1024` | - | - |  |  | - | - |  |  | 3.50611 ± 0.0215031 (W 0.0030081) | 0.44445 ± 0.00201596 (W 0.00143336) | 🔴 tlinalg-1lane 7.89× slower than `tlinalg-pool` |  | - | - |  |  |

### eigvalsh, canary-decompose

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigvalsh/n512/b1` | - | - |  |  | - | - |  |  | 12.0669 ± 0.315253 (W 0.00686904) | 7.24385 ± 0.0195218 (W 0.010559) | 🔴 tlinalg-1lane 1.67× slower than `tlinalg-pool` |  | - | - |  |  |

</details>

<details open markdown="1">
<summary><code>householder_factor</code>: f64</summary>

### householder_factor, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_factor/n16/b1024` | - | - |  |  | - | - |  |  | 2.67851 ± 0.0682697 (W 0.00303927) | 0.349584 ± 0.00505581 (W 0.00121048) | 🔴 tlinalg-1lane 7.66× slower than `tlinalg-pool` |  | - | - |  |  |
| `householder_factor/n32/b1024` | - | - |  |  | - | - |  |  | 8.8702 ± 0.14511 (W 0.00333615) | 1.14346 ± 0.00639861 (W 0.00157405) | 🔴 tlinalg-1lane 7.76× slower than `tlinalg-pool` |  | - | - |  |  |
| `householder_factor/n4/b1024` | - | - |  |  | - | - |  |  | 0.353494 ± 0.00311834 (W 0.000933216) | 0.0489335 ± 4.87904e-05 (W 0.000440332) | 🔴 tlinalg-1lane 7.22× slower than `tlinalg-pool` |  | - | - |  |  |
| `householder_factor/n64/b1024` | - | - |  |  | - | - |  |  | 29.7954 ± 0.407762 (W 0.0458831) | 3.76132 ± 0.0150472 (W 0.00675272) | 🔴 tlinalg-1lane 7.92× slower than `tlinalg-pool` |  | - | - |  |  |
| `householder_factor/n8/b1024` | - | - |  |  | - | - |  |  | 0.92799 ± 0.0392437 (W 0.00106523) | 0.121066 ± 0.00248902 (W 0.000755981) | 🔴 tlinalg-1lane 7.67× slower than `tlinalg-pool` | `!` between-start range over 5% | - | - |  |  |

### householder_factor, canary-decompose

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_factor/n512/b1` | - | - |  |  | - | - |  |  | 3.17737 ± 0.00750947 (W 0.00283053) | 1.12343 ± 0.00276408 (W 0.00216294) | 🔴 tlinalg-1lane 2.83× slower than `tlinalg-pool` |  | - | - |  |  |

### householder_factor, canary-rectangular

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_factor/4096x256/b1` | - | - |  |  | - | - |  |  | 10.1193 ± 0.0525317 (W 0.00431168) | 3.22552 ± 0.00473691 (W 0.00378854) | 🔴 tlinalg-1lane 3.14× slower than `tlinalg-pool` |  | - | - |  |  |

### householder_factor, householder-scaling

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_factor/1024x256/b1` | 2.41738 ± 0.00923481 (W 0.00326817) | - | - | `*` one row has no measurement here | 2.42338 ± 0.0190622 (W 0.00290622) | 1.26586 ± 0.00046669 (W 0.00237436) | 🔴 tlinalg-1lane 1.91× slower than `tlinalg-pool` |  | 2.41808 ± 0.00445548 (W 0.0040164) | 1.13988 ± 0.00616597 (W 0.00269358) | 🔴 tlinalg-1lane 2.12× slower than `tlinalg-pool` |  | 2.41885 ± 0.0125929 (W 0.00283466) | 1.35544 ± 0.00494975 (W 0.00388878) | 🔴 tlinalg-1lane 1.78× slower than `tlinalg-pool` |  |
| `householder_factor/1536x256/b1` | 3.71995 ± 0.000890247 (W 0.0033027) | - | - | `*` one row has no measurement here | 3.675 ± 0.0118235 (W 0.00241968) | 1.75288 ± 0.0040093 (W 0.00639548) | 🔴 tlinalg-1lane 2.10× slower than `tlinalg-pool` |  | 3.6833 ± 0.0421909 (W 0.0105928) | 1.51652 ± 0.00111016 (W 0.00414525) | 🔴 tlinalg-1lane 2.43× slower than `tlinalg-pool` |  | 3.71091 ± 0.0447655 (W 0.00166603) | 1.77731 ± 0.00086267 (W 0.00560846) | 🔴 tlinalg-1lane 2.09× slower than `tlinalg-pool` |  |
| `householder_factor/2048x256/b1` | 4.91411 ± 0.0036713 (W 0.00285347) | - | - | `*` one row has no measurement here | 4.77775 ± 0.0778136 (W 0.00605451) | 2.17693 ± 0.0032732 (W 0.00443774) | 🔴 tlinalg-1lane 2.19× slower than `tlinalg-pool` |  | 4.7082 ± 0.0097008 (W 0.004734) | 1.86593 ± 0.00479348 (W 0.0046134) | 🔴 tlinalg-1lane 2.52× slower than `tlinalg-pool` |  | 4.72109 ± 0.00527502 (W 0.00794167) | 2.28607 ± 0.0276118 (W 0.300686) | 🔴 tlinalg-1lane 2.07× slower than `tlinalg-pool` |  |
| `householder_factor/3072x256/b1` | 7.52154 ± 0.0240848 (W 0.00367398) | - | - | `*` one row has no measurement here | 7.18063 ± 0.00594818 (W 0.00476669) | 3.09596 ± 0.0111589 (W 0.0056584) | 🔴 tlinalg-1lane 2.32× slower than `tlinalg-pool` |  | 7.17193 ± 0.00294015 (W 0.017876) | 2.50828 ± 0.00736098 (W 0.00614501) | 🔴 tlinalg-1lane 2.86× slower than `tlinalg-pool` |  | 7.18494 ± 0.0115174 (W 0.00929575) | 2.86956 ± 0.00951695 (W 0.00628623) | 🔴 tlinalg-1lane 2.50× slower than `tlinalg-pool` |  |
| `householder_factor/4096x256/b1` | 10.1343 ± 0.0354133 (W 0.00196617) | - | - | `*` one row has no measurement here | 9.69535 ± 0.00143048 (W 0.00895401) | 3.98402 ± 0.0246483 (W 0.00745607) | 🔴 tlinalg-1lane 2.43× slower than `tlinalg-pool` |  | 9.68562 ± 0.00652023 (W 0.00694233) | 3.15824 ± 0.00929845 (W 0.00661294) | 🔴 tlinalg-1lane 3.07× slower than `tlinalg-pool` |  | 9.6911 ± 0.0286166 (W 0.00584896) | 3.73903 ± 0.00924118 (W 0.00784077) | 🔴 tlinalg-1lane 2.59× slower than `tlinalg-pool` |  |
| `householder_factor/512x256/b1` | 1.11552 ± 0.00354331 (W 0.00126885) | - | - | `*` one row has no measurement here | 1.06636 ± 0.00810274 (W 0.0013697) | 0.685733 ± 0.000940452 (W 0.00251589) | 🔴 tlinalg-1lane 1.56× slower than `tlinalg-pool` |  | 1.125 ± 0.00152028 (W 0.00158547) | 0.651969 ± 0.000282843 (W 0.00219702) | 🔴 tlinalg-1lane 1.73× slower than `tlinalg-pool` |  | 1.11888 ± 0.00736027 (W 0.00274564) | 0.79297 ± 0.000431335 (W 0.00348181) | 🔴 tlinalg-1lane 1.41× slower than `tlinalg-pool` |  |

Not applicable to this population's shapes and reported as skipped: `householder_factor/1024x256`, `householder_factor/1536x256`, `householder_factor/2048x256`, `householder_factor/3072x256`, `householder_factor/4096x256`, `householder_factor/512x256`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64</summary>

### householder_apply, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n16/b1024` | - | - |  |  | - | - |  |  | 1.48487 ± 0.0071842 (W 0.00117576) | 0.192114 ± 0.000410122 (W 0.000395922) | 🔴 tlinalg-1lane 7.73× slower than `tlinalg-pool` |  | - | - |  |  |
| `householder_apply/n32/b1024` | - | - |  |  | - | - |  |  | 6.13421 ± 0.058202 (W 0.00287475) | 0.770131 ± 0.004179 (W 0.00185577) | 🔴 tlinalg-1lane 7.97× slower than `tlinalg-pool` |  | - | - |  |  |
| `householder_apply/n4/b1024` | - | - |  |  | - | - |  |  | 0.156625 ± 0.00108894 (W 0.000154015) | 0.02435 ± 4.24264e-05 (W 9.0011e-05) | 🔴 tlinalg-1lane 6.43× slower than `tlinalg-pool` |  | - | - |  |  |
| `householder_apply/n64/b1024` | - | - |  |  | - | - |  |  | 31.9403 ± 0.168412 (W 0.0739443) | 4.16827 ± 0.0245833 (W 0.00652753) | 🔴 tlinalg-1lane 7.66× slower than `tlinalg-pool` |  | - | - |  |  |
| `householder_apply/n8/b1024` | - | - |  |  | - | - |  |  | 0.444406 ± 0.00589727 (W 0.00133128) | 0.060533 ± 0.000629325 (W 8.89133e-05) | 🔴 tlinalg-1lane 7.34× slower than `tlinalg-pool` |  | - | - |  |  |

### householder_apply, canary-decompose

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n512/b1` | - | - |  |  | - | - |  |  | 4.45822 ± 0.0210704 (W 0.00457154) | 0.783791 ± 0.00113773 (W 0.00243117) | 🔴 tlinalg-1lane 5.69× slower than `tlinalg-pool` |  | - | - |  |  |

</details>

<details open markdown="1">
<summary><code>svd_full</code>: f64</summary>

### svd_full, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_full/n16/b1024` | - | - |  |  | - | - |  |  | 26.9565 ± 0.464858 (W 0.0097192) | 3.61021 ± 0.172174 (W 0.00465765) | 🔴 tlinalg-1lane 7.47× slower than `tlinalg-pool` | `!` between-start range over 5% | - | - |  |  |
| `svd_full/n32/b1024` | - | - |  |  | - | - |  |  | 104.56 ± 0.765478 (W 0.0488803) | 13.7488 ± 0.767339 (W 0.00836601) | 🔴 tlinalg-1lane 7.61× slower than `tlinalg-pool` | `!` between-start range over 5% | - | - |  |  |
| `svd_full/n4/b1024` | - | - |  |  | - | - |  |  | 2.60535 ± 0.000807516 (W 0.00731797) | 0.337574 ± 0.00368332 (W 0.00222997) | 🔴 tlinalg-1lane 7.72× slower than `tlinalg-pool` |  | - | - |  |  |
| `svd_full/n64/b1024` | - | - |  |  | - | - |  |  | 398.21 ± 2.02917 (W 0.596909) | 50.9251 ± 1.42443 (W 0.0163624) | 🔴 tlinalg-1lane 7.82× slower than `tlinalg-pool` |  | - | - |  |  |
| `svd_full/n8/b1024` | - | - |  |  | - | - |  |  | 7.97928 ± 0.0320185 (W 0.00192153) | 1.03919 ± 0.0321656 (W 0.00200488) | 🔴 tlinalg-1lane 7.68× slower than `tlinalg-pool` |  | - | - |  |  |

</details>

<details open markdown="1">
<summary><code>eig</code>: f64</summary>

### eig, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eig/n16/b1024` | - | - |  |  | - | - |  |  | 46.9499 ± 0.0983451 (W 0.0225955) | 5.97875 ± 0.00610799 (W 0.00780837) | 🔴 tlinalg-1lane 7.85× slower than `tlinalg-pool` |  | - | - |  |  |
| `eig/n32/b1024` | - | - |  |  | - | - |  |  | 187.283 ± 0.335973 (W 0.0415687) | 23.5792 ± 0.0819919 (W 0.00951115) | 🔴 tlinalg-1lane 7.94× slower than `tlinalg-pool` |  | - | - |  |  |
| `eig/n4/b1024` | - | - |  |  | - | - |  |  | 4.36585 ± 0.0840446 (W 0.00200186) | 0.557468 ± 0.00675216 (W 0.00192502) | 🔴 tlinalg-1lane 7.83× slower than `tlinalg-pool` |  | - | - |  |  |
| `eig/n64/b1024` | - | - |  |  | - | - |  |  | 893.43 ± 1.81944 (W 0.211328) | 115.287 ± 0.287486 (W 0.250788) | 🔴 tlinalg-1lane 7.75× slower than `tlinalg-pool` |  | - | - |  |  |
| `eig/n8/b1024` | - | - |  |  | - | - |  |  | 13.7289 ± 0.0315893 (W 0.0149556) | 1.75804 ± 0.00546523 (W 0.00358102) | 🔴 tlinalg-1lane 7.81× slower than `tlinalg-pool` |  | - | - |  |  |

</details>

<details open markdown="1">
<summary><code>eigvals</code>: f64</summary>

### eigvals, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigvals/n16/b1024` | - | - |  |  | - | - |  |  | 31.5638 ± 0.114133 (W 0.0135315) | 3.99686 ± 0.0180885 (W 0.00329928) | 🔴 tlinalg-1lane 7.90× slower than `tlinalg-pool` |  | - | - |  |  |
| `eigvals/n32/b1024` | - | - |  |  | - | - |  |  | 131.791 ± 0.192444 (W 0.0267783) | 16.6315 ± 0.0807756 (W 0.0147816) | 🔴 tlinalg-1lane 7.92× slower than `tlinalg-pool` |  | - | - |  |  |
| `eigvals/n4/b1024` | - | - |  |  | - | - |  |  | 2.15879 ± 0.0329293 (W 0.00182199) | 0.277871 ± 0.00277115 (W 0.00114633) | 🔴 tlinalg-1lane 7.77× slower than `tlinalg-pool` |  | - | - |  |  |
| `eigvals/n64/b1024` | - | - |  |  | - | - |  |  | 592.024 ± 1.83587 (W 0.176182) | 74.5771 ± 0.214899 (W 0.0403171) | 🔴 tlinalg-1lane 7.94× slower than `tlinalg-pool` |  | - | - |  |  |
| `eigvals/n8/b1024` | - | - |  |  | - | - |  |  | 8.25628 ± 0.0752574 (W 0.00926027) | 1.06028 ± 0.00301298 (W 0.000789146) | 🔴 tlinalg-1lane 7.79× slower than `tlinalg-pool` |  | - | - |  |  |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64</summary>

### full_piv_lu, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n16/b1024` | - | - |  |  | - | - |  |  | 2.84653 ± 0.0269174 (W 0.00452856) | 0.388277 ± 0.000495682 (W 0.0019163) | 🔴 tlinalg-1lane 7.33× slower than `tlinalg-pool` |  | - | - |  |  |
| `full_piv_lu/n32/b1024` | - | - |  |  | - | - |  |  | 11.3322 ± 0.0349686 (W 0.0198491) | 1.465 ± 0.0224146 (W 0.00453808) | 🔴 tlinalg-1lane 7.74× slower than `tlinalg-pool` |  | - | - |  |  |
| `full_piv_lu/n4/b1024` | - | - |  |  | - | - |  |  | 0.394423 ± 0.0101901 (W 0.00158775) | 0.397262 ± 0.00153442 (W 0.00198841) | · |  | - | - |  |  |
| `full_piv_lu/n64/b1024` | - | - |  |  | - | - |  |  | 47.1477 ± 0.439658 (W 0.0660992) | 6.48457 ± 0.0030243 (W 0.0440247) | 🔴 tlinalg-1lane 7.27× slower than `tlinalg-pool` |  | - | - |  |  |
| `full_piv_lu/n8/b1024` | - | - |  |  | - | - |  |  | 0.997358 ± 0.0164473 (W 0.00393555) | 0.139401 ± 0.00033234 (W 0.00116889) | 🔴 tlinalg-1lane 7.15× slower than `tlinalg-pool` |  | - | - |  |  |

</details>

<details open markdown="1">
<summary><code>full_piv_lu_solve</code>: f64</summary>

### full_piv_lu_solve, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu_solve/n16/b1024` | - | - |  |  | - | - |  |  | 2.85981 ± 0.0609073 (W 0.0105756) | 0.379523 ± 0.00488611 (W 0.00301852) | 🔴 tlinalg-1lane 7.54× slower than `tlinalg-pool` |  | - | - |  |  |
| `full_piv_lu_solve/n32/b1024` | - | - |  |  | - | - |  |  | 9.13138 ± 0.088715 (W 0.0165926) | 1.18129 ± 0.00245366 (W 0.00428439) | 🔴 tlinalg-1lane 7.73× slower than `tlinalg-pool` |  | - | - |  |  |
| `full_piv_lu_solve/n4/b1024` | - | - |  |  | - | - |  |  | 0.474136 ± 0.0135616 (W 0.00226761) | 0.066883 ± 0.00221324 (W 0.000616966) | 🔴 tlinalg-1lane 7.09× slower than `tlinalg-pool` |  | - | - |  |  |
| `full_piv_lu_solve/n64/b1024` | - | - |  |  | - | - |  |  | 37.065 ± 0.41031 (W 0.0201804) | 4.82911 ± 0.0114608 (W 0.014359) | 🔴 tlinalg-1lane 7.68× slower than `tlinalg-pool` |  | - | - |  |  |
| `full_piv_lu_solve/n8/b1024` | - | - |  |  | - | - |  |  | 1.11421 ± 0.0257875 (W 0.00276762) | 0.147501 ± 0.00139371 (W 0.00105668) | 🔴 tlinalg-1lane 7.55× slower than `tlinalg-pool` |  | - | - |  |  |

</details>

<details markdown="1">
<summary><code>lu_factor</code>: c64</summary>

### lu_factor, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu_factor/n16/b1024` | - | - |  |  | - | - |  |  | 1.80499 ± 0.0162988 (W 0.00650632) | 0.241082 ± 0.00127279 (W 0.0013928) | 🔴 tlinalg-1lane 7.49× slower than `tlinalg-pool` |  | - | - |  |  |
| `lu_factor/n32/b1024` | - | - |  |  | - | - |  |  | 7.30961 ± 0.105039 (W 0.0101812) | 0.943331 ± 0.00362109 (W 0.00572577) | 🔴 tlinalg-1lane 7.75× slower than `tlinalg-pool` |  | - | - |  |  |
| `lu_factor/n4/b1024` | - | - |  |  | - | - |  |  | 0.238577 ± 0.000827315 (W 0.00120546) | 0.048538 ± 0.000226274 (W 0.000471835) | 🔴 tlinalg-1lane 4.92× slower than `tlinalg-pool` |  | - | - |  |  |
| `lu_factor/n64/b1024` | - | - |  |  | - | - |  |  | 33.7806 ± 0.147168 (W 0.018226) | 4.37739 ± 0.00950139 (W 0.0171301) | 🔴 tlinalg-1lane 7.72× slower than `tlinalg-pool` |  | - | - |  |  |
| `lu_factor/n8/b1024` | - | - |  |  | - | - |  |  | 0.564142 ± 0.00972979 (W 0.00155309) | 0.0850825 ± 0.000828022 (W 0.000781052) | 🔴 tlinalg-1lane 6.63× slower than `tlinalg-pool` |  | - | - |  |  |

### lu_factor, canary-factor

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu_factor/n128/b1` | - | - |  |  | - | - |  |  | 0.134615 ± 0.000183141 (W 0.0014939) | 0.094597 ± 0.000353553 (W 0.000868758) | 🔴 tlinalg-1lane 1.42× slower than `tlinalg-pool` |  | - | - |  |  |

</details>

<details markdown="1">
<summary><code>lu_solve_prepared</code>: c64</summary>

### lu_solve_prepared, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu_solve_prepared/n16/b1024` | - | - |  |  | - | - |  |  | 0.909326 ± 0.000629325 (W 0.00149296) | 0.128426 ± 0.000212132 (W 0.000498281) | 🔴 tlinalg-1lane 7.08× slower than `tlinalg-pool` |  | - | - |  |  |
| `lu_solve_prepared/n32/b1024` | - | - |  |  | - | - |  |  | 2.66823 ± 0.0237312 (W 0.00636924) | 0.348629 ± 0.00086267 (W 0.00123343) | 🔴 tlinalg-1lane 7.65× slower than `tlinalg-pool` |  | - | - |  |  |
| `lu_solve_prepared/n4/b1024` | - | - |  |  | - | - |  |  | 0.118781 ± 6.29325e-05 (W 0.00118295) | 0.025929 ± 1.41421e-05 (W 0.000175632) | 🔴 tlinalg-1lane 4.58× slower than `tlinalg-pool` |  | - | - |  |  |
| `lu_solve_prepared/n64/b1024` | - | - |  |  | - | - |  |  | 16.9056 ± 0.295141 (W 0.0825415) | 2.30726 ± 0.0359189 (W 0.00742588) | 🔴 tlinalg-1lane 7.33× slower than `tlinalg-pool` |  | - | - |  |  |
| `lu_solve_prepared/n8/b1024` | - | - |  |  | - | - |  |  | 0.358434 ± 0.000699329 (W 0.00225083) | 0.057888 ± 0.000212132 (W 0.000262864) | 🔴 tlinalg-1lane 6.19× slower than `tlinalg-pool` |  | - | - |  |  |

### lu_solve_prepared, canary-factor

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu_solve_prepared/n128/b1` | - | - |  |  | - | - |  |  | 0.01806 ± 7.07107e-05 (W 7.61003e-05) | 0.022034 ± 0.000162635 (W 7.61923e-05) | 🔵 tlinalg-1lane 1.22× faster than `tlinalg-pool` | dispatch-dominated (row under 20 us) | - | - |  |  |

</details>

<details markdown="1">
<summary><code>lu_factor_solve</code>: c64</summary>

### lu_factor_solve, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu_factor_solve/n16/b1024` | - | - |  |  | - | - |  |  | 2.80452 ± 0.0207755 (W 0.00696731) | 0.363338 ± 0.00329512 (W 0.00192008) | 🔴 tlinalg-1lane 7.72× slower than `tlinalg-pool` |  | - | - |  |  |
| `lu_factor_solve/n32/b1024` | - | - |  |  | - | - |  |  | 9.91538 ± 0.0765245 (W 0.0575169) | 1.27673 ± 0.00660508 (W 0.00495872) | 🔴 tlinalg-1lane 7.77× slower than `tlinalg-pool` |  | - | - |  |  |
| `lu_factor_solve/n4/b1024` | - | - |  |  | - | - |  |  | 0.353589 ± 0.00127279 (W 0.00144765) | 0.059668 ± 0.00039598 (W 0.000855592) | 🔴 tlinalg-1lane 5.93× slower than `tlinalg-pool` |  | - | - |  |  |
| `lu_factor_solve/n64/b1024` | - | - |  |  | - | - |  |  | 41.9327 ± 0.31584 (W 0.0427323) | 5.35494 ± 0.0131324 (W 0.0120084) | 🔴 tlinalg-1lane 7.83× slower than `tlinalg-pool` |  | - | - |  |  |
| `lu_factor_solve/n8/b1024` | - | - |  |  | - | - |  |  | 0.927166 ± 0.00258094 (W 0.00185704) | 0.126681 ± 0.000601041 (W 0.000994344) | 🔴 tlinalg-1lane 7.32× slower than `tlinalg-pool` |  | - | - |  |  |

### lu_factor_solve, canary-factor

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu_factor_solve/n128/b1` | - | - |  |  | - | - |  |  | 0.155435 ± 0.000622254 (W 0.00111889) | 0.109952 ± 0.000260922 (W 0.000275557) | 🔴 tlinalg-1lane 1.41× slower than `tlinalg-pool` |  | - | - |  |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64</summary>

### solve, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n16/b1024` | - | - |  |  | - | - |  |  | 2.98229 ± 0.0127421 (W 0.00345373) | 0.384488 ± 0.000876812 (W 0.00216136) | 🔴 tlinalg-1lane 7.76× slower than `tlinalg-pool` |  | - | - |  |  |
| `solve/n32/b1024` | - | - |  |  | - | - |  |  | 10.3946 ± 0.0116701 (W 0.0136386) | 1.35928 ± 0.005403 (W 0.0481903) | 🔴 tlinalg-1lane 7.65× slower than `tlinalg-pool` |  | - | - |  |  |
| `solve/n4/b1024` | - | - |  |  | - | - |  |  | 0.431732 ± 0.00717643 (W 0.0024861) | 0.060008 ± 0.000820244 (W 0.000221909) | 🔴 tlinalg-1lane 7.19× slower than `tlinalg-pool` |  | - | - |  |  |
| `solve/n64/b1024` | - | - |  |  | - | - |  |  | 40.4587 ± 0.869084 (W 0.030544) | 5.31457 ± 0.0472064 (W 0.0101233) | 🔴 tlinalg-1lane 7.61× slower than `tlinalg-pool` |  | - | - |  |  |
| `solve/n8/b1024` | - | - |  |  | - | - |  |  | 1.05666 ± 0.0116963 (W 0.004369) | 0.139495 ± 7.00036e-05 (W 0.00085598) | 🔴 tlinalg-1lane 7.57× slower than `tlinalg-pool` |  | - | - |  |  |

### solve, canary-factor

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n128/b1` | - | - |  |  | - | - |  |  | 0.16371 ± 0.00255195 (W 0.00122108) | 0.13249 ± 0.000162635 (W 0.00148887) | 🔴 tlinalg-1lane 1.24× slower than `tlinalg-pool` |  | - | - |  |  |

</details>

<details markdown="1">
<summary><code>lu</code>: c64</summary>

### lu, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n16/b1024` | - | - |  |  | - | - |  |  | 2.58264 ± 0.0647271 (W 0.00628921) | 0.33694 ± 0.000891662 (W 0.00202737) | 🔴 tlinalg-1lane 7.66× slower than `tlinalg-pool` |  | - | - |  |  |
| `lu/n32/b1024` | - | - |  |  | - | - |  |  | 11.8249 ± 0.0167825 (W 0.0224425) | 1.55449 ± 0.00182363 (W 0.0107142) | 🔴 tlinalg-1lane 7.61× slower than `tlinalg-pool` |  | - | - |  |  |
| `lu/n4/b1024` | - | - |  |  | - | - |  |  | 0.362564 ± 0.00170483 (W 0.00218522) | 0.0569235 ± 0.000658316 (W 0.000655721) | 🔴 tlinalg-1lane 6.37× slower than `tlinalg-pool` |  | - | - |  |  |
| `lu/n64/b1024` | - | - |  |  | - | - |  |  | 45.8827 ± 1.17472 (W 0.170354) | 6.58596 ± 0.0358086 (W 0.0977521) | 🔴 tlinalg-1lane 6.97× slower than `tlinalg-pool` |  | - | - |  |  |
| `lu/n8/b1024` | - | - |  |  | - | - |  |  | 0.833979 ± 0.0115188 (W 0.00251112) | 0.118981 ± 0.000601041 (W 0.000810715) | 🔴 tlinalg-1lane 7.01× slower than `tlinalg-pool` |  | - | - |  |  |

### lu, canary-factor

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n128/b1` | - | - |  |  | - | - |  |  | 0.188204 ± 0.000410122 (W 0.00156479) | 0.153975 ± 0.00046669 (W 0.0011281) | 🔴 tlinalg-1lane 1.22× slower than `tlinalg-pool` |  | - | - |  |  |

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64</summary>

### cholesky, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n16/b1024` | - | - |  |  | - | - |  |  | 0.854917 ± 0.0018307 (W 0.00146823) | 0.112777 ± 8.41457e-05 (W 0.000173616) | 🔴 tlinalg-1lane 7.58× slower than `tlinalg-pool` |  | - | - |  |  |
| `cholesky/n32/b1024` | - | - |  |  | - | - |  |  | 3.90484 ± 0.115494 (W 0.00807544) | 0.493874 ± 0.00796202 (W 0.003028) | 🔴 tlinalg-1lane 7.91× slower than `tlinalg-pool` |  | - | - |  |  |
| `cholesky/n4/b1024` | - | - |  |  | - | - |  |  | 0.151286 ± 0.000424971 (W 0.000832393) | 0.023544 ± 2.12132e-05 (W 0.000183527) | 🔴 tlinalg-1lane 6.43× slower than `tlinalg-pool` |  | - | - |  |  |
| `cholesky/n64/b1024` | - | - |  |  | - | - |  |  | 20.8337 ± 0.277347 (W 0.0176216) | 3.00969 ± 0.00683631 (W 0.0507913) | 🔴 tlinalg-1lane 6.92× slower than `tlinalg-pool` |  | - | - |  |  |
| `cholesky/n8/b1024` | - | - |  |  | - | - |  |  | 0.290906 ± 0.00195869 (W 0.00116414) | 0.040519 ± 9.89949e-05 (W 0.000102456) | 🔴 tlinalg-1lane 7.18× slower than `tlinalg-pool` |  | - | - |  |  |

### cholesky, canary-factor

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | - | - |  |  | - | - |  |  | 0.0849975 ± 0.000366988 (W 0.000493259) | 0.082723 ± 0.000473762 (W 0.000658484) | · |  | - | - |  |  |

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64</summary>

### triangular_solve, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n16/b1024` | - | - |  |  | - | - |  |  | 0.680288 ± 0.000622254 (W 0.00238723) | 0.091727 ± 0.000749533 (W 0.000729477) | 🔴 tlinalg-1lane 7.42× slower than `tlinalg-pool` |  | - | - |  |  |
| `triangular_solve/n32/b1024` | - | - |  |  | - | - |  |  | 1.83695 ± 0.0156271 (W 0.00180078) | 0.228933 ± 0.000565685 (W 0.000819806) | 🔴 tlinalg-1lane 8.02× slower than `tlinalg-pool` |  | - | - |  |  |
| `triangular_solve/n4/b1024` | - | - |  |  | - | - |  |  | 0.124256 ± 0.000636396 (W 0.000927727) | 0.0202 ± 0.000113137 (W 5.68925e-05) | 🔴 tlinalg-1lane 6.15× slower than `tlinalg-pool` |  | - | - |  |  |
| `triangular_solve/n64/b1024` | - | - |  |  | - | - |  |  | 9.50207 ± 0.0685413 (W 0.26206) | 1.30665 ± 0.00185333 (W 0.00646269) | 🔴 tlinalg-1lane 7.27× slower than `tlinalg-pool` |  | - | - |  |  |
| `triangular_solve/n8/b1024` | - | - |  |  | - | - |  |  | 0.30336 ± 0.000564978 (W 0.00118127) | 0.043769 ± 0.0010748 (W 0.000986138) | 🔴 tlinalg-1lane 6.93× slower than `tlinalg-pool` |  | - | - |  |  |

### triangular_solve, canary-factor

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | - | - |  |  | - | - |  |  | 0.0110295 ± 7.14178e-05 (W 5.5369e-05) | 0.0147245 ± 3.46482e-05 (W 8.58768e-05) | 🔵 tlinalg-1lane 1.34× faster than `tlinalg-pool` | dispatch-dominated (row under 20 us) | - | - |  |  |

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64</summary>

### svd_values, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n16/b1024` | - | - |  |  | - | - |  |  | 17.1426 ± 0.15818 (W 0.0174478) | 2.15691 ± 0.017416 (W 0.00278314) | 🔴 tlinalg-1lane 7.95× slower than `tlinalg-pool` |  | - | - |  |  |
| `svd_values/n32/b1024` | - | - |  |  | - | - |  |  | 55.3934 ± 0.12006 (W 0.0168253) | 7.0096 ± 0.0247502 (W 0.0030182) | 🔴 tlinalg-1lane 7.90× slower than `tlinalg-pool` |  | - | - |  |  |
| `svd_values/n4/b1024` | - | - |  |  | - | - |  |  | 2.33853 ± 0.000784181 (W 0.00180862) | 0.299731 ± 0.000820244 (W 0.00178888) | 🔴 tlinalg-1lane 7.80× slower than `tlinalg-pool` |  | - | - |  |  |
| `svd_values/n64/b1024` | - | - |  |  | - | - |  |  | 219.496 ± 0.0486376 (W 0.0784535) | 27.5909 ± 0.038142 (W 0.0145496) | 🔴 tlinalg-1lane 7.96× slower than `tlinalg-pool` |  | - | - |  |  |
| `svd_values/n8/b1024` | - | - |  |  | - | - |  |  | 6.15769 ± 0.0568662 (W 0.00280006) | 0.778076 ± 0.00366281 (W 0.00103621) | 🔴 tlinalg-1lane 7.91× slower than `tlinalg-pool` |  | - | - |  |  |

### svd_values, canary-factor

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | - | - |  |  | - | - |  |  | 1.058 ± 0.00415779 (W 0.0105025) | 1.06709 ± 0.0082583 (W 0.0105195) | · |  | - | - |  |  |

</details>

<details markdown="1">
<summary><code>qr</code>: c64</summary>

### qr, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n16/b1024` | - | - |  |  | - | - |  |  | 5.55745 ± 0.0481335 (W 0.00914939) | 0.737617 ± 0.00243245 (W 0.00295109) | 🔴 tlinalg-1lane 7.53× slower than `tlinalg-pool` |  | - | - |  |  |
| `qr/n32/b1024` | - | - |  |  | - | - |  |  | 25.9011 ± 0.169227 (W 0.0100548) | 3.38688 ± 0.00299177 (W 0.00498371) | 🔴 tlinalg-1lane 7.65× slower than `tlinalg-pool` |  | - | - |  |  |
| `qr/n4/b1024` | - | - |  |  | - | - |  |  | 0.603341 ± 0.00233345 (W 0.00163711) | 0.080582 ± 6.36396e-05 (W 0.000538894) | 🔴 tlinalg-1lane 7.49× slower than `tlinalg-pool` |  | - | - |  |  |
| `qr/n64/b1024` | - | - |  |  | - | - |  |  | 142.451 ± 0.737722 (W 0.0920861) | 18.3059 ± 0.0244666 (W 0.0101372) | 🔴 tlinalg-1lane 7.78× slower than `tlinalg-pool` |  | - | - |  |  |
| `qr/n8/b1024` | - | - |  |  | - | - |  |  | 1.6557 ± 0.0119155 (W 0.00265053) | 0.221033 ± 0.000240416 (W 0.00208445) | 🔴 tlinalg-1lane 7.49× slower than `tlinalg-pool` |  | - | - |  |  |

### qr, canary-decompose

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n512/b1` | - | - |  |  | - | - |  |  | 26.5852 ± 0.0175193 (W 0.0143983) | 5.5125 ± 0.0117585 (W 0.00564152) | 🔴 tlinalg-1lane 4.82× slower than `tlinalg-pool` |  | - | - |  |  |

### qr, canary-rectangular

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/4096x256/b1` | - | - |  |  | - | - |  |  | 88.7216 ± 0.242534 (W 0.0506952) | 21.0665 ± 0.0338386 (W 0.0303528) | 🔴 tlinalg-1lane 4.21× slower than `tlinalg-pool` |  | - | - |  |  |

</details>

<details markdown="1">
<summary><code>rank_revealing_qr</code>: c64</summary>

### rank_revealing_qr, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `rank_revealing_qr/n16/b1024` | - | - |  |  | - | - |  |  | 7.81237 ± 0.00355392 (W 0.00455091) | 0.992993 ± 0.000531037 (W 0.00234913) | 🔴 tlinalg-1lane 7.87× slower than `tlinalg-pool` |  | - | - |  |  |
| `rank_revealing_qr/n32/b1024` | - | - |  |  | - | - |  |  | 35.6825 ± 0.206104 (W 0.0347907) | 4.56031 ± 0.0224485 (W 0.0136917) | 🔴 tlinalg-1lane 7.82× slower than `tlinalg-pool` |  | - | - |  |  |
| `rank_revealing_qr/n4/b1024` | - | - |  |  | - | - |  |  | 1.08836 ± 0.00646154 (W 0.00333278) | 0.142465 ± 2.82843e-05 (W 0.000370369) | 🔴 tlinalg-1lane 7.64× slower than `tlinalg-pool` |  | - | - |  |  |
| `rank_revealing_qr/n64/b1024` | - | - |  |  | - | - |  |  | 177.919 ± 1.31654 (W 0.122974) | 22.4932 ± 0.0951879 (W 0.0209085) | 🔴 tlinalg-1lane 7.91× slower than `tlinalg-pool` |  | - | - |  |  |
| `rank_revealing_qr/n8/b1024` | - | - |  |  | - | - |  |  | 2.60211 ± 0.0200041 (W 0.00406867) | 0.332564 ± 0.00130744 (W 0.0014274) | 🔴 tlinalg-1lane 7.82× slower than `tlinalg-pool` |  | - | - |  |  |

### rank_revealing_qr, canary-decompose

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `rank_revealing_qr/n512/b1` | - | - |  |  | - | - |  |  | 41.2258 ± 0.0570154 (W 0.0182037) | 7.93346 ± 0.0473189 (W 0.00990727) | 🔴 tlinalg-1lane 5.20× slower than `tlinalg-pool` |  | - | - |  |  |

### rank_revealing_qr, canary-rectangular

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `rank_revealing_qr/4096x256/b1` | - | - |  |  | - | - |  |  | 133.635 ± 0.427708 (W 0.0543468) | 25.2597 ± 0.0296002 (W 0.013657) | 🔴 tlinalg-1lane 5.29× slower than `tlinalg-pool` |  | - | - |  |  |

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64</summary>

### svd_thin, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n16/b1024` | - | - |  |  | - | - |  |  | 32.0353 ± 0.131062 (W 0.0179357) | 4.07856 ± 0.0299672 (W 0.00665131) | 🔴 tlinalg-1lane 7.85× slower than `tlinalg-pool` |  | - | - |  |  |
| `svd_thin/n32/b1024` | - | - |  |  | - | - |  |  | 141.496 ± 0.488451 (W 0.0638847) | 18.1564 ± 0.203845 (W 0.0179323) | 🔴 tlinalg-1lane 7.79× slower than `tlinalg-pool` |  | - | - |  |  |
| `svd_thin/n4/b1024` | - | - |  |  | - | - |  |  | 3.36219 ± 0.000578413 (W 0.00161111) | 0.455043 ± 0.00713754 (W 0.000912387) | 🔴 tlinalg-1lane 7.39× slower than `tlinalg-pool` |  | - | - |  |  |
| `svd_thin/n64/b1024` | - | - |  |  | - | - |  |  | 606.863 ± 2.94863 (W 0.572855) | 76.7574 ± 0.118486 (W 0.0503821) | 🔴 tlinalg-1lane 7.91× slower than `tlinalg-pool` |  | - | - |  |  |
| `svd_thin/n8/b1024` | - | - |  |  | - | - |  |  | 9.66296 ± 0.0224033 (W 0.0035319) | 1.31425 ± 0.0329448 (W 0.00202664) | 🔴 tlinalg-1lane 7.35× slower than `tlinalg-pool` |  | - | - |  |  |

### svd_thin, canary-decompose

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n512/b1` | - | - |  |  | - | - |  |  | 114.453 ± 0.26299 (W 0.502843) | 38.2909 ± 0.0116899 (W 0.217209) | 🔴 tlinalg-1lane 2.99× slower than `tlinalg-pool` |  | - | - |  |  |

### svd_thin, canary-rectangular

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/4096x256/b1` | - | - |  |  | - | - |  |  | 146.683 ± 3.26429 (W 1.08477) | 46.6825 ± 0.0181627 (W 0.0721686) | 🔴 tlinalg-1lane 3.14× slower than `tlinalg-pool` |  | - | - |  |  |

</details>

<details markdown="1">
<summary><code>eigh</code>: c64</summary>

### eigh, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n16/b1024` | - | - |  |  | - | - |  |  | 19.5622 ± 0.0695991 (W 0.00946669) | 2.46969 ± 0.00377878 (W 0.00463201) | 🔴 tlinalg-1lane 7.92× slower than `tlinalg-pool` |  | - | - |  |  |
| `eigh/n32/b1024` | - | - |  |  | - | - |  |  | 67.7096 ± 0.302372 (W 0.0212796) | 8.53738 ± 0.0255414 (W 0.0125402) | 🔴 tlinalg-1lane 7.93× slower than `tlinalg-pool` |  | - | - |  |  |
| `eigh/n4/b1024` | - | - |  |  | - | - |  |  | 1.9919 ± 0.00589656 (W 0.0010399) | 0.255908 ± 0.000206475 (W 0.000531086) | 🔴 tlinalg-1lane 7.78× slower than `tlinalg-pool` |  | - | - |  |  |
| `eigh/n64/b1024` | - | - |  |  | - | - |  |  | 263.137 ± 0.0970843 (W 0.0801573) | 33.2591 ± 0.01597 (W 0.0215568) | 🔴 tlinalg-1lane 7.91× slower than `tlinalg-pool` |  | - | - |  |  |
| `eigh/n8/b1024` | - | - |  |  | - | - |  |  | 6.02995 ± 0.031875 (W 0.00178642) | 0.765324 ± 9.68736e-05 (W 0.00244231) | 🔴 tlinalg-1lane 7.88× slower than `tlinalg-pool` |  | - | - |  |  |

### eigh, canary-decompose

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n512/b1` | - | - |  |  | - | - |  |  | 44.2597 ± 0.00919522 (W 0.0357986) | 9.31025 ± 0.012491 (W 0.0189164) | 🔴 tlinalg-1lane 4.75× slower than `tlinalg-pool` |  | - | - |  |  |

</details>

<details markdown="1">
<summary><code>eigvalsh</code>: c64</summary>

### eigvalsh, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigvalsh/n16/b1024` | - | - |  |  | - | - |  |  | 10.6984 ± 0.027795 (W 0.00344244) | 1.35601 ± 0.00500632 (W 0.00237494) | 🔴 tlinalg-1lane 7.89× slower than `tlinalg-pool` |  | - | - |  |  |
| `eigvalsh/n32/b1024` | - | - |  |  | - | - |  |  | 40.5577 ± 0.188529 (W 0.0224022) | 5.12828 ± 0.000622254 (W 0.00560588) | 🔴 tlinalg-1lane 7.91× slower than `tlinalg-pool` |  | - | - |  |  |
| `eigvalsh/n4/b1024` | - | - |  |  | - | - |  |  | 1.35024 ± 0.00736735 (W 0.00201589) | 0.175009 ± 0.000106066 (W 0.000995044) | 🔴 tlinalg-1lane 7.72× slower than `tlinalg-pool` |  | - | - |  |  |
| `eigvalsh/n64/b1024` | - | - |  |  | - | - |  |  | 163.229 ± 0.310175 (W 0.123971) | 20.6317 ± 0.00784959 (W 0.00522924) | 🔴 tlinalg-1lane 7.91× slower than `tlinalg-pool` |  | - | - |  |  |
| `eigvalsh/n8/b1024` | - | - |  |  | - | - |  |  | 3.7425 ± 0.0034924 (W 0.00176916) | 0.47591 ± 0.00130815 (W 0.00146454) | 🔴 tlinalg-1lane 7.86× slower than `tlinalg-pool` |  | - | - |  |  |

### eigvalsh, canary-decompose

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigvalsh/n512/b1` | - | - |  |  | - | - |  |  | 28.5267 ± 0.0682945 (W 0.0109031) | 9.86774 ± 0.00261912 (W 0.00692673) | 🔴 tlinalg-1lane 2.89× slower than `tlinalg-pool` |  | - | - |  |  |

</details>

<details markdown="1">
<summary><code>householder_factor</code>: c64</summary>

### householder_factor, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_factor/n16/b1024` | - | - |  |  | - | - |  |  | 3.20827 ± 0.0988302 (W 0.00207581) | 0.408867 ± 0.00501975 (W 0.00109717) | 🔴 tlinalg-1lane 7.85× slower than `tlinalg-pool` |  | - | - |  |  |
| `householder_factor/n32/b1024` | - | - |  |  | - | - |  |  | 12.8466 ± 0.323392 (W 0.0112992) | 1.60868 ± 0.0237857 (W 0.00387573) | 🔴 tlinalg-1lane 7.99× slower than `tlinalg-pool` |  | - | - |  |  |
| `householder_factor/n4/b1024` | - | - |  |  | - | - |  |  | 0.426217 ± 0.0011738 (W 0.00145021) | 0.057983 ± 0.000190919 (W 0.000527155) | 🔴 tlinalg-1lane 7.35× slower than `tlinalg-pool` |  | - | - |  |  |
| `householder_factor/n64/b1024` | - | - |  |  | - | - |  |  | 64.0206 ± 0.111217 (W 0.034816) | 8.13053 ± 0.00950988 (W 0.00609762) | 🔴 tlinalg-1lane 7.87× slower than `tlinalg-pool` |  | - | - |  |  |
| `householder_factor/n8/b1024` | - | - |  |  | - | - |  |  | 1.07917 ± 0.00311198 (W 0.0019995) | 0.140195 ± 0 (W 0.000788137) | 🔴 tlinalg-1lane 7.70× slower than `tlinalg-pool` |  | - | - |  |  |

### householder_factor, canary-decompose

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_factor/n512/b1` | - | - |  |  | - | - |  |  | 10.6903 ± 0.0615968 (W 0.00246011) | 2.60289 ± 0.00835235 (W 0.00374536) | 🔴 tlinalg-1lane 4.11× slower than `tlinalg-pool` |  | - | - |  |  |

### householder_factor, canary-rectangular

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_factor/4096x256/b1` | - | - |  |  | - | - |  |  | 32.4754 ± 0.161569 (W 0.0378764) | 7.39682 ± 0.00668711 (W 0.0166513) | 🔴 tlinalg-1lane 4.39× slower than `tlinalg-pool` |  | - | - |  |  |

### householder_factor, householder-scaling

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_factor/1024x256/b1` | 7.66741 ± 0.00117521 (W 0.00322794) | - | - | `*` one row has no measurement here | 7.46814 ± 0.0136882 (W 0.0310238) | 2.85826 ± 0.00249609 (W 0.00414904) | 🔴 tlinalg-1lane 2.61× slower than `tlinalg-pool` |  | 7.49598 ± 0.0135623 (W 0.0233997) | 2.20127 ± 0.00686601 (W 0.00398071) | 🔴 tlinalg-1lane 3.41× slower than `tlinalg-pool` |  | 7.45828 ± 0.0438958 (W 0.00412551) | 2.51779 ± 0.0108612 (W 0.00733934) | 🔴 tlinalg-1lane 2.96× slower than `tlinalg-pool` |  |
| `householder_factor/1536x256/b1` | 11.7046 ± 0.0111249 (W 0.00539651) | - | - | `*` one row has no measurement here | 11.4416 ± 0.000195161 (W 0.00704909) | 4.14028 ± 0.00147644 (W 0.00623126) | 🔴 tlinalg-1lane 2.76× slower than `tlinalg-pool` |  | 11.4279 ± 0.0168426 (W 0.011806) | 3.03705 ± 0.0117592 (W 0.00394518) | 🔴 tlinalg-1lane 3.76× slower than `tlinalg-pool` |  | 11.4346 ± 0.0254403 (W 0.0324911) | 3.27819 ± 0.0131946 (W 0.00395023) | 🔴 tlinalg-1lane 3.49× slower than `tlinalg-pool` |  |
| `householder_factor/2048x256/b1` | 15.8919 ± 0.0625804 (W 0.0126282) | - | - | `*` one row has no measurement here | 15.5595 ± 0.0689733 (W 0.00806336) | 5.38996 ± 0.00707177 (W 0.00783535) | 🔴 tlinalg-1lane 2.89× slower than `tlinalg-pool` |  | 15.5045 ± 0.00932745 (W 0.0192693) | 3.92451 ± 0.010649 (W 0.0120052) | 🔴 tlinalg-1lane 3.95× slower than `tlinalg-pool` |  | 15.4847 ± 0.0363319 (W 0.00393567) | 4.45392 ± 0.00745998 (W 0.0120197) | 🔴 tlinalg-1lane 3.48× slower than `tlinalg-pool` |  |
| `householder_factor/3072x256/b1` | 23.9953 ± 0.067948 (W 0.0288509) | - | - | `*` one row has no measurement here | 23.376 ± 0.0563946 (W 0.012016) | 7.89611 ± 0.00973898 (W 0.0162063) | 🔴 tlinalg-1lane 2.96× slower than `tlinalg-pool` |  | 23.4338 ± 0.0138395 (W 0.0251348) | 5.54948 ± 0.00280792 (W 0.0174193) | 🔴 tlinalg-1lane 4.22× slower than `tlinalg-pool` |  | 23.3541 ± 0.033688 (W 0.00800905) | 6.2558 ± 0.0244581 (W 0.0121297) | 🔴 tlinalg-1lane 3.73× slower than `tlinalg-pool` |  |
| `householder_factor/4096x256/b1` | 32.2819 ± 0.074534 (W 0.0250134) | - | - | `*` one row has no measurement here | 31.4226 ± 0.0434149 (W 0.0186363) | 10.4376 ± 0.023966 (W 0.0132294) | 🔴 tlinalg-1lane 3.01× slower than `tlinalg-pool` |  | 31.4784 ± 0.0488936 (W 0.0138003) | 7.23099 ± 0.0170837 (W 0.0275392) | 🔴 tlinalg-1lane 4.35× slower than `tlinalg-pool` |  | 31.4553 ± 0.067091 (W 0.00913262) | 7.71294 ± 0.125478 (W 0.0336609) | 🔴 tlinalg-1lane 4.08× slower than `tlinalg-pool` |  |
| `householder_factor/512x256/b1` | 3.64566 ± 0.00463791 (W 0.0051031) | - | - | `*` one row has no measurement here | 3.6495 ± 0.0170116 (W 0.00483477) | 1.57523 ± 0.000685894 (W 0.00428242) | 🔴 tlinalg-1lane 2.32× slower than `tlinalg-pool` |  | 3.65205 ± 0.0130249 (W 0.00621849) | 1.29227 ± 0.00367696 (W 0.00291558) | 🔴 tlinalg-1lane 2.83× slower than `tlinalg-pool` |  | 3.645 ± 0.0258073 (W 0.0061379) | 1.47977 ± 0.012933 (W 0.00790664) | 🔴 tlinalg-1lane 2.46× slower than `tlinalg-pool` |  |

Not applicable to this population's shapes and reported as skipped: `householder_factor/1024x256`, `householder_factor/1536x256`, `householder_factor/2048x256`, `householder_factor/3072x256`, `householder_factor/4096x256`, `householder_factor/512x256`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64</summary>

### householder_apply, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n16/b1024` | - | - |  |  | - | - |  |  | 2.31407 ± 0.0273997 (W 0.00727895) | 0.310964 ± 0.0203003 (W 0.0015272) | 🔴 tlinalg-1lane 7.44× slower than `tlinalg-pool` | `!` between-start range over 5% | - | - |  |  |
| `householder_apply/n32/b1024` | - | - |  |  | - | - |  |  | 13.8498 ± 0.0321359 (W 0.0297745) | 1.79487 ± 0.0437183 (W 0.00326929) | 🔴 tlinalg-1lane 7.72× slower than `tlinalg-pool` |  | - | - |  |  |
| `householder_apply/n4/b1024` | - | - |  |  | - | - |  |  | 0.170629 ± 0.00170342 (W 0.00110526) | 0.026124 ± 7.77817e-05 (W 0.000130781) | 🔴 tlinalg-1lane 6.53× slower than `tlinalg-pool` |  | - | - |  |  |
| `householder_apply/n64/b1024` | - | - |  |  | - | - |  |  | 86.3415 ± 0.259507 (W 0.0666321) | 11.0615 ± 0.0222088 (W 0.00884389) | 🔴 tlinalg-1lane 7.81× slower than `tlinalg-pool` |  | - | - |  |  |
| `householder_apply/n8/b1024` | - | - |  |  | - | - |  |  | 0.559087 ± 0.000671044 (W 0.001423) | 0.077153 ± 0.00359917 (W 0.000801417) | 🔴 tlinalg-1lane 7.25× slower than `tlinalg-pool` | `!` between-start range over 5% | - | - |  |  |

### householder_apply, canary-decompose

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n512/b1` | - | - |  |  | - | - |  |  | 15.3852 ± 0.249155 (W 0.0114552) | 2.27225 ± 0.00614547 (W 0.0708014) | 🔴 tlinalg-1lane 6.77× slower than `tlinalg-pool` |  | - | - |  |  |

</details>

<details markdown="1">
<summary><code>svd_full</code>: c64</summary>

### svd_full, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_full/n16/b1024` | - | - |  |  | - | - |  |  | 32.4443 ± 0.783464 (W 0.010457) | 4.30334 ± 0.0555977 (W 0.00511433) | 🔴 tlinalg-1lane 7.54× slower than `tlinalg-pool` |  | - | - |  |  |
| `svd_full/n32/b1024` | - | - |  |  | - | - |  |  | 138.432 ± 0.897871 (W 0.0416999) | 18.5474 ± 0.636255 (W 0.0101228) | 🔴 tlinalg-1lane 7.46× slower than `tlinalg-pool` |  | - | - |  |  |
| `svd_full/n4/b1024` | - | - |  |  | - | - |  |  | 3.37578 ± 0.027399 (W 0.00201957) | 0.456421 ± 0.00458912 (W 0.00122512) | 🔴 tlinalg-1lane 7.40× slower than `tlinalg-pool` |  | - | - |  |  |
| `svd_full/n64/b1024` | - | - |  |  | - | - |  |  | 604.827 ± 0.478168 (W 0.170276) | 76.2834 ± 0.461463 (W 0.0492412) | 🔴 tlinalg-1lane 7.93× slower than `tlinalg-pool` |  | - | - |  |  |
| `svd_full/n8/b1024` | - | - |  |  | - | - |  |  | 9.63097 ± 0.00380423 (W 0.00673701) | 1.32389 ± 0.0203703 (W 0.00172181) | 🔴 tlinalg-1lane 7.27× slower than `tlinalg-pool` |  | - | - |  |  |

</details>

<details markdown="1">
<summary><code>eig</code>: c64</summary>

### eig, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eig/n16/b1024` | - | - |  |  | - | - |  |  | 87.8862 ± 0.0648686 (W 0.0376291) | 11.1608 ± 0.0230573 (W 0.0111944) | 🔴 tlinalg-1lane 7.87× slower than `tlinalg-pool` |  | - | - |  |  |
| `eig/n32/b1024` | - | - |  |  | - | - |  |  | 360.86 ± 0.708413 (W 0.118848) | 45.4977 ± 0.0248414 (W 0.0164753) | 🔴 tlinalg-1lane 7.93× slower than `tlinalg-pool` |  | - | - |  |  |
| `eig/n4/b1024` | - | - |  |  | - | - |  |  | 7.36456 ± 0.108375 (W 0.00760336) | 0.936386 ± 0.00262337 (W 0.00208942) | 🔴 tlinalg-1lane 7.86× slower than `tlinalg-pool` |  | - | - |  |  |
| `eig/n64/b1024` | - | - |  |  | - | - |  |  | 1970.75 ± 4.29289 (W 0.473457) | 250.525 ± 0.201745 (W 0.0760878) | 🔴 tlinalg-1lane 7.87× slower than `tlinalg-pool` |  | - | - |  |  |
| `eig/n8/b1024` | - | - |  |  | - | - |  |  | 24.3499 ± 0.0486525 (W 0.0161226) | 3.10678 ± 0.0165251 (W 0.00193405) | 🔴 tlinalg-1lane 7.84× slower than `tlinalg-pool` |  | - | - |  |  |

</details>

<details markdown="1">
<summary><code>eigvals</code>: c64</summary>

### eigvals, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigvals/n16/b1024` | - | - |  |  | - | - |  |  | 52.6866 ± 0.103004 (W 0.0213218) | 6.6745 ± 0.00286449 (W 0.00521123) | 🔴 tlinalg-1lane 7.89× slower than `tlinalg-pool` |  | - | - |  |  |
| `eigvals/n32/b1024` | - | - |  |  | - | - |  |  | 228.24 ± 0.11918 (W 0.0960343) | 28.8458 ± 0.000306177 (W 0.00964563) | 🔴 tlinalg-1lane 7.91× slower than `tlinalg-pool` |  | - | - |  |  |
| `eigvals/n4/b1024` | - | - |  |  | - | - |  |  | 3.55974 ± 0.0100975 (W 0.00750157) | 0.459315 ± 0.00586899 (W 0.00219947) | 🔴 tlinalg-1lane 7.75× slower than `tlinalg-pool` |  | - | - |  |  |
| `eigvals/n64/b1024` | - | - |  |  | - | - |  |  | 1137.08 ± 0.0514887 (W 0.187489) | 143.405 ± 0.075543 (W 0.036462) | 🔴 tlinalg-1lane 7.93× slower than `tlinalg-pool` |  | - | - |  |  |
| `eigvals/n8/b1024` | - | - |  |  | - | - |  |  | 13.8841 ± 0.014956 (W 0.00917447) | 1.76093 ± 0.00495682 (W 0.00305438) | 🔴 tlinalg-1lane 7.88× slower than `tlinalg-pool` |  | - | - |  |  |

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64</summary>

### full_piv_lu, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n16/b1024` | - | - |  |  | - | - |  |  | 3.63985 ± 0.100597 (W 0.00391559) | 0.48365 ± 0.00871863 (W 0.00181595) | 🔴 tlinalg-1lane 7.53× slower than `tlinalg-pool` |  | - | - |  |  |
| `full_piv_lu/n32/b1024` | - | - |  |  | - | - |  |  | 16.6197 ± 0.277946 (W 0.0128708) | 2.24103 ± 0.0145798 (W 0.0113133) | 🔴 tlinalg-1lane 7.42× slower than `tlinalg-pool` |  | - | - |  |  |
| `full_piv_lu/n4/b1024` | - | - |  |  | - | - |  |  | 0.461251 ± 0.00355604 (W 0.0069349) | 0.073128 ± 0.00106066 (W 0.000946457) | 🔴 tlinalg-1lane 6.31× slower than `tlinalg-pool` |  | - | - |  |  |
| `full_piv_lu/n64/b1024` | - | - |  |  | - | - |  |  | 79.4562 ± 0.109549 (W 0.0582591) | 10.9813 ± 0.018249 (W 0.078576) | 🔴 tlinalg-1lane 7.24× slower than `tlinalg-pool` |  | - | - |  |  |
| `full_piv_lu/n8/b1024` | - | - |  |  | - | - |  |  | 1.25281 ± 0.0433506 (W 0.00360949) | 0.172519 ± 0.00191626 (W 0.00114424) | 🔴 tlinalg-1lane 7.26× slower than `tlinalg-pool` |  | - | - |  |  |

</details>

<details markdown="1">
<summary><code>full_piv_lu_solve</code>: c64</summary>

### full_piv_lu_solve, batch-small

Threads: `1T` (CPU 8), `4T` (CPU 0-3), `8T` (CPU 0-7), `16T` (CPU 0-15)

| case | tlinalg-1lane 1T | tlinalg-pool 1T | vs `tlinalg-pool` 1T | notes 1T | tlinalg-1lane 4T | tlinalg-pool 4T | vs `tlinalg-pool` 4T | notes 4T | tlinalg-1lane 8T | tlinalg-pool 8T | vs `tlinalg-pool` 8T | notes 8T | tlinalg-1lane 16T | tlinalg-pool 16T | vs `tlinalg-pool` 16T | notes 16T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu_solve/n16/b1024` | - | - |  |  | - | - |  |  | 4.33295 ± 0.0429907 (W 0.00407047) | 0.563982 ± 0.00108894 (W 0.00114756) | 🔴 tlinalg-1lane 7.68× slower than `tlinalg-pool` |  | - | - |  |  |
| `full_piv_lu_solve/n32/b1024` | - | - |  |  | - | - |  |  | 14.9308 ± 0.642547 (W 0.00793791) | 1.92943 ± 0.0366691 (W 0.00461411) | 🔴 tlinalg-1lane 7.74× slower than `tlinalg-pool` | `!` between-start range over 5% | - | - |  |  |
| `full_piv_lu_solve/n4/b1024` | - | - |  |  | - | - |  |  | 0.687208 ± 0.00431335 (W 0.0027504) | 0.094492 ± 0.00118087 (W 0.00110169) | 🔴 tlinalg-1lane 7.27× slower than `tlinalg-pool` |  | - | - |  |  |
| `full_piv_lu_solve/n64/b1024` | - | - |  |  | - | - |  |  | 73.8285 ± 1.56667 (W 0.0245996) | 9.7947 ± 0.00043982 (W 0.0108617) | 🔴 tlinalg-1lane 7.54× slower than `tlinalg-pool` |  | - | - |  |  |
| `full_piv_lu_solve/n8/b1024` | - | - |  |  | - | - |  |  | 1.71648 ± 0.00340118 (W 0.00436335) | 0.231232 ± 0.00470933 (W 0.000998897) | 🔴 tlinalg-1lane 7.42× slower than `tlinalg-pool` |  | - | - |  |  |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- faer provider: `colmat` 0.37.0 (linked dependency of the measured provider; source registry+https://github.com/rust-lang/crates.io-index); `colmat-traits` 0.26.0 (linked dependency of the measured provider; source registry+https://github.com/rust-lang/crates.io-index)
- harness commit: `8a7a6d2090a7b06fcc1354791abf532f0a1b1b36`
- toolkit commit: `d4db467287723bd0de8e34dab96d68c92d7b14ff`
- measured binary SHA-256: `dc02ca3590dd2038001d8775a644c3ea7b6ebac556c7e25f7b4431af7a2602db`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py evo2-zen5-16c-smt-off tlinalg-scaling --aa 2 --reps 5 --prime-ms 250 --label p261-68d84a80-20261229-scaling-job9065`
- harness environment: `FBENCH_CELL_OMIT` unset, `MKL_DYNAMIC` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/tlinalg-scaling/20261229T051754Z-p261-68d84a80-20261229-scaling-job9065/`

**What was measured**

The `batched dense kernels` workload, declared in `benchmarks/suites/tlinalg-scaling.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `faer-1lane` as built in this run: `colmat` 0.37.0 (linked dependency of the measured provider; source registry+https://github.com/rust-lang/crates.io-index)
- `faer-pool` as built in this run: `colmat` 0.37.0 (linked dependency of the measured provider; source registry+https://github.com/rust-lang/crates.io-index)

**Hardware**

- CPU: `AMD Ryzen AI MAX+ 395`
- logical CPUs: `16`
- L3: `64 MiB (2 instances)`
- L3 domains: `0-7: 32 MiB shared; 8-15: 32 MiB shared`
- OS / arch: `Linux 7.0.0-44-generic` / `x86_64`
- hostname: `EVO-X2`
- CPU sets: 1T -> `8`, 4T -> `0-3`, 8T -> `0-7`, 16T -> `0-15`
- CPU allocation: **not recorded** - the CPU sets above are the declared ones, never read back from the measured process
- CPU frequency / temperature: sampled every 1 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 1T: min 2971026 kHz, mean 2975492.929 kHz, median 2974851.5 kHz; max 42.375 °C; observer `0-7`; min_freq_khz 2850000 (2 cell(s), 14 sample(s))
  - 4T: min 2000000 kHz, mean 2822852.913 kHz, median 2966974.0 kHz; max 42.25 °C; observer `8-15`; min_freq_khz 2850000 (2 cell(s), 20 sample(s))  **WARNING: run0-householder-scaling-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-householder-scaling-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - 8T: min 2000000 kHz, mean 2431489.193 kHz, median 2000000.0 kHz; max 43.5 °C; observer `8-15`; min_freq_khz 2850000 (10 cell(s), 748 sample(s))  **WARNING: run0-batch-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-canary-factor-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-canary-decompose-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-canary-rectangular-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-householder-scaling-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-batch-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-canary-factor-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-canary-decompose-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-canary-rectangular-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-householder-scaling-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - 16T: min 2000000 kHz, mean 2809771.756 kHz, median 2973195.0 kHz; max 41.375 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (2 cell(s), 20 sample(s))  **WARNING: run0-householder-scaling-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-householder-scaling-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (540 sample(s) across 14 cell(s); recorded; run kept).**
</details>
