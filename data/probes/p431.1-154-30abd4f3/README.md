# `p431.1` threadteam-rs#154 (`pin once per Team`) probe on `EVO-X2`

Refs tensor4all/threadteam-rs#154 (prototype branch `opus/154-pin-once-per-team`).

## Revisions (full 40-hex)

- **Arm A (before, `main`):** threadteam `7294fd08e38dab26550a93fb16a0b3babcc1497b`
  — binary `bin/probe-a` sha256 `f765d2b2c5fcc1287e43a8584cb09b1861aee3965a8436830dbc39085cdf38ba`.
- **Arm B (after, prototype `opus/154-pin-once-per-team`):** threadteam
  `30abd4f3c4cc482331fb029672fb7591d11e9d4e`
  — binary `bin/probe-b` sha256 `ff1de118c4c67da0a22393d8f382d74d098119ad51e0084e45e6065a8656ff73`.
- **Arm C (reference, released 0.7.6):** threadteam `39c5970636c13d28d8250f6b2f3a9340935d3de1`
  — binary `bin/probe-c` sha256 `4fdd7d821dc4752c434d3a11836718cabeeae78c9b0e3f0804b785012bcfd66d`.

The same three revisions were used for every cell; `binaries.tsv` records the same sha256s.
The probe crate is `tt154-probe` with colmat `=0.37.2` (`default-features = false`,
`features = ["std", "threadteam"]`) and `[patch.crates-io] threadteam` pointed at the arm's
source tree. Source is in `probe/` (`Cargo.toml.template` + `src/main.rs`).

## Host and method

- Host: `EVO-X2` (`AMD Ryzen AI MAX+ 395`), `nproc` 16, SMT off, boost 0, governor
  `performance`, max frequency 3.0 GHz; Slurm partition `perf`, `--exclusive`, `-N 1 -n 1 -c 16`,
  `--mem=29000M`, `NodeList=EVO-X2`, `ProcCnt=16`.
- Cells: Class A, quiet-host idle gate before each ABBA round (worst CPU busy <= 0.05 over 3 s);
  `power.py` records governor/boost before and after; ABBA >= 3 rounds per cell plus one C
  reference run; fsync after every cell write.
- Frequency: per-row MHz median **2967.6**, p5 **2950.0**, p95 **2974.6** (n = 11279).
  **17 rows** fell back to the 2000.0 MHz placeholder (scaling_cur_freq unavailable):
  13 in `issue33-w16`, 3 in `gemm-sweep`, 1 in `qr256-gap20`. A further 26 `masks` rows carry
  the 2000.0 placeholder (mask rows, excluded from the frequency statistic).
- Summary is pooled per-launch raw samples where raw rows exist (median, p5/p95 over all
  launches), otherwise the per-run summary values; `B_over_A` = B median / A median, `C_over_A`
  = C median / A median.

## Jobs

All eleven jobs (`10792`–`10802`) are `COMPLETED` with `ExitCode=0:0` on `EVO-X2` (`ProcCnt=16`).
`jobs.tsv` holds the manifest with state, exit code and start/end times (JST, +09:00).

| Job | Name | State | Exit | Start | End | Purpose |
|---:|---|---|---|---|---|---|
| 10792 | `A-p431.1-154-build` | `COMPLETED` | `0:0` | 18:33:14 | 18:35:53 | build arms a/b/c |
| 10793 | `A-p431.1-154-qr256-gap20` | `COMPLETED` | `0:0` | 18:35:54 | 18:36:57 | QR 256 gap 20 ms |
| 10794 | `A-p431.1-154-gemm512-2t` | `COMPLETED` | `0:0` | 18:36:58 | 18:38:09 | GEMM 512 2T, gap 0/20 |
| 10795 | `A-p431.1-154-gemm-sweep` | `COMPLETED` | `0:0` | 18:38:10 | 18:42:12 | GEMM 64..2048 2T gap 0 |
| 10796 | `A-p431.1-154-broadcast8` | `COMPLETED` | `0:0` | 18:42:13 | 18:42:58 | 8-wide broadcast |
| 10797 | `A-p431.1-154-external8` | `COMPLETED` | `0:0` | 18:42:59 | 18:43:46 | `Exec::external` |
| 10798 | `A-p431.1-154-entry-splits` | `COMPLETED` | `0:0` | 18:43:47 | 18:45:22 | entry tokens and splits |
| 10799 | `A-p431.1-154-masks` | `COMPLETED` | `0:0` | 18:45:23 | 18:45:38 | participant CPU masks |
| 10800 | `A-p431.1-154-colmat-loop` | `COMPLETED` | `0:0` | 18:45:39 | 18:46:04 | colmat GEMM/QR/SVD loop |
| 10801 | `A-p431.1-154-issue33-w16` | `COMPLETED` | `0:0` | 18:46:05 | 18:47:19 | threadteam-rs#33 repro at 16 |
| 10802 | `A-p431.1-154-count-strace` | `COMPLETED` | `0:0` | 18:47:19 | 18:47:34 | `sched_setaffinity` counts |

## Row counts

- `rows.tsv`: **11,305** data rows (A 5,185 / B 5,185 / C 935), 20 columns.
- `summary.tsv`: **147** rows; `summary.md`: 147-row markdown copy.
- `rounds.tsv`: **195** per-round rows.
- `table.tsv` / `table.md`: **88** pooled rows (per cell: `qr256-gap20` 3, `gemm512-2t` 2,
  `gemm-sweep` 6, `broadcast8` 3, `external8` 3, `entry-splits` 32, `masks` 7,
  `colmat-loop` 8, `issue33-w16` 16, `count-strace` 8).
- Raw rows per cell: `qr256-gap20` 1014, `gemm512-2t` 1846, `gemm-sweep` 7280, `broadcast8` 39,
  `external8` 39, `entry-splits` 416, `masks` 231, `colmat-loop` 104, `issue33-w16` 312,
  `count-strace` 24.

The full 88-row pooled table is in [`table.md`](table.md) / [`table.tsv`](table.tsv).

## Headline results

`B/A < 1` means arm B (prototype) is faster than arm A (`main`); C is the released 0.7.6
reference.

| Cell | Row | T | Variant | A | B | B/A | C | C/A |
|---|---|---:|---|---:|---:|---:|---:|---:|
| `qr256-gap20` | `qr` | 8 | `n256_gap20` | 1570.0 us | 1655.9 us | 1.0547 | 1568.4 us | 0.9990 |
| `qr256-gap20` | `qr` | 16 | `n256_gap20` | 2244.2 us | 2349.0 us | 1.0467 | 2223.4 us | 0.9907 |
| `qr256-gap20` | `qr_split8422` | 16 | `n256_gap20` | 2049.0 us | 1969.1 us | 0.9610 | 2060.5 us | 1.0056 |
| `gemm-sweep` | `gemm` | 2 | `n64_gap0` | 31.959 us | 29.439 us | 0.9211 | 31.899 us | 0.9981 |
| `gemm-sweep` | `gemm` | 2 | `n2048_gap0` | 1013743.7 us | 1014011.7 us | 1.0003 | 1010433.9 us | 0.9967 |
| `entry-splits` | `team_new` | 16 | `entry` | 13775.7 ns | 2008.5 ns | 0.1458 | 13639.5 ns | 0.9901 |
| `entry-splits` | `team_new` | 8 | `entry` | 7133.5 ns | 923.3 ns | 0.1294 | 7060.1 ns | 0.9897 |
| `broadcast8` | `broadcast` | 8 | `team_new` | 3315.6 ns | 816.3 ns | 0.2462 | 3303.8 ns | 0.9964 |
| `colmat-loop` | `colmat_gemm` | 16 | `loop` | 44.214 us | 30.994 us | 0.7010 | 44.699 us | 1.0110 |
| `external8` | `external` | 8 | `external_only` | 2647.9 ns | 3228.1 ns | 1.2191 | 2334.1 ns | 0.8815 |
| `external8` | `external` | 8 | `external_sleep_fork` | 556301.1 ns | 844753.6 ns | 1.5185 | 271871.4 ns | 0.4887 |
| `broadcast8` | `broadcast` | 8 | `kept` | 4559.5 ns | 5327.7 ns | 1.1685 | 4552.7 ns | 0.9985 |
| `entry-splits` | `fork_kept` | 16 | `entry` | 2198.1 ns | 2312.5 ns | 1.0520 | 2221.4 ns | 1.0106 |
| `entry-splits` | `split_kept[16]` | 16 | `splits` | 2290.9 ns | 2428.1 ns | 1.0599 | 2246.9 ns | 0.9808 |
| `entry-splits` | `split_kept[8]` | 8 | `splits` | 1012.0 ns | 1094.3 ns | 1.0813 | 989.0 ns | 0.9773 |

- QR 256 gap-20 8T: 1570.0 → 1655.9 us (B/A 1.0547; p5–p95 1089.5–1601.5 → 1167.4–1695.9);
  16T: 2244.2 → 2349.0 us (B/A 1.0467; p5–p95 1201.8–2403.0 → 1428.7–2437.2).
  Layout `[8,4,2,2]` 16T: 2049.0 → 1969.1 us (B/A 0.9610).
- `gemm-sweep` 2T all six sizes (64–2048): B/A 0.9211–1.0034.
- `entry-splits` `team_new` entry 16T: 13775.7 → 2008.5 ns (B/A 0.1458); 8T: 7133.5 → 923.3 ns
  (B/A 0.1294).
- `broadcast8` `team_new`: 3315.6 → 816.3 ns (B/A 0.2462).
- `colmat-loop` `colmat_gemm` 16T: 44.214 → 30.994 us (B/A 0.7010).
- `external8`: `external_only` 1.2191 and `external_sleep_fork` 1.5185 are noisy with wide
  p5–p95 (only/external_sleep_fork B p5–p95 664475.9–1148353.2 ns), so the external rows are
  weak evidence.
- Small regressions on the kept-token paths: `broadcast8` `kept` 1.1685 (p5–p95
  4081.8–8365.3 → 4760.5–8404.5 ns, also noisy), `entry-splits` `fork_kept` entry 1.0520,
  `split_kept[16]` 1.0599, `split_kept[8]` 8T 1.0813.
- `count-strace` `sched_setaffinity` at 8T: `create` 2392 → 2392, `external` 82 → 478,
  `team_new` 216 → 16, `team_scope` 916 → 16 (plain new/kept and broadcast new/kept are 0 in
  both arms).

## Files

- [`rows.tsv`](rows.tsv) — 11,305 harvested rows (20 columns: `arm cell row kind threads
  variant n index value unit p05 p95 min max moved bin_sha host mhz nproc extra`).
- [`summary.tsv`](summary.tsv), [`summary.md`](summary.md), [`rounds.tsv`](rounds.tsv) —
  per-row summary (A/B/C medians, ratios, per-round ratios) and per-round rows.
- [`table.tsv`](table.tsv), [`table.md`](table.md) — 88-row pooled table (raw-sample pools where
  raw rows exist).
- [`binaries.tsv`](binaries.tsv) — arm, revision, binary sha256.
- [`jobs.tsv`](jobs.tsv), [`dry-runs.tsv`](dry-runs.tsv), [`dry/`](dry/) — job manifest with
  states/start/end and the `sbatch --test-only` record.
- [`logs/`](logs/) — 186 Slurm stdout/stderr, cell, idle-gate, power and strace logs.
- [`scripts/`](scripts/) — `build.sbatch`, `cell.sbatch`, `submit.py`, `harvest.py`, `idle.py`,
  `power.py`, `fsync.py`, `strace_row.py`; [`table.py`](table.py) and
  [`sync_and_submit.sh`](sync_and_submit.sh) at the probe root.
- [`probe/`](probe/) — `Cargo.toml.template` and `src/main.rs` of `tt154-probe`.

Host absolute paths in copied logs and the dry-run log are replaced by `~/work/...`; timing
values and log text are otherwise verbatim. Re-running `scripts/harvest.py` from the work folder
(with `cells/*.tsv`) reproduces `rows.tsv`, `summary.tsv`, `summary.md` and `rounds.tsv`
byte-for-byte; `table.py` reproduces `table.tsv` and `table.md`.
