#!/usr/bin/env bash
# Run on evo. Copies the clean prepared folder to evo2:~/work/p431.1-conf-30abd4f3/
# and runs dry-run (one sbatch --test-only) then submit.  Prints the submitted
# manifest and submit/dry logs so they can be recorded locally.
set -euo pipefail
WORK="${WORK:-$HOME/work/p431.1-conf-30abd4f3}"
REMOTE="${REMOTE:-evo2}"
RDIR='work/p431.1-conf-30abd4f3'
ssh -o BatchMode=yes -o ConnectTimeout=10 "$REMOTE" "mkdir -p \"\$HOME/$RDIR\""
tar -C "$WORK" -cf - \
    --exclude='./rehearsal' --exclude='./target*' --exclude='./bin' \
    --exclude='./cells' --exclude='./logs' --exclude='./dry' \
    --exclude='./jobs.tsv' --exclude='./dry-runs.tsv' \
    --exclude='./rows.tsv' --exclude='./summary.tsv' --exclude='./summary.md' \
    --exclude='./rounds.tsv' --exclude='./table.tsv' --exclude='./table.md' . \
    | ssh -o BatchMode=yes -o ConnectTimeout=10 "$REMOTE" "tar -xf - -C \"\$HOME/$RDIR\""
ssh -o BatchMode=yes -o ConnectTimeout=10 "$REMOTE" "cd \"\$HOME/$RDIR\" && \
    python3 scripts/submit.py dry && python3 scripts/submit.py submit && \
    echo '=== jobs.tsv ===' && cat jobs.tsv && \
    echo '=== dry-runs.tsv ===' && cat dry-runs.tsv && \
    for f in logs/submit-*.log dry/*.log; do echo \"=== \$f ===\"; cat \"\$f\"; done"
