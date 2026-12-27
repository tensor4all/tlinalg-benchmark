#!/usr/bin/env python3
"""Dry-run and submit the p293.5 rows/region next grid on evo2.

Grid: 8 new shapes (rows=m x cols=n), dtypes c64/f64, threads 4/8/16,
approaches control/rows/region, two independent runs per cell (run1, run2).
The n=256 series with m=1024 and m=4096 is reused from p293.2, not re-run.
One cell per `sbatch --exclusive` job, chained with afterany.
"""
import argparse
import csv
import subprocess
import sys
import time
from pathlib import Path

WORK = Path('/home/shinaoka/work/p293.5-143-next-grid')
SBATCH = WORK / 'scripts/cell.sbatch'
LOGS = WORK / 'logs'
DRY_LOG = WORK / 'dry-run.log'
JOBS_TSV = WORK / 'jobs.tsv'
APPROACHES = ['control', 'rows', 'region']
SHAPES = [(512, 256), (1536, 256), (2048, 256), (3072, 256), (8192, 256),
          (1024, 64), (2048, 64), (4096, 64)]
DTYPES = ['c64', 'f64']
THREADS = [4, 8, 16]
RUNS = [1, 2]
REPEATS = 7
CANDIDATE_REV = '500d3fd1fd0bb1e000e87a6a9159ba384c8bfe3f'
BASELINE_REV = '5076ababa459e035bd5e35bde6c07a1ae0c6f977'
FIELDS = ['revision', 'baseline_revision', 'step', 'job_name', 'cell_id',
          'approach', 'rows', 'cols', 'dtype', 'threads', 'run', 'repeats',
          'partition', 'timelimit', 'job_id', 'dependency', 'state',
          'exit_code', 'start', 'end', 'walltime', 'submitted_at']


def cells():
    out = []
    for run in RUNS:
        for rows, cols in SHAPES:
            for dtype in DTYPES:
                for approach in APPROACHES:
                    for threads in THREADS:
                        base = f'{approach}-{rows}x{cols}-{dtype}-{threads}T'
                        out.append(dict(
                            cell_id=f'{base}-r{run}', base_key=base,
                            approach=approach, rows=rows, cols=cols,
                            dtype=dtype, threads=threads, run=run,
                            repeats=REPEATS))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--after', default='5842',
                    help='job id of the tail job to chain the first new job after')
    ap.add_argument('--submit', action='store_true')
    args = ap.parse_args()
    LOGS.mkdir(parents=True, exist_ok=True)
    grid = cells()
    lines = []
    ok = 0
    for c in grid:
        name = f"hh143n-{c['base_key']}-r{c['run']}"
        cmd = ['sbatch', '--test-only', '-p', 'bench', '--exclusive',
               f'--job-name={name}',
               f'--output={LOGS}/%j-{c["base_key"]}-r{c["run"]}.out',
               f'--error={LOGS}/%j-{c["base_key"]}-r{c["run"]}.err',
               str(SBATCH), c['approach'], str(c['rows']), str(c['cols']),
               c['dtype'], str(c['threads']), str(c['run']), str(c['repeats'])]
        p = subprocess.run(cmd, text=True, capture_output=True)
        out = (p.stdout + p.stderr).strip()
        if p.returncode != 0:
            lines.append(f"DRY_RUN FAIL: {c['cell_id']} rc={p.returncode} -> {out}")
            print(lines[-1], flush=True)
            continue
        ok += 1
        lines.append(f"DRY_RUN PASS: {c['cell_id']} -> {out}")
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
        name = f"hh143n-{c['base_key']}-r{c['run']}"
        dep = f'afterany:{prev}'
        cmd = ['sbatch', '-p', 'bench', '--exclusive',
               '--dependency=' + dep,
               f'--job-name={name}',
               f'--output={LOGS}/%j-{c["base_key"]}-r{c["run"]}.out',
               f'--error={LOGS}/%j-{c["base_key"]}-r{c["run"]}.err',
               str(SBATCH), c['approach'], str(c['rows']), str(c['cols']),
               c['dtype'], str(c['threads']), str(c['run']), str(c['repeats'])]
        p = subprocess.run(cmd, text=True, capture_output=True)
        if p.returncode != 0:
            print('SUBMIT FAIL', c['cell_id'], p.stdout, p.stderr, flush=True)
            sys.exit(1)
        jid = p.stdout.strip().split()[-1]
        rows.append(dict(
            revision=CANDIDATE_REV, baseline_revision=BASELINE_REV,
            step='cell', job_name=name, cell_id=c['cell_id'],
            approach=c['approach'], rows=c['rows'], cols=c['cols'],
            dtype=c['dtype'], threads=c['threads'], run=c['run'],
            repeats=c['repeats'], partition='bench', timelimit='00:05:00',
            job_id=jid, dependency=dep, state='PENDING', exit_code='',
            start='', end='', walltime='',
            submitted_at=time.strftime('%Y-%m-%dT%H:%M:%S')))
        prev = jid
        print(f"SUBMIT {c['cell_id']} job={jid} dep={dep}", flush=True)
    with JOBS_TSV.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    print(f'SUBMITTED {len(rows)} jobs; last={prev}', flush=True)


if __name__ == '__main__':
    main()
