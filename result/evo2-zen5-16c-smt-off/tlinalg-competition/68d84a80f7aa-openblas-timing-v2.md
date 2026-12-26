<!-- generated from data/results/evo2-zen5-16c-smt-off/tlinalg-competition/20261222T180654Z-weekly-68d84a80-20261222-competition-openblas-job1347/report.md by scripts/publish_report.py; the report below is the source of truth -->

# `tlinalg-competition` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-22T18:20:57.111962Z`
- tlinalg-rs commit: `68d84a80f7aad8f35bf326b7b29e79b778db2a58`, features `tlinalg-bench/link-openblas-static`
- vendor arm: `openblas` 0.3.32, linked static, kernel `Cooperlake`, pthread threading, config `OpenBLAS 0.3.32 DYNAMIC_ARCH NO_AFFINITY Cooperlake MAX_THREADS=16`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.62%, worst 42.45% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 22 of 476 engine cells exceed 5% and carry `!`; median within-process relative SD 0.22%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu_factor</code>: f64</summary>

### lu_factor, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu_factor/n16/b1024` | 0.138385 ± 0.00188161 (W 0.000494444) | 1.20159 ± 0.0102955 (W 0.00356462) | 🔵 tlinalg-pool 8.68× faster than `lapack-openblas` |  |
| `lu_factor/n32/b1024` | 0.414357 ± 0.000749533 (W 0.00172024) | 4.26469 ± 0.0493836 (W 0.00465982) | 🔵 tlinalg-pool 10.29× faster than `lapack-openblas` |  |
| `lu_factor/n4/b1024` | 0.15285 ± 0.000756604 (W 0.000785471) | 0.146321 ± 0.00211496 (W 0.000934908) | · |  |
| `lu_factor/n64/b1024` | 1.75892 ± 0.00874691 (W 0.0063851) | 19.1115 ± 0.159812 (W 0.0166633) | 🔵 tlinalg-pool 10.87× faster than `lapack-openblas` |  |
| `lu_factor/n8/b1024` | 0.055848 ± 8.48528e-05 (W 0.000671678) | 0.380783 ± 0.00109602 (W 0.00192814) | 🔵 tlinalg-pool 6.82× faster than `lapack-openblas` |  |

### lu_factor, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu_factor/n128/b1` | 0.048334 ± 0.000374767 (W 0.000735656) | 0.0720925 ± 0.000106773 (W 7.08673e-05) | 🔵 tlinalg-pool 1.49× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>lu_solve_prepared</code>: f64</summary>

### lu_solve_prepared, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu_solve_prepared/n16/b1024` | 0.072413 ± 0.000233345 (W 0.000234004) | 1.03829 ± 0.00968666 (W 0.0055071) | 🔵 tlinalg-pool 14.34× faster than `lapack-openblas` |  |
| `lu_solve_prepared/n32/b1024` | 0.1585 ± 0.00092631 (W 0.000978519) | 1.51113 ± 0.0215102 (W 0.00783015) | 🔵 tlinalg-pool 9.53× faster than `lapack-openblas` |  |
| `lu_solve_prepared/n4/b1024` | 0.017834 ± 7.07107e-06 (W 9.81074e-05) | 0.676073 ± 0.00419244 (W 0.0036212) | 🔵 tlinalg-pool 37.91× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu_solve_prepared/n64/b1024` | 0.706557 ± 0.0157253 (W 0.00249209) | 4.24453 ± 0.0221317 (W 0.0157421) | 🔵 tlinalg-pool 6.01× faster than `lapack-openblas` |  |
| `lu_solve_prepared/n8/b1024` | 0.037694 ± 0.000205061 (W 0.00037432) | 0.830039 ± 0.0137525 (W 0.00321872) | 🔵 tlinalg-pool 22.02× faster than `lapack-openblas` |  |

### lu_solve_prepared, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu_solve_prepared/n128/b1` | 0.00974 ± 5.65685e-05 (W 7.89132e-05) | 0.0082795 ± 2.75772e-05 (W 7.16077e-05) | 🔴 tlinalg-pool 1.18× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |

</details>

<details open markdown="1">
<summary><code>lu_factor_solve</code>: f64</summary>

### lu_factor_solve, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu_factor_solve/n16/b1024` | 0.193749 ± 0.000657609 (W 0.000991926) | 2.60699 ± 0.0177767 (W 0.00706603) | 🔵 tlinalg-pool 13.46× faster than `lapack-openblas` |  |
| `lu_factor_solve/n32/b1024` | 0.541578 ± 0.00104015 (W 0.00149799) | 6.47308 ± 0.0427517 (W 0.00938439) | 🔵 tlinalg-pool 11.95× faster than `lapack-openblas` |  |
| `lu_factor_solve/n4/b1024` | 0.039308 ± 0.000282843 (W 0.000318994) | 0.917461 ± 0.0117097 (W 0.00598881) | 🔵 tlinalg-pool 23.34× faster than `lapack-openblas` |  |
| `lu_factor_solve/n64/b1024` | 2.10662 ± 0.00589798 (W 0.0495625) | 22.8908 ± 0.224256 (W 0.0247979) | 🔵 tlinalg-pool 10.87× faster than `lapack-openblas` |  |
| `lu_factor_solve/n8/b1024` | 0.0777775 ± 0.000607405 (W 0.00100728) | 1.35163 ± 0.00919168 (W 0.00501477) | 🔵 tlinalg-pool 17.38× faster than `lapack-openblas` |  |

### lu_factor_solve, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu_factor_solve/n128/b1` | 0.0545485 ± 7.00036e-05 (W 0.000284193) | 0.082877 ± 0.000381838 (W 0.00102075) | 🔵 tlinalg-pool 1.52× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64</summary>

### solve, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `solve/n16/b1024` | 0.214708 ± 0.00120915 (W 0.000860905) | 2.57904 ± 0.0327461 (W 0.0164152) | 🔵 tlinalg-pool 12.01× faster than `lapack-openblas` |  |
| `solve/n32/b1024` | 0.588817 ± 0.00232709 (W 0.00276351) | 6.44518 ± 0.0354593 (W 0.0101686) | 🔵 tlinalg-pool 10.95× faster than `lapack-openblas` |  |
| `solve/n4/b1024` | 0.037824 ± 0.000176777 (W 0.000448296) | 0.836828 ± 0.00676701 (W 0.00378607) | 🔵 tlinalg-pool 22.12× faster than `lapack-openblas` |  |
| `solve/n64/b1024` | 2.07129 ± 0.000608819 (W 0.00765219) | 22.5589 ± 2.54558e-05 (W 0.00792119) | 🔵 tlinalg-pool 10.89× faster than `lapack-openblas` |  |
| `solve/n8/b1024` | 0.085127 ± 0.0025173 (W 0.00047725) | 1.40849 ± 0.00237588 (W 0.00523704) | 🔵 tlinalg-pool 16.55× faster than `lapack-openblas` |  |

### solve, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `solve/n128/b1` | 0.064663 ± 9.19239e-05 (W 0.000751269) | 0.087787 ± 0.00039598 (W 0.000327161) | 🔵 tlinalg-pool 1.36× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>lu</code>: f64</summary>

### lu, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu/n16/b1024` | 0.217613 ± 0.000282843 (W 0.000971921) | 1.56868 ± 0.000296278 (W 0.0045217) | 🔵 tlinalg-pool 7.21× faster than `lapack-openblas` |  |
| `lu/n32/b1024` | 0.76818 ± 0.0115463 (W 0.00392891) | 6.13203 ± 0.0371917 (W 0.00971905) | 🔵 tlinalg-pool 7.98× faster than `lapack-openblas` |  |
| `lu/n4/b1024` | 0.203798 ± 0.00238224 (W 0.00141346) | 0.223813 ± 0.000523259 (W 0.00209419) | 🔵 tlinalg-pool 1.10× faster than `lapack-openblas` |  |
| `lu/n64/b1024` | 3.24714 ± 0.0184689 (W 0.00841382) | 24.4454 ± 0.096163 (W 0.0237995) | 🔵 tlinalg-pool 7.53× faster than `lapack-openblas` |  |
| `lu/n8/b1024` | 0.080072 ± 0.00053033 (W 0.000451391) | 0.549997 ± 0.00989313 (W 0.00400494) | 🔵 tlinalg-pool 6.87× faster than `lapack-openblas` |  |

### lu, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu/n128/b1` | 0.092892 ± 0.000629325 (W 0.00172002) | 0.081242 ± 0.000275772 (W 0.000293081) | 🔴 tlinalg-pool 1.14× slower than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64</summary>

### cholesky, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n16/b1024` | 0.077943 ± 0.000346482 (W 0.000227641) | 0.685144 ± 0.00688015 (W 0.00215902) | 🔵 tlinalg-pool 8.79× faster than `lapack-openblas` |  |
| `cholesky/n32/b1024` | 0.276451 ± 0.000678823 (W 0.00122837) | 2.20401 ± 0.0440301 (W 0.00296317) | 🔵 tlinalg-pool 7.97× faster than `lapack-openblas` |  |
| `cholesky/n4/b1024` | 0.13991 ± 0.000488611 (W 0.000503672) | 0.132775 ± 0.00122966 (W 0.000768885) | 🔴 tlinalg-pool 1.05× slower than `lapack-openblas` |  |
| `cholesky/n64/b1024` | 1.33975 ± 0.0109382 (W 0.0187769) | 10.2859 ± 0.0139017 (W 0.0201654) | 🔵 tlinalg-pool 7.68× faster than `lapack-openblas` |  |
| `cholesky/n8/b1024` | 0.036684 ± 0.000176777 (W 0.000137294) | 0.259987 ± 0.00160443 (W 0.00147212) | 🔵 tlinalg-pool 7.09× faster than `lapack-openblas` |  |

### cholesky, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n128/b1` | 0.036334 ± 0.00013435 (W 0.00484452) | 0.0430685 ± 0.000113844 (W 0.000543623) | 🔵 tlinalg-pool 1.19× faster than `lapack-openblas` (marginal: spread 0.72 of the difference) |  |

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64</summary>

### triangular_solve, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `triangular_solve/n16/b1024` | 0.051244 ± 0.00053033 (W 0.000230183) | 0.717218 ± 0.0362017 (W 0.00552182) | 🔵 tlinalg-pool 14.00× faster than `lapack-openblas` | `!` between-start range over 5% |
| `triangular_solve/n32/b1024` | 0.107802 ± 0.000275772 (W 0.000644191) | 0.979359 ± 0.0232348 (W 0.00423612) | 🔵 tlinalg-pool 9.08× faster than `lapack-openblas` |  |
| `triangular_solve/n4/b1024` | 0.0132895 ± 5.58614e-05 (W 0.000101188) | 0.429062 ± 0.00675287 (W 0.00584681) | 🔵 tlinalg-pool 32.29× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1024` | 0.390788 ± 0.00451134 (W 0.00342756) | 3.26574 ± 0.0429836 (W 0.0122531) | 🔵 tlinalg-pool 8.36× faster than `lapack-openblas` |  |
| `triangular_solve/n8/b1024` | 0.026424 ± 6.36396e-05 (W 0.000146009) | 0.597341 ± 0.0109453 (W 0.00310407) | 🔵 tlinalg-pool 22.61× faster than `lapack-openblas` |  |

### triangular_solve, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00782 ± 0.000141421 (W 6.37212e-05) | 0.004555 ± 0.000120208 (W 6.9565e-05) | 🔴 tlinalg-pool 1.72× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64</summary>

### svd_values, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `svd_values/n16/b1024` | 1.88606 ± 0.0156193 (W 0.00379993) | 15.1204 ± 0.0717763 (W 0.0254564) | 🔵 tlinalg-pool 8.02× faster than `lapack-openblas` |  |
| `svd_values/n32/b1024` | 5.73715 ± 0.000183848 (W 0.0024822) | 48.5152 ± 0.0333175 (W 0.00766919) | 🔵 tlinalg-pool 8.46× faster than `lapack-openblas` |  |
| `svd_values/n4/b1024` | 0.251947 ± 0.00211425 (W 0.00112889) | 2.03812 ± 0.0121905 (W 0.0024609) | 🔵 tlinalg-pool 8.09× faster than `lapack-openblas` |  |
| `svd_values/n64/b1024` | 20.0108 ± 0.125804 (W 0.0128792) | 175.131 ± 0.0135581 (W 0.0451901) | 🔵 tlinalg-pool 8.75× faster than `lapack-openblas` |  |
| `svd_values/n8/b1024` | 0.682988 ± 0.00438335 (W 0.00115736) | 5.26633 ± 0.00514067 (W 0.00443732) | 🔵 tlinalg-pool 7.71× faster than `lapack-openblas` |  |

### svd_values, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `svd_values/n128/b1` | 0.625396 ± 0.00195869 (W 0.00128083) | 0.872583 ± 0.000707814 (W 0.00141921) | 🔵 tlinalg-pool 1.40× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64</summary>

### qr, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `qr/n16/b1024` | 0.545652 ± 0.00750877 (W 0.00110384) | 5.20105 ± 0.0141987 (W 0.00831882) | 🔵 tlinalg-pool 9.53× faster than `lapack-openblas` |  |
| `qr/n32/b1024` | 1.86405 ± 0.000827315 (W 0.00426978) | 17.9615 ± 0.141368 (W 0.0162723) | 🔵 tlinalg-pool 9.64× faster than `lapack-openblas` |  |
| `qr/n4/b1024` | 0.0738475 ± 0.000255266 (W 0.000715682) | 0.64469 ± 0.00434164 (W 0.00129032) | 🔵 tlinalg-pool 8.73× faster than `lapack-openblas` |  |
| `qr/n64/b1024` | 7.45205 ± 0.00119572 (W 0.0104947) | 74.5751 ± 0.155677 (W 0.0361078) | 🔵 tlinalg-pool 10.01× faster than `lapack-openblas` |  |
| `qr/n8/b1024` | 0.191719 ± 0.00207182 (W 0.000491188) | 1.76717 ± 0.0138232 (W 0.00587301) | 🔵 tlinalg-pool 9.22× faster than `lapack-openblas` |  |

### qr, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `qr/n512/b1` | 2.64844 ± 0.00111794 (W 0.00460295) | 9.2882 ± 0.0182151 (W 0.0166711) | 🔵 tlinalg-pool 3.51× faster than `lapack-openblas` |  |

### qr, canary-rectangular

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `qr/4096x256/b1` | 8.90197 ± 0.00126643 (W 0.0274277) | 21.5498 ± 0.198872 (W 0.0255012) | 🔵 tlinalg-pool 2.42× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>rank_revealing_qr</code>: f64</summary>

### rank_revealing_qr, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `rank_revealing_qr/n16/b1024` | 0.731482 ± 0.0011243 (W 0.00315394) | 6.31324 ± 0.0167507 (W 0.0135961) | 🔵 tlinalg-pool 8.63× faster than `lapack-openblas` |  |
| `rank_revealing_qr/n32/b1024` | 2.70642 ± 0.0178325 (W 0.00569164) | 22.329 ± 0.0872761 (W 0.129808) | 🔵 tlinalg-pool 8.25× faster than `lapack-openblas` |  |
| `rank_revealing_qr/n4/b1024` | 0.113396 ± 9.89949e-05 (W 0.000713402) | 0.812624 ± 0.0409973 (W 0.00254971) | 🔵 tlinalg-pool 7.17× faster than `lapack-openblas` | `!` between-start range over 5% |
| `rank_revealing_qr/n64/b1024` | 10.2623 ± 0.00293379 (W 0.00437942) | 91.366 ± 0.0469377 (W 0.0633343) | 🔵 tlinalg-pool 8.90× faster than `lapack-openblas` |  |
| `rank_revealing_qr/n8/b1024` | 0.268566 ± 0.00113844 (W 0.00118435) | 2.0968 ± 0.029019 (W 0.00710837) | 🔵 tlinalg-pool 7.81× faster than `lapack-openblas` |  |

### rank_revealing_qr, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `rank_revealing_qr/n512/b1` | 4.47383 ± 0.00941796 (W 0.00661922) | 16.9752 ± 0.0236541 (W 0.0341832) | 🔵 tlinalg-pool 3.79× faster than `lapack-openblas` |  |

### rank_revealing_qr, canary-rectangular

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `rank_revealing_qr/4096x256/b1` | 11.4337 ± 0.0331704 (W 0.0205396) | 23.9687 ± 0.262326 (W 0.020321) | 🔵 tlinalg-pool 2.10× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64</summary>

### svd_thin, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `svd_thin/n16/b1024` | 3.53476 ± 0.058144 (W 0.00742307) | 37.1612 ± 0.00987121 (W 0.0187138) | 🔵 tlinalg-pool 10.51× faster than `lapack-openblas` |  |
| `svd_thin/n32/b1024` | 13.3698 ± 0.0987651 (W 0.0138462) | 127.606 ± 1.47019 (W 0.0469866) | 🔵 tlinalg-pool 9.54× faster than `lapack-openblas` |  |
| `svd_thin/n4/b1024` | 0.349239 ± 0.00910754 (W 0.000694591) | 3.32084 ± 0.0372702 (W 0.0033361) | 🔵 tlinalg-pool 9.51× faster than `lapack-openblas` |  |
| `svd_thin/n64/b1024` | 50.9819 ± 0.631955 (W 0.0219384) | 443.981 ± 6.04844 (W 0.34555) | 🔵 tlinalg-pool 8.71× faster than `lapack-openblas` |  |
| `svd_thin/n8/b1024` | 1.01725 ± 7.77817e-05 (W 0.000466624) | 10.2279 ± 0.0306305 (W 0.00289513) | 🔵 tlinalg-pool 10.05× faster than `lapack-openblas` |  |

### svd_thin, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `svd_thin/n512/b1` | 19.0728 ± 0.0155259 (W 0.0255818) | 66.0718 ± 0.672748 (W 0.298607) | 🔵 tlinalg-pool 3.46× faster than `lapack-openblas` |  |

### svd_thin, canary-rectangular

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `svd_thin/4096x256/b1` | 14.7543 ± 0.0214819 (W 0.0226815) | 37.1459 ± 0.0160124 (W 0.131456) | 🔵 tlinalg-pool 2.52× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64</summary>

### eigh, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `eigh/n16/b1024` | 2.22443 ± 0.00565685 (W 0.00279392) | 21.5002 ± 0.170153 (W 0.00744591) | 🔵 tlinalg-pool 9.67× faster than `lapack-openblas` |  |
| `eigh/n32/b1024` | 7.03301 ± 0.0141556 (W 0.00670274) | 69.3395 ± 0.457364 (W 0.0722562) | 🔵 tlinalg-pool 9.86× faster than `lapack-openblas` |  |
| `eigh/n4/b1024` | 0.221573 ± 0.000961665 (W 0.000988283) | 1.71688 ± 0.00116602 (W 0.00233184) | 🔵 tlinalg-pool 7.75× faster than `lapack-openblas` |  |
| `eigh/n64/b1024` | 22.4261 ± 0.0289617 (W 0.011544) | 232.592 ± 0.825461 (W 0.228938) | 🔵 tlinalg-pool 10.37× faster than `lapack-openblas` |  |
| `eigh/n8/b1024` | 0.690608 ± 0.00207889 (W 0.00148161) | 5.80796 ± 0.0583625 (W 0.0033) | 🔵 tlinalg-pool 8.41× faster than `lapack-openblas` |  |

### eigh, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `eigh/n512/b1` | 4.92781 ± 0.00613698 (W 0.0171249) | 15.6663 ± 0.0772359 (W 0.0243496) | 🔵 tlinalg-pool 3.18× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>eigvalsh</code>: f64</summary>

### eigvalsh, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `eigvalsh/n16/b1024` | 1.31513 ± 0.00786232 (W 0.00210761) | 10.0607 ± 0.00281428 (W 0.0114848) | 🔵 tlinalg-pool 7.65× faster than `lapack-openblas` |  |
| `eigvalsh/n32/b1024` | 4.60699 ± 0.00445407 (W 0.0060077) | 34.4159 ± 0.137457 (W 0.0733811) | 🔵 tlinalg-pool 7.47× faster than `lapack-openblas` |  |
| `eigvalsh/n4/b1024` | 0.16545 ± 0.000289914 (W 0.000499274) | 0.943796 ± 0.0168921 (W 0.00279122) | 🔵 tlinalg-pool 5.70× faster than `lapack-openblas` |  |
| `eigvalsh/n64/b1024` | 16.4214 ± 0.044115 (W 0.0111538) | 130.329 ± 0.689338 (W 0.0612302) | 🔵 tlinalg-pool 7.94× faster than `lapack-openblas` |  |
| `eigvalsh/n8/b1024` | 0.444751 ± 0.00221324 (W 0.00199387) | 3.11091 ± 0.00792596 (W 0.00623873) | 🔵 tlinalg-pool 6.99× faster than `lapack-openblas` |  |

### eigvalsh, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `eigvalsh/n512/b1` | 7.26591 ± 0.0149984 (W 0.0209843) | 7.46312 ± 0.00178827 (W 0.00445173) | · |  |

</details>

<details open markdown="1">
<summary><code>householder_factor</code>: f64</summary>

### householder_factor, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `householder_factor/n16/b1024` | 0.349689 ± 0.0120915 (W 0.00155815) | 2.91056 ± 0.00226274 (W 0.00318424) | 🔵 tlinalg-pool 8.32× faster than `lapack-openblas` |  |
| `householder_factor/n32/b1024` | 1.16014 ± 0.0108117 (W 0.00198004) | 9.58989 ± 0.0264232 (W 0.0140693) | 🔵 tlinalg-pool 8.27× faster than `lapack-openblas` |  |
| `householder_factor/n4/b1024` | 0.0488085 ± 0.000311834 (W 0.00034095) | 0.371178 ± 4.17193e-05 (W 0.00127697) | 🔵 tlinalg-pool 7.60× faster than `lapack-openblas` |  |
| `householder_factor/n64/b1024` | 3.74624 ± 0.00846336 (W 0.00420988) | 38.2371 ± 0.153782 (W 0.0177488) | 🔵 tlinalg-pool 10.21× faster than `lapack-openblas` |  |
| `householder_factor/n8/b1024` | 0.122691 ± 0.00415072 (W 0.000700672) | 1.01833 ± 0.00266579 (W 0.00481034) | 🔵 tlinalg-pool 8.30× faster than `lapack-openblas` |  |

### householder_factor, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `householder_factor/n512/b1` | 1.11979 ± 0.00667438 (W 0.00289145) | 4.66282 ± 0.0114551 (W 0.00909225) | 🔵 tlinalg-pool 4.16× faster than `lapack-openblas` |  |

### householder_factor, canary-rectangular

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `householder_factor/4096x256/b1` | 3.19468 ± 0.0455999 (W 0.00884525) | 10.7838 ± 0.145955 (W 0.0199162) | 🔵 tlinalg-pool 3.38× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64</summary>

### householder_apply, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `householder_apply/n16/b1024` | 0.192024 ± 5.72756e-05 (W 0.000664243) | 2.94243 ± 0.0563904 (W 0.00303162) | 🔵 tlinalg-pool 15.32× faster than `lapack-openblas` |  |
| `householder_apply/n32/b1024` | 0.772866 ± 0.00475176 (W 0.0034721) | 11.8192 ± 0.0185106 (W 0.0166636) | 🔵 tlinalg-pool 15.29× faster than `lapack-openblas` |  |
| `householder_apply/n4/b1024` | 0.024264 ± 2.12132e-05 (W 0.000162483) | 0.266072 ± 0.000989949 (W 0.00132583) | 🔵 tlinalg-pool 10.97× faster than `lapack-openblas` |  |
| `householder_apply/n64/b1024` | 4.07854 ± 0.0356933 (W 0.00789316) | 46.244 ± 1.72571 (W 0.0503284) | 🔵 tlinalg-pool 11.34× faster than `lapack-openblas` | `!` between-start range over 5% |
| `householder_apply/n8/b1024` | 0.060788 ± 0.000721249 (W 0.000371705) | 0.786765 ± 0.00039598 (W 0.00252966) | 🔵 tlinalg-pool 12.94× faster than `lapack-openblas` |  |

### householder_apply, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `householder_apply/n512/b1` | 0.740467 ± 0.00360624 (W 0.00177877) | 7.91457 ± 0.0428485 (W 0.00992546) | 🔵 tlinalg-pool 10.69× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>svd_full</code>: f64</summary>

### svd_full, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `svd_full/n16/b1024` | 3.4283 ± 0.0956758 (W 0.00657571) | 37.1951 ± 0.0410391 (W 0.025592) | 🔵 tlinalg-pool 10.85× faster than `lapack-openblas` |  |
| `svd_full/n32/b1024` | 13.2791 ± 0.138073 (W 0.0150829) | 127.337 ± 0.140315 (W 0.0682568) | 🔵 tlinalg-pool 9.59× faster than `lapack-openblas` |  |
| `svd_full/n4/b1024` | 0.344309 ± 0.00178191 (W 0.00110276) | 3.32601 ± 0.0196137 (W 0.00983089) | 🔵 tlinalg-pool 9.66× faster than `lapack-openblas` |  |
| `svd_full/n64/b1024` | 51.4607 ± 0.614163 (W 0.0320363) | 443.314 ± 4.88417 (W 0.265091) | 🔵 tlinalg-pool 8.61× faster than `lapack-openblas` |  |
| `svd_full/n8/b1024` | 1.03956 ± 0.0354324 (W 0.00146977) | 10.2397 ± 0.0880383 (W 0.00766085) | 🔵 tlinalg-pool 9.85× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>eig</code>: f64</summary>

### eig, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `eig/n16/b1024` | 5.99097 ± 0.029789 (W 0.00813385) | 44.813 ± 0.204838 (W 0.0445146) | 🔵 tlinalg-pool 7.48× faster than `lapack-openblas` |  |
| `eig/n32/b1024` | 23.5541 ± 0.00690207 (W 0.00624719) | 212.477 ± 0.255582 (W 0.479791) | 🔵 tlinalg-pool 9.02× faster than `lapack-openblas` |  |
| `eig/n4/b1024` | 0.559932 ± 0.00704278 (W 0.00101704) | 3.54025 ± 0.0288203 (W 0.003883) | 🔵 tlinalg-pool 6.32× faster than `lapack-openblas` |  |
| `eig/n64/b1024` | 115.473 ± 0.0788177 (W 0.2648) | 1165.37 ± 2.75019 (W 3.79446) | 🔵 tlinalg-pool 10.09× faster than `lapack-openblas` |  |
| `eig/n8/b1024` | 1.7617 ± 0.00551543 (W 0.00180976) | 11.5664 ± 0.00445407 (W 0.0156158) | 🔵 tlinalg-pool 6.57× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>eigvals</code>: f64</summary>

### eigvals, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `eigvals/n16/b1024` | 3.99108 ± 0.013696 (W 0.00510859) | 32.7974 ± 0.0379186 (W 0.0549641) | 🔵 tlinalg-pool 8.22× faster than `lapack-openblas` |  |
| `eigvals/n32/b1024` | 16.5897 ± 0.0159509 (W 0.0100614) | 141.754 ± 0.0900069 (W 0.738748) | 🔵 tlinalg-pool 8.54× faster than `lapack-openblas` |  |
| `eigvals/n4/b1024` | 0.273097 ± 0.00208597 (W 0.00108589) | 2.2633 ± 0.0113908 (W 0.00395599) | 🔵 tlinalg-pool 8.29× faster than `lapack-openblas` |  |
| `eigvals/n64/b1024` | 74.5478 ± 0.0550306 (W 0.0243557) | 677.015 ± 2.65711 (W 2.96542) | 🔵 tlinalg-pool 9.08× faster than `lapack-openblas` |  |
| `eigvals/n8/b1024` | 1.05011 ± 0.00136401 (W 0.00197418) | 8.74309 ± 0.0142475 (W 0.0389418) | 🔵 tlinalg-pool 8.33× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64</summary>

### full_piv_lu, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `full_piv_lu/n16/b1024` | 0.385403 ± 0.0025668 (W 0.00216801) | 2.50652 ± 0.0208512 (W 0.00588092) | 🔵 tlinalg-pool 6.50× faster than `lapack-openblas` |  |
| `full_piv_lu/n32/b1024` | 1.4602 ± 0.00467398 (W 0.00747993) | 16.0538 ± 0.315594 (W 0.030563) | 🔵 tlinalg-pool 10.99× faster than `lapack-openblas` |  |
| `full_piv_lu/n4/b1024` | 0.393802 ± 0.00795424 (W 0.00131256) | 0.229678 ± 0.000403051 (W 0.001075) | 🔴 tlinalg-pool 1.71× slower than `lapack-openblas` |  |
| `full_piv_lu/n64/b1024` | 6.45373 ± 0.0347034 (W 0.0337778) | 95.1796 ± 0.1228 (W 0.187146) | 🔵 tlinalg-pool 14.75× faster than `lapack-openblas` |  |
| `full_piv_lu/n8/b1024` | 0.140186 ± 0.000226274 (W 0.00164306) | 0.64235 ± 0.0121474 (W 0.00186481) | 🔵 tlinalg-pool 4.58× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>full_piv_lu_solve</code>: f64</summary>

### full_piv_lu_solve, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `full_piv_lu_solve/n16/b1024` | 0.382463 ± 0.00323077 (W 0.00184928) | 3.55295 ± 0.0579241 (W 0.00896452) | 🔵 tlinalg-pool 9.29× faster than `lapack-openblas` |  |
| `full_piv_lu_solve/n32/b1024` | 1.18919 ± 0.0074522 (W 0.00314616) | 17.0505 ± 0.0743353 (W 0.0780169) | 🔵 tlinalg-pool 14.34× faster than `lapack-openblas` |  |
| `full_piv_lu_solve/n4/b1024` | 0.067193 ± 0.00132229 (W 0.000354022) | 0.569782 ± 0.00130108 (W 0.00226713) | 🔵 tlinalg-pool 8.48× faster than `lapack-openblas` |  |
| `full_piv_lu_solve/n64/b1024` | 4.93852 ± 0.0577904 (W 0.00819788) | 99.4556 ± 0.558788 (W 0.0770884) | 🔵 tlinalg-pool 20.14× faster than `lapack-openblas` |  |
| `full_piv_lu_solve/n8/b1024` | 0.15382 ± 0.00218496 (W 0.000722146) | 1.20409 ± 0.00181019 (W 0.00252794) | 🔵 tlinalg-pool 7.83× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>lu_factor</code>: c64</summary>

### lu_factor, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu_factor/n16/b1024` | 0.237552 ± 0.00132865 (W 0.000934659) | 1.76459 ± 0.00566393 (W 0.00383571) | 🔵 tlinalg-pool 7.43× faster than `lapack-openblas` |  |
| `lu_factor/n32/b1024` | 0.94877 ± 0.00678823 (W 0.00344445) | 6.55115 ± 0.0200238 (W 0.0144255) | 🔵 tlinalg-pool 6.90× faster than `lapack-openblas` |  |
| `lu_factor/n4/b1024` | 0.048244 ± 9.19239e-05 (W 0.000543096) | 0.183979 ± 0.0022981 (W 0.00110007) | 🔵 tlinalg-pool 3.81× faster than `lapack-openblas` |  |
| `lu_factor/n64/b1024` | 4.27772 ± 0.0217711 (W 0.00527848) | 30.6327 ± 0.187103 (W 0.0231544) | 🔵 tlinalg-pool 7.16× faster than `lapack-openblas` |  |
| `lu_factor/n8/b1024` | 0.0842425 ± 0.00102601 (W 0.000880709) | 0.509314 ± 0.0121608 (W 0.00187178) | 🔵 tlinalg-pool 6.05× faster than `lapack-openblas` |  |

### lu_factor, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu_factor/n128/b1` | 0.095507 ± 0.000707107 (W 0.000761368) | 0.115011 ± 0.000657609 (W 0.00111274) | 🔵 tlinalg-pool 1.20× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>lu_solve_prepared</code>: c64</summary>

### lu_solve_prepared, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu_solve_prepared/n16/b1024` | 0.128671 ± 0.000304056 (W 0.000597111) | 1.18299 ± 0.138355 (W 0.00351194) | 🔵 tlinalg-pool 9.19× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu_solve_prepared/n32/b1024` | 0.349714 ± 0.00279307 (W 0.00139075) | 2.18084 ± 0.171079 (W 0.00899722) | 🔵 tlinalg-pool 6.24× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu_solve_prepared/n4/b1024` | 0.0258495 ± 0.000156271 (W 9.20278e-05) | 0.586442 ± 0.176022 (W 0.00259631) | 🔵 tlinalg-pool 22.69× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu_solve_prepared/n64/b1024` | 2.30631 ± 0.00650468 (W 0.00947226) | 7.86617 ± 0.0747822 (W 0.0209804) | 🔵 tlinalg-pool 3.41× faster than `lapack-openblas` |  |
| `lu_solve_prepared/n8/b1024` | 0.057983 ± 7.07107e-06 (W 0.000227388) | 0.920496 ± 0.00647003 (W 0.00399649) | 🔵 tlinalg-pool 15.88× faster than `lapack-openblas` |  |

### lu_solve_prepared, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu_solve_prepared/n128/b1` | 0.0219545 ± 0.000119501 (W 0.000103353) | 0.0194045 ± 7.70746e-05 (W 0.000128036) | 🔴 tlinalg-pool 1.13× slower than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>lu_factor_solve</code>: c64</summary>

### lu_factor_solve, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu_factor_solve/n16/b1024` | 0.360468 ± 0.000975807 (W 0.00076321) | 3.27201 ± 0.108729 (W 0.0135919) | 🔵 tlinalg-pool 9.08× faster than `lapack-openblas` |  |
| `lu_factor_solve/n32/b1024` | 1.28444 ± 0.0125929 (W 0.00479695) | 9.45562 ± 0.0136118 (W 0.00904258) | 🔵 tlinalg-pool 7.36× faster than `lapack-openblas` |  |
| `lu_factor_solve/n4/b1024` | 0.060563 ± 7.07107e-06 (W 0.000871517) | 0.838933 ± 0.183742 (W 0.00490975) | 🔵 tlinalg-pool 13.85× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu_factor_solve/n64/b1024` | 5.24281 ± 0.0125575 (W 0.00808377) | 38.1372 ± 0.000223446 (W 0.0373649) | 🔵 tlinalg-pool 7.27× faster than `lapack-openblas` |  |
| `lu_factor_solve/n8/b1024` | 0.126516 ± 0.000876812 (W 0.000854231) | 1.58744 ± 0.0298314 (W 0.00643466) | 🔵 tlinalg-pool 12.55× faster than `lapack-openblas` |  |

### lu_factor_solve, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu_factor_solve/n128/b1` | 0.114977 ± 0.000537401 (W 0.000376128) | 0.13825 ± 0.00262266 (W 0.000996774) | 🔵 tlinalg-pool 1.20× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64</summary>

### solve, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `solve/n16/b1024` | 0.386253 ± 0.000233345 (W 0.00197029) | 3.41611 ± 0.0154503 (W 0.018383) | 🔵 tlinalg-pool 8.84× faster than `lapack-openblas` |  |
| `solve/n32/b1024` | 1.37328 ± 0.0365984 (W 0.00309336) | 10.021 ± 0.045544 (W 0.00899121) | 🔵 tlinalg-pool 7.30× faster than `lapack-openblas` |  |
| `solve/n4/b1024` | 0.063593 ± 0.000247487 (W 0.000489267) | 1.01313 ± 0.0372914 (W 0.00444435) | 🔵 tlinalg-pool 15.93× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n64/b1024` | 5.30158 ± 0.00628547 (W 0.00923773) | 41.0897 ± 0.382584 (W 0.0297944) | 🔵 tlinalg-pool 7.75× faster than `lapack-openblas` |  |
| `solve/n8/b1024` | 0.14374 ± 0.000813173 (W 0.00101517) | 1.50181 ± 0.118635 (W 0.00671588) | 🔵 tlinalg-pool 10.45× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

### solve, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `solve/n128/b1` | 0.133401 ± 0.000572756 (W 0.000915828) | 0.14876 ± 0.00143472 (W 0.00185055) | 🔵 tlinalg-pool 1.12× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: c64</summary>

### lu, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu/n16/b1024` | 0.338964 ± 0.000502046 (W 0.00167141) | 2.32439 ± 0.00510602 (W 0.00324345) | 🔵 tlinalg-pool 6.86× faster than `lapack-openblas` |  |
| `lu/n32/b1024` | 1.56076 ± 0.00281428 (W 0.0142027) | 10.6042 ± 0.0276267 (W 0.0197829) | 🔵 tlinalg-pool 6.79× faster than `lapack-openblas` |  |
| `lu/n4/b1024` | 0.057938 ± 7.07107e-05 (W 0.00041165) | 0.258916 ± 0.000813173 (W 0.00146546) | 🔵 tlinalg-pool 4.47× faster than `lapack-openblas` |  |
| `lu/n64/b1024` | 6.57497 ± 0.0297961 (W 0.060068) | 44.3174 ± 0.0777499 (W 0.0350949) | 🔵 tlinalg-pool 6.74× faster than `lapack-openblas` |  |
| `lu/n8/b1024` | 0.119676 ± 0.00311056 (W 0.0014098) | 0.742122 ± 0.0442274 (W 0.00240755) | 🔵 tlinalg-pool 6.20× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

### lu, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu/n128/b1` | 0.15494 ± 0.000431335 (W 0.00114061) | 0.14732 ± 0.00108117 (W 0.00108941) | 🔴 tlinalg-pool 1.05× slower than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64</summary>

### cholesky, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n16/b1024` | 0.111301 ± 0.000854892 (W 0.000657155) | 1.01819 ± 0.002856 (W 0.00326033) | 🔵 tlinalg-pool 9.15× faster than `lapack-openblas` |  |
| `cholesky/n32/b1024` | 0.49302 ± 0.0078701 (W 0.00347832) | 4.18582 ± 0.0261983 (W 0.00861874) | 🔵 tlinalg-pool 8.49× faster than `lapack-openblas` |  |
| `cholesky/n4/b1024` | 0.023469 ± 4.24264e-05 (W 0.000106563) | 0.15475 ± 0.000247487 (W 0.000985017) | 🔵 tlinalg-pool 6.59× faster than `lapack-openblas` |  |
| `cholesky/n64/b1024` | 2.98023 ± 0.00891732 (W 0.0418255) | 25.7457 ± 0.258117 (W 0.0541928) | 🔵 tlinalg-pool 8.64× faster than `lapack-openblas` |  |
| `cholesky/n8/b1024` | 0.0413835 ± 0.000303349 (W 0.000488667) | 0.340084 ± 0.00385373 (W 0.00178954) | 🔵 tlinalg-pool 8.22× faster than `lapack-openblas` |  |

### cholesky, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n128/b1` | 0.0825275 ± 0.0009751 (W 0.000473252) | 0.085092 ± 0.000502046 (W 0.00130325) | · |  |

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64</summary>

### triangular_solve, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `triangular_solve/n16/b1024` | 0.090687 ± 0.000155563 (W 0.000783504) | 0.843563 ± 0.0427637 (W 0.00466637) | 🔵 tlinalg-pool 9.30× faster than `lapack-openblas` | `!` between-start range over 5% |
| `triangular_solve/n32/b1024` | 0.230673 ± 0.00175362 (W 0.000806978) | 1.53395 ± 0.0859036 (W 0.00373263) | 🔵 tlinalg-pool 6.65× faster than `lapack-openblas` | `!` between-start range over 5% |
| `triangular_solve/n4/b1024` | 0.020304 ± 4.94975e-05 (W 0.000403796) | 0.520058 ± 0.0521053 (W 0.00254472) | 🔵 tlinalg-pool 25.61× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `triangular_solve/n64/b1024` | 1.30922 ± 0.0034924 (W 0.0112889) | 5.60538 ± 0.308954 (W 0.0148671) | 🔵 tlinalg-pool 4.28× faster than `lapack-openblas` | `!` between-start range over 5% |
| `triangular_solve/n8/b1024` | 0.0429285 ± 0.000437699 (W 0.000161555) | 0.678494 ± 0.0246285 (W 0.00340736) | 🔵 tlinalg-pool 15.81× faster than `lapack-openblas` | `!` between-start range over 5% |

### triangular_solve, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.0147695 ± 8.41457e-05 (W 0.000119252) | 0.010185 ± 0.000162635 (W 0.000465113) | 🔴 tlinalg-pool 1.45× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64</summary>

### svd_values, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `svd_values/n16/b1024` | 2.14221 ± 0.00215668 (W 0.00250211) | 20.5263 ± 0.0306425 (W 0.0442729) | 🔵 tlinalg-pool 9.58× faster than `lapack-openblas` |  |
| `svd_values/n32/b1024` | 7.05787 ± 0.0008358 (W 0.00626079) | 68.6839 ± 0.33382 (W 0.0458546) | 🔵 tlinalg-pool 9.73× faster than `lapack-openblas` |  |
| `svd_values/n4/b1024` | 0.300855 ± 0.000826608 (W 0.000774063) | 2.714 ± 0.00104581 (W 0.0060361) | 🔵 tlinalg-pool 9.02× faster than `lapack-openblas` |  |
| `svd_values/n64/b1024` | 27.5425 ± 0.00456367 (W 0.0202781) | 282.794 ± 0.234086 (W 0.344099) | 🔵 tlinalg-pool 10.27× faster than `lapack-openblas` |  |
| `svd_values/n8/b1024` | 0.785865 ± 0.00039598 (W 0.00494791) | 6.7363 ± 0.00277822 (W 0.00393381) | 🔵 tlinalg-pool 8.57× faster than `lapack-openblas` |  |

### svd_values, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `svd_values/n128/b1` | 1.06123 ± 0.0148697 (W 0.0126621) | 1.70221 ± 0.00150684 (W 0.00559378) | 🔵 tlinalg-pool 1.60× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>qr</code>: c64</summary>

### qr, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `qr/n16/b1024` | 0.736071 ± 0.000898026 (W 0.00154709) | 8.0825 ± 0.051652 (W 0.0133692) | 🔵 tlinalg-pool 10.98× faster than `lapack-openblas` |  |
| `qr/n32/b1024` | 3.41905 ± 0.0365277 (W 0.016098) | 32.9943 ± 0.136025 (W 0.0208379) | 🔵 tlinalg-pool 9.65× faster than `lapack-openblas` |  |
| `qr/n4/b1024` | 0.0795925 ± 0.00017607 (W 0.000566086) | 0.865463 ± 0.00253144 (W 0.00206056) | 🔵 tlinalg-pool 10.87× faster than `lapack-openblas` |  |
| `qr/n64/b1024` | 18.3022 ± 0.00884873 (W 0.0194606) | 165.608 ± 2.07345 (W 0.128898) | 🔵 tlinalg-pool 9.05× faster than `lapack-openblas` |  |
| `qr/n8/b1024` | 0.216543 ± 0.00173948 (W 0.00108632) | 2.39854 ± 0.00506218 (W 0.00419662) | 🔵 tlinalg-pool 11.08× faster than `lapack-openblas` |  |

### qr, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `qr/n512/b1` | 5.55438 ± 0.00445477 (W 0.0101232) | 14.5248 ± 0.0268998 (W 0.0101618) | 🔵 tlinalg-pool 2.62× faster than `lapack-openblas` |  |

### qr, canary-rectangular

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `qr/4096x256/b1` | 21.1963 ± 0.0670507 (W 0.0176808) | 25.0847 ± 0.032691 (W 0.0318912) | 🔵 tlinalg-pool 1.18× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>rank_revealing_qr</code>: c64</summary>

### rank_revealing_qr, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `rank_revealing_qr/n16/b1024` | 0.990789 ± 0.00373352 (W 0.00206028) | 10.8536 ± 0.0290034 (W 0.0147355) | 🔵 tlinalg-pool 10.95× faster than `lapack-openblas` |  |
| `rank_revealing_qr/n32/b1024` | 4.52057 ± 0.00613769 (W 0.00373435) | 43.2785 ± 0.0910994 (W 0.0764124) | 🔵 tlinalg-pool 9.57× faster than `lapack-openblas` |  |
| `rank_revealing_qr/n4/b1024` | 0.1403 ± 0.00108187 (W 0.000774166) | 1.18389 ± 0.0017112 (W 0.00416632) | 🔵 tlinalg-pool 8.44× faster than `lapack-openblas` |  |
| `rank_revealing_qr/n64/b1024` | 22.5001 ± 0.0433895 (W 0.0218711) | 207.93 ± 0.152399 (W 0.300161) | 🔵 tlinalg-pool 9.24× faster than `lapack-openblas` |  |
| `rank_revealing_qr/n8/b1024` | 0.328785 ± 0.00183141 (W 0.00147223) | 3.32991 ± 0.00543836 (W 0.0096435) | 🔵 tlinalg-pool 10.13× faster than `lapack-openblas` |  |

### rank_revealing_qr, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `rank_revealing_qr/n512/b1` | 8.0016 ± 0.00805253 (W 0.0100722) | 15.6181 ± 0.0486885 (W 0.0249142) | 🔵 tlinalg-pool 1.95× faster than `lapack-openblas` |  |

### rank_revealing_qr, canary-rectangular

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `rank_revealing_qr/4096x256/b1` | 25.434 ± 0.146428 (W 0.0451059) | 28.9174 ± 0.416752 (W 0.0607041) | 🔵 tlinalg-pool 1.14× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64</summary>

### svd_thin, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `svd_thin/n16/b1024` | 4.499 ± 0.477883 (W 0.00630329) | 45.0286 ± 0.0723052 (W 0.0542537) | 🔵 tlinalg-pool 10.01× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n32/b1024` | 18.592 ± 0.978737 (W 0.0222101) | 164.985 ± 0.56296 (W 0.147417) | 🔵 tlinalg-pool 8.87× faster than `lapack-openblas` | `!` between-start range over 5% |
| `svd_thin/n4/b1024` | 0.461451 ± 0.0152664 (W 0.000966089) | 4.21601 ± 0.0219118 (W 0.0168374) | 🔵 tlinalg-pool 9.14× faster than `lapack-openblas` |  |
| `svd_thin/n64/b1024` | 78.6969 ± 1.37344 (W 0.0276853) | 695.506 ± 3.18521 (W 0.302844) | 🔵 tlinalg-pool 8.84× faster than `lapack-openblas` |  |
| `svd_thin/n8/b1024` | 1.29211 ± 0.0626624 (W 0.00186653) | 12.3799 ± 0.0325064 (W 0.0106212) | 🔵 tlinalg-pool 9.58× faster than `lapack-openblas` | `!` between-start range over 5% |

### svd_thin, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `svd_thin/n512/b1` | 37.9813 ± 0.183237 (W 0.27157) | 71.2999 ± 0.264394 (W 0.0493501) | 🔵 tlinalg-pool 1.88× faster than `lapack-openblas` |  |

### svd_thin, canary-rectangular

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `svd_thin/4096x256/b1` | 46.275 ± 0.0551126 (W 0.127306) | 53.4929 ± 0.802874 (W 0.186827) | 🔵 tlinalg-pool 1.16× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>eigh</code>: c64</summary>

### eigh, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `eigh/n16/b1024` | 2.4802 ± 0.0118716 (W 0.00722722) | 33.9117 ± 0.105704 (W 0.0298082) | 🔵 tlinalg-pool 13.67× faster than `lapack-openblas` |  |
| `eigh/n32/b1024` | 8.57285 ± 0.0573075 (W 0.00943732) | 181.942 ± 0.106712 (W 0.106548) | 🔵 tlinalg-pool 21.22× faster than `lapack-openblas` |  |
| `eigh/n4/b1024` | 0.256637 ± 0.00212839 (W 0.000556953) | 2.21531 ± 0.00189575 (W 0.00443772) | 🔵 tlinalg-pool 8.63× faster than `lapack-openblas` |  |
| `eigh/n64/b1024` | 33.2172 ± 0.0715168 (W 0.0140513) | 1141.19 ± 1.68052 (W 0.130476) | 🔵 tlinalg-pool 34.36× faster than `lapack-openblas` |  |
| `eigh/n8/b1024` | 0.769116 ± 0.00569928 (W 0.00212894) | 7.83925 ± 0.00392303 (W 0.00852142) | 🔵 tlinalg-pool 10.19× faster than `lapack-openblas` |  |

### eigh, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `eigh/n512/b1` | 9.30765 ± 0.0120852 (W 0.0290653) | 405.398 ± 0.550867 (W 0.270523) | 🔵 tlinalg-pool 43.56× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>eigvalsh</code>: c64</summary>

### eigvalsh, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `eigvalsh/n16/b1024` | 1.36123 ± 0.0102375 (W 0.00340304) | 13.1243 ± 0.00089944 (W 0.0190714) | 🔵 tlinalg-pool 9.64× faster than `lapack-openblas` |  |
| `eigvalsh/n32/b1024` | 5.1715 ± 0.0546834 (W 0.00606082) | 48.946 ± 0.124614 (W 0.121034) | 🔵 tlinalg-pool 9.46× faster than `lapack-openblas` |  |
| `eigvalsh/n4/b1024` | 0.17531 ± 0.00226911 (W 0.000814796) | 1.43073 ± 0.00294015 (W 0.0025713) | 🔵 tlinalg-pool 8.16× faster than `lapack-openblas` |  |
| `eigvalsh/n64/b1024` | 20.637 ± 0.00890177 (W 0.012401) | 216.649 ± 0.233453 (W 0.103009) | 🔵 tlinalg-pool 10.50× faster than `lapack-openblas` |  |
| `eigvalsh/n8/b1024` | 0.480795 ± 0.0071835 (W 0.00171918) | 4.17164 ± 0.0039796 (W 0.0088734) | 🔵 tlinalg-pool 8.68× faster than `lapack-openblas` |  |

### eigvalsh, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `eigvalsh/n512/b1` | 9.86772 ± 0.0130044 (W 0.0194588) | 19.3164 ± 0.0856229 (W 0.0105065) | 🔵 tlinalg-pool 1.96× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>householder_factor</code>: c64</summary>

### householder_factor, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `householder_factor/n16/b1024` | 0.404643 ± 0.00133643 (W 0.00104859) | 4.73238 ± 0.0287269 (W 0.00909706) | 🔵 tlinalg-pool 11.70× faster than `lapack-openblas` |  |
| `householder_factor/n32/b1024` | 1.59408 ± 0.00562928 (W 0.00549448) | 17.3462 ± 0.0542337 (W 0.0306965) | 🔵 tlinalg-pool 10.88× faster than `lapack-openblas` |  |
| `householder_factor/n4/b1024` | 0.058418 ± 2.82843e-05 (W 0.000422034) | 0.596831 ± 0.000820951 (W 0.00241411) | 🔵 tlinalg-pool 10.22× faster than `lapack-openblas` |  |
| `householder_factor/n64/b1024` | 8.14876 ± 0.0200345 (W 0.0135183) | 85.1497 ± 0.334715 (W 0.0941014) | 🔵 tlinalg-pool 10.45× faster than `lapack-openblas` |  |
| `householder_factor/n8/b1024` | 0.140121 ± 0.00123673 (W 0.0001983) | 1.52224 ± 0.0140205 (W 0.0028223) | 🔵 tlinalg-pool 10.86× faster than `lapack-openblas` |  |

### householder_factor, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `householder_factor/n512/b1` | 2.60583 ± 0.0292594 (W 0.00468453) | 7.30816 ± 0.0893479 (W 0.00900872) | 🔵 tlinalg-pool 2.80× faster than `lapack-openblas` |  |

### householder_factor, canary-rectangular

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `householder_factor/4096x256/b1` | 7.32593 ± 0.123972 (W 0.0143362) | 12.5093 ± 0.0887666 (W 0.0181957) | 🔵 tlinalg-pool 1.71× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64</summary>

### householder_apply, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `householder_apply/n16/b1024` | 0.29581 ± 0.000934088 (W 0.0012813) | 4.50779 ± 0.00519511 (W 0.0049477) | 🔵 tlinalg-pool 15.24× faster than `lapack-openblas` |  |
| `householder_apply/n32/b1024` | 1.76989 ± 0.00152806 (W 0.00411424) | 23.2526 ± 0.618074 (W 0.0290847) | 🔵 tlinalg-pool 13.14× faster than `lapack-openblas` |  |
| `householder_apply/n4/b1024` | 0.0264845 ± 9.2631e-05 (W 0.000114472) | 0.280922 ± 0.00253144 (W 0.00122321) | 🔵 tlinalg-pool 10.61× faster than `lapack-openblas` |  |
| `householder_apply/n64/b1024` | 11.0805 ± 0.0863109 (W 0.01271) | 93.0583 ± 0.147526 (W 0.0578118) | 🔵 tlinalg-pool 8.40× faster than `lapack-openblas` |  |
| `householder_apply/n8/b1024` | 0.074902 ± 0.000120208 (W 0.000248548) | 0.982399 ± 0.00182434 (W 0.00127488) | 🔵 tlinalg-pool 13.12× faster than `lapack-openblas` |  |

### householder_apply, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `householder_apply/n512/b1` | 2.25783 ± 0.000205061 (W 0.00368147) | 10.2806 ± 0.0198768 (W 0.0156531) | 🔵 tlinalg-pool 4.55× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>svd_full</code>: c64</summary>

### svd_full, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `svd_full/n16/b1024` | 4.39595 ± 0.326668 (W 0.00463053) | 45.0623 ± 0.0211885 (W 0.028125) | 🔵 tlinalg-pool 10.25× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_full/n32/b1024` | 18.4439 ± 0.647067 (W 0.014878) | 164.711 ± 0.13806 (W 0.13377) | 🔵 tlinalg-pool 8.93× faster than `lapack-openblas` |  |
| `svd_full/n4/b1024` | 0.462796 ± 0.0194306 (W 0.00123099) | 4.22169 ± 0.0265215 (W 0.00531229) | 🔵 tlinalg-pool 9.12× faster than `lapack-openblas` | `!` between-start range over 5% |
| `svd_full/n64/b1024` | 77.3682 ± 0.72476 (W 0.0683546) | 695.598 ± 3.52708 (W 0.355899) | 🔵 tlinalg-pool 8.99× faster than `lapack-openblas` |  |
| `svd_full/n8/b1024` | 1.29126 ± 0.061927 (W 0.00277043) | 12.412 ± 0.041225 (W 0.0105856) | 🔵 tlinalg-pool 9.61× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>eig</code>: c64</summary>

### eig, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `eig/n16/b1024` | 11.1461 ± 0.00882752 (W 0.00812192) | 118.529 ± 0.0211177 (W 0.0532427) | 🔵 tlinalg-pool 10.63× faster than `lapack-openblas` |  |
| `eig/n32/b1024` | 45.2546 ± 0.0341709 (W 0.0357709) | 561.939 ± 0.66168 (W 0.215574) | 🔵 tlinalg-pool 12.42× faster than `lapack-openblas` |  |
| `eig/n4/b1024` | 0.929936 ± 0.00275065 (W 0.00167815) | 8.31633 ± 0.0337021 (W 0.00832371) | 🔵 tlinalg-pool 8.94× faster than `lapack-openblas` |  |
| `eig/n64/b1024` | 250.419 ± 0.0286102 (W 0.119472) | 3160.45 ± 4.08454 (W 3.93016) | 🔵 tlinalg-pool 12.62× faster than `lapack-openblas` |  |
| `eig/n8/b1024` | 3.08747 ± 0.00392303 (W 0.00609298) | 29.4766 ± 0.131126 (W 0.0418687) | 🔵 tlinalg-pool 9.55× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>eigvals</code>: c64</summary>

### eigvals, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `eigvals/n16/b1024` | 6.65224 ± 0.0509739 (W 0.0037061) | 86.799 ± 0.141817 (W 0.0343683) | 🔵 tlinalg-pool 13.05× faster than `lapack-openblas` |  |
| `eigvals/n32/b1024` | 28.7889 ± 0.00217718 (W 0.0088385) | 358.913 ± 0.70266 (W 0.422485) | 🔵 tlinalg-pool 12.47× faster than `lapack-openblas` |  |
| `eigvals/n4/b1024` | 0.44953 ± 0.00258023 (W 0.00341382) | 6.44676 ± 0.0104228 (W 0.00919737) | 🔵 tlinalg-pool 14.34× faster than `lapack-openblas` |  |
| `eigvals/n64/b1024` | 143.415 ± 0.0312647 (W 0.0333174) | 1717.97 ± 3.16325 (W 3.64546) | 🔵 tlinalg-pool 11.98× faster than `lapack-openblas` |  |
| `eigvals/n8/b1024` | 1.73264 ± 0.00460327 (W 0.00342185) | 23.3776 ± 0.0332333 (W 0.0150973) | 🔵 tlinalg-pool 13.49× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64</summary>

### full_piv_lu, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `full_piv_lu/n16/b1024` | 0.498639 ± 0.0227321 (W 0.00226739) | 19.2195 ± 0.0113844 (W 0.0287531) | 🔵 tlinalg-pool 38.54× faster than `lapack-openblas` | `!` between-start range over 5% |
| `full_piv_lu/n32/b1024` | 2.2265 ± 0.00939745 (W 0.015412) | 122.166 ± 0.171782 (W 0.0420619) | 🔵 tlinalg-pool 54.87× faster than `lapack-openblas` |  |
| `full_piv_lu/n4/b1024` | 0.0704475 ± 0.000410829 (W 0.000697221) | 0.476164 ± 0.00629254 (W 0.00203874) | 🔵 tlinalg-pool 6.76× faster than `lapack-openblas` |  |
| `full_piv_lu/n64/b1024` | 11.0525 ± 0.0576702 (W 0.0458398) | 762.187 ± 2.2054 (W 0.13963) | 🔵 tlinalg-pool 68.96× faster than `lapack-openblas` |  |
| `full_piv_lu/n8/b1024` | 0.170264 ± 0.00019799 (W 0.00152892) | 1.98873 ± 0.00417193 (W 0.0033424) | 🔵 tlinalg-pool 11.68× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>full_piv_lu_solve</code>: c64</summary>

### full_piv_lu_solve, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-pool (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `full_piv_lu_solve/n16/b1024` | 0.569372 ± 0.00627911 (W 0.00233343) | 21.0621 ± 0.05917 (W 0.0177923) | 🔵 tlinalg-pool 36.99× faster than `lapack-openblas` |  |
| `full_piv_lu_solve/n32/b1024` | 1.90721 ± 0.0035419 (W 0.00377469) | 125.363 ± 0.0028659 (W 0.078674) | 🔵 tlinalg-pool 65.73× faster than `lapack-openblas` |  |
| `full_piv_lu_solve/n4/b1024` | 0.094997 ± 0.00226274 (W 0.00143301) | 0.968104 ± 0.00134987 (W 0.00248849) | 🔵 tlinalg-pool 10.19× faster than `lapack-openblas` |  |
| `full_piv_lu_solve/n64/b1024` | 9.73735 ± 0.0620253 (W 0.00903117) | 772.192 ± 1.41013 (W 0.19818) | 🔵 tlinalg-pool 79.30× faster than `lapack-openblas` |  |
| `full_piv_lu_solve/n8/b1024` | 0.232333 ± 0.00254558 (W 0.00163459) | 2.84228 ± 0.0274768 (W 0.0055919) | 🔵 tlinalg-pool 12.23× faster than `lapack-openblas` |  |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- faer provider: `colmat` 0.37.0 (linked dependency of the measured provider; source registry+https://github.com/rust-lang/crates.io-index); `colmat-traits` 0.26.0 (linked dependency of the measured provider; source registry+https://github.com/rust-lang/crates.io-index)
- harness commit: `a32bc3a07a6a26a77daf1ff98e6239352728fa0c`
- toolkit commit: `5b95e98c89d13ab5e2de2727aa7e2cd5c916af78`
- measured binary SHA-256: `dc02ca3590dd2038001d8775a644c3ea7b6ebac556c7e25f7b4431af7a2602db`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off tlinalg-competition --vendor openblas --aa 2 --reps 5 --prime-ms 250 --label weekly-68d84a80-20261222-competition-openblas-job1347`
- harness environment: `FBENCH_CELL_OMIT` unset, `MKL_DYNAMIC` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/tlinalg-competition/20261222T180654Z-weekly-68d84a80-20261222-competition-openblas-job1347/`

**What was measured**

The `batched dense kernels` workload, declared in `benchmarks/suites/tlinalg-competition.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `faer-pool` as built in this run: `colmat` 0.37.0 (linked dependency of the measured provider; source registry+https://github.com/rust-lang/crates.io-index)
- `lapack-openblas` as built in this run: linked static; openblas 0.3.32; kernel dispatched to `Cooperlake`; pthread threading; config `OpenBLAS 0.3.32 DYNAMIC_ARCH NO_AFFINITY Cooperlake MAX_THREADS=16`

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
  - 8T: min 2000000 kHz, mean 2419149.158 kHz, median 2000000.0 kHz; max 45.5 °C; observer `8-15`; min_freq_khz 2850000 (8 cell(s), 727 sample(s))  **WARNING: run0-batch-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-canary-factor-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-canary-decompose-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-canary-rectangular-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-batch-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-canary-factor-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-canary-decompose-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-canary-rectangular-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (529 sample(s) across 8 cell(s); recorded; run kept).**
</details>
