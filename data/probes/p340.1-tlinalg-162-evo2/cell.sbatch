#!/bin/bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:10:00
set -euo pipefail
ARM="${1:?usage: cell.sbatch before|after THREADS}"
THREADS="${2:?usage: cell.sbatch before|after THREADS}"
ROWS="${3:-4096}"
COLS="${4:-256}"
DTYPE="${5:-c64}"
REPEATS="${6:-7}"
WORK="$HOME/work/p340.1-tlinalg-162-evo2"
BIN="$WORK/bin/tlinalg-162-$ARM"
SRC="$WORK/$ARM/tlinalg-rs"
OUT="$WORK/results/$ARM"
echo "cell arm=$ARM threads=$THREADS shape=${ROWS}x${COLS} dtype=$DTYPE job=${SLURM_JOB_ID:-unset} host=$(hostname) nproc=$(nproc) base=$(git -C "$SRC" rev-parse HEAD) start=$(date -Is)"
exec python3 "$WORK/scripts/run_cell.py" \
  --binary "$BIN" \
  --repo "$SRC" \
  --approach control \
  --rows "$ROWS" \
  --cols "$COLS" \
  --dtype "$DTYPE" \
  --threads "$THREADS" \
  --repeats "$REPEATS" \
  --out "$OUT"
