from lib import *
c = Canvas(900, 450)
c.text(20, 30, 'Git flow: two long-lived lines and three kinds of short branch', size=17, font='hd')
y0, dy, dx, x0 = 112, 66, 66, 200
rows = [('main', GREEN, 'released versions'), ('hotfix/1.0.1', RED, 'from main'), ('release/1.0', PURPLE, 'from develop'),
        ('develop', BLUE, 'next version'), ('feature/scores', ORANGE, 'from develop')]
for k, (n, col, note) in enumerate(rows):
    c.text(170, y0 + k * dy + 1, n, size=12, font='mono', weight=700, fill=col, anchor='end')
    c.text(170, y0 + k * dy + 17, note, size=11, cls='f-mute', anchor='end')
pos = c.rail(x0, y0, [
    ('m0', 0, 0, [], GREEN, ''), ('d0', 1, 3, ['m0'], BLUE), ('f1', 2, 4, ['d0'], ORANGE), ('f2', 3, 4, ['f1'], ORANGE),
    ('d1', 4, 3, ['d0', 'f2'], BLUE), ('r1', 5, 2, ['d1'], PURPLE), ('m1', 6.3, 0, ['m0', 'r1'], GREEN),
    ('d2', 7.1, 3, ['d1', 'r1'], BLUE), ('h1', 7.7, 1, ['m1'], RED), ('m2', 8.8, 0, ['m1', 'h1'], GREEN),
    ('d3', 9.6, 3, ['d2', 'h1'], BLUE),
], dx=dx, dy=dy, ids=False)
def note(n, s, dy_=26, anchor='middle'):
    c.text(pos[n][0], pos[n][1] + dy_, s, size=11, cls='f-mute', anchor=anchor)
note('f1', 'Add score')
note('f2', 'counter')
note('d1', 'merge feature')
note('r1', 'Bump version', 26, 'start')
note('m1', 'merge release', -42)
note('d2', 'merge back')
c.text(pos['h1'][0] - 14, pos['h1'][1] + 24, 'Fix crash', size=11, cls='f-mute', anchor='end')
note('m2', 'merge hotfix', -42)
note('d3', 'merge hotfix')
note('m0', 'Start', -16)
for n, t in (('m1', 'v1.0.0'), ('m2', 'v1.0.1')):
    c.pill(pos[n][0], pos[n][1] - 16, '\u2691 ' + t, GREY, filled=False, size=11)
c.text(20, 438, 'Every arrow into main is a --no-ff merge, tagged with a version. Release and hotfix branches are merged twice: into main and back into develop.', size=12, cls='f-mute')
c.save('w1-gitflow')
