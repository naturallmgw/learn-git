from lib import *
c = Canvas(880, 470)
c.text(20, 28, 'Which files Git ignores, and which line says so', size=17, font='hd')
rows = [
    (0, 'game/', None, None),
    (1, '.gitignore', 'keep', None),
    (1, 'README.md', 'keep', None),
    (1, 'src/', None, None),
    (2, 'game.py', 'keep', None),
    (2, '__pycache__/', 'skip', '__pycache__/'),
    (1, 'build/', 'skip', 'build/'),
    (1, 'logs/', None, None),
    (2, 'debug.log', 'skip', '*.log'),
    (2, 'keep.log', 'keep', '!logs/keep.log'),
    (1, '.env', 'skip', '.env'),
    (1, '.vscode/', 'skip', 'global: .vscode/'),
    (1, '.DS_Store', 'skip', 'global: .DS_Store'),
]
y0, lh = 70, 29
for i, (d, name, st, pat) in enumerate(rows):
    y = y0 + i * lh
    x = 30 + d * 26
    if d:
        c.path('M%g %g v%g h10' % (x - 16, y - 18, 13), cls='s-rule', sw=1.5)
    if st == 'skip':
        c.text(x, y, name, size=14, font='mono', cls='f-mute')
        c.line(x - 2, y - 5, x + len(name) * 8.4 + 2, y - 5, cls='s-mute', sw=1.3)
    else:
        c.text(x, y, name, size=14, font='mono', cls='f-ink', weight=700 if name.endswith('/') else None)
    if st == 'keep':
        c.circle(250, y - 5, 5, fill=GREEN)
        c.text(262, y, 'tracked', size=12, fill=GREEN)
    if pat:
        col = GREEN if pat.startswith('!') else (PURPLE if pat.startswith('global') else GREY)
        c.pill(430, y + 5, pat, col, filled=pat.startswith('!') or pat.startswith('global'), size=12)
# the .gitignore file
bx, by = 560, 52
c.box(bx, by, 300, 262, title='.gitignore', colour=GREY, size=13)
lines = ['# build output', 'build/', '__pycache__/', '', '# logs, but keep one', '*.log', '!logs/keep.log', '', '# secrets', '.env']
for i, l in enumerate(lines):
    c.text(bx + 16, by + 62 + i * 19.5, l, size=13, font='mono', cls='f-mute' if l.startswith('#') else 'f-ink')
c.box(bx, by + 280, 300, 110, title='~/.gitignore_global', colour=PURPLE, size=13)
c.lines(bx + 16, by + 342, ['.DS_Store', '.vscode/'], size=13, font='mono', gap=19.5)
c.text(bx + 16, by + 382, 'yours, for every repository', size=12, cls='f-mute')
c.text(20, 458, 'Struck-out names never appear in git status and are never added by git add .', size=12, cls='f-mute')
c.save('a7-patterns')
