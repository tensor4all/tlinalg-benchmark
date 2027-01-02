#!/usr/bin/env python3
"""Dry-run (sbatch --test-only) and submit the p431.1 wake cell chain.

  A-p431.1-wake-build  (build, 30 min, nice 13000, no dependency)
  A-p431.1-wake        (wake, 15 min, nice 11500, afterok:<wake-build>)

Nice = 10000 + 100 * minutes of the time limit.  The build is needed because
the probe gains the `wake` mode and the three threadteam source trees carry the
wake_log instrumentation.
"""
import datetime
import pathlib
import socket
import subprocess
import sys

def _host_options(argv):
    import argparse
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument("--host", default="evo2")
    ap.add_argument("--workdir", default=None)
    ap.add_argument("--expected-hostname", default=None)
    return ap.parse_known_args(argv)


def configure(argv):
    global W, LOGS, SCRIPT, BUILD, JOBS_SPEC
    opts, rest = _host_options(argv)
    if opts.expected_hostname:
        observed = socket.gethostname()
        if observed != opts.expected_hostname:
            sys.exit(
                f"hostname mismatch for host {opts.host!r}: "
                f"expected {opts.expected_hostname!r}, observed {observed!r}"
            )
    if opts.workdir:
        W = pathlib.Path(opts.workdir)
        LOGS = W / "logs"
        SCRIPT = W / "scripts" / "cell.sbatch"
        BUILD = W / "scripts" / "build.sbatch"
        JOBS_SPEC = [
            (name, SCRIPT if script.name == "cell.sbatch" else BUILD,
             args, tlimit, nice, deps)
            for name, script, args, tlimit, nice, deps in JOBS_SPEC
        ]
    return rest


W = pathlib.Path.cwd()
SCRIPT = W / "scripts" / "cell.sbatch"
BUILD = W / "scripts" / "build.sbatch"
LOGS = W / "logs"
DRY = W / "dry-wake"
JOBS = W / "jobs-wake.tsv"
DRY_TSV = W / "dry-runs-wake.tsv"

JOBS_SPEC = [
    ("A-p431.1-wake-build", BUILD, ["build"], "00:30:00", 13000, []),
    ("A-p431.1-wake", SCRIPT, ["wake"], "00:15:00", 11500,
     [("afterok", "A-p431.1-wake-build")]),
]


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
    for name, script, args, tlimit, nice, deps in JOBS_SPEC:
        cmd = base_cmd(name, tlimit, nice)
        # build id does not exist yet; test the cell script with no dependency
        cmd += ["--test-only", str(script), *args]
        res = subprocess.run(cmd, text=True, capture_output=True, cwd=str(W))
        (DRY / f"{name}.test-only.log").write_text(
            f"$ {' '.join(cmd)}\nrc={res.returncode}\n--- stdout ---\n{res.stdout}\n--- stderr ---\n{res.stderr}\n")
        ok = res.returncode == 0
        msg = (res.stderr or res.stdout).strip().replace("\n", " | ")
        lines.append("\t".join([name, name, ",".join(f"{k}:{n}" for k, n in deps) or "-",
                                "PASS" if ok else "FAIL", msg]))
        print(f"dry-run {'PASS' if ok else 'FAIL'} {name}: {msg}", flush=True)
        if not ok:
            DRY_TSV.write_text("\n".join(lines) + "\n")
            sys.exit(f"refusing to submit: dry-run failed for {name}")
    DRY_TSV.write_text("\n".join(lines) + "\n")


def submit():
    if not DRY_TSV.exists():
        sys.exit("refusing: no dry-runs-wake.tsv")
    rows = DRY_TSV.read_text().splitlines()
    if len(rows) != len(JOBS_SPEC) + 1 or any("\tFAIL\t" in r or "\tPASS\t" not in r for r in rows[1:]):
        sys.exit(f"refusing: dry run not PASS or wrong shape ({len(rows)-1} rows)")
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
            fh.write("\t".join([name, name, jid, ",".join(dep_args) or "-", " ".join(args),
                                tlimit, str(nice), now]) + "\n")
        print(f"submitted {name} job {jid} dep {','.join(dep_args) or '-'}", flush=True)


if __name__ == "__main__":
    args = configure(sys.argv[1:])
    mode = args[0] if args else ""
    if mode == "dry":
        dry_run()
    elif mode == "submit":
        submit()
    else:
        sys.exit("usage: submit_wake.py dry|submit")
