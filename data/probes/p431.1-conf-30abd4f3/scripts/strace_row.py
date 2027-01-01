#!/usr/bin/env python3
"""Turn one `strace -f -c -e trace=sched_setaffinity` log into a TSV row."""
import os
import socket
import sys

arm, variant, ops, sha, cell, strace_path, out_path = sys.argv[1:8]
calls = 0
errors = 0
total = 0
try:
    with open(strace_path) as fh:
        for line in fh:
            t = line.split()
            if not t:
                continue
            if t[-1] == "sched_setaffinity":
                calls = int(t[-2])
                errors = int(t[-3]) if len(t) >= 6 else 0
            elif t[-1] == "total":
                total = int(t[-2])
except OSError:
    pass

host = socket.gethostname()
try:
    nproc = len(os.sched_getaffinity(0))
except AttributeError:
    nproc = os.cpu_count() or 0
mhz = 0.0
try:
    v = []
    with open("/proc/cpuinfo") as fh:
        for line in fh:
            if line.startswith("cpu MHz"):
                v.append(float(line.split(":")[1]))
    mhz = max(v) if v else 0.0
except OSError:
    pass

row = [
    arm,
    cell,
    "sched_setaffinity",
    "count",
    "8",
    variant,
    str(ops),
    "-",
    f"{calls:.3f}",
    "calls",
    "-",
    "-",
    "-",
    "-",
    str(errors),
    sha,
    host,
    f"{mhz:.1f}",
    str(nproc),
    f"ops={ops};syscall_total={total}",
]
with open(out_path, "a") as fh:
    fh.write("\t".join(row) + "\n")
    fh.flush()
    os.fsync(fh.fileno())
