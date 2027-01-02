#!/usr/bin/env python3
"""Dry-run (one sbatch --test-only) and submit the p431.1 evo2 chain."""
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
DRY = W / "dry"
JOBS = W / "jobs.tsv"
DRY_TSV = W / "dry-runs.tsv"

CELLS = [
    "qr256-gap20",
    "gemm512-2t",
    "gemm-sweep",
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
    JOBS_SPEC.append((name, SCRIPT, [cell], "00:15:00", 11500, deps))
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
    name, script, args, tlimit, nice, deps = JOBS_SPEC[0]
    cmd = base_cmd(name, tlimit, nice) + ["--test-only", str(script), *args]
    res = subprocess.run(cmd, text=True, capture_output=True, cwd=str(W))
    (DRY / f"{name}.test-only.log").write_text(
        f"$ {' '.join(cmd)}\nrc={res.returncode}\n--- stdout ---\n{res.stdout}\n--- stderr ---\n{res.stderr}\n")
    ok = res.returncode == 0
    msg = (res.stderr or res.stdout).strip().replace("\n", " | ")
    lines = [
        "step\tcell_id\tdependency\tstatus\tmessage",
        "\t".join([name, name, "-", "PASS" if ok else "FAIL", msg]),
    ]
    DRY_TSV.write_text("\n".join(lines) + "\n")
    print(f"dry-run {'PASS' if ok else 'FAIL'} {name}: {msg}", flush=True)
    if not ok:
        sys.exit(f"refusing to submit: dry-run failed for {name}")


def submit():
    if not DRY_TSV.exists():
        sys.exit("refusing: no dry-runs.tsv")
    rows = DRY_TSV.read_text().splitlines()
    if len(rows) != 2 or "\tFAIL\t" in rows[1] or "\tPASS\t" not in rows[1]:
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
            fh.write("\t".join([name, name, jid, ",".join(dep_args) or "-", " ".join(args), tlimit, str(nice), now]) + "\n")
        print(f"submitted {name} job {jid} dep {','.join(dep_args) or '-'}", flush=True)


if __name__ == "__main__":
    args = configure(sys.argv[1:])
    mode = args[0] if args else ""
    if mode == "dry":
        dry_run()
    elif mode == "submit":
        submit()
    else:
        sys.exit("usage: submit.py dry|submit")
