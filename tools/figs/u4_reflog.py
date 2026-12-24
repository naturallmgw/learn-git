from lib import *
c = Canvas(880, 400)
R = LINE['u']
c.text(20, 30, 'After git reset --hard HEAD~2: the branch forgot two commits, the reflog did not', size=17, font='hd')
pos = c.rail(70, 150, [
    ('df6947a', 0, 0, [], R, 'Start'),
    ('a508991', 1, 0, ['df6947a'], R, 'Add dal'),
    ('479b226', 2, 0, ['a508991'], R, 'Add rice'),
    ('b0a0b24', 3, 0, ['479b226'], R, 'Add khichuri'),
    ('f52e000', 4, 0, ['b0a0b24'], R, 'Add fish curry', True),
    ('829856a', 5, 0, ['f52e000'], R, 'Add spices', True),
], branches=[('main', 'b0a0b24', R)], head='main', dx=140, size=12)
x, y = pos['829856a']
c.text(x, y - 34, 'faded: on no branch,', size=12, cls='f-mute', anchor='middle')
c.text(x, y - 19, 'only the reflog knows', size=12, cls='f-mute', anchor='middle')
# reflog panel
px, py, pw, ph = 70, 235, 740, 145
c.box(px, py, pw, ph, title='git reflog  (newest first)', colour=R, size=13)
rows = [('b0a0b24', 'HEAD@{0}', 'reset: moving to HEAD~2', 'b0a0b24'),
        ('829856a', 'HEAD@{1}', 'commit: Add spices to fish curry', '829856a'),
        ('f52e000', 'HEAD@{2}', 'commit: Add fish curry', 'f52e000'),
        ('b0a0b24', 'HEAD@{3}', 'commit: Add khichuri', 'b0a0b24')]
for i, (cid, n, what, tgt) in enumerate(rows):
    yy = py + 52 + i * 23
    c.text(px + 16, yy, cid, size=13, font='mono', cls='f-mute')
    c.text(px + 100, yy, n, size=13, font='mono', cls='f-ink', weight=700)
    c.text(px + 200, yy, what, size=13, font='mono', cls='f-ink')
c.text(px + 500, py + 75, 'HEAD@{1} = where HEAD was', size=12.5, cls='f-mute')
c.text(px + 500, py + 93, 'one move ago, so', size=12.5, cls='f-mute')
c.text(px + 500, py + 116, 'git reset --hard HEAD@{1}', size=13, font='mono', cls='f-ink', weight=700)
c.text(px + 500, py + 134, 'brings both commits back', size=12.5, cls='f-mute')
c.save('u4-reflog')
