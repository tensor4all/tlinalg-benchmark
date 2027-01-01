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

if [[ "$REH" == "1" ]]; then
    W_FULL=4; W_SPLIT=16; LAUNCH_QR=2; LAUNCH_GEMM=2; GEMM_N=128
    ITERS=1; CG=64; CQ=64; CS=32; ISSUE_W=4; REPS=1; OPS=5
else
    W_FULL=8; W_SPLIT=16; LAUNCH_QR=25; LAUNCH_GEMM=70; GEMM_N=512
    ITERS=15; CG=256; CQ=256; CS=128; ISSUE_W=16; REPS=3; OPS=100
fi

echo "=== p431.1 cell=$CELL job=${SLURM_JOB_ID:-manual} rehearse=$REH host=$(hostname) nproc=$(nproc) start=$(date -Is) ===" | tee -a "$LOG"
taskset -pc $$ 2>&1 | tee -a "$LOG" || true

if [[ "$REH" != "1" ]]; then
    python3 scripts/power.py "cell-$CELL-before" | tee -a "$LOG"
fi

idle_gate() {
    local arm=$1 attempt
    if [[ "$REH" == "1" ]]; then
        return 0
    fi
    for attempt in 1 2 3; do
        if python3 scripts/idle.py 3 0.05 > "logs/idle-$CELL-$arm-$attempt.log" 2>&1; then
            cat "logs/idle-$CELL-$arm-$attempt.log" >> "$LOG"
            return 0
        fi
        echo "idle gate failed arm=$arm attempt=$attempt/3" | tee -a "$LOG"
        cat "logs/idle-$CELL-$arm-$attempt.log" >> "$LOG"
    done
    echo "ERROR: idle gate failed for arm=$arm" | tee -a "$LOG"
    return 1
}

run_arm() {
    local arm=$1
    shift
    idle_gate "$arm"
    local bin="bin/probe-$arm"
    local sha
    sha=$(sha256sum "$bin" | awk '{print $1}')
    echo "--- arm=$arm sha256=$sha cmd=$* start=$(date -Is) ---" | tee -a "$LOG"
    "$bin" --arm "$arm" --cell "$CELL" --sha "$sha" "$@" >> "$OUT"
    python3 scripts/fsync.py "$OUT"
    echo "--- arm=$arm done end=$(date -Is) ---" | tee -a "$LOG"
}

case "$CELL" in
    qr256-gap20)
        for arm in a b c; do
            run_arm "$arm" qr "$W_FULL" 20 "$LAUNCH_QR" full
            if [[ "$REH" == "1" ]]; then
                run_arm "$arm" qr "$W_FULL" 20 "$LAUNCH_QR" full
            else
                run_arm "$arm" qr 16 20 "$LAUNCH_QR" full
            fi
            run_arm "$arm" qr "$W_SPLIT" 20 "$LAUNCH_QR" split8422
        done
        ;;
    gemm512-2t)
        for arm in a b c; do
            run_arm "$arm" gemm 2 "$GEMM_N" 0 "$LAUNCH_GEMM"
            run_arm "$arm" gemm 2 "$GEMM_N" 20 "$LAUNCH_GEMM"
        done
        ;;
    broadcast8)
        for arm in a b c; do
            run_arm "$arm" broadcast "$W_FULL" new
            run_arm "$arm" broadcast "$W_FULL" kept
            run_arm "$arm" broadcast "$W_FULL" team_new
        done
        ;;
    external8)
        for arm in a b c; do
            run_arm "$arm" external "$W_FULL" external_only
            run_arm "$arm" external "$W_FULL" external_fork
            run_arm "$arm" external "$W_FULL" external_sleep_fork
        done
        ;;
    entry-splits)
        for arm in a b c; do
            run_arm "$arm" entry "$W_FULL"
            if [[ "$REH" == "1" ]]; then
                run_arm "$arm" entry "$W_FULL"
            else
                run_arm "$arm" entry 16
            fi
            run_arm "$arm" splits "$W_FULL"
            if [[ "$REH" == "1" ]]; then
                run_arm "$arm" splits "$W_FULL"
            else
                run_arm "$arm" splits "$W_SPLIT"
            fi
        done
        ;;
    masks)
        for arm in a b c; do
            run_arm "$arm" masks "$W_FULL"
            if [[ "$REH" == "1" ]]; then
                run_arm "$arm" masks "$W_SPLIT" 8,4,2,2
            else
                run_arm "$arm" masks 16
                run_arm "$arm" masks 16 4,4,4,4
                run_arm "$arm" masks 16 8,8
                run_arm "$arm" masks 16 8,4,2,2
            fi
        done
        ;;
    colmat-loop)
        for arm in a b c; do
            run_arm "$arm" colmat-loop "$W_FULL" "$ITERS" "$CG" "$CQ" "$CS"
            if [[ "$REH" == "1" ]]; then
                run_arm "$arm" colmat-loop "$W_FULL" "$ITERS" "$CG" "$CQ" "$CS"
            else
                run_arm "$arm" colmat-loop "$W_SPLIT" "$ITERS" "$CG" "$CQ" "$CS"
            fi
        done
        ;;
    issue33-w16)
        for arm in a b c; do
            idle_gate "$arm"
            bin="bin/probe-$arm"
            sha=$(sha256sum "$bin" | awk '{print $1}')
            echo "--- arm=$arm sha256=$sha issue33 start=$(date -Is) ---" | tee -a "$LOG"
            for rep in $(seq 1 "$REPS"); do
                tag="p$rep"
                "$bin" --arm "$arm" --cell "$CELL" --sha "$sha" --tag "$tag" issue33 "$ISSUE_W" start flat >> "$OUT"
                "$bin" --arm "$arm" --cell "$CELL" --sha "$sha" --tag "$tag" issue33 "$ISSUE_W" start tree >> "$OUT"
                "$bin" --arm "$arm" --cell "$CELL" --sha "$sha" --tag "$tag" issue33 "$ISSUE_W" serial compute >> "$OUT"
                "$bin" --arm "$arm" --cell "$CELL" --sha "$sha" --tag "$tag" issue33 "$ISSUE_W" serial memory >> "$OUT"
            done
            python3 scripts/fsync.py "$OUT"
            echo "--- arm=$arm done end=$(date -Is) ---" | tee -a "$LOG"
        done
        ;;
    count-strace)
        for arm in a b c; do
            idle_gate "$arm"
            bin="bin/probe-$arm"
            sha=$(sha256sum "$bin" | awk '{print $1}')
            echo "--- arm=$arm sha256=$sha count-strace start=$(date -Is) ---" | tee -a "$LOG"
            for pair in plain_kept plain_new team_new team_scope broadcast_kept broadcast_new external create; do
                what=${pair%%:*}
                if [[ "$what" == "external" ]]; then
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
    *)
        echo "ERROR: unknown cell $CELL" >&2
        exit 2
        ;;
esac

if [[ "$REH" != "1" ]]; then
    python3 scripts/power.py "cell-$CELL-after" | tee -a "$LOG"
fi
echo "=== p431.1 cell=$CELL done end=$(date -Is) ===" | tee -a "$LOG"
