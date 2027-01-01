#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH --mem=29000M
set -euo pipefail
cd "$SLURM_SUBMIT_DIR"

CELL=${1:?cell name required}
W="$PWD"
REH=${P431_REHEARSE:-0}
export PATH="$HOME/.cargo/bin:$PATH"
unset OPENBLAS_NUM_THREADS OMP_NUM_THREADS RAYON_NUM_THREADS MKL_NUM_THREADS \
    MKL_DOMAIN_NUM_THREADS MKL_INTERFACE_LAYER MKL_THREADING_LAYER MKL_DYNAMIC \
    BLIS_NUM_THREADS FLA_NUM_THREADS

mkdir -p cells logs
OUT="cells/$CELL.tsv"
LOG="logs/cell-$CELL.log"
: > "$OUT"

if [[ "$REH" == "1" ]]; then
    W_FULL=4; W_SPLIT=16; LAUNCH_QR=2; ROUNDS=1
else
    W_FULL=8; W_SPLIT=16; LAUNCH_QR=25; ROUNDS=3
fi

echo "=== p431.1-conf cell=$CELL job=${SLURM_JOB_ID:-manual} rehearse=$REH host=$(hostname) nproc=$(nproc) rounds=$ROUNDS start=$(date -Is) ===" | tee -a "$LOG"
taskset -pc $$ 2>&1 | tee -a "$LOG" || true

if [[ "$REH" != "1" ]]; then
    python3 scripts/power.py "cell-$CELL-before" | tee -a "$LOG"
fi

idle_gate() {
    local label=$1 attempt
    if [[ "$REH" == "1" ]]; then
        return 0
    fi
    for attempt in 1 2 3; do
        if python3 scripts/idle.py 3 0.05 > "logs/idle-$CELL-$label-$attempt.log" 2>&1; then
            cat "logs/idle-$CELL-$label-$attempt.log" >> "$LOG"
            return 0
        fi
        echo "idle gate failed label=$label attempt=$attempt/3" | tee -a "$LOG"
        cat "logs/idle-$CELL-$label-$attempt.log" >> "$LOG"
    done
    echo "ERROR: idle gate failed for label=$label" | tee -a "$LOG"
    return 1
}

run_arm_once() {
    local arm=$1 tag=$2
    shift 2
    local bin="bin/probe-$arm"
    local sha
    sha=$(sha256sum "$bin" | awk '{print $1}')
    echo "--- arm=$arm tag=$tag sha256=$sha cmd=$* start=$(date -Is) ---" | tee -a "$LOG"
    "$bin" --arm "$arm" --cell "$CELL" --sha "$sha" --tag "$tag" "$@" >> "$OUT"
    python3 scripts/fsync.py "$OUT"
    echo "--- arm=$arm tag=$tag done end=$(date -Is) ---" | tee -a "$LOG"
}

# ABBA: three rounds of A B B A, then one reference C run.
run_case() {
    local label=$1
    shift
    local r
    for r in $(seq 1 "$ROUNDS"); do
        idle_gate "$label-r$r"
        run_arm_once a "r${r}s1a" "$@"
        run_arm_once b "r${r}s2b" "$@"
        run_arm_once b "r${r}s3b" "$@"
        run_arm_once a "r${r}s4a" "$@"
    done
    idle_gate "$label-c"
    run_arm_once c "refc" "$@"
}

case "$CELL" in
    qr256-gaps)
        run_case qr-w8-gap1 qr "$W_FULL" 1 "$LAUNCH_QR" full
        run_case qr-w8-gap5 qr "$W_FULL" 5 "$LAUNCH_QR" full
        run_case qr-w8-gap20 qr "$W_FULL" 20 "$LAUNCH_QR" full
        run_case qr-w16-gap1 qr "$W_SPLIT" 1 "$LAUNCH_QR" full
        run_case qr-w16-gap5 qr "$W_SPLIT" 5 "$LAUNCH_QR" full
        run_case qr-w16-gap20 qr "$W_SPLIT" 20 "$LAUNCH_QR" full
        ;;
    *)
        echo "ERROR: unknown cell $CELL" >&2
        exit 2
        ;;
esac

if [[ "$REH" != "1" ]]; then
    python3 scripts/power.py "cell-$CELL-after" | tee -a "$LOG"
fi
echo "=== p431.1-conf cell=$CELL done end=$(date -Is) ===" | tee -a "$LOG"
