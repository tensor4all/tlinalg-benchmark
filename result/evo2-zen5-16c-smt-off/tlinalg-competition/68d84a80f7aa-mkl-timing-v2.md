<!-- generated from data/results/evo2-zen5-16c-smt-off/tlinalg-competition/20261222T183517Z-weekly-68d84a80-20261222-competition-mkl-job1349/report.md by scripts/publish_report.py; the report below is the source of truth -->

# `tlinalg-competition` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-22T18:48:49.182928Z`
- tlinalg-rs commit: `68d84a80f7aad8f35bf326b7b29e79b778db2a58`, features `tlinalg-bench/link-mkl`
- vendor arm: `mkl` 2026.2, linked shared, kernel not reported by the vendor, openmp threading, config `Intel(R) oneAPI Math Kernel Library Version 2026.2-Product Build 20260915 for Intel(R) 64 architecture applications`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.47%, worst 20.38% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 16 of 476 engine cells exceed 5% and carry `!`; median within-process relative SD 0.22%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu_factor</code>: f64</summary>

### lu_factor, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `lu_factor/n16/b1024` | 0.135741 ± 0.000502046 (W 0.00148923) | 0.844668 ± 0.00365574 (W 0.00312233) | 🔵 tlinalg-pool 6.22× faster than `lapack-mkl` |  |
| `lu_factor/n32/b1024` | 0.415092 ± 0.00297692 (W 0.001235) | 6.57109 ± 0.0431109 (W 0.00885352) | 🔵 tlinalg-pool 15.83× faster than `lapack-mkl` |  |
| `lu_factor/n4/b1024` | 0.150956 ± 0.000424971 (W 0.00101321) | 0.12836 ± 0.0180376 (W 0.00135682) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu_factor/n64/b1024` | 1.76878 ± 0.00948937 (W 0.00595464) | 23.6786 ± 0.0627967 (W 0.0181317) | 🔵 tlinalg-pool 13.39× faster than `lapack-mkl` |  |
| `lu_factor/n8/b1024` | 0.056413 ± 0.000247487 (W 0.000482468) | 0.247092 ± 0.00384666 (W 0.00169952) | 🔵 tlinalg-pool 4.38× faster than `lapack-mkl` |  |

### lu_factor, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `lu_factor/n128/b1` | 0.047823 ± 7.77817e-05 (W 0.000246193) | 0.089317 ± 9.89949e-05 (W 0.000393884) | 🔵 tlinalg-pool 1.87× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>lu_solve_prepared</code>: f64</summary>

### lu_solve_prepared, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `lu_solve_prepared/n16/b1024` | 0.072098 ± 0.00079196 (W 0.000257036) | 0.678139 ± 0.00678823 (W 0.00121755) | 🔵 tlinalg-pool 9.41× faster than `lapack-mkl` |  |
| `lu_solve_prepared/n32/b1024` | 0.155905 ± 0.000480833 (W 0.00389101) | 2.65655 ± 0.0225419 (W 0.00345537) | 🔵 tlinalg-pool 17.04× faster than `lapack-mkl` |  |
| `lu_solve_prepared/n4/b1024` | 0.017854 ± 0.000106066 (W 0.000171938) | 0.086937 ± 9.89949e-05 (W 6.89267e-05) | 🔵 tlinalg-pool 4.87× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu_solve_prepared/n64/b1024` | 0.736262 ± 0.000304056 (W 0.00326984) | 6.12502 ± 0.0540074 (W 0.0205291) | 🔵 tlinalg-pool 8.32× faster than `lapack-mkl` |  |
| `lu_solve_prepared/n8/b1024` | 0.038063 ± 0.00111016 (W 0.000187998) | 0.403492 ± 0.00105359 (W 0.00188117) | 🔵 tlinalg-pool 10.60× faster than `lapack-mkl` |  |

### lu_solve_prepared, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `lu_solve_prepared/n128/b1` | 0.009815 ± 6.36396e-05 (W 8.05493e-05) | 0.010615 ± 7.77817e-05 (W 0.000129505) | 🔵 tlinalg-pool 1.08× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

</details>

<details open markdown="1">
<summary><code>lu_factor_solve</code>: f64</summary>

### lu_factor_solve, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `lu_factor_solve/n16/b1024` | 0.189659 ± 0.00113844 (W 0.000935673) | 1.53279 ± 0.0142128 (W 0.00298057) | 🔵 tlinalg-pool 8.08× faster than `lapack-mkl` |  |
| `lu_factor_solve/n32/b1024` | 0.546907 ± 0.000743169 (W 0.00253955) | 9.55345 ± 0.0130313 (W 0.0111128) | 🔵 tlinalg-pool 17.47× faster than `lapack-mkl` |  |
| `lu_factor_solve/n4/b1024` | 0.041849 ± 0.000311127 (W 0.000286911) | 0.186874 ± 0.00148492 (W 0.0011291) | 🔵 tlinalg-pool 4.47× faster than `lapack-mkl` |  |
| `lu_factor_solve/n64/b1024` | 2.15429 ± 0.00603798 (W 0.0100249) | 29.7449 ± 0.0195154 (W 0.0973722) | 🔵 tlinalg-pool 13.81× faster than `lapack-mkl` |  |
| `lu_factor_solve/n8/b1024` | 0.0797925 ± 0.000105359 (W 0.000945099) | 0.611715 ± 0.0096513 (W 0.0013323) | 🔵 tlinalg-pool 7.67× faster than `lapack-mkl` |  |

### lu_factor_solve, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `lu_factor_solve/n128/b1` | 0.054323 ± 0.000318198 (W 0.000288765) | 0.104627 ± 0.000438406 (W 0.00344805) | 🔵 tlinalg-pool 1.93× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64</summary>

### solve, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `solve/n16/b1024` | 0.223613 ± 0.000339411 (W 0.00148017) | 1.62956 ± 0.00567807 (W 0.0033438) | 🔵 tlinalg-pool 7.29× faster than `lapack-mkl` |  |
| `solve/n32/b1024` | 0.616331 ± 0.0010741 (W 0.00553148) | 9.66907 ± 0.054163 (W 0.0160165) | 🔵 tlinalg-pool 15.69× faster than `lapack-mkl` |  |
| `solve/n4/b1024` | 0.038159 ± 0.000268701 (W 0.000493474) | 0.233753 ± 0.00371938 (W 0.000950718) | 🔵 tlinalg-pool 6.13× faster than `lapack-mkl` |  |
| `solve/n64/b1024` | 2.14313 ± 0.00782696 (W 0.0129456) | 29.6709 ± 0.0286788 (W 0.0862679) | 🔵 tlinalg-pool 13.84× faster than `lapack-mkl` |  |
| `solve/n8/b1024` | 0.086483 ± 0.000346482 (W 0.000574013) | 0.684568 ± 0.00156978 (W 0.000756817) | 🔵 tlinalg-pool 7.92× faster than `lapack-mkl` |  |

### solve, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `solve/n128/b1` | 0.0656175 ± 0.000352846 (W 0.000824615) | 0.109992 ± 0.0011243 (W 0.000600333) | 🔵 tlinalg-pool 1.68× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>lu</code>: f64</summary>

### lu, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `lu/n16/b1024` | 0.242078 ± 0.00468741 (W 0.00102167) | 1.16062 ± 0.00404536 (W 0.00239459) | 🔵 tlinalg-pool 4.79× faster than `lapack-mkl` |  |
| `lu/n32/b1024` | 0.827254 ± 0.0198541 (W 0.00213974) | 8.50998 ± 0.0257656 (W 0.0071579) | 🔵 tlinalg-pool 10.29× faster than `lapack-mkl` |  |
| `lu/n4/b1024` | 0.202424 ± 0.00482247 (W 0.00538148) | 0.150315 ± 0.0104079 (W 0.00122916) | 🔴 tlinalg-pool 1.35× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n64/b1024` | 3.63091 ± 0.049291 (W 0.0156596) | 29.813 ± 0.126815 (W 0.0356002) | 🔵 tlinalg-pool 8.21× faster than `lapack-mkl` |  |
| `lu/n8/b1024` | 0.083882 ± 0.000855599 (W 0.000697354) | 0.402182 ± 0.0330275 (W 0.00156246) | 🔵 tlinalg-pool 4.79× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### lu, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `lu/n128/b1` | 0.106756 ± 0.000438406 (W 0.00119227) | 0.0992265 ± 0.000269408 (W 0.000728643) | 🔴 tlinalg-pool 1.08× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64</summary>

### cholesky, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `cholesky/n16/b1024` | 0.080692 ± 0.000374767 (W 7.13844e-05) | 0.697383 ± 0.000812466 (W 0.00191429) | 🔵 tlinalg-pool 8.64× faster than `lapack-mkl` |  |
| `cholesky/n32/b1024` | 0.288086 ± 0.00183141 (W 0.00128634) | 2.40479 ± 0.0227193 (W 0.00817779) | 🔵 tlinalg-pool 8.35× faster than `lapack-mkl` |  |
| `cholesky/n4/b1024` | 0.140825 ± 0.000226981 (W 0.000936716) | 0.0823925 ± 0.000260922 (W 0.000467092) | 🔴 tlinalg-pool 1.71× slower than `lapack-mkl` |  |
| `cholesky/n64/b1024` | 1.39258 ± 0.00499924 (W 0.0362961) | 11.4912 ± 0.002885 (W 0.0302434) | 🔵 tlinalg-pool 8.25× faster than `lapack-mkl` |  |
| `cholesky/n8/b1024` | 0.037863 ± 0.000346482 (W 7.98507e-05) | 0.203934 ± 0.00436992 (W 0.000900184) | 🔵 tlinalg-pool 5.39× faster than `lapack-mkl` |  |

### cholesky, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `cholesky/n128/b1` | 0.0386235 ± 0.000161927 (W 0.000168817) | 0.062368 ± 4.24264e-05 (W 0.000223778) | 🔵 tlinalg-pool 1.61× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64</summary>

### triangular_solve, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `triangular_solve/n16/b1024` | 0.0522885 ± 5.72756e-05 (W 0.000136137) | 0.361084 ± 0.0112352 (W 0.00290551) | 🔵 tlinalg-pool 6.91× faster than `lapack-mkl` |  |
| `triangular_solve/n32/b1024` | 0.109706 ± 0.0014425 (W 0.000771737) | 1.63966 ± 0.0286011 (W 0.00624717) | 🔵 tlinalg-pool 14.95× faster than `lapack-mkl` |  |
| `triangular_solve/n4/b1024` | 0.0134495 ± 0.000170413 (W 7.51047e-05) | 0.17753 ± 0.00140714 (W 0.000373488) | 🔵 tlinalg-pool 13.20× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1024` | 0.404017 ± 0.00582656 (W 0.00388504) | 3.58036 ± 0.0500823 (W 0.00568787) | 🔵 tlinalg-pool 8.86× faster than `lapack-mkl` |  |
| `triangular_solve/n8/b1024` | 0.027119 ± 0.000636396 (W 0.000122534) | 0.239108 ± 0.00700672 (W 0.0035912) | 🔵 tlinalg-pool 8.82× faster than `lapack-mkl` |  |

### triangular_solve, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00787 ± 7.07107e-05 (W 8.16021e-05) | 0.0064545 ± 0.000190212 (W 0.000205911) | 🔴 tlinalg-pool 1.22× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64</summary>

### svd_values, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `svd_values/n16/b1024` | 1.88897 ± 0.0061589 (W 0.00205202) | 12.5936 ± 0.0194377 (W 0.00711912) | 🔵 tlinalg-pool 6.67× faster than `lapack-mkl` |  |
| `svd_values/n32/b1024` | 5.7921 ± 0.00861256 (W 0.0100459) | 41.1038 ± 0.00627204 (W 0.0124935) | 🔵 tlinalg-pool 7.10× faster than `lapack-mkl` |  |
| `svd_values/n4/b1024` | 0.248817 ± 0.00109602 (W 0.00131197) | 1.88608 ± 0.000735391 (W 0.00229151) | 🔵 tlinalg-pool 7.58× faster than `lapack-mkl` |  |
| `svd_values/n64/b1024` | 19.729 ± 0.078112 (W 0.0148018) | 177.927 ± 0.425318 (W 0.0776692) | 🔵 tlinalg-pool 9.02× faster than `lapack-mkl` |  |
| `svd_values/n8/b1024` | 0.680284 ± 0.00654144 (W 0.00139109) | 4.59176 ± 0.0120413 (W 0.00431181) | 🔵 tlinalg-pool 6.75× faster than `lapack-mkl` |  |

### svd_values, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `svd_values/n128/b1` | 0.62884 ± 0.00196646 (W 0.00109345) | 0.731092 ± 0.00260852 (W 0.00149069) | 🔵 tlinalg-pool 1.16× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64</summary>

### qr, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `qr/n16/b1024` | 0.546353 ± 0.00164119 (W 0.00143353) | 3.45589 ± 0.019997 (W 0.00841709) | 🔵 tlinalg-pool 6.33× faster than `lapack-mkl` |  |
| `qr/n32/b1024` | 1.88857 ± 0.0245854 (W 0.00452676) | 13.2476 ± 0.0396949 (W 0.00980104) | 🔵 tlinalg-pool 7.01× faster than `lapack-mkl` |  |
| `qr/n4/b1024` | 0.0739125 ± 0.000812466 (W 0.000431819) | 0.449186 ± 0.00350725 (W 0.00145973) | 🔵 tlinalg-pool 6.08× faster than `lapack-mkl` |  |
| `qr/n64/b1024` | 7.5863 ± 0.0188083 (W 0.00271376) | 112.469 ± 0.208236 (W 0.0371646) | 🔵 tlinalg-pool 14.83× faster than `lapack-mkl` |  |
| `qr/n8/b1024` | 0.187454 ± 0.000678823 (W 0.000657533) | 1.08592 ± 0.0124019 (W 0.00337434) | 🔵 tlinalg-pool 5.79× faster than `lapack-mkl` |  |

### qr, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `qr/n512/b1` | 2.74158 ± 0.0410398 (W 0.0274836) | 6.45886 ± 0.0881034 (W 0.0152767) | 🔵 tlinalg-pool 2.36× faster than `lapack-mkl` |  |

### qr, canary-rectangular

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `qr/4096x256/b1` | 8.92879 ± 0.0235035 (W 0.0161168) | 11.2735 ± 0.0255824 (W 0.020226) | 🔵 tlinalg-pool 1.26× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>rank_revealing_qr</code>: f64</summary>

### rank_revealing_qr, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `rank_revealing_qr/n16/b1024` | 0.722072 ± 0.00113844 (W 0.00223216) | 5.84193 ± 0.00884591 (W 0.00846479) | 🔵 tlinalg-pool 8.09× faster than `lapack-mkl` |  |
| `rank_revealing_qr/n32/b1024` | 2.72864 ± 0.00512016 (W 0.00295517) | 20.1206 ± 0.0219903 (W 0.0183355) | 🔵 tlinalg-pool 7.37× faster than `lapack-mkl` |  |
| `rank_revealing_qr/n4/b1024` | 0.116171 ± 0.000686601 (W 0.000725633) | 0.93019 ± 0.00364796 (W 0.00358672) | 🔵 tlinalg-pool 8.01× faster than `lapack-mkl` |  |
| `rank_revealing_qr/n64/b1024` | 10.3952 ± 0.00512723 (W 0.00701084) | 134.817 ± 0.821922 (W 0.47068) | 🔵 tlinalg-pool 12.97× faster than `lapack-mkl` |  |
| `rank_revealing_qr/n8/b1024` | 0.268846 ± 0.00211425 (W 0.001152) | 2.17493 ± 0.00670337 (W 0.00531045) | 🔵 tlinalg-pool 8.09× faster than `lapack-mkl` |  |

### rank_revealing_qr, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `rank_revealing_qr/n512/b1` | 4.17013 ± 0.00576363 (W 0.0115582) | 17.4549 ± 0.383062 (W 0.193666) | 🔵 tlinalg-pool 4.19× faster than `lapack-mkl` |  |

### rank_revealing_qr, canary-rectangular

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `rank_revealing_qr/4096x256/b1` | 10.9807 ± 0.0113491 (W 0.0300364) | 34.6778 ± 2.10452 (W 0.791393) | 🔵 tlinalg-pool 3.16× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64</summary>

### svd_thin, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `svd_thin/n16/b1024` | 3.51538 ± 0.121527 (W 0.00403197) | 34.8786 ± 0.0334384 (W 0.0180842) | 🔵 tlinalg-pool 9.92× faster than `lapack-mkl` |  |
| `svd_thin/n32/b1024` | 13.6445 ± 0.718582 (W 0.0111364) | 128.92 ± 0.242163 (W 0.0955582) | 🔵 tlinalg-pool 9.45× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/n4/b1024` | 0.342619 ± 0.00113137 (W 0.0011522) | 4.07756 ± 0.00533795 (W 0.00513424) | 🔵 tlinalg-pool 11.90× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1024` | 52.1593 ± 1.84747 (W 0.0316887) | 451.57 ± 1.69353 (W 0.199913) | 🔵 tlinalg-pool 8.66× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/n8/b1024` | 1.0877 ± 0.0853874 (W 0.00226867) | 12.3994 ± 0.00181726 (W 0.00692606) | 🔵 tlinalg-pool 11.40× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### svd_thin, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `svd_thin/n512/b1` | 19.1215 ± 0.00717713 (W 0.0149071) | 37.7994 ± 2.4501 (W 0.234961) | 🔵 tlinalg-pool 1.98× faster than `lapack-mkl` | `!` between-start range over 5% |

### svd_thin, canary-rectangular

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `svd_thin/4096x256/b1` | 14.7104 ± 0.0277681 (W 0.0277106) | 21.4655 ± 0.0847793 (W 0.0269503) | 🔵 tlinalg-pool 1.46× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64</summary>

### eigh, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `eigh/n16/b1024` | 2.23586 ± 0.000912168 (W 0.00332302) | 15.6553 ± 0.00801081 (W 0.0135852) | 🔵 tlinalg-pool 7.00× faster than `lapack-mkl` |  |
| `eigh/n32/b1024` | 7.05407 ± 0.00839336 (W 0.00572657) | 64.9505 ± 0.0469144 (W 0.0255586) | 🔵 tlinalg-pool 9.21× faster than `lapack-mkl` |  |
| `eigh/n4/b1024` | 0.235893 ± 0.00250245 (W 0.00348736) | 1.9396 ± 0.00960887 (W 0.00510663) | 🔵 tlinalg-pool 8.22× faster than `lapack-mkl` |  |
| `eigh/n64/b1024` | 22.4962 ± 0.00960251 (W 0.00980283) | 176.229 ± 0.552721 (W 0.0777575) | 🔵 tlinalg-pool 7.83× faster than `lapack-mkl` |  |
| `eigh/n8/b1024` | 0.704387 ± 0.00309642 (W 0.00181206) | 5.16779 ± 0.00683772 (W 0.00432285) | 🔵 tlinalg-pool 7.34× faster than `lapack-mkl` |  |

### eigh, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `eigh/n512/b1` | 4.66679 ± 0.0381901 (W 0.00536604) | 9.69644 ± 0.0605057 (W 0.0214258) | 🔵 tlinalg-pool 2.08× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>eigvalsh</code>: f64</summary>

### eigvalsh, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `eigvalsh/n16/b1024` | 1.32331 ± 0.00462377 (W 0.00337309) | 8.46102 ± 0.00583434 (W 0.0226845) | 🔵 tlinalg-pool 6.39× faster than `lapack-mkl` |  |
| `eigvalsh/n32/b1024` | 4.64963 ± 0.0157897 (W 0.00770522) | 27.6588 ± 0.119243 (W 0.00857499) | 🔵 tlinalg-pool 5.95× faster than `lapack-mkl` |  |
| `eigvalsh/n4/b1024` | 0.17044 ± 0.00258165 (W 0.000958966) | 1.01306 ± 0.00178898 (W 0.00184872) | 🔵 tlinalg-pool 5.94× faster than `lapack-mkl` |  |
| `eigvalsh/n64/b1024` | 16.4022 ± 0.0298038 (W 0.00518101) | 107.24 ± 0.036853 (W 0.0270107) | 🔵 tlinalg-pool 6.54× faster than `lapack-mkl` |  |
| `eigvalsh/n8/b1024` | 0.454551 ± 0.00335805 (W 0.000877195) | 2.93769 ± 0.00201455 (W 0.00212065) | 🔵 tlinalg-pool 6.46× faster than `lapack-mkl` |  |

### eigvalsh, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `eigvalsh/n512/b1` | 7.25659 ± 0.0119635 (W 0.0294612) | 7.9345 ± 0.0399077 (W 0.00848374) | 🔵 tlinalg-pool 1.09× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>householder_factor</code>: f64</summary>

### householder_factor, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `householder_factor/n16/b1024` | 0.342179 ± 0.000848528 (W 0.00108907) | 1.9493 ± 0.0102099 (W 0.00156278) | 🔵 tlinalg-pool 5.70× faster than `lapack-mkl` |  |
| `householder_factor/n32/b1024` | 1.12943 ± 0.00487904 (W 0.161696) | 7.11721 ± 0.00237588 (W 0.00784335) | 🔵 tlinalg-pool 6.30× faster than `lapack-mkl` |  |
| `householder_factor/n4/b1024` | 0.0494785 ± 0.00149836 (W 0.000331517) | 0.227093 ± 0.00141421 (W 0.000796803) | 🔵 tlinalg-pool 4.59× faster than `lapack-mkl` |  |
| `householder_factor/n64/b1024` | 3.77814 ± 0.0424603 (W 0.00745279) | 38.3978 ± 0.0318467 (W 0.0150313) | 🔵 tlinalg-pool 10.16× faster than `lapack-mkl` |  |
| `householder_factor/n8/b1024` | 0.122566 ± 0.00403051 (W 0.000443941) | 0.571372 ± 0.00595313 (W 0.00137988) | 🔵 tlinalg-pool 4.66× faster than `lapack-mkl` |  |

### householder_factor, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `householder_factor/n512/b1` | 1.12547 ± 0.00224082 (W 0.00132561) | 1.35196 ± 0.00253144 (W 0.00384827) | 🔵 tlinalg-pool 1.20× faster than `lapack-mkl` |  |

### householder_factor, canary-rectangular

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `householder_factor/4096x256/b1` | 3.22114 ± 2.82843e-05 (W 0.00450616) | 3.79965 ± 0.00871792 (W 0.0224528) | 🔵 tlinalg-pool 1.18× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64</summary>

### householder_apply, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `householder_apply/n16/b1024` | 0.190669 ± 0.000813173 (W 0.000760165) | 1.77898 ± 0.00482318 (W 0.00893414) | 🔵 tlinalg-pool 9.33× faster than `lapack-mkl` |  |
| `householder_apply/n32/b1024` | 0.751861 ± 0.00692187 (W 0.00142519) | 8.34581 ± 0.1094 (W 0.0379642) | 🔵 tlinalg-pool 11.10× faster than `lapack-mkl` |  |
| `householder_apply/n4/b1024` | 0.024274 ± 2.12132e-05 (W 0.000169156) | 0.211579 ± 2.05061e-05 (W 0.000978865) | 🔵 tlinalg-pool 8.72× faster than `lapack-mkl` |  |
| `householder_apply/n64/b1024` | 4.08485 ± 0.0153647 (W 0.0105122) | 22.3747 ± 0.0249892 (W 0.0366158) | 🔵 tlinalg-pool 5.48× faster than `lapack-mkl` |  |
| `householder_apply/n8/b1024` | 0.060743 ± 0.000784889 (W 0.000119214) | 0.541027 ± 0.010613 (W 0.00308102) | 🔵 tlinalg-pool 8.91× faster than `lapack-mkl` |  |

### householder_apply, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `householder_apply/n512/b1` | 0.774431 ± 0.00335805 (W 0.00203738) | 2.07127 ± 0.012013 (W 0.00781666) | 🔵 tlinalg-pool 2.67× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>svd_full</code>: f64</summary>

### svd_full, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `svd_full/n16/b1024` | 3.42715 ± 0.0641035 (W 0.00688665) | 34.9087 ± 0.011243 (W 0.0334314) | 🔵 tlinalg-pool 10.19× faster than `lapack-mkl` |  |
| `svd_full/n32/b1024` | 13.4569 ± 0.115743 (W 0.00879514) | 128.813 ± 0.139374 (W 0.0457091) | 🔵 tlinalg-pool 9.57× faster than `lapack-mkl` |  |
| `svd_full/n4/b1024` | 0.345184 ± 0.000417193 (W 0.0011483) | 4.09781 ± 0.00675994 (W 0.00527325) | 🔵 tlinalg-pool 11.87× faster than `lapack-mkl` |  |
| `svd_full/n64/b1024` | 51.4308 ± 0.626504 (W 0.0364623) | 452.297 ± 1.74625 (W 0.135247) | 🔵 tlinalg-pool 8.79× faster than `lapack-mkl` |  |
| `svd_full/n8/b1024` | 1.14271 ± 0.164694 (W 0.00572497) | 12.4521 ± 0.0200316 (W 0.00735904) | 🔵 tlinalg-pool 10.90× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details open markdown="1">
<summary><code>eig</code>: f64</summary>

### eig, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `eig/n16/b1024` | 5.9706 ± 0.00727613 (W 0.00362264) | 35.235 ± 0.0860238 (W 0.0537243) | 🔵 tlinalg-pool 5.90× faster than `lapack-mkl` |  |
| `eig/n32/b1024` | 23.5235 ± 0.00134987 (W 0.0361959) | 188.448 ± 0.0765698 (W 0.0537401) | 🔵 tlinalg-pool 8.01× faster than `lapack-mkl` |  |
| `eig/n4/b1024` | 0.559232 ± 0.000410122 (W 0.000958699) | 1.87696 ± 0.00532522 (W 0.00395181) | 🔵 tlinalg-pool 3.36× faster than `lapack-mkl` |  |
| `eig/n64/b1024` | 114.923 ± 0.0574793 (W 0.352045) | 1143.91 ± 0.262837 (W 0.242311) | 🔵 tlinalg-pool 9.95× faster than `lapack-mkl` |  |
| `eig/n8/b1024` | 1.75165 ± 0.000317491 (W 0.00468618) | 7.74165 ± 0.0308362 (W 0.0124991) | 🔵 tlinalg-pool 4.42× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>eigvals</code>: f64</summary>

### eigvals, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `eigvals/n16/b1024` | 3.99578 ± 0.00550129 (W 0.00361478) | 24.2435 ± 0.108841 (W 0.0481057) | 🔵 tlinalg-pool 6.07× faster than `lapack-mkl` |  |
| `eigvals/n32/b1024` | 16.5642 ± 0.0027365 (W 0.0107688) | 113.834 ± 0.0750778 (W 0.062087) | 🔵 tlinalg-pool 6.87× faster than `lapack-mkl` |  |
| `eigvals/n4/b1024` | 0.274336 ± 6.36396e-05 (W 0.000969515) | 1.38334 ± 0.000523259 (W 0.00169257) | 🔵 tlinalg-pool 5.04× faster than `lapack-mkl` |  |
| `eigvals/n64/b1024` | 74.7449 ± 0.532512 (W 0.0198114) | 630.314 ± 0.581786 (W 0.218859) | 🔵 tlinalg-pool 8.43× faster than `lapack-mkl` |  |
| `eigvals/n8/b1024` | 1.06524 ± 0.00113137 (W 0.00216605) | 5.93347 ± 0.0303342 (W 0.00846803) | 🔵 tlinalg-pool 5.57× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64</summary>

### full_piv_lu, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `full_piv_lu/n16/b1024` | 0.405587 ± 0.0010748 (W 0.00117) | 2.53538 ± 0.0119848 (W 0.00803062) | 🔵 tlinalg-pool 6.25× faster than `lapack-mkl` |  |
| `full_piv_lu/n32/b1024` | 1.51572 ± 0.000381838 (W 0.00372269) | 17.6534 ± 0.0118858 (W 0.00707327) | 🔵 tlinalg-pool 11.65× faster than `lapack-mkl` |  |
| `full_piv_lu/n4/b1024` | 0.394583 ± 0.0028355 (W 0.00196029) | 0.271946 ± 0.000474469 (W 0.00146853) | 🔴 tlinalg-pool 1.45× slower than `lapack-mkl` |  |
| `full_piv_lu/n64/b1024` | 6.58255 ± 0.0906624 (W 0.0300474) | 129.677 ± 0.224393 (W 0.123773) | 🔵 tlinalg-pool 19.70× faster than `lapack-mkl` |  |
| `full_piv_lu/n8/b1024` | 0.14009 ± 0.00143543 (W 0.00113191) | 0.658359 ± 0.00527502 (W 0.00214036) | 🔵 tlinalg-pool 4.70× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>full_piv_lu_solve</code>: f64</summary>

### full_piv_lu_solve, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `full_piv_lu_solve/n16/b1024` | 0.388863 ± 0.00136472 (W 0.0628083) | 3.60037 ± 0.00407223 (W 0.0295444) | 🔵 tlinalg-pool 9.26× faster than `lapack-mkl` |  |
| `full_piv_lu_solve/n32/b1024` | 1.20985 ± 0.0134845 (W 0.00451205) | 18.8147 ± 0.0219408 (W 0.0260973) | 🔵 tlinalg-pool 15.55× faster than `lapack-mkl` |  |
| `full_piv_lu_solve/n4/b1024` | 0.0656675 ± 0.000550836 (W 0.000367333) | 0.6379 ± 0.0126431 (W 0.0038169) | 🔵 tlinalg-pool 9.71× faster than `lapack-mkl` |  |
| `full_piv_lu_solve/n64/b1024` | 4.98919 ± 0.0500907 (W 0.00753166) | 132.153 ± 0.0311834 (W 0.111945) | 🔵 tlinalg-pool 26.49× faster than `lapack-mkl` |  |
| `full_piv_lu_solve/n8/b1024` | 0.15314 ± 0.00136472 (W 0.000896563) | 1.18545 ± 0.00516895 (W 0.00169547) | 🔵 tlinalg-pool 7.74× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>lu_factor</code>: c64</summary>

### lu_factor, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `lu_factor/n16/b1024` | 0.233328 ± 0.00219981 (W 0.00106005) | 1.62613 ± 0.000635689 (W 0.00298626) | 🔵 tlinalg-pool 6.97× faster than `lapack-mkl` |  |
| `lu_factor/n32/b1024` | 0.938605 ± 0.00292106 (W 0.00403368) | 9.85629 ± 0.058016 (W 0.00555549) | 🔵 tlinalg-pool 10.50× faster than `lapack-mkl` |  |
| `lu_factor/n4/b1024` | 0.047904 ± 0.000219203 (W 0.000875375) | 0.136951 ± 0.00234052 (W 0.000551884) | 🔵 tlinalg-pool 2.86× faster than `lapack-mkl` |  |
| `lu_factor/n64/b1024` | 4.34057 ± 0.00228325 (W 0.00846593) | 53.2417 ± 0.0133572 (W 0.0922755) | 🔵 tlinalg-pool 12.27× faster than `lapack-mkl` |  |
| `lu_factor/n8/b1024` | 0.084562 ± 3.53553e-05 (W 0.00051725) | 0.404357 ± 0.00212132 (W 0.00161222) | 🔵 tlinalg-pool 4.78× faster than `lapack-mkl` |  |

### lu_factor, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `lu_factor/n128/b1` | 0.095142 ± 0.000431335 (W 0.000855339) | 0.268342 ± 0.000155563 (W 0.00112941) | 🔵 tlinalg-pool 2.82× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>lu_solve_prepared</code>: c64</summary>

### lu_solve_prepared, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `lu_solve_prepared/n16/b1024` | 0.128411 ± 0.000742462 (W 0.00105751) | 1.57998 ± 0.00118723 (W 0.0061582) | 🔵 tlinalg-pool 12.30× faster than `lapack-mkl` |  |
| `lu_solve_prepared/n32/b1024` | 0.349559 ± 0.00164049 (W 0.00154656) | 3.34743 ± 0.101353 (W 0.00645031) | 🔵 tlinalg-pool 9.58× faster than `lapack-mkl` |  |
| `lu_solve_prepared/n4/b1024` | 0.026029 ± 0.000141421 (W 0.000114008) | 0.216983 ± 9.89949e-05 (W 0.000800384) | 🔵 tlinalg-pool 8.34× faster than `lapack-mkl` |  |
| `lu_solve_prepared/n64/b1024` | 2.31384 ± 0.0186457 (W 0.00650718) | 11.0577 ± 0.0934406 (W 0.0263444) | 🔵 tlinalg-pool 4.78× faster than `lapack-mkl` |  |
| `lu_solve_prepared/n8/b1024` | 0.058273 ± 7.07107e-06 (W 0.000171987) | 0.63342 ± 0.000594677 (W 0.000978815) | 🔵 tlinalg-pool 10.87× faster than `lapack-mkl` |  |

### lu_solve_prepared, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `lu_solve_prepared/n128/b1` | 0.0219645 ± 7.77817e-06 (W 0.000130707) | 0.0163645 ± 0.000147785 (W 0.000157373) | 🔴 tlinalg-pool 1.34× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>lu_factor_solve</code>: c64</summary>

### lu_factor_solve, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `lu_factor_solve/n16/b1024` | 0.356569 ± 0.00131593 (W 0.00126216) | 3.22712 ± 0.0196993 (W 0.00236946) | 🔵 tlinalg-pool 9.05× faster than `lapack-mkl` |  |
| `lu_factor_solve/n32/b1024` | 1.26636 ± 0.0021489 (W 0.00626131) | 13.8075 ± 0.0696974 (W 0.015151) | 🔵 tlinalg-pool 10.90× faster than `lapack-mkl` |  |
| `lu_factor_solve/n4/b1024` | 0.061213 ± 0.000968736 (W 0.0155084) | 0.349399 ± 0.000537401 (W 0.00151796) | 🔵 tlinalg-pool 5.71× faster than `lapack-mkl` |  |
| `lu_factor_solve/n64/b1024` | 5.2897 ± 0.0141131 (W 0.00673642) | 61.5526 ± 0.104365 (W 0.0479544) | 🔵 tlinalg-pool 11.64× faster than `lapack-mkl` |  |
| `lu_factor_solve/n8/b1024` | 0.123766 ± 0.00019799 (W 0.0014067) | 1.01772 ± 0.00311056 (W 0.00429348) | 🔵 tlinalg-pool 8.22× faster than `lapack-mkl` |  |

### lu_factor_solve, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `lu_factor_solve/n128/b1` | 0.108981 ± 0.000629325 (W 0.000840534) | 0.286111 ± 0.000113137 (W 0.00165735) | 🔵 tlinalg-pool 2.63× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64</summary>

### solve, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `solve/n16/b1024` | 0.392713 ± 0.00180312 (W 0.00160402) | 3.50285 ± 0.0942333 (W 0.00478948) | 🔵 tlinalg-pool 8.92× faster than `lapack-mkl` |  |
| `solve/n32/b1024` | 1.36491 ± 0.00733977 (W 0.00311679) | 13.952 ± 0.00692258 (W 0.0191926) | 🔵 tlinalg-pool 10.22× faster than `lapack-mkl` |  |
| `solve/n4/b1024` | 0.063793 ± 0.000205061 (W 0.00025409) | 0.397062 ± 7.70746e-05 (W 0.00133345) | 🔵 tlinalg-pool 6.22× faster than `lapack-mkl` |  |
| `solve/n64/b1024` | 5.36238 ± 0.020562 (W 0.00590476) | 62.1266 ± 0.0501042 (W 0.0258914) | 🔵 tlinalg-pool 11.59× faster than `lapack-mkl` |  |
| `solve/n8/b1024` | 0.14389 ± 0.000445477 (W 0.000739094) | 1.09389 ± 0.00289207 (W 0.00152435) | 🔵 tlinalg-pool 7.60× faster than `lapack-mkl` |  |

### solve, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `solve/n128/b1` | 0.124086 ± 0.000989949 (W 0.000912992) | 0.297926 ± 0.000474469 (W 0.00159243) | 🔵 tlinalg-pool 2.40× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: c64</summary>

### lu, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `lu/n16/b1024` | 0.347128 ± 0.00195091 (W 0.0038303) | 2.14348 ± 0.00277893 (W 0.00391541) | 🔵 tlinalg-pool 6.17× faster than `lapack-mkl` |  |
| `lu/n32/b1024` | 1.64693 ± 0.0130108 (W 0.0117684) | 13.7794 ± 0.157793 (W 0.0366771) | 🔵 tlinalg-pool 8.37× faster than `lapack-mkl` |  |
| `lu/n4/b1024` | 0.0519385 ± 0.000241123 (W 0.00038289) | 0.195128 ± 0.00200182 (W 0.00190793) | 🔵 tlinalg-pool 3.76× faster than `lapack-mkl` |  |
| `lu/n64/b1024` | 6.92307 ± 0.0351849 (W 0.0627323) | 63.6639 ± 0.159503 (W 0.0598699) | 🔵 tlinalg-pool 9.20× faster than `lapack-mkl` |  |
| `lu/n8/b1024` | 0.108562 ± 0.00137886 (W 0.000874612) | 0.592401 ± 0.00325269 (W 0.00169559) | 🔵 tlinalg-pool 5.46× faster than `lapack-mkl` |  |

### lu, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `lu/n128/b1` | 0.161255 ± 0.000947523 (W 0.00146831) | 0.287076 ± 0.000671751 (W 0.00134763) | 🔵 tlinalg-pool 1.78× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64</summary>

### cholesky, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `cholesky/n16/b1024` | 0.111702 ± 0.000543765 (W 0.00018036) | 1.1126 ± 0.0079401 (W 0.00207834) | 🔵 tlinalg-pool 9.96× faster than `lapack-mkl` |  |
| `cholesky/n32/b1024` | 0.510369 ± 0.00456084 (W 0.0028176) | 5.78173 ± 0.00158463 (W 0.0193925) | 🔵 tlinalg-pool 11.33× faster than `lapack-mkl` |  |
| `cholesky/n4/b1024` | 0.0232845 ± 4.87904e-05 (W 0.000460835) | 0.116167 ± 0.000847821 (W 0.000448491) | 🔵 tlinalg-pool 4.99× faster than `lapack-mkl` |  |
| `cholesky/n64/b1024` | 3.02452 ± 0.0196788 (W 0.025057) | 32.605 ± 0.139217 (W 0.0250943) | 🔵 tlinalg-pool 10.78× faster than `lapack-mkl` |  |
| `cholesky/n8/b1024` | 0.041764 ± 7.77817e-05 (W 0.000169514) | 0.307671 ± 0.000352846 (W 0.00164166) | 🔵 tlinalg-pool 7.37× faster than `lapack-mkl` |  |

### cholesky, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `cholesky/n128/b1` | 0.081928 ± 8.48528e-05 (W 0.000164794) | 0.272531 ± 0.000353553 (W 0.00152664) | 🔵 tlinalg-pool 3.33× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64</summary>

### triangular_solve, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `triangular_solve/n16/b1024` | 0.092287 ± 0.000127279 (W 0.000493811) | 0.840404 ± 0.000452548 (W 0.00541741) | 🔵 tlinalg-pool 9.11× faster than `lapack-mkl` |  |
| `triangular_solve/n32/b1024` | 0.230242 ± 0.000651245 (W 0.000508045) | 1.74936 ± 0.00259508 (W 0.002518) | 🔵 tlinalg-pool 7.60× faster than `lapack-mkl` |  |
| `triangular_solve/n4/b1024` | 0.021024 ± 0.000586899 (W 0.000180066) | 0.197974 ± 0.000551543 (W 0.00116827) | 🔵 tlinalg-pool 9.42× faster than `lapack-mkl` |  |
| `triangular_solve/n64/b1024` | 1.32157 ± 0.0214458 (W 0.0101809) | 6.39246 ± 0.0240841 (W 0.0168039) | 🔵 tlinalg-pool 4.84× faster than `lapack-mkl` |  |
| `triangular_solve/n8/b1024` | 0.042888 ± 0.000325269 (W 0.000204181) | 0.399357 ± 0.000650538 (W 0.00143597) | 🔵 tlinalg-pool 9.31× faster than `lapack-mkl` |  |

### triangular_solve, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.0147045 ± 4.87904e-05 (W 8.88199e-05) | 0.0084445 ± 5.02046e-05 (W 6.19054e-05) | 🔴 tlinalg-pool 1.74× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64</summary>

### svd_values, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `svd_values/n16/b1024` | 2.15091 ± 0.00373352 (W 0.0026989) | 17.7694 ± 0.0422411 (W 0.00375251) | 🔵 tlinalg-pool 8.26× faster than `lapack-mkl` |  |
| `svd_values/n32/b1024` | 6.93358 ± 0.0175857 (W 0.00556812) | 66.024 ± 0.0196844 (W 0.0336613) | 🔵 tlinalg-pool 9.52× faster than `lapack-mkl` |  |
| `svd_values/n4/b1024` | 0.300831 ± 0.000762968 (W 0.0014277) | 2.33994 ± 0.00322441 (W 0.00655419) | 🔵 tlinalg-pool 7.78× faster than `lapack-mkl` |  |
| `svd_values/n64/b1024` | 27.3721 ± 0.0722925 (W 0.00856204) | 316.2 ± 0.161959 (W 0.0719285) | 🔵 tlinalg-pool 11.55× faster than `lapack-mkl` |  |
| `svd_values/n8/b1024` | 0.77598 ± 0.000317491 (W 0.00145882) | 5.7547 ± 0.00656902 (W 0.00470652) | 🔵 tlinalg-pool 7.42× faster than `lapack-mkl` |  |

### svd_values, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `svd_values/n128/b1` | 1.0508 ± 0.00556564 (W 0.000699437) | 1.22037 ± 0.00673943 (W 0.00169457) | 🔵 tlinalg-pool 1.16× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>qr</code>: c64</summary>

### qr, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `qr/n16/b1024` | 0.753731 ± 0.000813173 (W 0.00148103) | 6.90995 ± 0.0325467 (W 0.00662253) | 🔵 tlinalg-pool 9.17× faster than `lapack-mkl` |  |
| `qr/n32/b1024` | 3.4136 ± 0.0108322 (W 0.00470303) | 32.4481 ± 0.0350364 (W 0.0289721) | 🔵 tlinalg-pool 9.51× faster than `lapack-mkl` |  |
| `qr/n4/b1024` | 0.0785875 ± 0.000340118 (W 0.000878575) | 0.632294 ± 0.00282065 (W 0.00137968) | 🔵 tlinalg-pool 8.05× faster than `lapack-mkl` |  |
| `qr/n64/b1024` | 18.4947 ± 0.0646564 (W 0.0207734) | 183.436 ± 0.137628 (W 0.0674973) | 🔵 tlinalg-pool 9.92× faster than `lapack-mkl` |  |
| `qr/n8/b1024` | 0.223373 ± 0.002786 (W 0.0009603) | 1.77325 ± 0.00682358 (W 0.00295649) | 🔵 tlinalg-pool 7.94× faster than `lapack-mkl` |  |

### qr, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `qr/n512/b1` | 5.58076 ± 0.0236874 (W 0.0158827) | 10.7398 ± 0.0124097 (W 0.0100316) | 🔵 tlinalg-pool 1.92× faster than `lapack-mkl` |  |

### qr, canary-rectangular

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `qr/4096x256/b1` | 20.8221 ± 0.0118582 (W 0.0251332) | 24.9697 ± 0.23268 (W 0.0775927) | 🔵 tlinalg-pool 1.20× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>rank_revealing_qr</code>: c64</summary>

### rank_revealing_qr, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `rank_revealing_qr/n16/b1024` | 1.00496 ± 0.00110309 (W 0.00141374) | 10.0518 ± 0.0244793 (W 0.0147716) | 🔵 tlinalg-pool 10.00× faster than `lapack-mkl` |  |
| `rank_revealing_qr/n32/b1024` | 4.50558 ± 0.00605283 (W 0.00598306) | 45.0016 ± 0.0828984 (W 0.0664097) | 🔵 tlinalg-pool 9.99× faster than `lapack-mkl` |  |
| `rank_revealing_qr/n4/b1024` | 0.1434 ± 6.36396e-06 (W 0.00063751) | 1.25947 ± 0.0033729 (W 0.00276233) | 🔵 tlinalg-pool 8.78× faster than `lapack-mkl` |  |
| `rank_revealing_qr/n64/b1024` | 22.5615 ± 0.00876812 (W 0.0289329) | 225.768 ± 0.494381 (W 0.242405) | 🔵 tlinalg-pool 10.01× faster than `lapack-mkl` |  |
| `rank_revealing_qr/n8/b1024` | 0.335665 ± 6.36396e-06 (W 0.00145269) | 3.12746 ± 0.00730441 (W 0.00943217) | 🔵 tlinalg-pool 9.32× faster than `lapack-mkl` |  |

### rank_revealing_qr, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `rank_revealing_qr/n512/b1` | 8.00894 ± 0.0113208 (W 0.0157201) | 38.969 ± 0.099847 (W 0.0598314) | 🔵 tlinalg-pool 4.87× faster than `lapack-mkl` |  |

### rank_revealing_qr, canary-rectangular

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `rank_revealing_qr/4096x256/b1` | 25.4795 ± 0.117072 (W 0.0619539) | 94.7503 ± 0.623075 (W 0.22553) | 🔵 tlinalg-pool 3.72× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64</summary>

### svd_thin, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `svd_thin/n16/b1024` | 4.08336 ± 0.0712453 (W 0.00570589) | 44.3158 ± 0.142153 (W 0.0204335) | 🔵 tlinalg-pool 10.85× faster than `lapack-mkl` |  |
| `svd_thin/n32/b1024` | 19.5397 ± 0.0440443 (W 0.00830943) | 186.898 ± 0.40506 (W 0.12912) | 🔵 tlinalg-pool 9.56× faster than `lapack-mkl` |  |
| `svd_thin/n4/b1024` | 0.46268 ± 0.0158321 (W 0.00138574) | 4.9189 ± 0.0137667 (W 0.00901031) | 🔵 tlinalg-pool 10.63× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1024` | 76.4244 ± 0.396927 (W 0.0344402) | 673.29 ± 0.743545 (W 0.137618) | 🔵 tlinalg-pool 8.81× faster than `lapack-mkl` |  |
| `svd_thin/n8/b1024` | 1.2698 ± 0.0345761 (W 0.00261657) | 14.4854 ± 0.0149405 (W 0.0224846) | 🔵 tlinalg-pool 11.41× faster than `lapack-mkl` |  |

### svd_thin, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `svd_thin/n512/b1` | 37.3093 ± 0.097259 (W 0.16228) | 65.4936 ± 2.13485 (W 0.149406) | 🔵 tlinalg-pool 1.76× faster than `lapack-mkl` |  |

### svd_thin, canary-rectangular

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `svd_thin/4096x256/b1` | 45.7683 ± 0.0090142 (W 0.08859) | 50.9172 ± 0.733706 (W 0.341977) | 🔵 tlinalg-pool 1.11× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>eigh</code>: c64</summary>

### eigh, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `eigh/n16/b1024` | 2.49968 ± 0.0408206 (W 0.00310539) | 21.0622 ± 0.0675831 (W 0.0295308) | 🔵 tlinalg-pool 8.43× faster than `lapack-mkl` |  |
| `eigh/n32/b1024` | 8.53837 ± 0.000650538 (W 0.00833023) | 96.9848 ± 0.0304763 (W 0.0341703) | 🔵 tlinalg-pool 11.36× faster than `lapack-mkl` |  |
| `eigh/n4/b1024` | 0.262471 ± 0.00132865 (W 0.00107366) | 1.92997 ± 0.00355675 (W 0.00412533) | 🔵 tlinalg-pool 7.35× faster than `lapack-mkl` |  |
| `eigh/n64/b1024` | 33.4434 ± 0.146621 (W 0.0197394) | 509.895 ± 0.096257 (W 0.130405) | 🔵 tlinalg-pool 15.25× faster than `lapack-mkl` |  |
| `eigh/n8/b1024` | 0.77002 ± 0.000487197 (W 0.00216352) | 5.88196 ± 0.0102523 (W 0.00233659) | 🔵 tlinalg-pool 7.64× faster than `lapack-mkl` |  |

### eigh, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `eigh/n512/b1` | 8.84018 ± 0.00876812 (W 0.00854851) | 42.3701 ± 0.244949 (W 0.0290804) | 🔵 tlinalg-pool 4.79× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>eigvalsh</code>: c64</summary>

### eigvalsh, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `eigvalsh/n16/b1024` | 1.35753 ± 0.00246073 (W 0.00301688) | 11.5332 ± 0.0213461 (W 0.0101341) | 🔵 tlinalg-pool 8.50× faster than `lapack-mkl` |  |
| `eigvalsh/n32/b1024` | 5.14186 ± 0.00957281 (W 0.00435746) | 47.3332 ± 0.076598 (W 0.02122) | 🔵 tlinalg-pool 9.21× faster than `lapack-mkl` |  |
| `eigvalsh/n4/b1024` | 0.177449 ± 0.000176777 (W 0.000927922) | 1.14971 ± 0.00109531 (W 0.0017057) | 🔵 tlinalg-pool 6.48× faster than `lapack-mkl` |  |
| `eigvalsh/n64/b1024` | 20.6252 ± 0.0184336 (W 0.0177307) | 238.869 ± 0.231343 (W 0.0694263) | 🔵 tlinalg-pool 11.58× faster than `lapack-mkl` |  |
| `eigvalsh/n8/b1024` | 0.474135 ± 0.00243245 (W 0.00110567) | 3.52215 ± 0.00507703 (W 0.00268191) | 🔵 tlinalg-pool 7.43× faster than `lapack-mkl` |  |

### eigvalsh, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `eigvalsh/n512/b1` | 9.92945 ± 0.00768554 (W 0.00952013) | 16.8884 ± 0.0423826 (W 0.0131798) | 🔵 tlinalg-pool 1.70× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>householder_factor</code>: c64</summary>

### householder_factor, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `householder_factor/n16/b1024` | 0.402548 ± 0.00114622 (W 0.00107786) | 4.12995 ± 0.0114827 (W 0.00276243) | 🔵 tlinalg-pool 10.26× faster than `lapack-mkl` |  |
| `householder_factor/n32/b1024` | 1.598 ± 0.00816708 (W 0.00322699) | 17.0853 ± 0.0467164 (W 0.0119975) | 🔵 tlinalg-pool 10.69× faster than `lapack-mkl` |  |
| `householder_factor/n4/b1024` | 0.057948 ± 0.000155563 (W 0.000197108) | 0.348859 ± 0.000268701 (W 0.00146616) | 🔵 tlinalg-pool 6.02× faster than `lapack-mkl` |  |
| `householder_factor/n64/b1024` | 8.19236 ± 0.00719128 (W 0.0193356) | 103.77 ± 0.0307804 (W 0.104457) | 🔵 tlinalg-pool 12.67× faster than `lapack-mkl` |  |
| `householder_factor/n8/b1024` | 0.13916 ± 0.000686601 (W 0.000557953) | 0.978894 ± 0.00150614 (W 0.00207248) | 🔵 tlinalg-pool 7.03× faster than `lapack-mkl` |  |

### householder_factor, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `householder_factor/n512/b1` | 2.59807 ± 0.002856 (W 0.00417414) | 3.58931 ± 0.00024678 (W 0.00484787) | 🔵 tlinalg-pool 1.38× faster than `lapack-mkl` |  |

### householder_factor, canary-rectangular

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `householder_factor/4096x256/b1` | 7.41 ± 0.0215795 (W 0.00792993) | 10.6518 ± 0.0547923 (W 0.0503602) | 🔵 tlinalg-pool 1.44× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64</summary>

### householder_apply, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `householder_apply/n16/b1024` | 0.298546 ± 0.000289207 (W 0.000842119) | 3.7419 ± 0.0354388 (W 0.0192677) | 🔵 tlinalg-pool 12.53× faster than `lapack-mkl` |  |
| `householder_apply/n32/b1024` | 1.69388 ± 0.0325821 (W 0.00818652) | 25.983 ± 0.00202162 (W 0.0567598) | 🔵 tlinalg-pool 15.34× faster than `lapack-mkl` |  |
| `householder_apply/n4/b1024` | 0.0262345 ± 0.000205768 (W 0.000177659) | 0.265632 ± 0.0020796 (W 0.00320346) | 🔵 tlinalg-pool 10.13× faster than `lapack-mkl` |  |
| `householder_apply/n64/b1024` | 11.0908 ± 0.070985 (W 0.0182967) | 58.6365 ± 0.160565 (W 0.0275677) | 🔵 tlinalg-pool 5.29× faster than `lapack-mkl` |  |
| `householder_apply/n8/b1024` | 0.075283 ± 6.36396e-05 (W 0.000169106) | 0.832334 ± 0.0144243 (W 0.0092555) | 🔵 tlinalg-pool 11.06× faster than `lapack-mkl` |  |

### householder_apply, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `householder_apply/n512/b1` | 2.19257 ± 0.00949644 (W 0.00883744) | 5.52056 ± 0.0268969 (W 0.0165489) | 🔵 tlinalg-pool 2.52× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>svd_full</code>: c64</summary>

### svd_full, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `svd_full/n16/b1024` | 4.03113 ± 0.013271 (W 0.00376944) | 44.4506 ± 0.0689189 (W 0.0502115) | 🔵 tlinalg-pool 11.03× faster than `lapack-mkl` |  |
| `svd_full/n32/b1024` | 17.7411 ± 0.0827075 (W 0.0066745) | 186.992 ± 0.41976 (W 0.108282) | 🔵 tlinalg-pool 10.54× faster than `lapack-mkl` |  |
| `svd_full/n4/b1024` | 0.465166 ± 0.0178891 (W 0.00143158) | 4.92314 ± 0.0268913 (W 0.0061936) | 🔵 tlinalg-pool 10.58× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_full/n64/b1024` | 76.3415 ± 0.0483718 (W 0.0220042) | 675.29 ± 1.15427 (W 0.106396) | 🔵 tlinalg-pool 8.85× faster than `lapack-mkl` |  |
| `svd_full/n8/b1024` | 1.29922 ± 0.0805727 (W 0.00291502) | 14.4909 ± 0.0268128 (W 0.00663947) | 🔵 tlinalg-pool 11.15× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>eig</code>: c64</summary>

### eig, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `eig/n16/b1024` | 11.2233 ± 0.0816334 (W 0.00682918) | 119.673 ± 0.202799 (W 0.0748709) | 🔵 tlinalg-pool 10.66× faster than `lapack-mkl` |  |
| `eig/n32/b1024` | 45.3618 ± 0.0758924 (W 0.0126634) | 552.104 ± 1.00033 (W 0.10494) | 🔵 tlinalg-pool 12.17× faster than `lapack-mkl` |  |
| `eig/n4/b1024` | 0.944195 ± 0.0134838 (W 0.00207929) | 8.13294 ± 0.101799 (W 0.00936517) | 🔵 tlinalg-pool 8.61× faster than `lapack-mkl` |  |
| `eig/n64/b1024` | 251.311 ± 0.0775463 (W 0.366854) | 3039.33 ± 23.8027 (W 3.30059) | 🔵 tlinalg-pool 12.09× faster than `lapack-mkl` |  |
| `eig/n8/b1024` | 3.10897 ± 0.0217216 (W 0.00578907) | 28.4666 ± 0.212988 (W 0.0226162) | 🔵 tlinalg-pool 9.16× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>eigvals</code>: c64</summary>

### eigvals, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `eigvals/n16/b1024` | 6.70858 ± 0.121336 (W 0.00576139) | 83.0479 ± 0.395041 (W 0.0853476) | 🔵 tlinalg-pool 12.38× faster than `lapack-mkl` |  |
| `eigvals/n32/b1024` | 28.7466 ± 0.0935545 (W 0.00805069) | 360.996 ± 0.312 (W 0.169846) | 🔵 tlinalg-pool 12.56× faster than `lapack-mkl` |  |
| `eigvals/n4/b1024` | 0.477244 ± 0.00154079 (W 0.0010689) | 6.25451 ± 0.0200033 (W 0.0235105) | 🔵 tlinalg-pool 13.11× faster than `lapack-mkl` |  |
| `eigvals/n64/b1024` | 143.476 ± 0.119901 (W 0.0617211) | 1778.75 ± 2.20437 (W 2.38432) | 🔵 tlinalg-pool 12.40× faster than `lapack-mkl` |  |
| `eigvals/n8/b1024` | 1.76648 ± 0.000621547 (W 0.00360965) | 22.4402 ± 0.183339 (W 0.0285602) | 🔵 tlinalg-pool 12.70× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64</summary>

### full_piv_lu, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `full_piv_lu/n16/b1024` | 0.518744 ± 0.0486893 (W 0.00153504) | 3.32452 ± 0.0279866 (W 0.00539335) | 🔵 tlinalg-pool 6.41× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n32/b1024` | 2.30256 ± 0.10508 (W 0.0149116) | 18.9992 ± 0.0804094 (W 0.0208311) | 🔵 tlinalg-pool 8.25× faster than `lapack-mkl` | `!` between-start range over 5% |
| `full_piv_lu/n4/b1024` | 0.071228 ± 0.000806102 (W 0.000863838) | 0.348599 ± 0.00231931 (W 0.00153547) | 🔵 tlinalg-pool 4.89× faster than `lapack-mkl` |  |
| `full_piv_lu/n64/b1024` | 11.153 ± 0.383282 (W 0.051438) | 120.105 ± 0.621661 (W 0.250106) | 🔵 tlinalg-pool 10.77× faster than `lapack-mkl` |  |
| `full_piv_lu/n8/b1024` | 0.168934 ± 0.00477933 (W 0.0012475) | 0.868332 ± 0.00948937 (W 0.00288715) | 🔵 tlinalg-pool 5.14× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>full_piv_lu_solve</code>: c64</summary>

### full_piv_lu_solve, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `full_piv_lu_solve/n16/b1024` | 0.596081 ± 0.0318608 (W 0.00259593) | 5.65789 ± 0.00649053 (W 0.00599239) | 🔵 tlinalg-pool 9.49× faster than `lapack-mkl` | `!` between-start range over 5% |
| `full_piv_lu_solve/n32/b1024` | 2.03539 ± 0.181799 (W 0.00552767) | 23.2701 ± 0.0382955 (W 0.0165551) | 🔵 tlinalg-pool 11.43× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu_solve/n4/b1024` | 0.091222 ± 0.000360624 (W 0.000272345) | 0.975364 ± 0.0011243 (W 0.00333522) | 🔵 tlinalg-pool 10.69× faster than `lapack-mkl` |  |
| `full_piv_lu_solve/n64/b1024` | 10.0619 ± 0.454641 (W 0.00924813) | 131.671 ± 0.0145657 (W 0.453668) | 🔵 tlinalg-pool 13.09× faster than `lapack-mkl` | `!` between-start range over 5% |
| `full_piv_lu_solve/n8/b1024` | 0.226053 ± 0.005671 (W 0.00164919) | 2.07782 ± 0.00181726 (W 0.00334586) | 🔵 tlinalg-pool 9.19× faster than `lapack-mkl` |  |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- faer provider: `colmat` 0.37.0 (linked dependency of the measured provider; source registry+https://github.com/rust-lang/crates.io-index); `colmat-traits` 0.26.0 (linked dependency of the measured provider; source registry+https://github.com/rust-lang/crates.io-index)
- harness commit: `a32bc3a07a6a26a77daf1ff98e6239352728fa0c`
- toolkit commit: `5b95e98c89d13ab5e2de2727aa7e2cd5c916af78`
- measured binary SHA-256: `cbd767140f119b33940c12b68eff295ec46e84f9f99887b7ae391b92a4f668c8`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off tlinalg-competition --vendor mkl --aa 2 --reps 5 --prime-ms 250 --label weekly-68d84a80-20261222-competition-mkl-job1349`
- harness environment: `FBENCH_CELL_OMIT` unset, `MKL_DYNAMIC=FALSE`
- raw data: `data/results/evo2-zen5-16c-smt-off/tlinalg-competition/20261222T183517Z-weekly-68d84a80-20261222-competition-mkl-job1349/`

**What was measured**

The `batched dense kernels` workload, declared in `benchmarks/suites/tlinalg-competition.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `faer-pool` as built in this run: `colmat` 0.37.0 (linked dependency of the measured provider; source registry+https://github.com/rust-lang/crates.io-index)
- `lapack-mkl` as built in this run: linked shared; mkl 2026.2; kernel not reported by the vendor; openmp threading; config `Intel(R) oneAPI Math Kernel Library Version 2026.2-Product Build 20260915 for Intel(R) 64 architecture applications`

**Hardware**

- CPU: `AMD Ryzen AI MAX+ 395`
- logical CPUs: `16`
- L3: `64 MiB (2 instances)`
- L3 domains: `0-7: 32 MiB shared; 8-15: 32 MiB shared`
- OS / arch: `Linux 7.0.0-44-generic` / `x86_64`
- hostname: `EVO-X2`
- CPU sets: 8T -> `0-7`
- CPU allocation: **not recorded** - the CPU sets above are the declared ones, never read back from the measured process
- CPU frequency / temperature: sampled every 1 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 8T: min 2000000 kHz, mean 2511720.218 kHz, median 2956994.5 kHz; max 46.25 °C; observer `8-15`; min_freq_khz 2850000 (8 cell(s), 697 sample(s))  **WARNING: run0-batch-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-canary-factor-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-canary-decompose-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-canary-rectangular-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-batch-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-canary-factor-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-canary-decompose-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-canary-rectangular-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (397 sample(s) across 8 cell(s); recorded; run kept).**
</details>
