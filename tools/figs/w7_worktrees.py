from lib import *
c = Canvas(880, 320)
T = LINE['w']
c.text(20, 30, 'Worktrees: several folders, one repository', size=17, font='hd')
c.box(300, 60, 280, 120, title='timetable/.git', colour=T, size=13,
      body=['every commit, branch and tag', 'stored once', 'shared by all worktrees'])
wts = [(20, 'timetable/', 'week-view', GREEN, 'your half-done feature,', 'left exactly as it was'), (620, 'timetable-hotfix/', 'hotfix', ORANGE, 'the urgent fix,', 'in its own folder')]
for x, folder, br, col, a, b in wts:
    c.rect(x, 200, 240, 106, rx=10, cls='f-paper', stroke=col, sw=2)
    c.text(x + 14, 226, folder, size=14, font='mono', weight=700)
    c.pill(x + 14 + len(br) * 3.8 + 7, 256, br, col, size=11)
    c.text(x + 14, 276, a, size=12, cls='f-mute')
    c.text(x + 14, 293, b, size=12, cls='f-mute')
c.arrow(140, 196, 300, 140, cls='s-mute', label='')
c.arrow(740, 196, 580, 140, cls='s-mute', label='')
c.text(20, 120, 'git worktree add', size=12, font='mono', cls='f-mute')
c.text(20, 138, '../timetable-hotfix -b hotfix', size=12, font='mono', cls='f-mute')
c.text(610, 100, 'A branch can be checked out', size=12, cls='f-mute')
c.text(610, 118, 'in only one worktree at a time.', size=12, cls='f-mute')
c.save('w7-worktrees')
