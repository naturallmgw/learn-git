from lib import *
c = Canvas(900, 400)
P = LINE['h']
c.text(20, 30, 'Naming commits from HEAD: ~ follows first parents, ^n picks a parent of a merge', size=17, font='hd')
pos = c.rail(60, 150, [
    ('033f510', 0, 0, [], P, 'Start'),
    ('63e10f4', 1, 0, ['033f510'], P, 'Add bus times'),
    ('059c391', 2, 1.6, ['63e10f4'], ORANGE, 'Add train times'),
    ('eba5caf', 3, 1.6, ['059c391'], ORANGE, 'Add weekend trains'),
    ('ed822cf', 3, 0, ['63e10f4'], P, 'Add ferry times'),
    ('5d413c3', 4, 0, ['ed822cf', 'eba5caf'], P, 'Merge trains'),
    ('c4528de', 5, 0, ['5d413c3'], P, 'Add night buses'),
    ('ba2c221', 6, 0, ['c4528de'], P, 'Fix ferry time'),
], branches=[('main', 'ba2c221', P)], head='main', dx=125, size=12)
labels = {
    'ba2c221': ['HEAD', '(or @)'],
    'c4528de': ['HEAD~1', 'HEAD^'],
    '5d413c3': ['HEAD~2', 'HEAD^^'],
    'ed822cf': ['HEAD~3', 'HEAD~2^1'],
    '63e10f4': ['HEAD~4', ''],
    '033f510': ['HEAD~5', ''],
    'eba5caf': ['HEAD~2^2', ''],
    '059c391': ['HEAD~2^2~1', ''],
}
for n, (a, b) in labels.items():
    x, y = pos[n]
    below = y > 160
    yy = y + 62 if below else y - 52
    if n == 'ba2c221': yy = y - 78
    c.text(x, yy, a, size=13, font='mono', fill=P, anchor='middle', weight=700)
    if b: c.text(x, yy + 16, b, size=12, font='mono', cls='f-mute', anchor='middle')
x, y = pos['5d413c3']
c.text(540, 350, 'At the merge commit:', size=12.5, cls='f-ink', weight=700)
c.text(540, 368, '^1 is the first parent (where main was),', size=12.5, cls='f-mute')
c.text(540, 386, '^2 is the second parent (the tip of trains).', size=12.5, cls='f-mute')
c.save('h1-ancestry')
