#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
# p410.2 on evo2: tlinalg c64 householder_factor (compact_factor), one lane, tlbench
# Arm A: tlinalg 5076abab (v0.17.1) + colmat 0.37.1 (fa6c7ab7)
# Arm B: tlinalg 08799fcc + colmat f2080915 (patched exactly as p407.1 after arm)
set -euo pipefail
cd "$SLURM_SUBMIT_DIR"

W="$PWD"
S=${P410_SLOT:-<slot>}
H_FB=${P410_H_FB:-$S/harness-fbench}
H_TL=${P410_H_TL:-$S/harness-tl}
TOOLKIT=${P410_TOOLKIT:-$S/toolkit}
TL_A=${P410_TL_A:-$S/tlinalg-rs-a}
TL_B=${P410_TL_B:-$S/tlinalg-rs-b}
COL_A=${P410_COL_A:-$S/colmat-0.37.1}
COL_B=${P410_COL_B:-$S/colmat-526}
CH_A=${P410_CH_A:-$S/cargo-home-a}
CH_B=${P410_CH_B:-$S/cargo-home-b}
UP=${P410_UPSTREAM:-$S/upstream-faer}
PROFILE=evo2-zen5-16c-smt-off

TL_A_SHA=5076ababa459e035bd5e35bde6c07a1ae0c6f977
TL_B_SHA=08799fcc4eb596b53044b76cc893954756ed54a2
COL_A_SHA=fa6c7ab7f8457c4b8d12056ae8f51ac0b6e22496
COL_B_SHA=f2080915623229efbdf1f675f59270ed54d3441a
UP_SHA=0539947ffb757a739d7e703a7d2fa0c792a909c1
H_FB_SHA=0a2ce8f9a4b24de0b2d2311f3b842d6129b9c4e1
H_TL_SHA=339e80b8841042463b4876c3ffdcf0bb6d5c1d3b
TOOLKIT_SHA=4d1ddd57e37a5748c0761515bbd9e92e73308748

export PATH="$HOME/.cargo/bin:$PATH"
export PYTHONPATH="$TOOLKIT${PYTHONPATH:+:$PYTHONPATH}"
export CARGO_BUILD_JOBS=${CARGO_BUILD_JOBS:-$(nproc)}
export RUSTC_WRAPPER=""
unset CARGO_ENCODED_RUSTFLAGS RUSTFLAGS
unset OPENBLAS_NUM_THREADS OMP_NUM_THREADS RAYON_NUM_THREADS MKL_NUM_THREADS \
    MKL_DOMAIN_NUM_THREADS MKL_INTERFACE_LAYER MKL_THREADING_LAYER MKL_DYNAMIC \
    BLIS_NUM_THREADS FLA_NUM_THREADS FBENCH_ALLOW_BOOST FBENCH_TARGET_CPU FBENCH_TARGET_FEATURES
export RUSTFLAGS="-C linker=$W/linker-wrapper.sh"

REHEARSE=${P410_REHEARSE:-0}
if [[ "$REHEARSE" == "1" ]]; then
    export FBENCH_ALLOW_BOOST=1 PINNED_MAX_BUSY=1.0 PINNED_IDLE_SECONDS=1 PINNED_RETRIES=8
    profile=$PROFILE
    allocated=""
    observer_tl=${P410_REHEARSE_OBSERVER:-4-7}
    PINNED_EVIDENCE_DIR=${PINNED_EVIDENCE_DIR:-$W/failed-evidence/rehearse}
else
    source "$H_FB/scripts/evo2/common.sh"
    evo2_check_slurm_and_partition perf ""
    evo2_check_forbidden_overrides
    evo2_check_host_cpu /
    evo2_check_power_state / before
    profile=$(evo2_detect_profile /)
    allocated=$(evo2_read_allocated_cpus /)
    PINNED_EVIDENCE_DIR=${PINNED_EVIDENCE_DIR:-$W/failed-evidence/${SLURM_JOB_ID:-manual}}
    observer_from_profile() {
        python3 - "$1" "$PROFILE" <<'PY'
import sys, yaml
doc = yaml.safe_load(open(sys.argv[1]))
for p in doc["profiles"]:
    if isinstance(p, dict) and p.get("name") == sys.argv[2]:
        for row in p.get("thread_rows") or []:
            if int(row["threads"]) == 1:
                print(row.get("observer") or "")
                raise SystemExit(0)
raise SystemExit(1)
PY
    }
    observer_tl=$(observer_from_profile "$H_TL/benchmarks/profiles.yaml")
fi
export PINNED_EVIDENCE_DIR
mkdir -p "$PINNED_EVIDENCE_DIR" "$W/logs" "$W/build" "$W/cells" "$W/links" "$W/placement" "$W/bin" "$W/dry"

RUSTC_BIN=$(command -v rustc)
SYSROOT=$("$RUSTC_BIN" --print sysroot)
LLD="$SYSROOT/lib/rustlib/x86_64-unknown-linux-gnu/bin/rust-lld"
[[ -x "$LLD" ]] || { echo "ERROR: rust-lld not found at $LLD" >&2; exit 2; }
printf '%s\n' "$LLD" > "$W/rust-lld.path"
chmod +x "$W/linker-wrapper.sh" "$W/bin/ld.lld"

maxfreq=$(cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_max_freq 2>/dev/null || echo na)
curfreq=$(cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_cur_freq 2>/dev/null || echo na)
echo "p410.2 init: job=${SLURM_JOB_ID:-manual} mode=${1:-} rehearse=$REHEARSE host=$(hostname) nproc=$(nproc) profile=$profile observer_tl=$observer_tl maxfreq_khz=$maxfreq curfreq_khz=$curfreq rustc=$($RUSTC_BIN --version) lld=$LLD"

check_rev() {
    local repo=$1 want=$2 got
    got=$(git -C "$repo" rev-parse HEAD)
    [[ "$got" == "$want" ]] || { echo "ERROR: $repo at $got, want $want" >&2; exit 2; }
    [[ -z "$(git -C "$repo" status --porcelain --untracked-files=no)" ]] || { echo "ERROR: $repo has tracked modifications" >&2; exit 2; }
}
check_colmat_version() {
    local dir=$1 want=$2 got
    got=$(grep -m1 '^version' "$dir/faer/Cargo.toml" | sed 's/.*"\(.*\)"/\1/')
    [[ "$got" == "$want" ]] || { echo "ERROR: $dir colmat version $got, want $want" >&2; exit 2; }
}
check_revs() {
    check_rev "$TL_A" "$TL_A_SHA"
    check_rev "$TL_B" "$TL_B_SHA"
    check_rev "$COL_A" "$COL_A_SHA"
    check_rev "$COL_B" "$COL_B_SHA"
    check_rev "$UP" "$UP_SHA"
    check_rev "$H_FB" "$H_FB_SHA"
    check_rev "$H_TL" "$H_TL_SHA"
    check_rev "$TOOLKIT" "$TOOLKIT_SHA"
    check_colmat_version "$COL_A" "0.37.1"
    check_colmat_version "$COL_B" "0.37.0"
}
check_revs

pre_measure() {
    if [[ "$REHEARSE" != "1" ]]; then
        evo2_check_power_state / before
        evo2_idle_gate "$H_FB" "$allocated" python3
    fi
}

place_fields() {
    python3 "$W/placement.py" --fields "$1"
}

write_provenance() {
    local arm=$1 tls colrev
    if [[ "$arm" == a ]]; then tls=$TL_A_SHA; colrev=$COL_A_SHA; else tls=$TL_B_SHA; colrev=$COL_B_SHA; fi
    python3 - "$W" "$arm" "$tls" "$colrev" "$COL_A_SHA" "$COL_B_SHA" "$UP_SHA" "$H_FB_SHA" "$H_TL_SHA" "$TOOLKIT_SHA" <<'PY'
import json, pathlib, sys
w, arm, tls, col, cola, colb, up, hfb, htl, tk = sys.argv[1:]
out = {
    "step": "p410.2",
    "arm": arm,
    "tlinalg": tls,
    "colmat": col,
    "colmat_arm_a": cola,
    "colmat_arm_b": colb,
    "upstream_faer": up,
    "harness_fbench": hfb,
    "harness_tlbench": htl,
    "toolkit": tk,
}
pathlib.Path(w, "build", f"provenance-{arm}.json").write_text(json.dumps(out, indent=2) + "\n")
print("provenance", out)
PY
}

build_tl_arm() {
    local arm=$1 H TL CH colrev tls out bin sha f kb0a kb0m kb1a kb1m seed rev
    H=$H_TL
    if [[ "$arm" == a ]]; then TL=$TL_A; CH=$CH_A; colrev=$COL_A_SHA; tls=$TL_A_SHA; else TL=$TL_B; CH=$CH_B; colrev=$COL_B_SHA; tls=$TL_B_SHA; fi
    out="$W/build/pin-tl-${arm}.env"
    P407_SHUFFLE_SEED= CARGO_HOME="$CH" "$H/scripts/build_for_tlinalg_rev.sh" "$TL" "$out" tlbench
    source "$out"
    bin="$BIN_DIR/tlbench"
    sha=$(sha256sum "$bin" | awk '{print $1}')
    f=$(place_fields "$bin")
    printf 'job_id\tharness\tarm\tcolmat_rev\ttlinalg_rev\tbinary\tsha256\tkb0_addrs\tkb0_mods\tkb1_addrs\tkb1_mods\n' \
        > "$W/placement/build-tl-${arm}.tsv"
    printf '%s\ttlbench\t%s\t%s\t%s\t%s\t%s\t%s\n' "${SLURM_JOB_ID:-manual}" "$arm" "$colrev" "$tls" "$bin" "$sha" "$f" \
        >> "$W/placement/build-tl-${arm}.tsv"
    echo "build tlbench arm=$arm tlinalg=$tls colmat=$colrev bin=$bin sha256=$sha placement=$f"

    printf 'arm\tlink\tlink_seed\tsha256\tkb0_addrs\tkb0_mods\tkb1_addrs\tkb1_mods\tbinary\n' \
        > "$W/build/links-build-${arm}.tsv"
    for seed in 1 2 3 4 5 6; do
        export P407_SHUFFLE_SEED="$seed"
        touch "$TL/crates/tlinalg-bench/src/bin/tlbench.rs"
        CARGO_HOME="$CH" "$H/scripts/build_for_tlinalg_rev.sh" "$TL" "$out" tlbench
        source "$out"
        bin="$BIN_DIR/tlbench"
        sha=$(sha256sum "$bin" | awk '{print $1}')
        f=$(place_fields "$bin")
        IFS=$'\t' read -r kb0a kb0m kb1a kb1m <<< "$f"
        printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
            "$arm" "$seed" "$seed" "$sha" "$kb0a" "$kb0m" "$kb1a" "$kb1m" "$bin" \
            >> "$W/build/links-build-${arm}.tsv"
        echo "build link arm=$arm seed=$seed sha256=$sha kb0_mods=$kb0m kb1_mods=$kb1m"
    done
    python3 "$W/scripts/check_link_series.py" links "$W/build/links-build-${arm}.tsv"
    write_provenance "$arm"
}

preflight_links() {
    local arm TL CH out H seed bin sha f kb0a kb0m kb1a kb1m
    H=$H_TL
    printf 'arm\tlink\tlink_seed\tsha256\tkb0_addrs\tkb0_mods\tkb1_addrs\tkb1_mods\tbinary\n' \
        > "$W/links/links-preflight-${SLURM_JOB_ID:-manual}.tsv"
    for arm in a b; do
        if [[ "$arm" == a ]]; then TL=$TL_A; CH=$CH_A; else TL=$TL_B; CH=$CH_B; fi
        out="$W/build/pin-tl-${arm}.env"
        for seed in 1 2 3 4 5 6; do
            export CARGO_HOME="$CH" P407_SHUFFLE_SEED="$seed"
            touch "$TL/crates/tlinalg-bench/src/bin/tlbench.rs"
            "$H/scripts/build_for_tlinalg_rev.sh" "$TL" "$out" tlbench
            source "$out"
            bin="$BIN_DIR/tlbench"
            sha=$(sha256sum "$bin" | awk '{print $1}')
            f=$(place_fields "$bin")
            IFS=$'\t' read -r kb0a kb0m kb1a kb1m <<< "$f"
            printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
                "$arm" "$seed" "$seed" "$sha" "$kb0a" "$kb0m" "$kb1a" "$kb1m" "$bin" \
                >> "$W/links/links-preflight-${SLURM_JOB_ID:-manual}.tsv"
            echo "preflight link arm=$arm seed=$seed sha256=$sha kb0_mods=$kb0m kb1_mods=$kb1m"
        done
    done
    python3 "$W/scripts/check_link_series.py" links "$W/links/links-preflight-${SLURM_JOB_ID:-manual}.tsv"
    awk -F'\t' 'NR>1 {print $1"\t"$3"\t"$4}' "$W/links/links-preflight-${SLURM_JOB_ID:-manual}.tsv" \
        > "$W/links/preflight-sha-${SLURM_JOB_ID:-manual}.tsv"
}

run_tl_one() {
    local shape=$1 arm=$2 round=$3 slot=$4 seed=$5
    local H=$H_TL TL CH colrev tls out bin sha f kb0a kb0m kb1a kb1m label want
    if [[ "$arm" == a ]]; then TL=$TL_A; CH=$CH_A; colrev=$COL_A_SHA; tls=$TL_A_SHA; else TL=$TL_B; CH=$CH_B; colrev=$COL_B_SHA; tls=$TL_B_SHA; fi
    export CARGO_HOME="$CH"
    export P407_SHUFFLE_SEED="$seed"
    touch "$TL/crates/tlinalg-bench/src/bin/tlbench.rs"
    out="$W/build/pin-tl-${arm}.env"
    "$H/scripts/build_for_tlinalg_rev.sh" "$TL" "$out" tlbench
    source "$out"
    bin="$BIN_DIR/tlbench"
    [[ -x "$bin" ]] || { echo "ERROR: missing $bin" >&2; exit 2; }
    sha=$(sha256sum "$bin" | awk '{print $1}')
    IFS=$'\t' read -r kb0a kb0m kb1a kb1m < <(place_fields "$bin")
    if [[ "$REHEARSE" != "1" ]]; then
        want=$(awk -F'\t' -v a="$arm" -v s="$seed" '$1==a && $2==s {print $3}' "$W/links/preflight-sha-${SLURM_JOB_ID:-manual}.tsv")
        [[ -n "$want" && "$want" == "$sha" ]] || { echo "ERROR: arm=$arm seed=$seed sha=$sha != preflight $want" >&2; exit 2; }
    fi
    label="p410.2-tl-${shape}-r${round}-s${slot}-${arm}-l${seed}-j${SLURM_JOB_ID:-manual}"
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
        "${SLURM_JOB_ID:-manual}" "tlbench" "$H_TL_SHA" "$tls" "$colrev" "$arm" "householder_factor" "$shape" \
        "$round" "$slot" "$seed" "$seed" "$bin" "$sha" "$kb0a" "$kb0m" "$kb1a" "$kb1m" "$label" \
        >> "$W/links/links-${SLURM_JOB_ID:-manual}-tl-${shape}.tsv"
    echo "=== tlinalg cell job=${SLURM_JOB_ID:-manual} shape=$shape arm=$arm round=$round slot=$slot seed=$seed tlinalg=$tls colmat=$colrev sha=$sha kb0_mods=$kb0m kb1_mods=$kb1m label=$label start=$(date -Is) ==="
    local -a cmd
    if [[ "$REHEARSE" == "1" ]]; then
        export P410_HARNESS="$H"
        cmd=(python3 "$W/rehearse_record.py" "$profile" tlinalg-scaling
            --checkout "$TL" --cells "householder-scaling/householder_factor/${shape}/c64/-/1"
            --aa 2 --reps 5 --prime-ms 1250 --no-publish --label "$label"
            --job-id "${SLURM_JOB_ID:-manual}" --allow-local-commits)
    else
        cmd=(python3 "$H/scripts/record_run.py" "$profile" tlinalg-scaling
            --checkout "$TL" --cells "householder-scaling/householder_factor/${shape}/c64/-/1"
            --aa 2 --reps 5 --prime-ms 1250 --no-publish --label "$label"
            --job-id "${SLURM_JOB_ID:-manual}" --allow-local-commits)
    fi
    pre_measure
    local rc=0
    ( cd "$H" && taskset -c "$observer_tl" "${cmd[@]}" ) || rc=$?
    if [[ $rc == 0 ]]; then
        local src_root="$H/data/results/$PROFILE/tlinalg-scaling"
        local dst_root="$W/harness-tl/data/results/$PROFILE/tlinalg-scaling"
        mkdir -p "$dst_root"
        local -a moved_dirs=("$src_root"/*-"$label")
        local d
        for d in "${moved_dirs[@]}"; do
            [[ -d "$d" ]] || continue
            mv "$d" "$dst_root/"
        done
    fi
    echo "=== tlinalg cell done arm=$arm round=$round slot=$slot rc=$rc end=$(date -Is) ==="
    return $rc
}

init_links_file() {
    local shape=$1
    printf 'job_id\tharness\tharness_commit\tlibrary_commit\tcolmat_rev\tarm\tcell\tshape\tround\tslot\tlink\tlink_seed\tbinary\tsha256\tkb0_addrs\tkb0_mods\tkb1_addrs\tkb1_mods\tlabel\n' \
        > "$W/links/links-${SLURM_JOB_ID:-manual}-tl-${shape}.tsv"
}

mode=${1:?mode required}
shift || true

rc=0
if [[ "$mode" == "build" ]]; then
    arm=${1:?build arm required}
    if [[ "$REHEARSE" != "1" ]]; then
        evo2_idle_gate "$H_FB" "$allocated" python3
    fi
    build_tl_arm "$arm"
    echo "p410.2 build done arm=$arm job=${SLURM_JOB_ID:-manual}"
elif [[ "$mode" == "cell" ]]; then
    preflight_links
    for shape in 4096x256 512x64; do
        init_links_file "$shape"
        items=()
        for round in 1 2 3; do
            for slot in 1 2 3 4; do
                case "$slot" in 1|4) arm=a ;; 2|3) arm=b ;; esac
                if [[ $slot -le 2 ]]; then seed=$((2*round-1)); else seed=$((2*round)); fi
                items+=("$arm $round $slot $seed")
            done
        done
        for item in "${items[@]}"; do
            read -r arm round slot seed <<< "$item"
            run_tl_one "$shape" "$arm" "$round" "$slot" "$seed" || { rc=$?; break 2; }
        done
        echo "p410.2 cell done shape=$shape job=${SLURM_JOB_ID:-manual} rc=$rc"
    done
    if [[ "$rc" == "0" ]]; then
        {
            head -n 1 "$W/links/links-${SLURM_JOB_ID:-manual}-tl-4096x256.tsv"
            tail -n +2 "$W/links/links-${SLURM_JOB_ID:-manual}-tl-4096x256.tsv"
            tail -n +2 "$W/links/links-${SLURM_JOB_ID:-manual}-tl-512x64.tsv"
        } > "$W/links/links-${SLURM_JOB_ID:-manual}-tl-all.tsv"
        python3 "$W/scripts/check_link_series.py" links "$W/links/links-${SLURM_JOB_ID:-manual}-tl-all.tsv"
    fi
    echo "p410.2 cell-all done job=${SLURM_JOB_ID:-manual} rc=$rc"
elif [[ "$mode" == "rehearse" ]]; then
    for shape in 4096x256 512x64; do
        init_links_file "$shape"
        for arm in a b; do
            run_tl_one "$shape" "$arm" 1 1 1 || { rc=$?; break 2; }
        done
        echo "p410.2 rehearse cell done shape=$shape rc=$rc"
    done
    echo "p410.2 rehearse done job=${SLURM_JOB_ID:-manual} rc=$rc"
else
    echo "ERROR: unknown mode $mode" >&2
    exit 2
fi

if [[ "$REHEARSE" != "1" ]]; then
    if ! (source "$H_FB/scripts/evo2/common.sh"; evo2_check_power_state / after); then
        echo "ERROR: post-measurement power drift job=${SLURM_JOB_ID:-manual}" >&2
        exit 2
    fi
fi
exit "$rc"
