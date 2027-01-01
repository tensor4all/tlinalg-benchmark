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
    W_FULL=4; W_SPLIT=16; LAUNCH_QR=2; LAUNCH_GEMM=2; GEMM_N=128
    ITERS=1; CG=64; CQ=64; CS=32; ISSUE_W=4; OPS=5; ROUNDS=1
else
    W_FULL=8; W_SPLIT=16; LAUNCH_QR=25; LAUNCH_GEMM=70; GEMM_N=512
    ITERS=15; CG=256; CQ=256; CS=128; ISSUE_W=16; OPS=100; ROUNDS=3
fi

echo "=== p431.1 cell=$CELL job=${SLURM_JOB_ID:-manual} rehearse=$REH host=$(hostname) nproc=$(nproc) rounds=$ROUNDS start=$(date -Is) ===" | tee -a "$LOG"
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

# Non-timing evidence (masks, syscall counts): one pass per arm.
run_single_all() {
    local label=$1
    shift
    idle_gate "$label"
    local arm
    for arm in a b c; do
        run_arm_once "$arm" "" "$@"
    done
}

case "$CELL" in
    qr256-gap20)
        run_case qr-w8-full qr "$W_FULL" 20 "$LAUNCH_QR" full
        run_case qr-w16-full qr "$W_SPLIT" 20 "$LAUNCH_QR" full
        run_case qr-w16-split8422 qr "$W_SPLIT" 20 "$LAUNCH_QR" split8422
        ;;
    gemm512-2t)
        run_case gemm-gap0 gemm 2 "$GEMM_N" 0 "$LAUNCH_GEMM"
        run_case gemm-gap20 gemm 2 "$GEMM_N" 20 "$LAUNCH_GEMM"
        ;;
    gemm-sweep)
        if [[ "$REH" == "1" ]]; then
            run_case gemm-n64 gemm 2 64 0 2
            run_case gemm-n2048 gemm 2 2048 0 1
        else
            run_case gemm-n64 gemm 2 64 0 201
            run_case gemm-n128 gemm 2 128 0 201
            run_case gemm-n256 gemm 2 256 0 61
            run_case gemm-n512 gemm 2 512 0 61
            run_case gemm-n1024 gemm 2 1024 0 21
            run_case gemm-n2048 gemm 2 2048 0 9
        fi
        ;;
    broadcast8)
        run_case broadcast-new broadcast "$W_FULL" new
        run_case broadcast-kept broadcast "$W_FULL" kept
        run_case broadcast-team broadcast "$W_FULL" team_new
        ;;
    external8)
        run_case external-only external "$W_FULL" external_only
        run_case external-fork external "$W_FULL" external_fork
        run_case external-sleep external "$W_FULL" external_sleep_fork
        ;;
    entry-splits)
        run_case entry-w-full entry "$W_FULL"
        if [[ "$REH" != "1" ]]; then
            run_case entry-w-split entry "$W_SPLIT"
        fi
        run_case splits-w-full splits "$W_FULL"
        if [[ "$REH" != "1" ]]; then
            run_case splits-w-split splits "$W_SPLIT"
        fi
        ;;
    masks)
        run_single_all masks-w-full masks "$W_FULL"
        if [[ "$REH" == "1" ]]; then
            run_single_all masks-w-split masks "$W_SPLIT" 8,4,2,2
        else
            run_single_all masks-w-split masks "$W_SPLIT"
            run_single_all masks-4444 masks "$W_SPLIT" 4,4,4,4
            run_single_all masks-88 masks "$W_SPLIT" 8,8
            run_single_all masks-8422 masks "$W_SPLIT" 8,4,2,2
        fi
        ;;
    colmat-loop)
        run_case colmat-w-full colmat-loop "$W_FULL" "$ITERS" "$CG" "$CQ" "$CS"
        if [[ "$REH" != "1" ]]; then
            run_case colmat-w-split colmat-loop "$W_SPLIT" "$ITERS" "$CG" "$CQ" "$CS"
        fi
        ;;
    issue33-w16)
        run_case issue33-start-flat issue33 "$ISSUE_W" start flat
        run_case issue33-start-tree issue33 "$ISSUE_W" start tree
        run_case issue33-serial-compute issue33 "$ISSUE_W" serial compute
        run_case issue33-serial-memory issue33 "$ISSUE_W" serial memory
        ;;
    count-strace)
        for arm in a b c; do
            idle_gate "count-strace-$arm"
            bin="bin/probe-$arm"
            sha=$(sha256sum "$bin" | awk '{print $1}')
            echo "--- arm=$arm sha256=$sha count-strace start=$(date -Is) ---" | tee -a "$LOG"
            for what in plain_kept plain_new team_new team_scope broadcast_kept broadcast_new external create; do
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
