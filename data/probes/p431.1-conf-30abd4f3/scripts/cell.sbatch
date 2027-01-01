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
    W_FULL=4; W_SPLIT=16; LAUNCH_QR=2; ROUNDS=1; ROUNDS_EXTRA=1; OPS=5
else
    W_FULL=8; W_SPLIT=16; LAUNCH_QR=25; ROUNDS=3; ROUNDS_EXTRA=5; OPS=100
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

# ABBA: ROUNDS rounds of A B B A, then one reference C run.
run_case_rounds() {
    local label=$1 rounds=$2
    shift 2
    local r
    for r in $(seq 1 "$rounds"); do
        idle_gate "$label-r$r"
        run_arm_once a "r${r}s1a" "$@"
        run_arm_once b "r${r}s2b" "$@"
        run_arm_once b "r${r}s3b" "$@"
        run_arm_once a "r${r}s4a" "$@"
    done
    idle_gate "$label-c"
    run_arm_once c "refc" "$@"
}

run_case() {
    local label=$1
    shift
    run_case_rounds "$label" "$ROUNDS" "$@"
}

# A/B only (no C reference), same ABBA shape.
run_case_rounds_ab() {
    local label=$1 rounds=$2
    shift 2
    local r
    for r in $(seq 1 "$rounds"); do
        idle_gate "$label-r$r"
        run_arm_once a "r${r}s1a" "$@"
        run_arm_once b "r${r}s2b" "$@"
        run_arm_once b "r${r}s3b" "$@"
        run_arm_once a "r${r}s4a" "$@"
    done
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
    extra)
        # QR gap 0 (back-to-back launches), same first/later definition.
        run_case qr-w8-gap0 qr "$W_FULL" 0 "$LAUNCH_QR" full
        run_case qr-w16-gap0 qr "$W_SPLIT" 0 "$LAUNCH_QR" full
        # The two cells above 3 % in p431.1, with ROUNDS_EXTRA ABBA rounds.
        run_case_rounds broadcast-kept "$ROUNDS_EXTRA" broadcast "$W_FULL" kept
        run_case_rounds external-only "$ROUNDS_EXTRA" external "$W_FULL" external_only
        run_case_rounds external-sleep "$ROUNDS_EXTRA" external "$W_FULL" external_sleep_fork
        # sched_setaffinity counts for the same operations (one pass per arm).
        for arm in a b c; do
            idle_gate "count-extra-$arm"
            bin="bin/probe-$arm"
            sha=$(sha256sum "$bin" | awk '{print $1}')
            echo "--- arm=$arm sha256=$sha count-extra start=$(date -Is) ---" | tee -a "$LOG"
            for what in broadcast_kept external_only external_sleep_fork; do
                if [[ "$what" == "external_sleep_fork" ]]; then
                    ops=$((OPS / 3)); [[ "$ops" -ge 1 ]] || ops=1
                else
                    ops="$OPS"
                fi
                log="logs/strace-$CELL-$arm-$what.log"
                strace -f -c -e trace=sched_setaffinity -o "$log" \
                    "$bin" --arm "$arm" --cell "$CELL" --sha "$sha" count "$W_FULL" "$what" "$ops"
                python3 scripts/strace_row.py "$arm" "$what" "$ops" "$sha" "$CELL" "$log" "$OUT"
            done
            python3 scripts/fsync.py "$OUT"
            echo "--- arm=$arm done end=$(date -Is) ---" | tee -a "$LOG"
        done
        ;;
    wake)
        if [[ "$REH" == "1" ]]; then
            run_case_rounds_ab wake-qr-w8-gap20 1 wake 8 20 2
        else
            run_case_rounds_ab wake-qr-w8-gap20 "$ROUNDS" wake 8 20 "$LAUNCH_QR"
            run_case_rounds_ab wake-qr-w8-gap5 "$ROUNDS" wake 8 5 "$LAUNCH_QR"
            run_case_rounds_ab wake-qr-w16-gap20 "$ROUNDS" wake 16 20 "$LAUNCH_QR"
            run_case_rounds_ab wake-qr-w16-gap5 "$ROUNDS" wake 16 5 "$LAUNCH_QR"
        fi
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
