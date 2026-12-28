#!/usr/bin/env python3
"""Dry-run and submit the p340.1 tlinalg-rs#162 before/after cells on evo2.

Builds two bench-only binaries (main 4a5c568... before, PR head eb4b2c14... after)
and runs householder_factor 4096x256 c64 panel+whole at 1/4/8 threads, one cell
per sbatch --exclusive perf job, chained with afterany behind job 8687.
"""
import argparse
import csv
import subprocess
import sys
import time
from pathlib import Path

WORK = Path.home() / 'work' / 'p340.1-tlinalg-162-evo2'
LOGS = WORK / 'logs'
DRY_LOG = WORK / 'dry-run.log'
JOBS_TSV = WORK / 'jobs.tsv'
BUILD_SBATCH = WORK / 'scripts' / 'build.sbatch'
CELL_SBATCH = WORK / 'scripts' / 'cell.sbatch'
REVS = {
    'before': '4a5c56870522c5ff0e89ca2fa6f834b4c2f9ec99',
    'after': 'eb4b2c14c0467be3ba7c1b97d72e302fdc245818',
}
SHAPE = '4096x256'
DTYPE = 'c64'
THREADS = [1, 4, 8]
TIMELIMIT_BUILD = '00:20:00'
TIMELIMIT_CELL = '00:10:00'
FIELDS = ['library_revision', 'role', 'arm', 'cell', 'threads', 'job_name',
          'partition', 'timelimit', 'job_id', 'dependency', 'state', 'submitted_at']


def common(c):
    return ['-p', 'perf', '-N', '1', '-n', '1', '-c', '16', '--exclusive',
            '-t', c['timelimit'], f'--job-name={c["job_name"]}',
            f'--output={LOGS}/%j-{c["job_name"]}.out',
            f'--error={LOGS}/%j-{c["job_name"]}.err']


def jobs():
    out = []
    for arm in ('before', 'after'):
        out.append(dict(library_revision=REVS[arm], role='build', arm=arm,
                        cell='build', threads='', job_name=f'p340.1-162-build-{arm}',
                        timelimit=TIMELIMIT_BUILD, script=BUILD_SBATCH, args=[arm]))
    for t in THREADS:
        for arm in ('before', 'after'):
            out.append(dict(library_revision=REVS[arm], role='cell', arm=arm,
                            cell=f'{SHAPE}-{DTYPE}-{t}T', threads=t,
                            job_name=f'p340.1-162-{arm}-{SHAPE}-{DTYPE}-{t}T',
                            timelimit=TIMELIMIT_CELL, script=CELL_SBATCH,
                            args=[arm, str(t), '4096', '256', DTYPE, '7']))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--after', default='8687')
    ap.add_argument('--submit', action='store_true')
    args = ap.parse_args()
    LOGS.mkdir(parents=True, exist_ok=True)
    grid = jobs()
    lines = []
    ok = 0
    for c in grid:
        cmd = ['sbatch', '--test-only', *common(c), str(c['script']), *c['args']]
        p = subprocess.run(cmd, text=True, capture_output=True)
        out = (p.stdout + p.stderr).strip()
        if p.returncode != 0:
            lines.append(f"DRY_RUN FAIL: {c['job_name']} rc={p.returncode} -> {out}")
            print(lines[-1], flush=True)
            continue
        ok += 1
        lines.append(f"DRY_RUN PASS: {c['job_name']} -> {out}")
        print(lines[-1], flush=True)
    lines.append(f'DRY_RUN SUMMARY: {ok}/{len(grid)} passed')
    DRY_LOG.write_text('\n'.join(lines) + '\n')
    print(lines[-1], flush=True)
    if ok != len(grid):
        sys.exit(1)
    if not args.submit:
        return
    prev = args.after
    rows = []
    for c in grid:
        dep = f'afterany:{prev}' if prev else ''
        cmd = ['sbatch', '--parsable', *common(c)]
        if dep:
            cmd.append(f'--dependency={dep}')
        cmd += [str(c['script']), *c['args']]
        p = subprocess.run(cmd, text=True, capture_output=True)
        if p.returncode != 0:
            print('SUBMIT FAIL', c['job_name'], p.stdout, p.stderr, flush=True)
            sys.exit(1)
        jid = p.stdout.strip().split(';')[0].strip()
        if not jid.isdigit():
            sys.exit(f'unexpected sbatch output for {c["job_name"]}: {p.stdout!r} {p.stderr!r}')
        rows.append(dict(library_revision=c['library_revision'], role=c['role'],
                         arm=c['arm'], cell=c['cell'], threads=c['threads'],
                         job_name=c['job_name'], partition='perf',
                         timelimit=c['timelimit'], job_id=jid, dependency=dep or '-',
                         state='PENDING',
                         submitted_at=time.strftime('%Y-%m-%dT%H:%M:%S')))
        prev = jid
        with JOBS_TSV.open('w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=FIELDS, delimiter='\t', lineterminator='\n')
            w.writeheader()
            w.writerows(rows)
        print(f"SUBMIT {c['job_name']} job={jid} dep={dep}", flush=True)
    print(f'SUBMITTED {len(rows)} jobs; last={prev}', flush=True)


if __name__ == '__main__':
    main()
