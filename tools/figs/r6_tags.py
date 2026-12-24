from lib import *
c = Canvas(900, 425)
c.text(20, 30, 'Tags are names for commits that never move', size=17, font='hd')
pos = c.rail(70, 245, [
    ('edd6d83', 0, 0, [], GREEN, 'Start'),
    ('e0160fa', 1, 0, ['edd6d83'], GREEN, 'Ship'),
    ('17d9486', 2, 0, ['e0160fa'], GREEN, 'Enemies'),
    ('3a4118f', 3, 0, ['17d9486'], GREEN, 'Score'),
    ('925161d', 4, 0, ['3a4118f'], GREEN, 'Start menu'),
    ('a571211', 5, 0, ['925161d'], GREEN, 'Lives'),
    ('4ff1537', 6, 0, ['a571211'], GREEN, 'Faster enemies'),
    ('d4fa413', 5, -1.5, ['925161d'], ORANGE, 'Score fix'),
], branches=[('main', '4ff1537', GREEN), ('fix-1.0', 'd4fa413', ORANGE)], head='main',
   tags=[('v0.9.0', '17d9486'), ('v1.0.0', '925161d'), ('v1.0.1', 'd4fa413')], dx=112, dy=60)
x, y = pos['4ff1537']
c.text(885, 165, 'git describe', size=12, font='mono', cls='f-mute', anchor='end')
c.text(885, 182, 'v1.0.0-2-g4ff1537', size=12, font='mono', fill=GREEN, weight=700, anchor='end')
c.text(885, 199, '2 commits after v1.0.0', size=11, cls='f-mute', anchor='end')
# legend boxes
c.box(20, 330, 420, 82, title='Lightweight tag:  git tag try-menu', size=13,
      body=['Just a name stored in .git/refs/tags, pointing at a commit.'])
c.box(460, 330, 420, 82, title='Annotated tag:  git tag -a v1.0.0 -m ...', size=13,
      body=['A tag object: tagger, date and message. Use it for releases.'])
c.text(20, 70, 'A branch name moves on with every commit; a tag stays on the commit you gave it.', size=13, cls='f-mute')
c.save('r6-tags')
