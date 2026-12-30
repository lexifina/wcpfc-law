"""Read an act as it stood on a day: python tools/on.py 2001-09-28 <act folder or file>. Git and Python only."""
import subprocess, sys
def git(*a): return subprocess.run(['git', *a], capture_output=True, text=True, encoding='utf-8').stdout
if len(sys.argv) != 3: sys.exit(__doc__)
day, path = sys.argv[1], sys.argv[2].strip('/')
best = None
for row in git('log', '--first-parent', '--format=%H%x09%(trailers:key=In-force,valueonly,separator=%x2C)', '--', path).splitlines():
    sha, _, d = row.partition('\t')
    d = d.split(',')[0].strip()
    if d and d <= day and (best is None or d > best[0]):
        best = (d, sha)
if not best: sys.exit(f'{path} was not in force on {day}, or is not in this record.')
for f in git('ls-tree', '-r', '--name-only', best[1], '--', path).splitlines():
    if not f.endswith('README.md') or f == path or len(git('ls-tree', '-r', '--name-only', best[1], '--', path).splitlines()) == 1: print(git('show', f'{best[1]}:{f}'))
