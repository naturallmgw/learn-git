from lib import *
c = Canvas(900, 470)
S = LINE['s']
c.text(20, 32, 'A first contribution: three copies of the project, one pull request', size=17, font='hd')
# upstream
c.box(20, 60, 300, 150, title='nadia/timetable', colour=BLUE, size=13)
c.text(34, 108, 'upstream: the original. You can read it,', size=12.5, cls='f-mute')
c.text(34, 125, 'but not push to it.', size=12.5, cls='f-mute')
c.rail(60, 175, [('A', 0, 0, [], BLUE), ('B', 1, 0, ['A'], BLUE), ('C', 2, 0, ['B'], BLUE)],
       branches=[('main', 'C', BLUE)], dx=70, ids=False)
# fork
c.box(580, 60, 300, 150, title='mitu/timetable', colour=S, size=13)
c.text(594, 108, 'origin: your fork, your copy on GitHub.', size=12.5, cls='f-mute')
c.text(594, 125, 'You can push here.', size=12.5, cls='f-mute')
c.rail(610, 175, [('A', 0, 0, [], S), ('B', 1, 0, ['A'], S), ('F', 2, 0, ['B'], ORANGE)],
       branches=[('add-friday', 'F', ORANGE)], dx=70, ids=False)
# computer
c.box(300, 290, 300, 160, title='Your computer', colour=GREEN, size=13)
c.text(314, 338, 'a clone of your fork, with both remotes', size=12.5, cls='f-mute')
c.rail(340, 415, [('A', 0, 0, [], GREEN), ('B', 1, 0, ['A'], GREEN), ('F', 2, 0, ['B'], ORANGE)],
       branches=[('add-friday', 'F', ORANGE)], dx=70, ids=False)
c.text(505, 420, 'fix, test,', size=12, cls='f-mute')
c.text(505, 436, 'commit -s', size=12, cls='f-mute', font='mono')
# arrows
c.arrow(322, 95, 578, 95, stroke=GREY, label='1. Fork (on GitHub)')
c.arrow(640, 212, 540, 288, cls='s-mute', curve=-0.15)
c.text(640, 262, '2. git clone', size=12.5, cls='f-mute', font='mono')
c.arrow(200, 212, 300, 330, cls='s-mute', curve=0.15)
c.text(30, 262, '3. git fetch upstream', size=12.5, cls='f-mute', font='mono')
c.arrow(600, 370, 760, 214, stroke=ORANGE, curve=0.2)
c.text(690, 330, '4. git push -u', size=12.5, cls='f-mute', font='mono')
c.text(690, 346, '   origin add-friday', size=12.5, cls='f-mute', font='mono')
c.arrow(578, 160, 322, 160, stroke=ORANGE, dash='6 5')
c.text(450, 152, '5. pull request: please merge', size=12.5, cls='f-ink', anchor='middle', weight=700)
c.text(450, 182, 'review comments come back here;', size=12, cls='f-mute', anchor='middle')
c.text(450, 198, 'new pushes update the PR', size=12, cls='f-mute', anchor='middle')
c.save('s4-fork-flow')
