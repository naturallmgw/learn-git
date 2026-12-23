from lib import *
c = Canvas(880, 330)
c.text(20, 30, 'Three kinds of version control', size=17, font='hd')
def hist(x, y, colour, n=3):
    for i in range(n):
        c.circle(x + i * 18, y, 5, cls='f-dot', stroke=colour, sw=3)
        if i: c.line(x + (i - 1) * 18 + 5, y, x + i * 18 - 5, y, stroke=colour, sw=3)
def pc(x, y, label, full=True, colour=GREEN):
    c.rect(x, y, 110, 54, rx=8, cls='f-paper s-rule')
    c.text(x + 55, y + 20, label, size=12, anchor='middle', font='hd')
    if full: hist(x + 37, y + 38, colour)
    else: c.text(x + 55, y + 40, 'files only', size=11, cls='f-mute', anchor='middle')
# local
c.box(20, 50, 250, 260, title='1. Local', body=[], colour=GREY, size=13)
pc(90, 120, 'your computer')
c.lines(36, 214, ['History lives on one machine.', 'No sharing; one broken disk', 'loses everything.', '(RCS, 1982)'], size=12, cls='f-mute')
# centralised
c.box(300, 50, 260, 260, title='2. Centralised', body=[], colour=ORANGE, size=13)
c.rect(375, 92, 110, 50, rx=8, cls='f-paper s-rule'); c.text(430, 110, 'server', size=12, anchor='middle', font='hd'); hist(412, 128, ORANGE)
for i, x in enumerate([315, 435]):
    pc(x, 178, 'Mitu' if i == 0 else 'Sam', full=False)
    c.line(x + 55, 178, 430, 144, cls='s-mute', sw=1.5)
c.lines(316, 262, ['One server holds the history.', 'Offline or server down: no commits.', '(CVS, Subversion)'], size=12, cls='f-mute')
# distributed
c.box(590, 50, 270, 260, title='3. Distributed', body=[], colour=GREEN, size=13)
c.rect(670, 92, 110, 50, rx=8, cls='f-paper s-rule'); c.text(725, 110, 'GitHub', size=12, anchor='middle', font='hd'); hist(707, 128, BLUE)
for i, x in enumerate([605, 735]):
    pc(x, 178, 'Mitu' if i == 0 else 'Sam')
    c.line(x + 55, 178, 725, 144, cls='s-mute', sw=1.5)
c.lines(606, 262, ['Every copy holds the full history.', 'Commit offline; any copy is a backup.', '(Git, Mercurial)'], size=12, cls='f-mute')
c.save('a1-models')
