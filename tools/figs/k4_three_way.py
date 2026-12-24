from lib import *
K = LINE['k']
c = Canvas(900, 430)
cols = [('Base', 'ce70e57', None), ('Ours', 'main', GREEN), ('Theirs', 'hard-mode', ORANGE), ('Result', 'after git merge', None)]
X = [20, 235, 450, 665]
W = 205
rows = [
    ('title = Space Rescue', 'title = Space Rescue', 'title = Space Rescue', 'title = Space Rescue', 'same'),
    ('lives = 3', 'lives = 5', 'lives = 3', 'lives = 5', 'ours'),
    ('sound = on', 'sound = on', 'sound = on', 'sound = on', 'same'),
    ('speed = 5', 'speed = 5', 'speed = 8', 'speed = 8', 'theirs'),
    ('music = calm', 'music = calm', 'music = calm', 'music = calm', 'same'),
    ('colour = blue', 'colour = green', 'colour = red', 'CONFLICT', 'both'),
    ('', '', 'enemies = 12', '', 'both'),
]
for (t, sub, col), x in zip(cols, X):
    c.text(x + 4, 30, t, size=16, font='hd')
    c.text(x + 4, 50, sub, size=12, font='mono', cls='f-mute')
    c.rect(x, 62, W, 7 * 36 + 16, rx=8, cls='f-paper s-rule')
y0 = 78
for i, (b, o, t, r, kind) in enumerate(rows):
    y = y0 + i * 36
    colr = {'same': None, 'ours': GREEN, 'theirs': ORANGE, 'both': RED}[kind]
    vals = [b, o, t]
    for k, (v, x) in enumerate(zip(vals, X[:3])):
        changed = (k == 1 and kind in ('ours', 'both') and v) or (k == 2 and kind in ('theirs', 'both') and v)
        if changed:
            c.rect(x + 8, y, W - 16, 28, rx=5, fill=GREEN if k == 1 else ORANGE, opacity=0.18)
            c.rect(x + 8, y, 4, 28, rx=2, fill=GREEN if k == 1 else ORANGE)
        if v:
            c.text(x + 20, y + 19, v, size=13, font='mono', cls='f-ink' if changed or kind == 'same' or k == 0 else 'f-mute')
    xr = X[3]
    if kind == 'both':
        continue
    if colr:
        c.rect(xr + 8, y, W - 16, 28, rx=5, fill=colr, opacity=0.18)
        c.rect(xr + 8, y, 4, 28, rx=2, fill=colr)
    c.text(xr + 20, y + 19, r, size=13, font='mono')
# conflict block in result spanning last two rows
yc = y0 + 5 * 36
c.rect(X[3] + 8, yc, W - 16, 64, rx=5, fill=RED, opacity=0.16)
c.rect(X[3] + 8, yc, 4, 64, rx=2, fill=RED)
c.text(X[3] + 20, yc + 22, 'conflict:', size=13, weight=700, fill=RED)
c.text(X[3] + 20, yc + 42, 'green  vs', size=12, font='mono')
c.text(X[3] + 20, yc + 58, 'red + enemies', size=12, font='mono')
# legend
ly = 370
items = [(GREEN, 'only ours changed it: take ours'), (ORANGE, 'only theirs changed it: take theirs'), (RED, 'both changed it: you decide')]
lx = 20
for colr, txt in items:
    c.rect(lx, ly, 18, 18, rx=4, fill=colr)
    c.text(lx + 26, ly + 14, txt, size=13)
    lx += 290
c.text(20, 412, 'Lines nobody changed stay as they were. Changes next to each other count as overlapping.', size=13, cls='f-mute')
c.save('k4-three-way')
