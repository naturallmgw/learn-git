from lib import *
c = Canvas(880, 385)
c.text(20, 30, '--force-with-lease: overwrite only what you have seen', size=17, font='hd')
c.lines(20, 56, ['Your bookmark origin/menu says where GitHub\u2019s menu was when you last fetched or pushed.',
                 'The lease asks GitHub: is menu still there? Only then may it be replaced.'], size=13, cls='f-mute')

def row(y, title, colour, sam, verdict, vcol, words):
    c.box(20, y, 840, 132, colour=colour)
    c.text(34, y + 28, title, size=15, font='hd')
    commits = [('A', 0, 0, [], BLUE, 'Add menu')]
    br = [('menu', 'A', BLUE)]
    if sam:
        commits.append(('S', 1, 0, ['A'], ORANGE, 'Sam: Add prices'))
        br = [('menu', 'S', ORANGE)]
    c.text(34, y + 62, 'GitHub', size=12, cls='f-mute', weight=700)
    c.rail(120, y + 80, commits, branches=br, dx=120)
    c.text(400, y + 62, 'Yours', size=12, cls='f-mute', weight=700)
    c.pill(460, y + 92, 'origin/menu', BLUE, filled=False, dashed=True)
    c.text(460, y + 112, 'still points at A', size=12, cls='f-mute', anchor='middle')
    c.text(560, y + 58, verdict, size=15, fill=vcol, weight=700, font='mono')
    c.lines(560, y + 80, words, size=12, cls='f-mute')

row(95, 'GitHub\u2019s menu is still where you last saw it', GREEN, False, '+ forced update', GREEN,
    ['Nobody pushed since you looked,', 'so nothing you haven\u2019t seen is lost.'])
row(240, 'Sam pushed since you last fetched', RED, True, '! [rejected] (stale info)', RED,
    ['GitHub\u2019s menu moved on. --force would', 'drop S; the lease refuses. Fetch and look.'])
c.save('r4-lease')
