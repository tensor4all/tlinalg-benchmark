<!-- generated from data/results/evo2-zen5-16c-smt-off/tlinalg-scaling/20261222T182105Z-weekly-68d84a80-20261222-scaling-job1348/report.md by scripts/publish_report.py; the report below is the source of truth -->

# `tlinalg-scaling` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-22T18:35:08.728461Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.49%, worst 19.07% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 17 of 476 engine cells exceed 5% and carry `!`; median within-process relative SD 0.20%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu_factor</code>: f64</summary>

### lu_factor, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `lu_factor/n16/b1024` | 1.01268 ± 0.00144957 (W 0.00614682) | 0.139281 ± 0.00249538 (W 0.00127082) | 🔴 tlinalg-1lane 7.27× slower than `tlinalg-pool` |  |
| `lu_factor/n32/b1024` | 3.17618 ± 0.00885227 (W 0.00671764) | 0.413417 ± 0.00169706 (W 0.00160625) | 🔴 tlinalg-1lane 7.68× slower than `tlinalg-pool` |  |
| `lu_factor/n4/b1024` | 0.153295 ± 0.00123037 (W 0.0011327) | 0.150861 ± 0.000119501 (W 0.000940287) | · |  |
| `lu_factor/n64/b1024` | 13.4185 ± 0.0302628 (W 0.0204208) | 1.75973 ± 0.00507632 (W 0.00736571) | 🔴 tlinalg-1lane 7.63× slower than `tlinalg-pool` |  |
| `lu_factor/n8/b1024` | 0.334045 ± 0.00132158 (W 0.00154247) | 0.056228 ± 0.00173948 (W 0.00161137) | 🔴 tlinalg-1lane 5.94× slower than `tlinalg-pool` |  |

### lu_factor, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `lu_factor/n128/b1` | 0.0481035 ± 0.000204354 (W 0.000122754) | 0.0476585 ± 0.00028355 (W 0.000376411) | · |  |

</details>

<details open markdown="1">
<summary><code>lu_solve_prepared</code>: f64</summary>

### lu_solve_prepared, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `lu_solve_prepared/n16/b1024` | 0.449951 ± 0.00132158 (W 0.00239318) | 0.0722075 ± 0.00050841 (W 0.00018749) | 🔴 tlinalg-1lane 6.23× slower than `tlinalg-pool` |  |
| `lu_solve_prepared/n32/b1024` | 1.07133 ± 0.00669559 (W 0.00167533) | 0.158394 ± 0.000381131 (W 0.000560785) | 🔴 tlinalg-1lane 6.76× slower than `tlinalg-pool` |  |
| `lu_solve_prepared/n4/b1024` | 0.0548835 ± 0.000191626 (W 0.000358902) | 0.017779 ± 5.65685e-05 (W 0.00010699) | 🔴 tlinalg-1lane 3.09× slower than `tlinalg-pool` |  |
| `lu_solve_prepared/n64/b1024` | 6.00641 ± 0.0307514 (W 0.00697284) | 0.714627 ± 0.0152587 (W 0.00245221) | 🔴 tlinalg-1lane 8.40× slower than `tlinalg-pool` |  |
| `lu_solve_prepared/n8/b1024` | 0.195729 ± 2.12132e-05 (W 0.00105432) | 0.037349 ± 0.000155563 (W 0.000141931) | 🔴 tlinalg-1lane 5.24× slower than `tlinalg-pool` |  |

### lu_solve_prepared, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `lu_solve_prepared/n128/b1` | 0.006045 ± 7.07107e-06 (W 6.00311e-05) | 0.0095445 ± 7.77817e-06 (W 7.87915e-05) | 🔵 tlinalg-1lane 1.58× faster than `tlinalg-pool` | dispatch-dominated (row under 20 us) |

</details>

<details open markdown="1">
<summary><code>lu_factor_solve</code>: f64</summary>

### lu_factor_solve, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `lu_factor_solve/n16/b1024` | 1.45395 ± 0.0121198 (W 0.00219332) | 0.194848 ± 0.000402344 (W 0.000871043) | 🔴 tlinalg-1lane 7.46× slower than `tlinalg-pool` |  |
| `lu_factor_solve/n32/b1024` | 4.19714 ± 0.0195727 (W 0.00653752) | 0.545333 ± 0.000834386 (W 0.00212251) | 🔴 tlinalg-1lane 7.70× slower than `tlinalg-pool` |  |
| `lu_factor_solve/n4/b1024` | 0.192289 ± 0.00163342 (W 0.00103766) | 0.041304 ± 0.000247487 (W 0.000283648) | 🔴 tlinalg-1lane 4.66× slower than `tlinalg-pool` |  |
| `lu_factor_solve/n64/b1024` | 16.0239 ± 0.101085 (W 0.0155787) | 2.12177 ± 0.00244659 (W 0.0870417) | 🔴 tlinalg-1lane 7.55× slower than `tlinalg-pool` |  |
| `lu_factor_solve/n8/b1024` | 0.529903 ± 0.000919239 (W 0.002429) | 0.075498 ± 0.00115966 (W 0.000506201) | 🔴 tlinalg-1lane 7.02× slower than `tlinalg-pool` |  |

### lu_factor_solve, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `lu_factor_solve/n128/b1` | 0.053108 ± 0.000141421 (W 7.37131e-05) | 0.0517085 ± 0.000113844 (W 0.000193132) | · |  |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64</summary>

### solve, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `solve/n16/b1024` | 1.65333 ± 0.00435578 (W 0.00200066) | 0.213788 ± 0.000799031 (W 0.000930887) | 🔴 tlinalg-1lane 7.73× slower than `tlinalg-pool` |  |
| `solve/n32/b1024` | 4.5397 ± 0.0227257 (W 0.00195153) | 0.586027 ± 0.00160513 (W 0.00342992) | 🔴 tlinalg-1lane 7.75× slower than `tlinalg-pool` |  |
| `solve/n4/b1024` | 0.253292 ± 0.00274357 (W 0.00110201) | 0.0384085 ± 0.000198697 (W 0.0005442) | 🔴 tlinalg-1lane 6.59× slower than `tlinalg-pool` |  |
| `solve/n64/b1024` | 15.9698 ± 0.172671 (W 0.0167182) | 2.07247 ± 0.000318198 (W 0.00409903) | 🔴 tlinalg-1lane 7.71× slower than `tlinalg-pool` |  |
| `solve/n8/b1024` | 0.606186 ± 0.00301935 (W 0.00126142) | 0.0827525 ± 0.00021991 (W 0.000172744) | 🔴 tlinalg-1lane 7.33× slower than `tlinalg-pool` |  |

### solve, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `solve/n128/b1` | 0.059783 ± 0.000403051 (W 0.000149697) | 0.064138 ± 0.000226274 (W 0.00114359) | 🔵 tlinalg-1lane 1.07× faster than `tlinalg-pool` |  |

</details>

<details open markdown="1">
<summary><code>lu</code>: f64</summary>

### lu, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `lu/n16/b1024` | 1.63192 ± 0.0401269 (W 0.0105477) | 0.217673 ± 7.07107e-05 (W 0.00131883) | 🔴 tlinalg-1lane 7.50× slower than `tlinalg-pool` |  |
| `lu/n32/b1024` | 6.22339 ± 0.106359 (W 0.0107215) | 0.773796 ± 0.00199404 (W 0.0022862) | 🔴 tlinalg-1lane 8.04× slower than `tlinalg-pool` |  |
| `lu/n4/b1024` | 0.205008 ± 0.00119501 (W 0.00163147) | 0.206328 ± 0.00265094 (W 0.00178562) | · |  |
| `lu/n64/b1024` | 24.5986 ± 0.442082 (W 0.0306705) | 3.25428 ± 0.0148697 (W 0.0133033) | 🔴 tlinalg-1lane 7.56× slower than `tlinalg-pool` |  |
| `lu/n8/b1024` | 0.520823 ± 0.00524744 (W 0.00329501) | 0.078797 ± 0.000707107 (W 0.000488508) | 🔴 tlinalg-1lane 6.61× slower than `tlinalg-pool` |  |

### lu, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `lu/n128/b1` | 0.088262 ± 0.00174655 (W 0.000177358) | 0.093237 ± 0.000141421 (W 0.000790165) | 🔵 tlinalg-1lane 1.06× faster than `tlinalg-pool` |  |

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64</summary>

### cholesky, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `cholesky/n16/b1024` | 0.571362 ± 0.00166877 (W 0.00103602) | 0.0758275 ± 0.000352846 (W 0.000167418) | 🔴 tlinalg-1lane 7.54× slower than `tlinalg-pool` |  |
| `cholesky/n32/b1024` | 2.09421 ± 0.0298392 (W 0.00607) | 0.272841 ± 0.000268701 (W 0.00102508) | 🔴 tlinalg-1lane 7.68× slower than `tlinalg-pool` |  |
| `cholesky/n4/b1024` | 0.140991 ± 7.70746e-05 (W 0.000566396) | 0.141791 ± 0.000148492 (W 0.00111191) | · |  |
| `cholesky/n64/b1024` | 9.65934 ± 0.145702 (W 0.0165508) | 1.33237 ± 0.0189787 (W 0.0161328) | 🔴 tlinalg-1lane 7.25× slower than `tlinalg-pool` |  |
| `cholesky/n8/b1024` | 0.257812 ± 0.000523259 (W 0.000861195) | 0.037349 ± 5.65685e-05 (W 8.80052e-05) | 🔴 tlinalg-1lane 6.90× slower than `tlinalg-pool` |  |

### cholesky, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `cholesky/n128/b1` | 0.031379 ± 2.82843e-05 (W 8.50035e-05) | 0.035934 ± 0.000120208 (W 0.000637535) | 🔵 tlinalg-1lane 1.15× faster than `tlinalg-pool` |  |

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64</summary>

### triangular_solve, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `triangular_solve/n16/b1024` | 0.363938 ± 0.000975807 (W 0.00134082) | 0.0510185 ± 0.000437699 (W 0.000211318) | 🔴 tlinalg-1lane 7.13× slower than `tlinalg-pool` |  |
| `triangular_solve/n32/b1024` | 0.815534 ± 0.00308299 (W 0.00141141) | 0.109661 ± 0.0004179 (W 0.000939416) | 🔴 tlinalg-1lane 7.44× slower than `tlinalg-pool` |  |
| `triangular_solve/n4/b1024` | 0.068808 ± 2.82843e-05 (W 9.04934e-05) | 0.013295 ± 3.53553e-05 (W 8.12189e-05) | 🔴 tlinalg-1lane 5.18× slower than `tlinalg-pool` |  |
| `triangular_solve/n64/b1024` | 3.68188 ± 0.0137037 (W 0.0365504) | 0.423407 ± 0.0251864 (W 0.00460739) | 🔴 tlinalg-1lane 8.70× slower than `tlinalg-pool` | `!` between-start range over 5% |
| `triangular_solve/n8/b1024` | 0.174424 ± 0.000339411 (W 0.00112573) | 0.026764 ± 0.000346482 (W 0.000103995) | 🔴 tlinalg-1lane 6.52× slower than `tlinalg-pool` |  |

### triangular_solve, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.004385 ± 3.53553e-05 (W 5.79405e-05) | 0.00784 ± 4.24264e-05 (W 5.15698e-05) | 🔵 tlinalg-1lane 1.79× faster than `tlinalg-pool` | dispatch-dominated (row under 20 us) |

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64</summary>

### svd_values, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `svd_values/n16/b1024` | 14.8427 ± 0.0718187 (W 0.0106172) | 1.88069 ± 0.00495611 (W 0.00280579) | 🔴 tlinalg-1lane 7.89× slower than `tlinalg-pool` |  |
| `svd_values/n32/b1024` | 45.3585 ± 0.145604 (W 0.0366411) | 5.71122 ± 0.000586899 (W 0.00517357) | 🔴 tlinalg-1lane 7.94× slower than `tlinalg-pool` |  |
| `svd_values/n4/b1024` | 1.94697 ± 0.00275772 (W 0.00271035) | 0.250677 ± 0.000558614 (W 0.00188474) | 🔴 tlinalg-1lane 7.77× slower than `tlinalg-pool` |  |
| `svd_values/n64/b1024` | 155.608 ± 0.487989 (W 0.157404) | 19.8914 ± 0.0147135 (W 0.010975) | 🔴 tlinalg-1lane 7.82× slower than `tlinalg-pool` |  |
| `svd_values/n8/b1024` | 5.32887 ± 0.0102806 (W 0.00284142) | 0.684923 ± 0.00174655 (W 0.00111304) | 🔴 tlinalg-1lane 7.78× slower than `tlinalg-pool` |  |

### svd_values, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `svd_values/n128/b1` | 0.62324 ± 0.00079196 (W 0.000931668) | 0.624175 ± 0.000459619 (W 0.00129679) | · |  |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64</summary>

### qr, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `qr/n16/b1024` | 4.24726 ± 0.0690461 (W 0.00375763) | 0.541888 ± 0.00316006 (W 0.00163838) | 🔴 tlinalg-1lane 7.84× slower than `tlinalg-pool` |  |
| `qr/n32/b1024` | 14.6662 ± 0.143595 (W 0.014707) | 1.85338 ± 0.0032237 (W 0.00529403) | 🔴 tlinalg-1lane 7.91× slower than `tlinalg-pool` |  |
| `qr/n4/b1024` | 0.555152 ± 0.027534 (W 0.00240568) | 0.073848 ± 0.000226274 (W 0.000291272) | 🔴 tlinalg-1lane 7.52× slower than `tlinalg-pool` | `!` between-start range over 5% |
| `qr/n64/b1024` | 58.8682 ± 0.100256 (W 0.0584578) | 7.50658 ± 0.0480104 (W 0.00547978) | 🔴 tlinalg-1lane 7.84× slower than `tlinalg-pool` |  |
| `qr/n8/b1024` | 1.48404 ± 0.0246413 (W 0.00372756) | 0.190644 ± 0.00039598 (W 0.00108543) | 🔴 tlinalg-1lane 7.78× slower than `tlinalg-pool` |  |

### qr, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `qr/n512/b1` | 8.50868 ± 0.00516895 (W 0.00496006) | 2.71039 ± 0.035757 (W 0.0204336) | 🔴 tlinalg-1lane 3.14× slower than `tlinalg-pool` |  |

### qr, canary-rectangular

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `qr/4096x256/b1` | 27.027 ± 0.107046 (W 0.00688163) | 9.1509 ± 0.0058902 (W 0.0163072) | 🔴 tlinalg-1lane 2.95× slower than `tlinalg-pool` |  |

</details>

<details open markdown="1">
<summary><code>rank_revealing_qr</code>: f64</summary>

### rank_revealing_qr, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `rank_revealing_qr/n16/b1024` | 5.70593 ± 0.0387693 (W 0.00403445) | 0.725277 ± 0.00568514 (W 0.00149725) | 🔴 tlinalg-1lane 7.87× slower than `tlinalg-pool` |  |
| `rank_revealing_qr/n32/b1024` | 21.3989 ± 0.29052 (W 0.00837969) | 2.69233 ± 0.0285445 (W 0.00259785) | 🔴 tlinalg-1lane 7.95× slower than `tlinalg-pool` |  |
| `rank_revealing_qr/n4/b1024` | 0.840368 ± 0.0130885 (W 0.00215891) | 0.112937 ± 0.000622254 (W 0.00072149) | 🔴 tlinalg-1lane 7.44× slower than `tlinalg-pool` |  |
| `rank_revealing_qr/n64/b1024` | 80.4134 ± 0.861129 (W 0.0405169) | 10.2921 ± 0.0694146 (W 0.0115658) | 🔴 tlinalg-1lane 7.81× slower than `tlinalg-pool` |  |
| `rank_revealing_qr/n8/b1024` | 2.06992 ± 0.00803203 (W 0.00628518) | 0.265931 ± 0.000113844 (W 0.0010695) | 🔴 tlinalg-1lane 7.78× slower than `tlinalg-pool` |  |

### rank_revealing_qr, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `rank_revealing_qr/n512/b1` | 16.9255 ± 0.0162698 (W 0.0230071) | 4.4567 ± 0.00243315 (W 0.00756041) | 🔴 tlinalg-1lane 3.80× slower than `tlinalg-pool` |  |

### rank_revealing_qr, canary-rectangular

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `rank_revealing_qr/4096x256/b1` | 54.592 ± 0.00644811 (W 0.017948) | 11.5699 ± 0.0182914 (W 0.0274963) | 🔴 tlinalg-1lane 4.72× slower than `tlinalg-pool` |  |

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64</summary>

### svd_thin, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `svd_thin/n16/b1024` | 26.5792 ± 0.0729218 (W 0.0524182) | 3.51328 ± 0.215399 (W 0.00254956) | 🔴 tlinalg-1lane 7.57× slower than `tlinalg-pool` | `!` between-start range over 5% |
| `svd_thin/n32/b1024` | 103.43 ± 0.0832081 (W 0.0349854) | 14.048 ± 0.753313 (W 0.0104998) | 🔴 tlinalg-1lane 7.36× slower than `tlinalg-pool` | `!` between-start range over 5% |
| `svd_thin/n4/b1024` | 2.66273 ± 0.00605283 (W 0.00161235) | 0.347305 ± 0.00744513 (W 0.00100399) | 🔴 tlinalg-1lane 7.67× slower than `tlinalg-pool` |  |
| `svd_thin/n64/b1024` | 399.253 ± 2.33856 (W 0.267072) | 50.3285 ± 0.267512 (W 0.0279468) | 🔴 tlinalg-1lane 7.93× slower than `tlinalg-pool` |  |
| `svd_thin/n8/b1024` | 8.02675 ± 0.0275687 (W 0.00572366) | 1.01719 ± 0.00210718 (W 0.00120783) | 🔴 tlinalg-1lane 7.89× slower than `tlinalg-pool` |  |

### svd_thin, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `svd_thin/n512/b1` | 52.4234 ± 0.129474 (W 0.0307373) | 19.0357 ± 0.0198902 (W 0.0175543) | 🔴 tlinalg-1lane 2.75× slower than `tlinalg-pool` |  |

### svd_thin, canary-rectangular

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `svd_thin/4096x256/b1` | 42.3668 ± 0.765857 (W 0.13726) | 14.8391 ± 0.0131239 (W 0.0261991) | 🔴 tlinalg-1lane 2.86× slower than `tlinalg-pool` |  |

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64</summary>

### eigh, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `eigh/n16/b1024` | 17.5254 ± 0.0676037 (W 0.00553376) | 2.20713 ± 0.00103238 (W 0.00219139) | 🔴 tlinalg-1lane 7.94× slower than `tlinalg-pool` |  |
| `eigh/n32/b1024` | 55.8082 ± 0.229796 (W 0.0165976) | 7.03491 ± 0.00381838 (W 0.00827602) | 🔴 tlinalg-1lane 7.93× slower than `tlinalg-pool` |  |
| `eigh/n4/b1024` | 1.70125 ± 0.00112501 (W 0.00171898) | 0.220358 ± 0.000275772 (W 0.00383294) | 🔴 tlinalg-1lane 7.72× slower than `tlinalg-pool` |  |
| `eigh/n64/b1024` | 178.091 ± 0.0155182 (W 0.0559326) | 22.4551 ± 0.029323 (W 0.0134437) | 🔴 tlinalg-1lane 7.93× slower than `tlinalg-pool` |  |
| `eigh/n8/b1024` | 5.41477 ± 0.00963009 (W 0.0328691) | 0.686758 ± 0.0011738 (W 0.00168295) | 🔴 tlinalg-1lane 7.88× slower than `tlinalg-pool` |  |

### eigh, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `eigh/n512/b1` | 16.8426 ± 0.0358623 (W 0.0100792) | 4.91347 ± 0.0157756 (W 0.0128867) | 🔴 tlinalg-1lane 3.43× slower than `tlinalg-pool` |  |

</details>

<details open markdown="1">
<summary><code>eigvalsh</code>: f64</summary>

### eigvalsh, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `eigvalsh/n16/b1024` | 10.319 ± 0.0752128 (W 0.00782059) | 1.31152 ± 0.00222668 (W 0.00261747) | 🔴 tlinalg-1lane 7.87× slower than `tlinalg-pool` |  |
| `eigvalsh/n32/b1024` | 36.5303 ± 0.0334179 (W 0.0176818) | 4.62396 ± 0.0208589 (W 0.00439498) | 🔴 tlinalg-1lane 7.90× slower than `tlinalg-pool` |  |
| `eigvalsh/n4/b1024` | 1.24872 ± 0.000536694 (W 0.0031628) | 0.162875 ± 5.65685e-05 (W 0.000785919) | 🔴 tlinalg-1lane 7.67× slower than `tlinalg-pool` |  |
| `eigvalsh/n64/b1024` | 130.443 ± 0.312434 (W 0.0811672) | 16.4734 ± 0.107979 (W 0.013539) | 🔴 tlinalg-1lane 7.92× slower than `tlinalg-pool` |  |
| `eigvalsh/n8/b1024` | 3.45991 ± 0.0119848 (W 0.00409883) | 0.442546 ± 0.00181019 (W 0.00130131) | 🔴 tlinalg-1lane 7.82× slower than `tlinalg-pool` |  |

### eigvalsh, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `eigvalsh/n512/b1` | 11.8476 ± 0.022032 (W 0.00763644) | 7.25961 ± 0.00685186 (W 0.0160077) | 🔴 tlinalg-1lane 1.63× slower than `tlinalg-pool` |  |

</details>

<details open markdown="1">
<summary><code>householder_factor</code>: f64</summary>

### householder_factor, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `householder_factor/n16/b1024` | 2.64523 ± 0.0443907 (W 0.00237458) | 0.341004 ± 0.00296278 (W 0.000962873) | 🔴 tlinalg-1lane 7.76× slower than `tlinalg-pool` |  |
| `householder_factor/n32/b1024` | 8.69879 ± 0.107095 (W 0.00356182) | 1.1175 ± 0.00154927 (W 0.00141186) | 🔴 tlinalg-1lane 7.78× slower than `tlinalg-pool` |  |
| `householder_factor/n4/b1024` | 0.355244 ± 0.000106066 (W 0.00234389) | 0.0488485 ± 9.97021e-05 (W 0.000505124) | 🔴 tlinalg-1lane 7.27× slower than `tlinalg-pool` |  |
| `householder_factor/n64/b1024` | 29.4372 ± 0.215506 (W 0.0193829) | 3.73374 ± 0.0206115 (W 0.00702496) | 🔴 tlinalg-1lane 7.88× slower than `tlinalg-pool` |  |
| `householder_factor/n8/b1024` | 0.915701 ± 0.00120208 (W 0.00101684) | 0.118421 ± 0.000331633 (W 0.000658287) | 🔴 tlinalg-1lane 7.73× slower than `tlinalg-pool` |  |

### householder_factor, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `householder_factor/n512/b1` | 3.16386 ± 0.00264458 (W 0.00333462) | 1.11731 ± 0.00131522 (W 0.00193709) | 🔴 tlinalg-1lane 2.83× slower than `tlinalg-pool` |  |

### householder_factor, canary-rectangular

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `householder_factor/4096x256/b1` | 10.1095 ± 0.000389616 (W 0.00460545) | 3.2238 ± 0.00670974 (W 0.0067202) | 🔴 tlinalg-1lane 3.14× slower than `tlinalg-pool` |  |

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64</summary>

### householder_apply, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `householder_apply/n16/b1024` | 1.4779 ± 0.00103238 (W 0.00164835) | 0.190934 ± 2.82843e-05 (W 0.000734578) | 🔴 tlinalg-1lane 7.74× slower than `tlinalg-pool` |  |
| `householder_apply/n32/b1024` | 6.07357 ± 0.0225772 (W 0.00848314) | 0.767991 ± 0.00456084 (W 0.00199957) | 🔴 tlinalg-1lane 7.91× slower than `tlinalg-pool` |  |
| `householder_apply/n4/b1024` | 0.15536 ± 0.00013435 (W 0.000712436) | 0.0248345 ± 0.00024678 (W 0.000141008) | 🔴 tlinalg-1lane 6.26× slower than `tlinalg-pool` |  |
| `householder_apply/n64/b1024` | 31.3415 ± 0.0807346 (W 0.0770391) | 4.09267 ± 0.046307 (W 0.0160013) | 🔴 tlinalg-1lane 7.66× slower than `tlinalg-pool` |  |
| `householder_apply/n8/b1024` | 0.435291 ± 0.00163271 (W 0.00174376) | 0.060568 ± 0.000537401 (W 0.00290011) | 🔴 tlinalg-1lane 7.19× slower than `tlinalg-pool` |  |

### householder_apply, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `householder_apply/n512/b1` | 4.27602 ± 0.0942043 (W 0.00733491) | 0.783015 ± 0.0032237 (W 0.00285861) | 🔴 tlinalg-1lane 5.46× slower than `tlinalg-pool` |  |

</details>

<details open markdown="1">
<summary><code>svd_full</code>: f64</summary>

### svd_full, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `svd_full/n16/b1024` | 26.8912 ± 0.513958 (W 0.0172196) | 3.74343 ± 0.387178 (W 0.00976543) | 🔴 tlinalg-1lane 7.18× slower than `tlinalg-pool` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_full/n32/b1024` | 103.1 ± 0.11189 (W 0.057932) | 13.6657 ± 1.02221 (W 0.00946104) | 🔴 tlinalg-1lane 7.54× slower than `tlinalg-pool` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_full/n4/b1024` | 2.66281 ± 0.0127201 (W 0.00764674) | 0.347384 ± 0.00491439 (W 0.00149053) | 🔴 tlinalg-1lane 7.67× slower than `tlinalg-pool` |  |
| `svd_full/n64/b1024` | 397.457 ± 0.404409 (W 0.367874) | 50.1439 ± 0.167933 (W 0.0173532) | 🔴 tlinalg-1lane 7.93× slower than `tlinalg-pool` |  |
| `svd_full/n8/b1024` | 8.05927 ± 0.0758556 (W 0.00540538) | 1.05048 ± 0.0407633 (W 0.00202636) | 🔴 tlinalg-1lane 7.67× slower than `tlinalg-pool` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>eig</code>: f64</summary>

### eig, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `eig/n16/b1024` | 46.9696 ± 0.00391879 (W 0.0160878) | 5.94464 ± 0.00986485 (W 0.00865693) | 🔴 tlinalg-1lane 7.90× slower than `tlinalg-pool` |  |
| `eig/n32/b1024` | 187.14 ± 0.335591 (W 0.0607071) | 23.5128 ± 0.0107615 (W 0.0164125) | 🔴 tlinalg-1lane 7.96× slower than `tlinalg-pool` |  |
| `eig/n4/b1024` | 4.34441 ± 0.0222802 (W 0.00252525) | 0.552167 ± 0.000333047 (W 0.000718312) | 🔴 tlinalg-1lane 7.87× slower than `tlinalg-pool` |  |
| `eig/n64/b1024` | 893.185 ± 0.958422 (W 0.387405) | 114.589 ± 0.0802312 (W 0.202246) | 🔴 tlinalg-1lane 7.79× slower than `tlinalg-pool` |  |
| `eig/n8/b1024` | 13.7563 ± 0.00375403 (W 0.00682205) | 1.73528 ± 0.0036416 (W 0.00268411) | 🔴 tlinalg-1lane 7.93× slower than `tlinalg-pool` |  |

</details>

<details open markdown="1">
<summary><code>eigvals</code>: f64</summary>

### eigvals, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `eigvals/n16/b1024` | 31.5604 ± 0.0847574 (W 0.0221385) | 3.98084 ± 0.0308362 (W 0.0037302) | 🔴 tlinalg-1lane 7.93× slower than `tlinalg-pool` |  |
| `eigvals/n32/b1024` | 131.891 ± 0.0857537 (W 0.0406332) | 16.6038 ± 0.0215519 (W 0.00620588) | 🔴 tlinalg-1lane 7.94× slower than `tlinalg-pool` |  |
| `eigvals/n4/b1024` | 2.12062 ± 0.00182434 (W 0.0014941) | 0.273761 ± 0.000707814 (W 0.00135891) | 🔴 tlinalg-1lane 7.75× slower than `tlinalg-pool` |  |
| `eigvals/n64/b1024` | 591.588 ± 2.93819 (W 0.207833) | 74.3139 ± 0.0318976 (W 0.0373868) | 🔴 tlinalg-1lane 7.96× slower than `tlinalg-pool` |  |
| `eigvals/n8/b1024` | 8.25149 ± 0.000204354 (W 0.0334099) | 1.04879 ± 0.00320319 (W 0.00187724) | 🔴 tlinalg-1lane 7.87× slower than `tlinalg-pool` |  |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64</summary>

### full_piv_lu, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `full_piv_lu/n16/b1024` | 2.84919 ± 0.0183211 (W 0.00968114) | 0.385648 ± 0.00329512 (W 0.00184121) | 🔴 tlinalg-1lane 7.39× slower than `tlinalg-pool` |  |
| `full_piv_lu/n32/b1024` | 11.3538 ± 0.0223863 (W 0.0190031) | 1.48088 ± 0.0278091 (W 0.00195991) | 🔴 tlinalg-1lane 7.67× slower than `tlinalg-pool` |  |
| `full_piv_lu/n4/b1024` | 0.392483 ± 0.000826608 (W 0.00257949) | 0.397878 ± 0.00408708 (W 0.00186534) | · |  |
| `full_piv_lu/n64/b1024` | 46.5135 ± 0.0176063 (W 0.0193686) | 6.51561 ± 0.00646366 (W 0.0495052) | 🔴 tlinalg-1lane 7.14× slower than `tlinalg-pool` |  |
| `full_piv_lu/n8/b1024` | 0.991148 ± 0.00818759 (W 0.00581197) | 0.139711 ± 0.00224224 (W 0.00138819) | 🔴 tlinalg-1lane 7.09× slower than `tlinalg-pool` |  |

</details>

<details open markdown="1">
<summary><code>full_piv_lu_solve</code>: f64</summary>

### full_piv_lu_solve, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `full_piv_lu_solve/n16/b1024` | 2.85769 ± 0.0371924 (W 0.00940641) | 0.384277 ± 0.00180949 (W 0.00201647) | 🔴 tlinalg-1lane 7.44× slower than `tlinalg-pool` |  |
| `full_piv_lu_solve/n32/b1024` | 8.923 ± 0.0281634 (W 0.01234) | 1.19671 ± 0.0136189 (W 0.00671672) | 🔴 tlinalg-1lane 7.46× slower than `tlinalg-pool` |  |
| `full_piv_lu_solve/n4/b1024` | 0.478634 ± 0.0142687 (W 0.0059841) | 0.066678 ± 0.000339411 (W 0.000364477) | 🔴 tlinalg-1lane 7.18× slower than `tlinalg-pool` |  |
| `full_piv_lu_solve/n64/b1024` | 36.0933 ± 0.0506904 (W 0.0231639) | 4.91557 ± 0.0101046 (W 0.00771966) | 🔴 tlinalg-1lane 7.34× slower than `tlinalg-pool` |  |
| `full_piv_lu_solve/n8/b1024` | 1.13513 ± 0.0221105 (W 0.00445014) | 0.150515 ± 0.000338704 (W 0.00163757) | 🔴 tlinalg-1lane 7.54× slower than `tlinalg-pool` |  |

</details>

<details markdown="1">
<summary><code>lu_factor</code>: c64</summary>

### lu_factor, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `lu_factor/n16/b1024` | 1.80533 ± 0.0129181 (W 0.00300746) | 0.243577 ± 0.0011243 (W 0.000900835) | 🔴 tlinalg-1lane 7.41× slower than `tlinalg-pool` |  |
| `lu_factor/n32/b1024` | 7.33548 ± 0.138157 (W 0.0112202) | 0.947025 ± 0.00881762 (W 0.00371629) | 🔴 tlinalg-1lane 7.75× slower than `tlinalg-pool` |  |
| `lu_factor/n4/b1024` | 0.237692 ± 0.00312541 (W 0.000842171) | 0.048314 ± 0.000869741 (W 0.000276289) | 🔴 tlinalg-1lane 4.92× slower than `tlinalg-pool` |  |
| `lu_factor/n64/b1024` | 33.6966 ± 0.190128 (W 0.0399721) | 4.39379 ± 0.00667438 (W 0.0074077) | 🔴 tlinalg-1lane 7.67× slower than `tlinalg-pool` |  |
| `lu_factor/n8/b1024` | 0.555787 ± 0.00106702 (W 0.001387) | 0.084542 ± 0.00200111 (W 0.000661208) | 🔴 tlinalg-1lane 6.57× slower than `tlinalg-pool` |  |

### lu_factor, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `lu_factor/n128/b1` | 0.134816 ± 0.000650538 (W 0.000984799) | 0.095197 ± 0.000311127 (W 0.000734557) | 🔴 tlinalg-1lane 1.42× slower than `tlinalg-pool` |  |

</details>

<details markdown="1">
<summary><code>lu_solve_prepared</code>: c64</summary>

### lu_solve_prepared, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `lu_solve_prepared/n16/b1024` | 0.906181 ± 0.00120208 (W 0.000922996) | 0.128086 ± 9.89949e-05 (W 0.000238718) | 🔴 tlinalg-1lane 7.07× slower than `tlinalg-pool` |  |
| `lu_solve_prepared/n32/b1024` | 2.64162 ± 0.0116178 (W 0.0048575) | 0.349994 ± 0.00187383 (W 0.00151922) | 🔴 tlinalg-1lane 7.55× slower than `tlinalg-pool` |  |
| `lu_solve_prepared/n4/b1024` | 0.117751 ± 0.000247487 (W 0.000541813) | 0.0258495 ± 8.55599e-05 (W 0.000292686) | 🔴 tlinalg-1lane 4.56× slower than `tlinalg-pool` |  |
| `lu_solve_prepared/n64/b1024` | 16.8264 ± 0.282275 (W 0.0950529) | 2.31461 ± 0.0637082 (W 0.0112386) | 🔴 tlinalg-1lane 7.27× slower than `tlinalg-pool` |  |
| `lu_solve_prepared/n8/b1024` | 0.360928 ± 0.000170413 (W 0.00119705) | 0.058218 ± 0.000212132 (W 0.000173297) | 🔴 tlinalg-1lane 6.20× slower than `tlinalg-pool` |  |

### lu_solve_prepared, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `lu_solve_prepared/n128/b1` | 0.0182845 ± 7.84889e-05 (W 8.204e-05) | 0.0221095 ± 7.00036e-05 (W 6.75622e-05) | 🔵 tlinalg-1lane 1.21× faster than `tlinalg-pool` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>lu_factor_solve</code>: c64</summary>

### lu_factor_solve, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `lu_factor_solve/n16/b1024` | 2.81524 ± 0.0277893 (W 0.0039144) | 0.364074 ± 0.00335946 (W 0.000899745) | 🔴 tlinalg-1lane 7.73× slower than `tlinalg-pool` |  |
| `lu_factor_solve/n32/b1024` | 9.96749 ± 0.0213751 (W 0.0103563) | 1.27577 ± 0.00569857 (W 0.00719704) | 🔴 tlinalg-1lane 7.81× slower than `tlinalg-pool` |  |
| `lu_factor_solve/n4/b1024` | 0.355409 ± 0.00101753 (W 0.00186241) | 0.060378 ± 0.000890955 (W 0.000162388) | 🔴 tlinalg-1lane 5.89× slower than `tlinalg-pool` |  |
| `lu_factor_solve/n64/b1024` | 42.0708 ± 0.438598 (W 0.0699869) | 5.36558 ± 0.0431738 (W 0.0174888) | 🔴 tlinalg-1lane 7.84× slower than `tlinalg-pool` |  |
| `lu_factor_solve/n8/b1024` | 0.918401 ± 0.00292742 (W 0.00245736) | 0.126451 ± 0.0020294 (W 0.00112173) | 🔴 tlinalg-1lane 7.26× slower than `tlinalg-pool` |  |

### lu_factor_solve, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `lu_factor_solve/n128/b1` | 0.156855 ± 0.000240416 (W 0.000824648) | 0.114307 ± 0.000156271 (W 0.000676602) | 🔴 tlinalg-1lane 1.37× slower than `tlinalg-pool` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64</summary>

### solve, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `solve/n16/b1024` | 3.00035 ± 0.0437685 (W 0.00262909) | 0.387883 ± 0.00154856 (W 0.00160075) | 🔴 tlinalg-1lane 7.74× slower than `tlinalg-pool` |  |
| `solve/n32/b1024` | 10.4899 ± 0.114512 (W 0.0229125) | 1.37267 ± 0.0200528 (W 0.00328435) | 🔴 tlinalg-1lane 7.64× slower than `tlinalg-pool` |  |
| `solve/n4/b1024` | 0.455666 ± 0.00103167 (W 0.00284748) | 0.064028 ± 0.000452548 (W 0.000320294) | 🔴 tlinalg-1lane 7.12× slower than `tlinalg-pool` |  |
| `solve/n64/b1024` | 40.5912 ± 0.930381 (W 0.0306428) | 5.3312 ± 0.0500052 (W 0.0111704) | 🔴 tlinalg-1lane 7.61× slower than `tlinalg-pool` |  |
| `solve/n8/b1024` | 1.08403 ± 0.00151321 (W 0.00475797) | 0.147315 ± 0.00492076 (W 0.00256269) | 🔴 tlinalg-1lane 7.36× slower than `tlinalg-pool` |  |

### solve, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `solve/n128/b1` | 0.1642 ± 0.000374767 (W 0.00127049) | 0.133041 ± 6.36396e-05 (W 0.000933735) | 🔴 tlinalg-1lane 1.23× slower than `tlinalg-pool` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: c64</summary>

### lu, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `lu/n16/b1024` | 2.60632 ± 0.00631446 (W 0.0134491) | 0.34027 ± 0.00113208 (W 0.00188259) | 🔴 tlinalg-1lane 7.66× slower than `tlinalg-pool` |  |
| `lu/n32/b1024` | 11.7867 ± 0.122742 (W 0.0412153) | 1.56051 ± 0.00490025 (W 0.00621696) | 🔴 tlinalg-1lane 7.55× slower than `tlinalg-pool` |  |
| `lu/n4/b1024` | 0.377178 ± 0.00168291 (W 0.00524643) | 0.0584685 ± 0.000183141 (W 0.000440184) | 🔴 tlinalg-1lane 6.45× slower than `tlinalg-pool` |  |
| `lu/n64/b1024` | 45.0922 ± 0.643708 (W 0.266371) | 6.55368 ± 0.0381399 (W 0.0731293) | 🔴 tlinalg-1lane 6.88× slower than `tlinalg-pool` |  |
| `lu/n8/b1024` | 0.847493 ± 0.01393 (W 0.00277559) | 0.120906 ± 0.00127279 (W 0.00116471) | 🔴 tlinalg-1lane 7.01× slower than `tlinalg-pool` |  |

### lu, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `lu/n128/b1` | 0.186974 ± 0.00114551 (W 0.00221099) | 0.15475 ± 0.000431335 (W 0.000816391) | 🔴 tlinalg-1lane 1.21× slower than `tlinalg-pool` |  |

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64</summary>

### cholesky, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `cholesky/n16/b1024` | 0.869337 ± 0.0215166 (W 0.00303651) | 0.114857 ± 0.00110309 (W 0.00121141) | 🔴 tlinalg-1lane 7.57× slower than `tlinalg-pool` |  |
| `cholesky/n32/b1024` | 4.00567 ± 0.140229 (W 0.0125732) | 0.524509 ± 0.0312888 (W 0.00412968) | 🔴 tlinalg-1lane 7.64× slower than `tlinalg-pool` | `!` between-start range over 5% |
| `cholesky/n4/b1024` | 0.153996 ± 0.000960958 (W 0.0004084) | 0.0234045 ± 0.000260922 (W 9.96475e-05) | 🔴 tlinalg-1lane 6.58× slower than `tlinalg-pool` |  |
| `cholesky/n64/b1024` | 20.9002 ± 0.120205 (W 0.024403) | 3.03134 ± 0.0073532 (W 0.0297922) | 🔴 tlinalg-1lane 6.89× slower than `tlinalg-pool` |  |
| `cholesky/n8/b1024` | 0.294691 ± 0.00854185 (W 0.0016679) | 0.041394 ± 0.000162635 (W 0.000130657) | 🔴 tlinalg-1lane 7.12× slower than `tlinalg-pool` |  |

### cholesky, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `cholesky/n128/b1` | 0.084847 ± 0.00066468 (W 0.000538085) | 0.082417 ± 0.00120208 (W 0.000607149) | · |  |

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64</summary>

### triangular_solve, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `triangular_solve/n16/b1024` | 0.688663 ± 0.00369817 (W 0.00145979) | 0.092362 ± 0.000289914 (W 0.000378421) | 🔴 tlinalg-1lane 7.46× slower than `tlinalg-pool` |  |
| `triangular_solve/n32/b1024` | 1.84969 ± 0.00707743 (W 0.00468869) | 0.229033 ± 0.00111723 (W 0.00109589) | 🔴 tlinalg-1lane 8.08× slower than `tlinalg-pool` |  |
| `triangular_solve/n4/b1024` | 0.124246 ± 0.000254558 (W 0.00059026) | 0.020914 ± 0.000756604 (W 8.92765e-05) | 🔴 tlinalg-1lane 5.94× slower than `tlinalg-pool` | `!` between-start range over 5% |
| `triangular_solve/n64/b1024` | 9.09863 ± 0.240734 (W 0.265077) | 1.32858 ± 0.00168928 (W 0.00685292) | 🔴 tlinalg-1lane 6.85× slower than `tlinalg-pool` |  |
| `triangular_solve/n8/b1024` | 0.307165 ± 0.01231 (W 0.00166776) | 0.043969 ± 0.000268701 (W 0.000177997) | 🔴 tlinalg-1lane 6.99× slower than `tlinalg-pool` | `!` between-start range over 5% |

### triangular_solve, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.011055 ± 6.36396e-05 (W 5.19583e-05) | 0.014564 ± 4.94975e-05 (W 0.000119645) | 🔵 tlinalg-1lane 1.32× faster than `tlinalg-pool` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64</summary>

### svd_values, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `svd_values/n16/b1024` | 16.9329 ± 0.0166729 (W 0.00456259) | 2.15041 ± 0.0053033 (W 0.00219884) | 🔴 tlinalg-1lane 7.87× slower than `tlinalg-pool` |  |
| `svd_values/n32/b1024` | 55.5038 ± 0.392955 (W 0.0184679) | 7.11842 ± 0.177853 (W 0.00738211) | 🔴 tlinalg-1lane 7.80× slower than `tlinalg-pool` |  |
| `svd_values/n4/b1024` | 2.33734 ± 0.00395273 (W 0.00213867) | 0.30069 ± 0.00154079 (W 0.00095791) | 🔴 tlinalg-1lane 7.77× slower than `tlinalg-pool` |  |
| `svd_values/n64/b1024` | 219.87 ± 0.479533 (W 0.141969) | 27.6891 ± 0.0432728 (W 0.00997108) | 🔴 tlinalg-1lane 7.94× slower than `tlinalg-pool` |  |
| `svd_values/n8/b1024` | 6.11936 ± 0.00789768 (W 0.0041721) | 0.778245 ± 0.0035921 (W 0.00197195) | 🔴 tlinalg-1lane 7.86× slower than `tlinalg-pool` |  |

### svd_values, canary-factor

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `svd_values/n128/b1` | 1.06648 ± 0.00628618 (W 0.0107345) | 1.06084 ± 0.00133643 (W 0.00988235) | · |  |

</details>

<details markdown="1">
<summary><code>qr</code>: c64</summary>

### qr, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `qr/n16/b1024` | 5.62793 ± 0.0782527 (W 0.00735249) | 0.739652 ± 0.00267923 (W 0.0017052) | 🔴 tlinalg-1lane 7.61× slower than `tlinalg-pool` |  |
| `qr/n32/b1024` | 25.974 ± 0.39418 (W 0.0561018) | 3.42049 ± 0.0183204 (W 0.00597944) | 🔴 tlinalg-1lane 7.59× slower than `tlinalg-pool` |  |
| `qr/n4/b1024` | 0.590456 ± 0.00538108 (W 0.0013808) | 0.079822 ± 0.000516188 (W 0.000399344) | 🔴 tlinalg-1lane 7.40× slower than `tlinalg-pool` |  |
| `qr/n64/b1024` | 142.952 ± 0.871688 (W 0.0768305) | 18.337 ± 0.0224429 (W 0.0190422) | 🔴 tlinalg-1lane 7.80× slower than `tlinalg-pool` |  |
| `qr/n8/b1024` | 1.65695 ± 0.010217 (W 0.00300277) | 0.220698 ± 0.000445477 (W 0.00118139) | 🔴 tlinalg-1lane 7.51× slower than `tlinalg-pool` |  |

### qr, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `qr/n512/b1` | 26.5083 ± 0.0185106 (W 0.02256) | 5.53381 ± 0.0322434 (W 0.0216741) | 🔴 tlinalg-1lane 4.79× slower than `tlinalg-pool` |  |

### qr, canary-rectangular

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `qr/4096x256/b1` | 87.7404 ± 0.160295 (W 0.0804737) | 21.0153 ± 0.0117302 (W 0.0226206) | 🔴 tlinalg-1lane 4.18× slower than `tlinalg-pool` |  |

</details>

<details markdown="1">
<summary><code>rank_revealing_qr</code>: c64</summary>

### rank_revealing_qr, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `rank_revealing_qr/n16/b1024` | 7.75983 ± 0.0192192 (W 0.00369418) | 0.983003 ± 0.000459619 (W 0.00121242) | 🔴 tlinalg-1lane 7.89× slower than `tlinalg-pool` |  |
| `rank_revealing_qr/n32/b1024` | 35.5976 ± 0.219713 (W 0.0655683) | 4.54526 ± 0.0080398 (W 0.00811494) | 🔴 tlinalg-1lane 7.83× slower than `tlinalg-pool` |  |
| `rank_revealing_qr/n4/b1024` | 1.062 ± 0.012805 (W 0.00229918) | 0.139225 ± 0.000622254 (W 0.000768162) | 🔴 tlinalg-1lane 7.63× slower than `tlinalg-pool` |  |
| `rank_revealing_qr/n64/b1024` | 174.199 ± 0.252378 (W 0.0648883) | 22.3902 ± 0.0333175 (W 0.0349224) | 🔴 tlinalg-1lane 7.78× slower than `tlinalg-pool` |  |
| `rank_revealing_qr/n8/b1024` | 2.56383 ± 0.00229103 (W 0.00321101) | 0.32936 ± 0.000594677 (W 0.000929048) | 🔴 tlinalg-1lane 7.78× slower than `tlinalg-pool` |  |

### rank_revealing_qr, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `rank_revealing_qr/n512/b1` | 41.1884 ± 0.0305887 (W 0.0213097) | 7.96198 ± 0.0582076 (W 0.0102086) | 🔴 tlinalg-1lane 5.17× slower than `tlinalg-pool` |  |

### rank_revealing_qr, canary-rectangular

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `rank_revealing_qr/4096x256/b1` | 132.895 ± 0.177102 (W 0.161368) | 25.2009 ± 0.0318686 (W 0.0326566) | 🔴 tlinalg-1lane 5.27× slower than `tlinalg-pool` |  |

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64</summary>

### svd_thin, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `svd_thin/n16/b1024` | 32.6825 ± 0.769563 (W 0.0362583) | 4.19804 ± 0.223516 (W 0.00569024) | 🔴 tlinalg-1lane 7.79× slower than `tlinalg-pool` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n32/b1024` | 137.381 ± 0.257494 (W 0.0328141) | 17.5788 ± 0.0991123 (W 0.0142676) | 🔴 tlinalg-1lane 7.82× slower than `tlinalg-pool` |  |
| `svd_thin/n4/b1024` | 3.52888 ± 0.0139152 (W 0.00162227) | 0.448926 ± 0.000212132 (W 0.00157179) | 🔴 tlinalg-1lane 7.86× slower than `tlinalg-pool` |  |
| `svd_thin/n64/b1024` | 602.33 ± 0.310099 (W 0.13085) | 76.3378 ± 0.237743 (W 0.0337605) | 🔴 tlinalg-1lane 7.89× slower than `tlinalg-pool` |  |
| `svd_thin/n8/b1024` | 9.83989 ± 0.03208 (W 0.0058193) | 1.23933 ± 0.00183211 (W 0.00278543) | 🔴 tlinalg-1lane 7.94× slower than `tlinalg-pool` |  |

### svd_thin, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `svd_thin/n512/b1` | 114.427 ± 0.247799 (W 0.12237) | 37.7784 ± 0.0859955 (W 0.186701) | 🔴 tlinalg-1lane 3.03× slower than `tlinalg-pool` |  |

### svd_thin, canary-rectangular

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `svd_thin/4096x256/b1` | 142.903 ± 0.843291 (W 0.765553) | 45.9835 ± 0.0499408 (W 0.0898222) | 🔴 tlinalg-1lane 3.11× slower than `tlinalg-pool` |  |

</details>

<details markdown="1">
<summary><code>eigh</code>: c64</summary>

### eigh, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `eigh/n16/b1024` | 19.5176 ± 0.0133926 (W 0.00860853) | 2.46777 ± 0.00201455 (W 0.00221434) | 🔴 tlinalg-1lane 7.91× slower than `tlinalg-pool` |  |
| `eigh/n32/b1024` | 67.5293 ± 0.0931875 (W 0.0298069) | 8.51209 ± 0.0101541 (W 0.0113161) | 🔴 tlinalg-1lane 7.93× slower than `tlinalg-pool` |  |
| `eigh/n4/b1024` | 1.98569 ± 0.00822365 (W 0.00212987) | 0.257072 ± 0.0014425 (W 0.0009112) | 🔴 tlinalg-1lane 7.72× slower than `tlinalg-pool` |  |
| `eigh/n64/b1024` | 262.628 ± 0.0840411 (W 0.055943) | 33.2357 ± 0.0503092 (W 0.00810994) | 🔴 tlinalg-1lane 7.90× slower than `tlinalg-pool` |  |
| `eigh/n8/b1024` | 6.02655 ± 0.0184838 (W 0.00801288) | 0.762865 ± 0.000255266 (W 0.00191492) | 🔴 tlinalg-1lane 7.90× slower than `tlinalg-pool` |  |

### eigh, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `eigh/n512/b1` | 44.4137 ± 0.0358355 (W 0.0197538) | 9.3454 ± 0.0760331 (W 0.01823) | 🔴 tlinalg-1lane 4.75× slower than `tlinalg-pool` |  |

</details>

<details markdown="1">
<summary><code>eigvalsh</code>: c64</summary>

### eigvalsh, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `eigvalsh/n16/b1024` | 10.6801 ± 0.00582656 (W 0.00910639) | 1.35326 ± 0.000961665 (W 0.0026239) | 🔴 tlinalg-1lane 7.89× slower than `tlinalg-pool` |  |
| `eigvalsh/n32/b1024` | 40.4671 ± 0.071451 (W 0.0426101) | 5.12804 ± 0.0171961 (W 0.00577501) | 🔴 tlinalg-1lane 7.89× slower than `tlinalg-pool` |  |
| `eigvalsh/n4/b1024` | 1.34431 ± 0.00360554 (W 0.00180879) | 0.174704 ± 0.000480833 (W 0.00567522) | 🔴 tlinalg-1lane 7.69× slower than `tlinalg-pool` |  |
| `eigvalsh/n64/b1024` | 162.279 ± 0.139828 (W 0.0877005) | 20.55 ± 0.074365 (W 0.0219286) | 🔴 tlinalg-1lane 7.90× slower than `tlinalg-pool` |  |
| `eigvalsh/n8/b1024` | 3.73267 ± 0.00189575 (W 0.0033295) | 0.476055 ± 0.00066468 (W 0.00142258) | 🔴 tlinalg-1lane 7.84× slower than `tlinalg-pool` |  |

### eigvalsh, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `eigvalsh/n512/b1` | 28.4823 ± 0.0328649 (W 0.0135145) | 9.89128 ± 0.034429 (W 0.00669302) | 🔴 tlinalg-1lane 2.88× slower than `tlinalg-pool` |  |

</details>

<details markdown="1">
<summary><code>householder_factor</code>: c64</summary>

### householder_factor, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `householder_factor/n16/b1024` | 3.21577 ± 0.0683327 (W 0.00394276) | 0.403992 ± 0.00280651 (W 0.00164238) | 🔴 tlinalg-1lane 7.96× slower than `tlinalg-pool` |  |
| `householder_factor/n32/b1024` | 12.5455 ± 0.260751 (W 0.00662608) | 1.59391 ± 0.0112989 (W 0.00495402) | 🔴 tlinalg-1lane 7.87× slower than `tlinalg-pool` |  |
| `householder_factor/n4/b1024` | 0.420932 ± 0.00187383 (W 0.00130982) | 0.058108 ± 0.000339411 (W 0.00014107) | 🔴 tlinalg-1lane 7.24× slower than `tlinalg-pool` |  |
| `householder_factor/n64/b1024` | 64.3707 ± 0.0248124 (W 0.016021) | 8.12818 ± 0.031112 (W 0.0146194) | 🔴 tlinalg-1lane 7.92× slower than `tlinalg-pool` |  |
| `householder_factor/n8/b1024` | 1.06461 ± 0.00339482 (W 0.00184252) | 0.140461 ± 0.000516188 (W 0.00052795) | 🔴 tlinalg-1lane 7.58× slower than `tlinalg-pool` |  |

### householder_factor, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `householder_factor/n512/b1` | 10.7118 ± 0.00270186 (W 0.00476732) | 2.62026 ± 0.00478004 (W 0.00858977) | 🔴 tlinalg-1lane 4.09× slower than `tlinalg-pool` |  |

### householder_factor, canary-rectangular

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `householder_factor/4096x256/b1` | 32.5178 ± 0.0741805 (W 0.0356945) | 7.4334 ± 0.0445392 (W 0.0143869) | 🔴 tlinalg-1lane 4.37× slower than `tlinalg-pool` |  |

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64</summary>

### householder_apply, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `householder_apply/n16/b1024` | 2.32849 ± 0.00607405 (W 0.00544822) | 0.298071 ± 0.00268771 (W 0.000688063) | 🔴 tlinalg-1lane 7.81× slower than `tlinalg-pool` |  |
| `householder_apply/n32/b1024` | 13.7596 ± 0.00559958 (W 0.01797) | 1.73389 ± 0.00620133 (W 0.00883899) | 🔴 tlinalg-1lane 7.94× slower than `tlinalg-pool` |  |
| `householder_apply/n4/b1024` | 0.171314 ± 0.000465983 (W 0.00117294) | 0.0262945 ± 9.12168e-05 (W 0.000165581) | 🔴 tlinalg-1lane 6.52× slower than `tlinalg-pool` |  |
| `householder_apply/n64/b1024` | 86.2894 ± 0.164886 (W 0.100016) | 10.9858 ± 0.0279866 (W 0.0100426) | 🔴 tlinalg-1lane 7.85× slower than `tlinalg-pool` |  |
| `householder_apply/n8/b1024` | 0.564882 ± 0.00132936 (W 0.00144264) | 0.074673 ± 0.000558614 (W 0.000420556) | 🔴 tlinalg-1lane 7.56× slower than `tlinalg-pool` |  |

### householder_apply, canary-decompose

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `householder_apply/n512/b1` | 15.2373 ± 0.166377 (W 0.00702335) | 2.26132 ± 0.00193677 (W 0.00538199) | 🔴 tlinalg-1lane 6.74× slower than `tlinalg-pool` |  |

</details>

<details markdown="1">
<summary><code>svd_full</code>: c64</summary>

### svd_full, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `svd_full/n16/b1024` | 32.6032 ± 0.837004 (W 0.0112489) | 4.54595 ± 0.499973 (W 0.00978207) | 🔴 tlinalg-1lane 7.17× slower than `tlinalg-pool` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_full/n32/b1024` | 137.771 ± 0.410364 (W 0.0612211) | 17.4241 ± 0.205953 (W 0.00786485) | 🔴 tlinalg-1lane 7.91× slower than `tlinalg-pool` |  |
| `svd_full/n4/b1024` | 3.51686 ± 0.00425608 (W 0.00282281) | 0.452121 ± 0.00439043 (W 0.00161368) | 🔴 tlinalg-1lane 7.78× slower than `tlinalg-pool` |  |
| `svd_full/n64/b1024` | 606.786 ± 4.47592 (W 0.195801) | 77.3901 ± 1.35711 (W 0.0353509) | 🔴 tlinalg-1lane 7.84× slower than `tlinalg-pool` |  |
| `svd_full/n8/b1024` | 9.78973 ± 0.00734048 (W 0.00774487) | 1.30046 ± 0.0880892 (W 0.00318593) | 🔴 tlinalg-1lane 7.53× slower than `tlinalg-pool` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>eig</code>: c64</summary>

### eig, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `eig/n16/b1024` | 87.7932 ± 0.28576 (W 0.0538337) | 11.1483 ± 0.0308497 (W 0.00523571) | 🔴 tlinalg-1lane 7.88× slower than `tlinalg-pool` |  |
| `eig/n32/b1024` | 360.124 ± 0.265591 (W 0.252962) | 45.362 ± 0.177168 (W 0.0335339) | 🔴 tlinalg-1lane 7.94× slower than `tlinalg-pool` |  |
| `eig/n4/b1024` | 7.25802 ± 0.0076714 (W 0.0253945) | 0.919716 ± 0.00470226 (W 0.00267157) | 🔴 tlinalg-1lane 7.89× slower than `tlinalg-pool` |  |
| `eig/n64/b1024` | 1970.12 ± 1.40544 (W 0.226706) | 250.315 ± 0.510214 (W 0.100174) | 🔴 tlinalg-1lane 7.87× slower than `tlinalg-pool` |  |
| `eig/n8/b1024` | 24.1669 ± 0.0475155 (W 0.0134318) | 3.09799 ± 0.0161001 (W 0.00561951) | 🔴 tlinalg-1lane 7.80× slower than `tlinalg-pool` |  |

</details>

<details markdown="1">
<summary><code>eigvals</code>: c64</summary>

### eigvals, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `eigvals/n16/b1024` | 52.3166 ± 0.0176565 (W 0.0177323) | 6.60308 ± 0.00120915 (W 0.038859) | 🔴 tlinalg-1lane 7.92× slower than `tlinalg-pool` |  |
| `eigvals/n32/b1024` | 227.326 ± 0.0050247 (W 0.0615223) | 28.7291 ± 0.00162635 (W 0.00970067) | 🔴 tlinalg-1lane 7.91× slower than `tlinalg-pool` |  |
| `eigvals/n4/b1024` | 3.52091 ± 0.0090446 (W 0.00205519) | 0.448011 ± 0.000417193 (W 0.00123295) | 🔴 tlinalg-1lane 7.86× slower than `tlinalg-pool` |  |
| `eigvals/n64/b1024` | 1135.6 ± 0.140313 (W 0.442858) | 143.404 ± 0.0141054 (W 0.0548735) | 🔴 tlinalg-1lane 7.92× slower than `tlinalg-pool` |  |
| `eigvals/n8/b1024` | 13.6808 ± 0.0656676 (W 0.00715726) | 1.73351 ± 0.0112925 (W 0.00378154) | 🔴 tlinalg-1lane 7.89× slower than `tlinalg-pool` |  |

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64</summary>

### full_piv_lu, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `full_piv_lu/n16/b1024` | 3.59672 ± 0.0155486 (W 0.00463511) | 0.48092 ± 0.00156271 (W 0.00132979) | 🔴 tlinalg-1lane 7.48× slower than `tlinalg-pool` |  |
| `full_piv_lu/n32/b1024` | 16.6332 ± 0.0616583 (W 0.0177122) | 2.29212 ± 0.0189356 (W 0.0264194) | 🔴 tlinalg-1lane 7.26× slower than `tlinalg-pool` |  |
| `full_piv_lu/n4/b1024` | 0.455056 ± 0.00174019 (W 0.00810989) | 0.070453 ± 0.00125158 (W 0.00060493) | 🔴 tlinalg-1lane 6.46× slower than `tlinalg-pool` |  |
| `full_piv_lu/n64/b1024` | 79.2957 ± 1.77472 (W 0.0510785) | 10.9456 ± 0.0406926 (W 0.0562776) | 🔴 tlinalg-1lane 7.24× slower than `tlinalg-pool` |  |
| `full_piv_lu/n8/b1024` | 1.19911 ± 0.00147785 (W 0.00269746) | 0.169994 ± 0.00137108 (W 0.00423937) | 🔴 tlinalg-1lane 7.05× slower than `tlinalg-pool` |  |

</details>

<details markdown="1">
<summary><code>full_piv_lu_solve</code>: c64</summary>

### full_piv_lu_solve, batch-small

Threads: `8T` (CPU 0-7)

| case | tlinalg-1lane (ms) | tlinalg-pool (ms) | vs `tlinalg-pool` | notes |
|---|---|---|---|---|
| `full_piv_lu_solve/n16/b1024` | 4.74902 ± 0.542948 (W 0.00629753) | 0.564692 ± 0.00455377 (W 0.00297276) | 🔴 tlinalg-1lane 8.41× slower than `tlinalg-pool` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu_solve/n32/b1024` | 16.0568 ± 2.16484 (W 0.012914) | 1.93369 ± 0.00441305 (W 0.00309723) | 🔴 tlinalg-1lane 8.30× slower than `tlinalg-pool` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu_solve/n4/b1024` | 0.688098 ± 0.000226274 (W 0.00193516) | 0.097122 ± 0.00242538 (W 0.000926967) | 🔴 tlinalg-1lane 7.08× slower than `tlinalg-pool` |  |
| `full_piv_lu_solve/n64/b1024` | 76.6264 ± 7.54803 (W 0.0321588) | 9.74661 ± 0.01639 (W 0.00752518) | 🔴 tlinalg-1lane 7.86× slower than `tlinalg-pool` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu_solve/n8/b1024` | 1.78958 ± 0.102775 (W 0.00474693) | 0.228833 ± 0.000622254 (W 0.000723084) | 🔴 tlinalg-1lane 7.82× slower than `tlinalg-pool` | `!` between-start range over 5% |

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
- command: `scripts/record_run.py evo2-zen5-16c-smt-off tlinalg-scaling --aa 2 --reps 5 --prime-ms 250 --label weekly-68d84a80-20261222-scaling-job1348`
- harness environment: `FBENCH_CELL_OMIT` unset, `MKL_DYNAMIC` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/tlinalg-scaling/20261222T182105Z-weekly-68d84a80-20261222-scaling-job1348/`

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
- CPU sets: 8T -> `0-7`
- CPU allocation: **not recorded** - the CPU sets above are the declared ones, never read back from the measured process
- CPU frequency / temperature: sampled every 1 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 8T: min 2000000 kHz, mean 2423376.711 kHz, median 2000000.0 kHz; max 45 °C; observer `8-15`; min_freq_khz 2850000 (8 cell(s), 728 sample(s))  **WARNING: run0-batch-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-canary-factor-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-canary-decompose-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-canary-rectangular-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-batch-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-canary-factor-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-canary-decompose-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-canary-rectangular-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (530 sample(s) across 8 cell(s); recorded; run kept).**
</details>
