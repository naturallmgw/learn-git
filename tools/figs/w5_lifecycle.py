from lib import *
c = Canvas(900, 400)
T = LINE['w']
c.text(20, 30, 'The life of an issue', size=17, font='hd')

# 1. the issue card
c.box(20, 50, 250, 150, title='Issue #12', colour=GREEN, size=13,
      body=['Crash on an empty list', 'labels: bug, triage', 'milestone: v1.0', 'assignee: mitu'])
c.pill(225, 78, 'Open', GREEN, size=11)

# 2. the branch and its commit, as a railway
pos = c.rail(330, 150, [('a', 0, 0, [], GREEN, ''), ('b', 1, 0, ['a'], GREEN, ''),
                        ('f', 2, -1, ['b'], T, ''), ('m', 3, 0, ['b', 'f'], GREEN, '')],
             branches=[], ids=False, dx=95, dy=60)
c.pill(pos['m'][0], pos['m'][1] + 36, 'main', GREEN, size=11)
c.pill(pos['f'][0], pos['f'][1] - 16, '12-empty-list-crash', T, size=11)
c.text(pos['f'][0], pos['f'][1] - 44, 'Fix crash on empty list (fixes #12)', size=11.5, anchor='middle', font='mono', cls='f-mute')
c.text(pos['m'][0] - 10, pos['m'][1] + 54, 'PR #13 merged', size=12, anchor='middle', cls='f-mute')
c.text(pos['m'][0] - 10, pos['m'][1] + 70, 'body: Closes #12', size=11.5, anchor='middle', font='mono', cls='f-mute')

# 3. closed issue
c.box(690, 50, 190, 150, title='Issue #12', colour=PURPLE, size=13,
      body=['closed by PR #13', 'as completed', 'milestone: 1 of 3', 'done'])
c.pill(830, 78, 'Closed', PURPLE, size=11)
c.arrow(270, 125, 330, 135, cls='s-mute', label='')
c.arrow(pos['m'][0] + 22, pos['m'][1] - 10, 682, 125, cls='s-mute')

# project status track
y = 290
c.text(20, y - 34, 'The same issue on the team\'s Project board (Status field)', size=13, cls='f-mute')
cols = [('Todo', GREY, 'added to the project'), ('In Progress', GOLD, 'branch pushed, PR opened'), ('Done', PURPLE, 'closed: a workflow moves it')]
for i, (name, col, why) in enumerate(cols):
    x = 20 + i * 295
    c.rect(x, y - 16, 260, 62, rx=10, cls='f-paper', stroke=col, sw=2)
    c.text(x + 14, y + 6, name, size=15, font='hd')
    c.text(x + 14, y + 30, why, size=12, cls='f-mute')
    if i < 2:
        c.arrow(x + 264, y + 15, x + 291, y + 15, cls='s-mute')
c.text(20, 385, 'One number ties it together: the issue, the branch name, the commit message and the pull request all say #12.', size=13, cls='f-mute')
c.save('w5-lifecycle')
