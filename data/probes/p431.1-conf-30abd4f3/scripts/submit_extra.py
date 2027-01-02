#!/usr/bin/env python3
"""Dry-run (sbatch --test-only) and submit the p431.1 extra cell chain.

The existing QR gap confirmation is jobs 10829 (build) and 10830
(qr256-gaps).  The extra cell needs a rebuild because the probe gains the
`external_only` / `external_sleep_fork` sched_setaffinity count operations, so
this chain is:

  A-p431.1-conf-extra-build  afterany:<existing cell job>
  A-p431.1-conf-extra        afterok:<extra build>,afterany:<existing cell job>

Nice = 10000 + 100 * minutes of the time limit (build 30 min -> 13000,
cell 15 min -> 11500).
"""
import datetime
import os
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
DRY = W / "dry-extra"
JOBS = W / "jobs-extra.tsv"
DRY_TSV = W / "dry-runs-extra.tsv"

_OPTS, _REST = _host_options(sys.argv[1:])
EXISTING = _REST[1] if len(_REST) > 1 else os.environ.get("P431_EXISTING_JOB", "10830")

# (name, script, args, time_limit, nice, deps)
JOBS_SPEC = [
    ("A-p431.1-conf-extra-build", BUILD, ["build"], "00:30:00", 13000,
     [("afterany", EXISTING)]),
    ("A-p431.1-conf-extra", SCRIPT, ["extra"], "00:15:00", 11500,
     [("afterok", "A-p431.1-conf-extra-build"), ("afterany", EXISTING)]),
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
        jid = jids.get(name) or (name if name.isdigit() else None)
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
        # The build id does not exist yet; test the cell with the existing
        # job dependency only (its arguments and script are what is checked).
        test_deps = [(k, n) for k, n in deps if n.isdigit()]
        cmd = base_cmd(name, tlimit, nice)
        if test_deps:
            cmd.append(f"--dependency={','.join(resolve_deps(test_deps, {}))}")
        cmd += ["--test-only", str(script), *args]
        res = subprocess.run(cmd, text=True, capture_output=True, cwd=str(W))
        (DRY / f"{name}.test-only.log").write_text(
            f"$ {' '.join(cmd)}\nrc={res.returncode}\n--- stdout ---\n{res.stdout}\n--- stderr ---\n{res.stderr}\n")
        ok = res.returncode == 0
        msg = (res.stderr or res.stdout).strip().replace("\n", " | ")
        lines.append("\t".join([name, name, ",".join(f"{k}:{n}" for k, n in test_deps) or "-",
                                "PASS" if ok else "FAIL", msg]))
        print(f"dry-run {'PASS' if ok else 'FAIL'} {name}: {msg}", flush=True)
        if not ok:
            DRY_TSV.write_text("\n".join(lines) + "\n")
            sys.exit(f"refusing to submit: dry-run failed for {name}")
    DRY_TSV.write_text("\n".join(lines) + "\n")


def submit():
    if not DRY_TSV.exists():
        sys.exit("refusing: no dry-runs-extra.tsv")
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
        sys.exit("usage: submit_extra.py dry|submit [existing_job_id]")
