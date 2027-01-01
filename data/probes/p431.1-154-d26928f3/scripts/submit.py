#!/usr/bin/env python3
"""Dry-run (sbatch --test-only) and submit the p431.1 evo2 chain."""
import datetime
import pathlib
import subprocess
import sys

W = pathlib.Path.cwd()
SCRIPT = W / "cell.sbatch"
BUILD = W / "build.sbatch"
LOGS = W / "logs"
DRY = W / "dry"
JOBS = W / "jobs.tsv"
DRY_TSV = W / "dry-runs.tsv"

CELLS = [
    "qr256-gap20",
    "gemm512-2t",
    "broadcast8",
    "external8",
    "entry-splits",
    "masks",
    "colmat-loop",
    "issue33-w16",
    "count-strace",
]

# (name, script, args, time_limit, nice, deps); nice = 10000 + 100 * minutes.
JOBS_SPEC = [("A-p431.1-154-build", BUILD, ["build"], "00:30:00", 13000, [])]
prev = None
for cell in CELLS:
    name = f"A-p431.1-154-{cell}"
    deps = [("afterok", "A-p431.1-154-build")]
    if prev:
        deps.append(("afterany", prev))
    JOBS_SPEC.append((name, SCRIPT, ["cell", cell], "00:15:00", 11500, deps))
    prev = name


def base_cmd(name, tlimit, nice):
    return [
        "sbatch", "--parsable", "-p", "perf", "-N", "1", "-n", "1", "-c", "16",
        "--exclusive", "--mem=29000M", f"--nice={nice}", f"--time={tlimit}", f"--chdir={W}",
        f"--job-name={name}", f"--output={LOGS}/%j.out", f"--error={LOGS}/%j.err",
    ]


def resolve_deps(deps, jids):
    out = []
    for kind, name in deps:
        jid = jids.get(name)
        if not jid:
            sys.exit(f"no job id for dependency {kind}:{name}")
        out.append(f"{kind}:{jid}")
    return out


def dry_run():
    if JOBS.exists():
        sys.exit(f"refusing: {JOBS} exists")
    DRY.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    lines = ["step\tcell_id\tdependency\tstatus\tmessage"]
    failed = []
    for name, script, args, tlimit, nice, deps in JOBS_SPEC:
        cmd = base_cmd(name, tlimit, nice) + ["--test-only", str(script), *args]
        res = subprocess.run(cmd, text=True, capture_output=True, cwd=str(W))
        (DRY / f"{name}.test-only.log").write_text(
            f"$ {' '.join(cmd)}\nrc={res.returncode}\n--- stdout ---\n{res.stdout}\n--- stderr ---\n{res.stderr}\n")
        ok = res.returncode == 0
        msg = (res.stderr or res.stdout).strip().replace("\n", " | ")
        depstr = ",".join(f"{k}:{n}" for k, n in deps) or "-"
        lines.append("\t".join([name, name, depstr, "PASS" if ok else "FAIL", msg]))
        print(f"dry-run {'PASS' if ok else 'FAIL'} {name}: {msg}", flush=True)
        if not ok:
            failed.append(name)
    DRY_TSV.write_text("\n".join(lines) + "\n")
    if failed:
        sys.exit(f"refusing to submit: dry-run failed for {failed}")


def submit():
    if not DRY_TSV.exists():
        sys.exit("refusing: no dry-runs.tsv")
    rows = DRY_TSV.read_text().splitlines()
    if any("\tFAIL\t" in r for r in rows) or len(rows) != 1 + len(JOBS_SPEC):
        sys.exit(f"refusing: dry runs not all PASS or wrong count ({len(rows)-1}/{len(JOBS_SPEC)})")
    if JOBS.exists():
        sys.exit(f"refusing: {JOBS} exists")
    LOGS.mkdir(parents=True, exist_ok=True)
    with JOBS.open("w") as fh:
        fh.write("step\tcell_id\tjob_id\tdependency\targs\ttime_limit\tnice\tsubmitted_at\n")
    jids = {}
    for name, script, args, tlimit, nice, deps in JOBS_SPEC:
        dep_args = resolve_deps(deps, jids)
        cmd = base_cmd(name, tlimit, nice)
        if dep_args:
            cmd.append(f"--dependency={','.join(dep_args)}")
        cmd += [str(script), *args]
        res = subprocess.run(cmd, text=True, capture_output=True, cwd=str(W))
        (LOGS / f"submit-{name}.log").write_text(
            f"$ {' '.join(cmd)}\nrc={res.returncode}\n{res.stdout}\n{res.stderr}\n")
        if res.returncode != 0:
            sys.exit(f"submit failed for {name}: {res.stderr}")
        jid = (res.stdout or res.stderr).strip().split(";")[0].strip()
        if not jid.isdigit():
            sys.exit(f"no numeric job id for {name}: {res.stdout!r} {res.stderr!r}")
        jids[name] = jid
        now = datetime.datetime.now().isoformat(timespec="seconds")
        with JOBS.open("a") as fh:
            fh.write("\t".join([name, name, jid, ",".join(dep_args) or "-", " ".join(args), tlimit, str(nice), now]) + "\n")
        print(f"submitted {name} job {jid} dep {','.join(dep_args) or '-'}", flush=True)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "dry":
        dry_run()
    elif mode == "submit":
        submit()
    else:
        sys.exit("usage: submit.py dry|submit")
