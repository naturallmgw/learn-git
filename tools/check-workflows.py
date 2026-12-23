#!/usr/bin/env python3
"""Lint every GitHub Actions workflow shown in the lessons with actionlint.

A lesson marks a complete workflow file by giving its yaml fence the meta word `workflow`:

    ```yaml workflow
    name: CI
    on: push
    ...
    ```

Usage: python3 tools/check-workflows.py [lesson.mdx ...]   (needs actionlint: pip install actionlint-py)
"""
import glob, os, re, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FENCE = re.compile(r'^```ya?ml workflow[^\n]*\n(.*?)^```', re.M | re.S)
files = sys.argv[1:] or sorted(glob.glob(os.path.join(ROOT, 'src', 'pages', 'lessons', '*.mdx')))
bad = n = 0
for f in files:
    for i, m in enumerate(FENCE.finditer(open(f, encoding='utf8').read())):
        n += 1
        d = tempfile.mkdtemp(); wf = os.path.join(d, '.github', 'workflows'); os.makedirs(wf)
        p = os.path.join(wf, 'w%d.yml' % i); open(p, 'w').write(m.group(1))
        r = subprocess.run(['actionlint', '-no-color', p], cwd=d, capture_output=True, text=True)
        if r.returncode:
            bad += 1; print('✗ %s workflow %d:\n%s' % (os.path.basename(f), i + 1, r.stdout.replace(d + '/', '')))
print('%d workflows checked, %d with problems' % (n, bad))
sys.exit(1 if bad else 0)
