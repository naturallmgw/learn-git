"""Run every figure script in this folder (files named like a4_*.py); SVGs go to src/figs/."""
import glob, os, runpy, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
only = sys.argv[1:]
n = 0
for f in sorted(glob.glob(os.path.join(here, '[a-z][0-9]*_*.py'))):
    if only and not any(os.path.basename(f).startswith(o) for o in only): continue
    runpy.run_path(f, run_name='__main__'); n += 1
print('built', n, 'figure scripts')
