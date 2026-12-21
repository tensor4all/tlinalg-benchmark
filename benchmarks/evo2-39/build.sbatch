#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:25:00
#SBATCH -J tlinalg-v017-build
#SBATCH -o /home/shinaoka/work/tlinalg-v0.17.0-evo2/logs/build-%j.log
set -euo pipefail

ROOT="$HOME/work/tlinalg-v0.17.0-evo2"
REPO="$ROOT/repo"
VENV="$ROOT/venv/bin"

export PATH="$HOME/.cargo/bin:$VENV:$PATH"
unset RUSTFLAGS CARGO_ENCODED_RUSTFLAGS FBENCH_TARGET_CPU FBENCH_TARGET_FEATURES
unset OPENBLAS_NUM_THREADS MKL_NUM_THREADS OMP_NUM_THREADS RAYON_NUM_THREADS
export RUSTC_WRAPPER=""
export CARGO_BUILD_JOBS="$(nproc)"
export MKLROOT="/opt/intel/oneapi/mkl/2026.2"
export MKL_THREADING_LIB="/opt/intel/oneapi/compiler/2026.2/lib/libiomp5.so"

cd "$REPO"
echo "=== tlinalg v0.17.0 build job=${SLURM_JOB_ID} partition=${SLURM_JOB_PARTITION} host=$(hostname) nproc=$(nproc) ==="
echo "rustc=$(rustc -V)"
echo "harness=$(git rev-parse HEAD) dirty=$(git status --porcelain --untracked-files=no | wc -l)"
echo "tlinalg-rs=$(git -C extern/tlinalg-rs rev-parse HEAD) dirty=$(git -C extern/tlinalg-rs status --porcelain --untracked-files=no | wc -l)"

scontrol show job "$SLURM_JOB_ID" > "$ROOT/meta/build-job${SLURM_JOB_ID}-scontrol-pre.txt"

echo "=== MKL link preflight ==="
"$VENV/campaign-link-preflight" --config benchmarks/link-preflight.yaml --arm mkl

echo "=== Build openblas arm ==="
BENCH_VENDOR=openblas bash scripts/build_for_tlinalg_rev.sh extern/tlinalg-rs "$ROOT/meta/build-openblas.env" tlbench
cat "$ROOT/meta/build-openblas.env"

echo "=== Build mkl arm ==="
BENCH_VENDOR=mkl bash scripts/build_for_tlinalg_rev.sh extern/tlinalg-rs "$ROOT/meta/build-mkl.env" tlbench
cat "$ROOT/meta/build-mkl.env"

echo "=== Binary SHA-256 and info ==="
# shellcheck disable=SC1091
source "$ROOT/meta/build-openblas.env"
OPENBLAS_BIN="$BIN_DIR/tlbench"
# shellcheck disable=SC1091
source "$ROOT/meta/build-mkl.env"
MKL_BIN="$BIN_DIR/tlbench"

sha256sum "$OPENBLAS_BIN" "$MKL_BIN"
echo "--- openblas info ---"
"$OPENBLAS_BIN" info
echo "--- mkl info ---"
"$MKL_BIN" info

scontrol show job "$SLURM_JOB_ID" > "$ROOT/meta/build-job${SLURM_JOB_ID}-scontrol-post.txt"
echo "=== BUILD COMPLETE ==="
