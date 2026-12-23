from lib import *
c = Canvas(780, 250)
c.text(20, 30, 'git commit --amend makes a new commit and moves the branch to it', size=17, font='hd')
R = LINE['u']
pos = c.rail(90, 190, [
    ('47d883b', 0, 0, [], R, 'Add game settings'),
    ('e3eb78b', 1, -1.6, ['47d883b'], R, 'Add level 1 (old)', True),
    ('8351c0b', 1, 0, ['47d883b'], R, 'Add level 1 (new)'),
], branches=[('main', '8351c0b', R)], head='main', dx=240, dy=60)
x, y = pos['e3eb78b']; x2, y2 = pos['8351c0b']
c.text(x + 70, y - 4, 'holds level1.txt', size=12, cls='f-mute')
c.text(x + 70, y + 14, 'left behind: HEAD@{1} in the reflog', size=12, cls='f-mute')
c.text(x2 + 70, y2 - 4, 'holds level1.txt and level1-art.txt', size=12, cls='f-mute')
c.text(x2 + 70, y2 + 14, 'same parent, new id', size=12, cls='f-mute')
c.save('u2-amend')
