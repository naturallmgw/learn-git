from lib import *
K = LINE['k']
c = Canvas(880, 375)
c.text(20, 30, 'A criss-cross merge: two best common ancestors', size=16, font='hd')
pos = c.rail(60, 130, [
    ('3fbb4ce', 0, 0.75, [], GREY, 'Start'),
    ('7bdff73', 1.4, 0, ['3fbb4ce'], GREEN, 'English'),
    ('8bad007', 1.4, 1.5, ['3fbb4ce'], ORANGE, 'Physics'),
    ('9c8b2e0', 3, 0, ['7bdff73', '8bad007'], GREEN, 'merge'),
    ('7578a40', 3, 1.5, ['8bad007', '7bdff73'], ORANGE, 'merge'),
    ('fe64568', 4.3, 0, ['9c8b2e0'], GREEN, 'room 9'),
    ('22f08f0', 4.3, 1.5, ['7578a40'], ORANGE, 'Friday'),
], branches=[('main', 'fe64568', GREEN), ('sam', '22f08f0', ORANGE)], dx=100, dy=100, ids=False, msgs=False)
lab = {'3fbb4ce': ('Start', 'below'), '7bdff73': ('English', 'above'), '9c8b2e0': ('merge', 'above'),
       'fe64568': ('room 9', 'below'), '8bad007': ('Physics', 'below'), '7578a40': ('merge', 'below'), '22f08f0': ('Friday', 'below')}
for n, (m, where) in lab.items():
    x, y = pos[n]
    if where == 'above':
        c.text(x, y - 40, n, size=11, cls='f-mute', anchor='middle', font='mono')
        c.text(x, y - 26, m, size=11, cls='f-mute', anchor='middle')
    else:
        c.text(x, y + 28, n, size=11, cls='f-mute', anchor='middle', font='mono')
        c.text(x, y + 42, m, size=11, cls='f-mute', anchor='middle')
for n in ('7bdff73', '8bad007'):
    x, y = pos[n]
    c.circle(x, y, 17, fill='none', stroke=GOLD, sw=2.5)
c.text(40, 358, 'Gold rings: both are best common ancestors (merge bases) of main and sam.', size=12, fill=GOLD, weight=700)
# virtual base panel
x0 = 560
c.rect(x0, 60, 300, 270, rx=10, cls='f-panel s-rule')
c.text(x0 + 16, 88, 'What ort does', size=15, font='hd')
c.rect(x0 + 20, 104, 120, 34, rx=6, cls='f-paper', stroke=GOLD, sw=2)
c.text(x0 + 80, 126, 'English', size=13, anchor='middle')
c.rect(x0 + 160, 104, 120, 34, rx=6, cls='f-paper', stroke=GOLD, sw=2)
c.text(x0 + 220, 126, 'Physics', size=13, anchor='middle')
c.arrow(x0 + 80, 140, x0 + 135, 172, stroke=GOLD, sw=2, head=7)
c.arrow(x0 + 220, 140, x0 + 165, 172, stroke=GOLD, sw=2, head=7)
c.rect(x0 + 60, 174, 180, 40, rx=6, cls='f-paper', stroke=GOLD, sw=2, dash='5 4')
c.text(x0 + 150, 192, 'virtual merge base', size=13, anchor='middle', weight=700)
c.text(x0 + 150, 207, 'lab + library', size=12, anchor='middle', cls='f-mute')
c.text(x0 + 16, 240, '1. merge the bases (inner merge)', size=13)
c.text(x0 + 16, 262, '2. three-way merge the tips', size=13)
c.text(x0 + 32, 280, 'against the virtual base', size=13)
c.text(x0 + 16, 308, 'Only Friday and room 9 look new.', size=12, cls='f-mute')
c.save('k4-criss-cross')
