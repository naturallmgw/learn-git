from lib import *
c = Canvas(760, 250)
c.text(20, 30, 'Three commits on main', size=17, font='hd')
c.rail(90, 140, [
    ('3a1f0c2', 0, 0, [], GREEN, 'Start notes'),
    ('9be41d7', 1, 0, ['3a1f0c2'], GREEN, 'Add shopping'),
    ('c02e5aa', 2, 0, ['9be41d7'], GREEN, 'Add ideas'),
], branches=[('main', 'c02e5aa', GREEN)], head='main', dx=150)
c.arrow(560, 140, 640, 140, label='next commit', cls='s-mute', dash='4 5')
c.station(670, 140, GREY, ghost=True)
c.text(20, 232, 'Each commit points back at its parent. The branch name main and HEAD move forward to each new commit.', size=13, cls='f-mute')
c.save('a4-first-commits')
