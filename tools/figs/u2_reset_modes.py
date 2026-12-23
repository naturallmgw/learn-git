from lib import *
c = Canvas(860, 440)
c.text(20, 30, 'git reset HEAD~2: the branch moves back, the mode decides the rest', size=17, font='hd')
R = LINE['u']
pos = c.rail(110, 130, [
    ('a1f', 0, 0, [], R, 'Start'),
    ('b2c', 1, 0, ['a1f'], R, 'Add settings'),
    ('c3d', 2, 0, ['b2c'], R, 'Add level 1', True),
    ('d4e', 3, 0, ['c3d'], R, 'Add level 2', True),
], branches=[('main', 'b2c', R)], head='main', dx=150)
x1, y = pos['d4e']; x0, _ = pos['b2c']
c.pill(x1, y - 18, 'main (before)', R, filled=False, dashed=True, size=12)
c.path('M%g %g C%g %g %g %g %g %g' % (x1, y - 46, x1 - 60, y - 80, x0 + 60, y - 80, x0 + 30, y - 52), stroke=GREY, sw=2, dash='5 4')
c.raw('<path d="M%g %g l2 -11 l8 7 z" fill="%s"/>' % (x0 + 28, y - 50, GREY))
c.text((x0 + x1) / 2, y - 76, 'git reset HEAD~2', size=13, anchor='middle', font='mono', cls='f-ink')
c.text(680, 135, 'faded: no longer on main,', size=12, cls='f-mute')
c.text(680, 151, 'still in the reflog', size=12, cls='f-mute')
# table
tx, ty, cw, rh = 40, 220, 195, 44
heads = ['Mode', 'Branch and HEAD', 'Staging area', 'Working tree']
for i, h in enumerate(heads):
    c.text(tx + 14 + i * cw, ty + 26, h, size=14, font='hd')
c.line(tx, ty + 38, tx + 4 * cw, ty + 38, cls='s-rule', sw=1.5)
rows = [('--soft', ['moved', 'kept', 'kept'], 'changes stay staged'),
        ('--mixed', ['moved', 'reset', 'kept'], 'changes become unstaged'),
        ('--hard', ['moved', 'reset', 'reset'], 'changes are gone from your files')]
for r, (mode, cells, note) in enumerate(rows):
    yy = ty + 38 + r * (rh + 18)
    c.text(tx + 14, yy + 28, mode, size=15, font='mono', cls='f-ink', weight=700)
    c.text(tx + 14, yy + 48, note, size=11.5, cls='f-mute')
    for i, v in enumerate(cells):
        col = R if v == 'reset' else (BLUE if v == 'moved' else GREEN)
        bx = tx + (i + 1) * cw + 10
        c.rect(bx, yy + 10, 120, 28, rx=14, fill='none', stroke=col, sw=2)
        c.text(bx + 60, yy + 29, v, size=13, anchor='middle', fill=col, weight=700)
c.save('u2-reset-modes')
