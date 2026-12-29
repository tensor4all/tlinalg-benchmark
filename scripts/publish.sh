#!/bin/sh
# One publication of this campaign on the reference host (`evo2-zen5-16c-smt-off`): the
# competition suite on both vendor arms, then the scaling suite (which has no vendor row),
# then the site.
#
# Run inside an exclusive Slurm allocation on evo2 (or set BENCH_PROFILE to override); each
# row's measured/observer CPUs come from `benchmarks/profiles.yaml`. The routine
# (campaign_toolkit.publish) preflights the machine and the trees, runs this, commits what it
# wrote and pushes.
set -eu
PROFILE="${BENCH_PROFILE:-evo2-zen5-16c-smt-off}"
REV=$(grep -v '^#' pins/tlinalg-rs.rev | grep -E '^[0-9a-f]{40}' | head -1)
LABEL="pub-$(echo "$REV" | cut -c1-8)-$(date -u +%Y%m%d)"
TASKSET="${BENCH_TASKSET:-taskset -c 8-15}"

# Each arm measures two engines (the library row plus this vendor's row), so the
# process-set count has to be a multiple of two for a complete rotation cycle.
for vendor in mkl openblas; do
    $TASKSET python3 scripts/record_run.py "$PROFILE" tlinalg-competition --vendor "$vendor" \
        --aa 4 --reps 5 --prime-ms 250 --label "$LABEL-competition-$vendor"
done
# The scaling suite declares no vendor row, so it takes no --vendor.
# For evo2, `householder-scaling` spans 1/4/8/16T whose per-row CPUs live in profiles.yaml,
# so let the recorder pin each row inside the exclusive allocation.
python3 scripts/record_run.py "$PROFILE" tlinalg-scaling \
    --aa 4 --reps 5 --prime-ms 250 --label "$LABEL-scaling"
