from lib import *
c = Canvas(900, 440)
B = LINE['b']
c.text(20, 30, 'Cherry-pick copies a commit\u2019s change onto another branch, as a new commit', size=16, font='hd')
X0, DX = 60, 108
main = [('A', 0, 0, [], GREEN, ''), ('Dk', 1, 0, ['A'], GREEN, 'dark mode'), ('F', 2, 0, ['Dk'], GREEN, 'Fix crash'),
        ('T', 3, 0, ['F'], GREEN, 'teacher'), ('C', 4, 0, ['T'], GREEN, 'CSV'), ('H1', 5, 0, ['C'], GREEN, 'holiday list'),
        ('H2', 6, 0, ['H1'], GREEN, 'skip holidays'), ('P', 7, 0, ['H2'], GREEN, 'pad days')]
rel = [('V', 1, 2.6, ['A'], B, 'version'), ('F2', 2, 2.6, ['V'], B, 'Fix crash\u2032'), ('H12', 5, 2.6, ['F2'], B, 'holiday list\u2032'),
       ('H22', 6, 2.6, ['H12'], B, 'skip holidays\u2032'), ('P2', 7, 2.6, ['H22'], B, 'pad days\u2032')]
pos = c.rail(X0, 110, main + rel, branches=[('main', 'P', GREEN)], tags=[('v1.0', 'A')], dx=DX, dy=60, ids=False, size=12)
def copy(a, b, label=None, col=GREY):
    x1, y1 = pos[a]; x2, y2 = pos[b]
    c.arrow(x1, y1 + 46, x2, y2 - 22, stroke=col, sw=2, dash='5 4')
for a, b in [('F', 'F2'), ('H1', 'H12'), ('H2', 'H22'), ('P', 'P2')]:
    copy(a, b)
c.text(pos['F'][0] + 10, 205, 'cherry-pick -x', size=12, cls='f-mute', font='mono')
c.text(pos['H1'][0] - 60, 205, 'a range: two commits', size=12, cls='f-mute')
c.text(pos['P'][0] + 10, 205, 'conflict,', size=12, cls='f-mute')
c.text(pos['P'][0] + 10, 221, 'resolved', size=12, cls='f-mute')
c.pill(pos['P2'][0] - 20, pos['P2'][1] + 66, 'HEAD → release/1.0', B, size=12)
c.station(pos['P2'][0], pos['P2'][1], B, head=True)
c.text(20, 370, 'Each copy (\u2032) makes the same change as the original, with the same message and author,', size=13, cls='f-mute')
c.text(20, 390, 'but it has a different parent, so it is a new commit with a new id. Dark mode, the teacher', size=13, cls='f-mute')
c.text(20, 410, 'column and the CSV export are new features, so they stay on main only.', size=13, cls='f-mute')
c.save('b8-backport')
