from lib import *
c = Canvas(860, 410)
c.text(20, 30, 'Two repositories, and the bookmark between them', size=17, font='hd')
# GitHub
c.box(20, 50, 470, 140, title='GitHub: mitu/notes', colour=BLUE)
c.rail(80, 140, [
    ('d149ad3', 0, 0, [], BLUE, 'Start notes'),
    ('d42e8db', 1, 0, ['d149ad3'], BLUE, 'Add shopping'),
    ('5b3342f', 2, 0, ['d42e8db'], BLUE, 'Add a goal'),
], branches=[('main', '5b3342f', BLUE)], dx=150)
# local
c.box(20, 245, 470, 150, title='Your repository (after git fetch)', colour=GREEN)
c.rail(80, 345, [
    ('d149ad3', 0, 0, [], GREEN, 'Start notes'),
    ('d42e8db', 1, 0, ['d149ad3'], GREEN, 'Add shopping'),
    ('5b3342f', 2, 0, ['d42e8db'], GREY, 'Add a goal'),
], branches=[('main', 'd42e8db', GREEN)], head='main', remotes=[('origin/main', '5b3342f', BLUE)], dx=150)
# arrows between
c.arrow(520, 250, 520, 185, stroke=ORANGE, sw=3)
c.text(535, 222, 'git push', size=14, font='mono', fill=ORANGE)
c.arrow(680, 185, 680, 250, stroke=BLUE, sw=3)
c.text(695, 222, 'git fetch', size=14, font='mono', fill=BLUE)
c.lines(520, 80, ['push: send your commits up,', 'move GitHub\u2019s branch'], size=13, cls='f-mute')
c.lines(520, 290, ['fetch: download commits,', 'move only origin/main', '', 'pull = fetch, then merge', 'origin/main into main'], size=13, cls='f-mute')
c.save('r2-remotes')
