from lib import *
c = Canvas(900, 520)
B = LINE['b']
c.text(20, 30, 'Fast-forward: git merge soup (main has not moved)', size=16, font='hd')
c.text(40, 60, 'before', size=13, cls='f-mute', weight=700)
c.rail(60, 140, [
    ('c7994cd', 0, 0, [], GREEN, 'Start'),
    ('0160d1c', 1, 0, ['c7994cd'], GREEN, 'Index'),
    ('3a0eafb', 2, 0, ['0160d1c'], B, 'Lentil'),
    ('63e449f', 3, 0, ['3a0eafb'], B, 'Tomato'),
], branches=[('main', '0160d1c', GREEN), ('soup', '63e449f', B)], head='main', dx=88)
c.arrow(395, 140, 455, 140, label='merge', dash='4 5')
c.text(480, 60, 'after', size=13, cls='f-mute', weight=700)
c.rail(500, 140, [
    ('c7994cd', 0, 0, [], GREEN, 'Start'),
    ('0160d1c', 1, 0, ['c7994cd'], GREEN, 'Index'),
    ('3a0eafb', 2, 0, ['0160d1c'], GREEN, 'Lentil'),
    ('63e449f', 3, 0, ['3a0eafb'], GREEN, 'Tomato'),
], branches=[('soup', '63e449f', B), ('main', '63e449f', GREEN)], head='main', dx=88)
c.text(500, 205, 'main slides forward. No new commit.', size=13, cls='f-mute')
c.line(20, 230, 880, 230, cls='s-rule', sw=1.2, dash='4 5')
c.text(20, 262, 'Three-way merge: git merge desserts (both branches moved)', size=16, font='hd')
c.text(40, 292, 'before', size=13, cls='f-mute', weight=700)
c.rail(60, 430, [
    ('0160d1c', 0, 0, [], GREEN, 'Index'),
    ('63e449f', 1, 0, ['0160d1c'], GREEN, 'merge base'),
    ('7979c06', 2.3, 0, ['63e449f'], GREEN, 'README'),
    ('af371ac', 2.3, -1.25, ['63e449f'], B, 'Lassi'),
], branches=[('main', '7979c06', GREEN), ('desserts', 'af371ac', B)], head='main', dx=88, dy=80)
c.circle(148, 430, 17, fill='none', stroke=GOLD, sw=2.5)
c.arrow(385, 430, 440, 430, label='merge', dash='4 5')
c.text(450, 292, 'after', size=13, cls='f-mute', weight=700)
c.rail(470, 430, [
    ('0160d1c', 0, 0, [], GREEN, 'Index'),
    ('63e449f', 1, 0, ['0160d1c'], GREEN, 'merge base'),
    ('7979c06', 2.2, 0, ['63e449f'], GREEN, 'README'),
    ('af371ac', 2.2, -1.25, ['63e449f'], B, 'Lassi'),
    ('5cb9aec', 3.5, 0, ['7979c06', 'af371ac'], GREEN, 'Merge'),
], branches=[('desserts', 'af371ac', B)], dx=85, dy=80)
mx = 470 + 3.5 * 85
c.station(mx, 430, GREEN, merge=True, head=True)
c.pill(mx + 72, 440, 'HEAD → main', GREEN)
c.text(20, 505, 'Git compares both tips with the merge base, combines the changes, and records a commit with two parents.', size=13, cls='f-mute')
c.save('b2-two-merges')
