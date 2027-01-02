# `tlinalg-benchmark`

The benchmark campaign for [tlinalg-rs](https://github.com/tensor4all/tlinalg-rs):
results keyed by **library commit × hardware profile**, with the staleness of
every cell visible rather than implied. It is the same shape as
[tprims-benchmark](https://github.com/tensor4all/tprims-benchmark), which owns the
same job for `tprims-rs`.

| | |
|---|---|
| Latest results | [`result/INDEX.md`](result/INDEX.md) — generated table of contents over the per-revision pages |
| Result layout | [`docs/results.md`](docs/results.md) |
| Timing policy | [`docs/timing-policy.md`](docs/timing-policy.md) |
| Reference revision | [`pins/tlinalg-rs.rev`](pins/tlinalg-rs.rev) — what `status` is measured against |
| Design record | [`docs/worklog.md`](docs/worklog.md) — decisions, fixed failures, open items |

## How it works

The harness lives in tlinalg-rs (`crates/tlinalg-bench`, binary `tlbench`) and is
built **out of the same checkout as the library it measures**, into a target
directory keyed by that commit. A harness built from this repository could
silently measure a different revision of the library than the one it was written
against; building it in place makes the recorded commit describe both.

```bash
./scripts/setup_extern_deps.sh                     # clone tlinalg-rs at pins/tlinalg-rs.rev
./scripts/setup_extern_deps.sh /path/to/checkout   # or symlink a local checkout

# record one cell on the reference host (`evo2-zen5-16c-smt-off`): for one vendor arm, build,
# verify, measure, validate, publish, reindex. One binary links one vendor library, so an arm
# is a run of its own.
python3 scripts/record_run.py evo2-zen5-16c-smt-off tlinalg-competition --vendor openblas
python3 scripts/record_run.py evo2-zen5-16c-smt-off tlinalg-competition --vendor mkl

# record the external PyTorch collector arm (install `requirements-torch.txt` first):
python3 scripts/benchmark_torch.py provider-json --out target/torch-provider.json
python3 scripts/record_run.py evo2-zen5-16c-smt-off tlinalg-competition --collector torch \
    --external-provider-json target/torch-provider.json
```

The comparison is between the two providers of the interface — the faer-backed
`tlinalg` and the LAPACK/BLAS-backed `tlinalg-blas` — plus the external PyTorch
CPU arm (`torch`, `scripts/benchmark_torch.py`, pinned in `requirements-torch.txt`),
which parallelises over the batch like `tlinalg-pool` and unlike `lapack-*`.
The vendor library is named and its own thread budget is set and read back, because
a row labelled `1T` is only a single-thread measurement if the vendor library also
ran on one thread.
OpenBLAS and Intel MKL are the two vendor arms; each is its own build and its own
run, because a single dynamic MKL and a static OpenBLAS cannot share a process,
and each page therefore carries its own faer rows and its own vendor identity.
BLIS is a later arm and needs its own linkage decision, since BLIS ships no LAPACK.

## Weekly hosted CPU benchmark

Every Sunday at 18:23 UTC, [the weekly workflow](.github/workflows/benchmark-weekly-linux-cpu.yml)
checks that the pinned `tlinalg-rs` revision still builds, verifies, and measures. It records
`tlinalg-competition` on the GitHub-hosted `gha-linux-cpu` profile, with separate `openblas`,
`mkl`, and CPU `torch` arms, all with `--no-publish`. Plan for several hours (an estimate, not
an established runtime); the job times out after 350 minutes.

The shared runner is `role: development`: hosted timings are a coarse signal, never shown
beside dedicated-host numbers. Hosted rows do not reach `main` or the Pages results site,
which continues to use dedicated-host recordings.

In Actions, open the run summary for the job outcome and the CPU image digest, if recorded.
Download `linux-cpu-benchmark-results-*` from Artifacts for each recorded arm's `run.yaml`
and raw CSVs, plus `image.txt`. On failure, look for `linux-cpu-benchmark-diagnostics-*`.
Artifacts are retained for 90 days.

From this repository, replace `<sha>` with the `tlinalg-rs` commit to test:

```sh
gh workflow run benchmark-weekly-linux-cpu.yml --ref main -f tlinalg_ref=<sha>
```

Omit `-f tlinalg_ref=…` to use `pins/tlinalg-rs.rev` from `main`.

## Tooling

The `scripts/*.py` entry points are thin shims over
[`campaign-toolkit`](https://github.com/tensor4all/campaign-toolkit), the shared
package the campaigns now have in common. `requirements.txt` pins it by git
revision; `benchmarks/campaign.yaml` is this campaign's descriptor, naming the
measured project, the vendor arms and every other value the toolkit needs. The
`schemas/` copies are gone: the toolkit supplies them.

## Bench hosts

`scripts/submit.py` (`campaign-submit`) takes `--host <name>` from the toolkit's
`campaign_toolkit/hosts.yaml` table (default `evo2`), which supplies the SSH route
and the `~/work/<campaign>` work root; `--ssh-route` overrides the route. Weekly
runs stay on `evo2`, and a before/after comparison whose two runs were recorded on
different hosts is refused. To add a host, follow "Add a bench host" in the
toolkit README; no host address or key belongs in this repository.

For local development, install the toolkit from a checkout instead of from git:

```bash
pip install -e ../campaign-toolkit
```

## What this repository is not

It is not the library's per-PR suite. tlinalg-rs keeps its own Criterion rows
(`crates/tlinalg-bench/benches/kernels.rs`), its protocol scripts
(`benchmarks/scripts/{pinned.sh,idle_cpus.py}`) and its harness; this repository
owns the campaign: the declarations, the revision pin, the run manifests, the
index and the published reports.
