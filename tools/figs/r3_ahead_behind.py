from lib import *
c = Canvas(820, 330)
c.text(20, 30, 'Ahead 1, behind 1: the branches have diverged', size=17, font='hd')
pos = c.rail(80, 235, [
    ('9ad7ddf', 0, 0, [], GREEN, 'Add Monday'),
    ('43fccf9', 1, 0, ['9ad7ddf'], BLUE, 'Add exams list'),
    ('a7084de', 2, 0, ['43fccf9'], BLUE, 'Add revision plan'),
    ('17fc3ee', 2, -1.6, ['43fccf9'], ORANGE, 'Add Physics exam'),
], branches=[('exams', 'a7084de', BLUE)], head='exams', remotes=[('origin/exams', '17fc3ee', ORANGE)], dx=180, dy=80)
c.pill(80, 217, 'main', GREEN)
x1, y1 = pos['a7084de']; x2, y2 = pos['17fc3ee']
c.text(x1 + 40, y1 + 5, 'ahead 1', size=15, fill=BLUE, weight=700)
c.text(x1 + 40, y1 + 25, 'yours only: git push would send it', size=12, cls='f-mute')
c.text(x2 + 40, y2 + 5, 'behind 1', size=15, fill=ORANGE, weight=700)
c.text(x2 + 40, y2 + 25, 'the laptop pushed it: git pull brings it', size=12, cls='f-mute')
c.text(20, 312, '$ git branch -vv', size=12, font='mono', cls='f-mute')
c.text(160, 312, '* exams a7084de [origin/exams: ahead 1, behind 1] Add revision plan', size=12, font='mono', cls='f-ink')
c.save('r3-ahead-behind')
