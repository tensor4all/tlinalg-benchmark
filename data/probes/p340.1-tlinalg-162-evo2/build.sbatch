#!/bin/bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:20:00
set -euo pipefail
ARM="${1:?usage: build.sbatch before|after}"
WORK="$HOME/work/p340.1-tlinalg-162-evo2"
SRC="$WORK/$ARM/tlinalg-rs"
export PATH="$HOME/.cargo/bin:$PATH"
export CARGO_TARGET_DIR="$WORK/target-$ARM"
export CARGO_BUILD_JOBS="${CARGO_BUILD_JOBS:-8}"
unset RUSTC_WRAPPER RUSTFLAGS CARGO_ENCODED_RUSTFLAGS
cd "$SRC"
echo "build arm=$ARM base=$(git rev-parse HEAD) dirty=$(git status --porcelain | wc -l) host=$(hostname) nproc=$(nproc) job=${SLURM_JOB_ID:-unset} start=$(date -Is)"
cargo test --release -p tlinalg --lib householder::issue143::benchmark --no-run --message-format=json > "$WORK/build-$ARM.json"
python3 - "$WORK/build-$ARM.json" "$WORK/bin/tlinalg-162-$ARM" <<'PY'
import json, shutil, sys
src, dst = sys.argv[1:3]
exe = None
for line in open(src):
    try:
        m = json.loads(line)
    except Exception:
        continue
    if (m.get('reason') == 'compiler-artifact'
            and m.get('target', {}).get('name') == 'tlinalg'
            and m.get('executable')):
        exe = m['executable']
if not exe:
    raise SystemExit('no executable found in cargo json')
shutil.copy2(exe, dst)
print('binary', dst)
PY
sha256sum "$WORK/bin/tlinalg-162-$ARM" | tee "$WORK/bin/tlinalg-162-$ARM.sha256"
echo "=== BUILD COMPLETE arm=$ARM ==="
