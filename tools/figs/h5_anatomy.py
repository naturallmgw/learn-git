from lib import *
c = Canvas(900, 470)
P = LINE['h']
c.text(20, 30, 'Reading a unified diff', size=17, font='hd')
rows = [
    ('diff --git a/levels.txt b/levels.txt', 'h'),
    ('index cc5916c..dcc4bf1 100644', 'h'),
    ('--- a/levels.txt', 'h'),
    ('+++ b/levels.txt', 'h'),
    ('@@ -12,7 +12,7 @@ Level 2: The forest', 'at'),
    ('   boss: none', 'c'),
    (' Level 3: The river', 'c'),
    ('   enemies: 5', 'c'),
    ('-  time: 120', 'm'),
    ('+  time: 150', 'p'),
    ('   music: water.ogg', 'c'),
    ('   coins: 20', 'c'),
    ('   boss: giant frog', 'c'),
]
x0, y0, lh, bw = 20, 62, 30, 430
c.rect(x0, y0 - 6, bw, len(rows) * lh + 12, rx=10, cls='f-panel s-rule')
for i, (t, k) in enumerate(rows):
    y = y0 + i * lh
    if k == 'm': c.rect(x0 + 4, y, bw - 8, lh - 2, rx=4, fill=RED, opacity=0.18)
    if k == 'p': c.rect(x0 + 4, y, bw - 8, lh - 2, rx=4, fill=GREEN, opacity=0.18)
    t = t.replace(' ', '\u00a0')
    col = {'m': RED, 'p': GREEN, 'at': P}.get(k)
    if col: c.text(x0 + 14, y + 20, t, size=14, font='mono', fill=col, weight=700)
    else: c.text(x0 + 14, y + 20, t, size=14, font='mono', cls='f-ink' if k == 'h' else 'f-mute')
def mid(i): return y0 + i * lh + 14
def label(i0, i1, title, body, ty):
    yb = (mid(i0) + mid(i1)) / 2
    c.path('M%g %g h10 V%g h-10' % (x0 + bw + 6, mid(i0) - 8, mid(i1) + 8), cls='s-mute', sw=1.5)
    c.arrow(x0 + bw + 16, yb, 500, ty, cls='s-mute', sw=1.5, head=7)
    c.text(508, ty - 4, title, size=14, font='hd')
    c.lines(508, ty + 15, body, size=12.5, gap=16, cls='f-mute')
label(0, 0, 'Which file', ['a/ is the old side, b/ the new side'], 70)
label(1, 1, 'Blob ids and file mode', ['short ids of the old and new contents;', '100644 is a normal file'], 112)
label(2, 3, 'Old file (---) and new file (+++)', ['/dev/null here means added or deleted'], 180)
label(4, 4, 'Hunk header', ['old file: 7 lines from line 12; new file:', '7 lines from line 12; then the nearest', 'line above that looks like a heading'], 232)
label(5, 7, 'Context (space)', ['unchanged lines, 3 on each side,', 'so the change can be found again'], 316)
label(8, 9, 'Removed (-) and added (+)', ['a changed line is one removal', 'plus one addition'], 378)
label(10, 12, 'More context', [], 436)
c.save('h5-anatomy')
