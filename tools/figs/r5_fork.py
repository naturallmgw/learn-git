from lib import *
c = Canvas(900, 430)
c.text(20, 30, 'A fork: your own copy of someone else\u2019s repository, on GitHub', size=17, font='hd')

# upstream (left) and fork (right) on GitHub
c.box(20, 60, 330, 130, title='nadia/timetable', colour=PURPLE,
      body=['The original project. You can read it,', 'but you can\u2019t push to it.', 'Your Git calls it  upstream'])
c.box(550, 60, 330, 130, title='mitu/timetable', colour=BLUE,
      body=['Your fork, in your account. You can', 'push branches here.', 'Your Git calls it  origin'])
c.text(450, 52, 'on GitHub', size=12, cls='f-mute', anchor='middle', weight=700)

# fork arrow and pull request arrow between them
c.arrow(355, 95, 545, 95, stroke=BLUE, sw=3, label=None)
c.text(450, 87, '1. Fork (on GitHub)', size=13, anchor='middle', fill=BLUE, weight=700)
c.arrow(545, 160, 355, 160, stroke=GREEN, sw=3, dash='7 5')
c.text(450, 152, '4. Pull request', size=13, anchor='middle', fill=GREEN, weight=700)
c.text(450, 178, 'asks Nadia to merge your branch', size=11, anchor='middle', cls='f-mute')

# local
c.box(240, 310, 420, 105, title='~/timetable on your computer', colour=GREEN)
for i, (n, u) in enumerate([('origin', 'https://github.com/mitu/timetable.git'), ('upstream', 'https://github.com/nadia/timetable.git')]):
    c.text(256, 366 + i * 22, n, size=12, font='mono', weight=700)
    c.text(340, 366 + i * 22, u, size=12, font='mono', cls='f-mute')

# clone down from the fork, push up to it
c.arrow(670, 195, 575, 305, stroke=BLUE, sw=3)
c.arrow(615, 305, 710, 195, stroke=BLUE, sw=3)
c.text(705, 262, '2. git clone (down),', size=13, fill=BLUE, font='mono')
c.text(705, 280, '   git push origin (up)', size=13, fill=BLUE, font='mono')
# fetch upstream
c.arrow(190, 195, 300, 305, stroke=PURPLE, sw=3)
c.text(20, 262, '3. git fetch upstream', size=13, fill=PURPLE, font='mono')
c.text(20, 280, 'keeps you in step with Nadia', size=12, cls='f-mute')
c.save('r5-fork')
