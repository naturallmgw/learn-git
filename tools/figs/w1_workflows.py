from lib import *
W = LINE['w']
c = Canvas(900, 566)
c.text(20, 30, 'Three ways a team can branch', size=17, font='hd')

def label(y, s, colour):
    c.text(150, y + 5, s, size=12, font='mono', weight=700, fill=colour, anchor='end')

# 1. GitHub flow
c.text(20, 66, '1. GitHub flow', size=15, font='hd')
c.text(20, 86, 'one main line, a short branch per change, merged by pull request', size=12, cls='f-mute')
y = 140
c.rail(180, y, [
    ('a', 0, 0, [], GREEN), ('b', 1, -1, ['a'], ORANGE), ('c', 2, -1, ['b'], ORANGE),
    ('d', 3, 0, ['a', 'c'], GREEN), ('e', 4, -1, ['d'], BLUE), ('f', 5, 0, ['d', 'e'], GREEN),
    ('g', 6, -1, ['f'], PINK), ('h', 7, -1, ['g'], PINK), ('i', 8, 0, ['f', 'h'], GREEN), ('j', 9, 0, ['i'], GREEN),
], dx=68, dy=36, ids=False)
label(y, 'main', GREEN)
label(y - 36, 'branches', ORANGE)
c.text(180 + 9 * 68, y + 28, 'main always works', size=12, cls='f-mute', anchor='end')

c.line(20, 178, 880, 178, cls='s-rule', sw=1.2, dash='4 5')
# 2. Git flow
c.text(20, 206, '2. Git flow', size=15, font='hd')
c.text(20, 226, 'develop gathers features; release and hotfix branches feed main, which holds only versions', size=12, cls='f-mute')
y0, dy = 262, 34
rows = [('main', GREEN), ('hotfix/*', RED), ('release/*', PURPLE), ('develop', BLUE), ('feature/*', ORANGE)]
for k, (n, col) in enumerate(rows):
    label(y0 + k * dy, n, col)
pos = c.rail(180, y0, [
    ('m0', 0, 0, [], GREEN), ('d0', 1, 3, ['m0'], BLUE), ('f1', 2, 4, ['d0'], ORANGE), ('f2', 3, 4, ['f1'], ORANGE),
    ('d1', 4, 3, ['d0', 'f2'], BLUE), ('r1', 5, 2, ['d1'], PURPLE), ('m1', 6.2, 0, ['m0', 'r1'], GREEN),
    ('d2', 7, 3, ['d1', 'r1'], BLUE), ('h1', 7.6, 1, ['m1'], RED), ('m2', 8.6, 0, ['m1', 'h1'], GREEN),
    ('d3', 9.4, 3, ['d2', 'h1'], BLUE),
], dx=68, dy=dy, ids=False)
for n, t in (('m1', 'v1.0.0'), ('m2', 'v1.0.1')):
    c.pill(pos[n][0], pos[n][1] - 16, '\u2691 ' + t, GREY, filled=False, size=11)

c.line(20, 420, 880, 420, cls='s-rule', sw=1.2, dash='4 5')
# 3. Trunk-based
c.text(20, 448, '3. Trunk-based development', size=15, font='hd')
c.text(20, 468, 'everyone joins main at least daily; unfinished work hides behind feature flags', size=12, cls='f-mute')
y = 522
c.rail(180, y, [
    ('t1', 0, 0, [], GREEN), ('t2', 1, 0, ['t1'], GREEN), ('b1', 1.8, -1, ['t2'], TEAL), ('t3', 2.6, 0, ['t2', 'b1'], GREEN),
    ('t4', 3.6, 0, ['t3'], GREEN), ('t5', 4.6, 0, ['t4'], GREEN), ('b2', 5.4, -1, ['t5'], TEAL), ('t6', 6.2, 0, ['t5', 'b2'], GREEN),
    ('t7', 7.2, 0, ['t6'], GREEN), ('t8', 8.2, 0, ['t7'], GREEN), ('t9', 9.2, 0, ['t8'], GREEN),
], dx=68, dy=30, ids=False)
label(y, 'main', GREEN)
label(y - 30, 'hours-long', TEAL)
c.pill(180 + 4.1 * 68, y + 32, 'flag: newSearch off', GOLD, filled=False, size=11)
c.save('w1-workflows')
