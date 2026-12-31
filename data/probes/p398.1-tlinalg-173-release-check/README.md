# `p398.1` Release check: `tensor4all/tlinalg-rs#173` (`householder::compact_factor*`, #162) on `evo2`

Refs tensor4all/tlinalg-rs#173

## Revisions (full 40-hex)

- **BEFORE (tag `v0.17.1`):** `5076ababa459e035bd5e35bde6c07a1ae0c6f977`
- **AFTER (`tensor4all/tlinalg-rs#173` head):** `08799fcc4eb596b53044b76cc893954756ed54a2`
- **Harness (`tlinalg-benchmark`, measurement branch `p398.1-tlinalg-173-release-check`):** `339e80b8841042463b4876c3ffdcf0bb6d5c1d3b`
- **Toolkit (`campaign-toolkit`):** `4d1ddd57e37a5748c0761515bbd9e92e73308748`

## Host and method

- Host: `EVO-X2` (`AMD Ryzen AI MAX+ 395`, `nproc` 16, SMT off, exclusive Slurm jobs on partition `perf`, `nice=12000`, 16 CPUs, 20 min limit).
- Functions: `householder::compact_factor*`, suite `tlinalg-scaling`, cell family `householder-scaling/householder_factor`.
- Harness: `scripts/record_run.py` (`evo2-zen5-16c-smt-off`, `tlinalg-scaling`, `--aa 2 --reps 5 --prime-ms 1250 --no-publish`, pinned to `taskset -c 0-7` for 1T runs).

## Follow-up: `c64` 1T symbol alignment, relink determinism, and ABBA remeasure (`out-followup/`)

### Correction (p410.1): the five "links" of job 10417 were one binary

- The five "links" of job 10417 were **one binary**, not five placements: every `before` link had `sha256 = a3388e19c6b6dfae1a163eec9bf17233ecb787f974b2d3de96f36f66d3fc0491` (`5076abab…`) and every `after` link had `sha256 = 4f0521d03c453c3ff4c06f29cfd7c969bb86f161bc06e3ff5d9acab6d6bb0b4e` (`08799fcc…`). Relinking restored the same binary, so no placement varied across the five rows.
- The executed copy of the complex rank-one kernel symbol is the `tlinalg` crate monomorphisation `kb0` (`Conj::No`): `5076abab` `0x593ce0` = `32 mod 64`, `08799fcc` `0x57d430` = `48 mod 64`, whereas the `tlinalg_bench` copy that [`out-followup/links-cell-10417.tsv`](out-followup/links-cell-10417.tsv) recorded was `0x53b400` = `0 mod 64` / `0x3530b0` = `48 mod 64` (`kb1`: `0x5942f0` = `48 mod 64` / `0x57da40` = `0 mod 64`).
- So the `+4.5–5.1 %` loss is one fixed binary pair (`32` vs `48 mod 64`), not five placements; the ratios stand.
- Rule from now on: a link series checks that the sha256 of the links of one arm differ before it measures; `scripts/check_link_series.py links <manifest.tsv>` refuses (non-zero exit) when two links of the same arm have the same sha256, and its `nm` mode reads the executed `tlinalg` crate symbol where present. The job 10417 link-series driver was an evo2 work-directory script, not part of this repository.

### Slurm jobs

All three jobs completed cleanly (`ExitCode=0:0`) on `EVO-X2`:

| Job ID | Job Name | State | ExitCode | RunTime | Purpose |
|---:|---|---|---|---|---|
| 10416 | `A-p398.1-tl173-fu-build` | `COMPLETED` | `0:0` | `00:00:04` | Initial build + 5 deterministic relink checks per arm + `nm` symbol check |
| 10417 | `A-p398.1-tl173-fu-links` | `COMPLETED` | `0:0` | `00:08:53` | 5 fresh relinks + fresh `record_run.py` processes per arm (ABBA order), `4096x256/c64/1T` |
| 10418 | `A-p398.1-tl173-fu-remeasure` | `COMPLETED` | `0:0` | `00:11:01` | 3 rounds ABBA remeasure, `512x64/c64/1T` and `4096x256/c64/1T` |

### Symbol alignment and deterministic relinks (jobs `10416` and `10417`)

Each `tlbench` binary contains one matching `vectorize3imp…ApplyOnLeft…ComplexImpldEKb0…tlinalg_bench` symbol:

- **BEFORE (`5076ababa459`, `v0.17.1`):** address `0x000000000053b400`, **`addr mod 64 = 0`**, `sha256 = a3388e19c6b6dfae1a163eec9bf17233ecb787f974b2d3de96f36f66d3fc0491` (identical across initial build + 5 relinks in job `10416` and all 5 fresh relinks in job `10417`).
- **AFTER (`08799fcc4eb5`, `tlinalg-rs#173` head):** address `0x00000000003530b0`, **`addr mod 64 = 48`**, `sha256 = 4f0521d03c453c3ff4c06f29cfd7c969bb86f161bc06e3ff5d9acab6d6bb0b4e` (identical across initial build + 5 relinks in job `10416` and all 5 fresh relinks in job `10417`).

**Placement check:** the `48 mod 64` placement occurs in **5/5** measured links of the `after` arm (`08799fcc4eb5`) and **0/5** measured links of the `before` arm (`5076ababa459`, all `0 mod 64`). (Correction: the addresses above are the `tlinalg_bench` copy; the executed `tlinalg` crate symbol was `32 mod 64` before and `48 mod 64` after, fixed in the one binary of each arm — see the correction at the top of this section.)

### Part (b): Per-link rows (job `10417`, `4096x256/c64/1T`, `faer-1lane`)

Each link row is a fresh relink followed by a fresh `record_run.py --aa 2 --reps 5 --prime-ms 1250` process (ABBA order across links: L1 `before/after`, L2 `after/before`, L3 `before/after`, L4 `after/before`, L5 `before/after`). `median_ns = round(median_ms * 1e6)`.

**Correction (p410.1):** these five rows per arm are not five distinct binaries: the five links of each arm had one identical sha256 (see the correction at the top of this section), and the `Symbol mod 64` column is the `tlinalg_bench` copy; the executed `tlinalg` crate symbol was fixed at `32 mod 64` (`before`) and `48 mod 64` (`after`). The per-link ratios stand.

| Arm | Link | Binary SHA-256 | Symbol `mod 64` | `run0` (ms) | `run1` (ms) | Median (ms) | Median (ns) | A/A (`run1/run0`) | Freq median (MHz) |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| `before` (`5076ababa459`) | 1 | `a3388e19c6b6dfae1a163eec9bf17233ecb787f974b2d3de96f36f66d3fc0491` | 0 | 31.438712 | 31.493623 | 31.466167 | 31466167 | 1.0017 | 2974.0 |
| `before` (`5076ababa459`) | 2 | `a3388e19c6b6dfae1a163eec9bf17233ecb787f974b2d3de96f36f66d3fc0491` | 0 | 31.410653 | 31.437242 | 31.423948 | 31423948 | 1.0008 | 2976.5 |
| `before` (`5076ababa459`) | 3 | `a3388e19c6b6dfae1a163eec9bf17233ecb787f974b2d3de96f36f66d3fc0491` | 0 | 31.484033 | 31.382745 | 31.433389 | 31433389 | 0.9968 | 2981.8 |
| `before` (`5076ababa459`) | 4 | `a3388e19c6b6dfae1a163eec9bf17233ecb787f974b2d3de96f36f66d3fc0491` | 0 | 31.415035 | 31.384605 | 31.399820 | 31399820 | 0.9990 | 2987.0 |
| `before` (`5076ababa459`) | 5 | `a3388e19c6b6dfae1a163eec9bf17233ecb787f974b2d3de96f36f66d3fc0491` | 0 | 31.390854 | 31.507330 | 31.449092 | 31449092 | 1.0037 | 2980.4 |
| `after` (`08799fcc4eb5`) | 1 | `4f0521d03c453c3ff4c06f29cfd7c969bb86f161bc06e3ff5d9acab6d6bb0b4e` | 48 | 32.994966 | 33.137992 | 33.066479 | 33066479 | 1.0043 | 2974.2 |
| `after` (`08799fcc4eb5`) | 2 | `4f0521d03c453c3ff4c06f29cfd7c969bb86f161bc06e3ff5d9acab6d6bb0b4e` | 48 | 32.951766 | 33.099402 | 33.025584 | 33025584 | 1.0045 | 2975.7 |
| `after` (`08799fcc4eb5`) | 3 | `4f0521d03c453c3ff4c06f29cfd7c969bb86f161bc06e3ff5d9acab6d6bb0b4e` | 48 | 32.877268 | 32.933626 | 32.905447 | 32905447 | 1.0017 | 2987.2 |
| `after` (`08799fcc4eb5`) | 4 | `4f0521d03c453c3ff4c06f29cfd7c969bb86f161bc06e3ff5d9acab6d6bb0b4e` | 48 | 33.011064 | 32.873809 | 32.942436 | 32942436 | 0.9958 | 2986.5 |
| `after` (`08799fcc4eb5`) | 5 | `4f0521d03c453c3ff4c06f29cfd7c969bb86f161bc06e3ff5d9acab6d6bb0b4e` | 48 | 32.872863 | 33.007031 | 32.939947 | 32939947 | 1.0041 | 2983.5 |

- `before` median across 5 links: `31.433389 ms` (`31,433,389 ns`), spread `0.21%` (`31.399820–31.466167 ms`).
- `after` median across 5 links: `32.942436 ms` (`32,942,436 ns`), spread `0.49%` (`32.905447–33.066479 ms`).
- Overall `after / before` ratio across links: **`1.0480` (`+4.80%`)**; per-link paired ratios `1.0468–1.0510` (`+4.68%` to `+5.10%`).

### Part (c): Remeasure (job `10418`, 3 rounds ABBA, `faer-1lane`)

Each round runs slots `s1=before`, `s2=after`, `s3=after`, `s4=before`, measuring both `512x64/c64/1T` and `4096x256/c64/1T` per `record_run.py` invocation (`--aa 2 --reps 5 --prime-ms 1250`).

#### `512x64/c64/1T`

| Round | `s1` before (ms) | `s2` after (ms) | `s3` after (ms) | `s4` before (ms) | Before median (ms) | After median (ms) | `after / before` | A/A before (`s4/s1`) | A/A after (`s3/s2`) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0.397826 | 0.415512 | 0.413525 | 0.395593 | 0.396709 | 0.414519 | 1.0449 (+4.49%) | 0.9944 | 0.9952 |
| 2 | 0.395778 | 0.413943 | 0.415733 | 0.396428 | 0.396103 | 0.414838 | 1.0473 (+4.73%) | 1.0016 | 1.0043 |
| 3 | 0.396807 | 0.413722 | 0.414412 | 0.396228 | 0.396518 | 0.414067 | 1.0443 (+4.43%) | 0.9985 | 1.0017 |
| **Overall (6 slots/arm)** | — | — | — | — | **0.396328** | **0.414178** | **1.0450 (+4.50%)** | **0.9985** (med) | **1.0017** (med) |

- Within-slot process-set A/A (`run1/run0`, 12 slots): `0.9921–1.0065` (median `1.0010`).

#### `4096x256/c64/1T`

| Round | `s1` before (ms) | `s2` after (ms) | `s3` after (ms) | `s4` before (ms) | Before median (ms) | After median (ms) | `after / before` | A/A before (`s4/s1`) | A/A after (`s3/s2`) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 32.449592 | 33.051956 | 33.190223 | 32.299231 | 32.374412 | 33.121089 | 1.0231 (+2.31%) | 0.9954 | 1.0042 |
| 2 | 32.435930 | 33.215099 | 33.057448 | 32.612785 | 32.524358 | 33.136274 | 1.0188 (+1.88%) | 1.0055 | 0.9953 |
| 3 | 32.871462 | 33.400635 | 33.283805 | 32.767071 | 32.819266 | 33.342220 | 1.0159 (+1.59%) | 0.9968 | 0.9965 |
| **Overall (6 slots/arm)** | — | — | — | — | **32.531188** | **33.202661** | **1.0206 (+2.06%)** | **0.9968** (med) | **0.9965** (med) |

- Within-slot process-set A/A (`run1/run0`, 12 slots): `0.9794–1.0182` (median `1.0040`).

### Coverage, frequency, and sanitization

- Harvested `136` timing rows (`68 ok` `faer-1lane`, `68 skipped` `faer-pool` at 1T) and `34` summaries across `22` run directories (`10` from job `10417`, `12` from job `10418`).
- `0/136` rows flagged `frequency_below_floor` (2.85 GHz floor); measured active frequency medians `2972.6–2988.6 MHz` (job `10417`) and `2980.0–2984.4 MHz` (job `10418`).
- Raw harvested tables are preserved verbatim under [`out-followup/`](out-followup/), with only the host work-directory prefix stripped from the `command` column of `rows.tsv` (`<work>/...`) and the `binary` column of `links-*.tsv` (relative `target/...`) so no absolute host paths or user names are committed.

### Files in `out-followup/`

- [`out-followup/rows.tsv`](out-followup/rows.tsv) — 136 timing rows (jobs `10417`, `10418`).
- [`out-followup/summary.tsv`](out-followup/summary.tsv) — 34 cell/slot summaries (jobs `10417`, `10418`).
- [`out-followup/jobs.tsv`](out-followup/jobs.tsv) — Slurm job manifest (jobs `10416`–`10418`).
- [`out-followup/links-build-10416.tsv`](out-followup/links-build-10416.tsv) — deterministic relink SHA-256 and symbol `addr_mod64` manifest (job `10416`).
- [`out-followup/links-cell-10417.tsv`](out-followup/links-cell-10417.tsv) — measured per-link SHA-256, symbol `addr_mod64`, and run label manifest (job `10417`).
- [`out-followup/nm-before-job10416.txt`](out-followup/nm-before-job10416.txt), [`out-followup/nm-after-job10416.txt`](out-followup/nm-after-job10416.txt) — `nm` lines for the matched `ApplyOnLeft` symbol in each arm.
