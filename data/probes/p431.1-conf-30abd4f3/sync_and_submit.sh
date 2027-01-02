#!/usr/bin/env bash
# Run on evo. Copies the clean prepared folder to <host>:~/work/p431.1-conf-30abd4f3/
# and runs dry-run (one sbatch --test-only) then submit.  Prints the submitted
# manifest and submit/dry logs so they can be recorded locally.
#
# The host defaults to evo2; --host <name> selects an entry from the toolkit's
# bench host table, which supplies the SSH route, work root and hostname.
set -euo pipefail
HOST="${HOST:-evo2}"
while [ "$#" -gt 0 ]; do
    case "$1" in
        --host) HOST="${2:?--host requires a name}"; shift 2 ;;
        --host=*) HOST="${1#*=}"; shift ;;
        *) echo "usage: $0 [--host <name>]" >&2; exit 2 ;;
    esac
done
CAMPAIGN='p431.1-conf-30abd4f3'
host_field() {
    python3 - "$HOST" "$1" "$CAMPAIGN" <<'PY'
import sys
from campaign_toolkit import hosts
host = hosts.resolve_host(sys.argv[1])
field = sys.argv[2]
if field == "ssh_route":
    print(hosts.ssh_route(host))
elif field == "work_dir":
    print(hosts.work_dir(host, sys.argv[3]))
else:
    print(getattr(host, field))
PY
}
ROUTE=$(host_field ssh_route)
WORK_DIR=$(host_field work_dir p431.1-conf-30abd4f3)
EXPECTED_HOSTNAME=$(host_field hostname)
WORK="${WORK:-$HOME/work/p431.1-conf-30abd4f3}"
if [[ "$WORK_DIR" == '$HOME/'* ]]; then
    RDIR="${WORK_DIR#\$HOME/}"
    REMOTE_DIR="\"\$HOME/$RDIR\""
else
    REMOTE_DIR="\"$WORK_DIR\""
fi
OBSERVED=$(ssh -o BatchMode=yes -o ConnectTimeout=10 "$ROUTE" hostname)
python3 -m campaign_toolkit.hosts --host "$HOST" --check-hostname "$OBSERVED"
ssh -o BatchMode=yes -o ConnectTimeout=10 "$ROUTE" "mkdir -p $REMOTE_DIR"
tar -C "$WORK" -cf - \
    --exclude='./rehearsal' --exclude='./target*' --exclude='./bin' \
    --exclude='./cells' --exclude='./logs' --exclude='./dry' \
    --exclude='./jobs.tsv' --exclude='./dry-runs.tsv' \
    --exclude='./rows.tsv' --exclude='./summary.tsv' --exclude='./summary.md' \
    --exclude='./rounds.tsv' --exclude='./table.tsv' --exclude='./table.md' . \
    | ssh -o BatchMode=yes -o ConnectTimeout=10 "$ROUTE" "tar -xf - -C $REMOTE_DIR"
ssh -o BatchMode=yes -o ConnectTimeout=10 "$ROUTE" "cd $REMOTE_DIR && \
    python3 scripts/submit.py --host '$HOST' --workdir $REMOTE_DIR --expected-hostname '$EXPECTED_HOSTNAME' dry && \
    python3 scripts/submit.py --host '$HOST' --workdir $REMOTE_DIR --expected-hostname '$EXPECTED_HOSTNAME' submit && \
    echo '=== jobs.tsv ===' && cat jobs.tsv && \
    echo '=== dry-runs.tsv ===' && cat dry-runs.tsv && \
    for f in logs/submit-*.log dry/*.log; do echo \"=== \$f ===\"; cat \"\$f\"; done"
