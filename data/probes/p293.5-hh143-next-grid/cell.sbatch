#!/bin/bash
#SBATCH -p bench
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:05:00
set -euo pipefail

APPROACH="${1:?usage: cell.sbatch APPROACH ROWS COLS DTYPE THREADS RUN [REPEATS]}"
ROWS="${2:?usage: cell.sbatch APPROACH ROWS COLS DTYPE THREADS RUN [REPEATS]}"
COLS="${3:?usage: cell.sbatch APPROACH ROWS COLS DTYPE THREADS RUN [REPEATS]}"
DTYPE="${4:?usage: cell.sbatch APPROACH ROWS COLS DTYPE THREADS RUN [REPEATS]}"
THREADS="${5:?usage: cell.sbatch APPROACH ROWS COLS DTYPE THREADS RUN [REPEATS]}"
RUN="${6:?usage: cell.sbatch APPROACH ROWS COLS DTYPE THREADS RUN [REPEATS]}"
REPEATS="${7:-7}"

WORK_ROOT="$HOME/work/p293.5-143-next-grid"
BIN="$WORK_ROOT/bin/tlinalg-143-500d3fd1"
REPO="$WORK_ROOT/tlinalg-rs"
OUT="$WORK_ROOT/results/run${RUN}"

exec python3 "$WORK_ROOT/scripts/run_cell.py" \
  --binary "$BIN" \
  --repo "$REPO" \
  --approach "$APPROACH" \
  --rows "$ROWS" \
  --cols "$COLS" \
  --dtype "$DTYPE" \
  --threads "$THREADS" \
  --repeats "$REPEATS" \
  --out "$OUT"
