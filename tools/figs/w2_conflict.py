from lib import *
c = Canvas(860, 340)
c.text(20, 30, 'Fixing a conflict: merge main into your branch, then push', size=17, font='hd')
pos = c.rail(70, 230, [
    ('f24abc4', 0, 0, [], GREEN, 'Add search box (#3)'),
    ('0b05b25', 2.2, 0, ['f24abc4'], GREEN, 'Rename to Family recipes'),
    ('42261c1', 1.6, -1.0, ['f24abc4'], ORANGE, 'Rename the site'),
    (' ', 4.4, -1.0, ['42261c1', '0b05b25'], ORANGE, ''),
    ('PR merged', 7.3, 0, ['0b05b25', ' '], GREEN, 'on GitHub', True),
], dx=100, dy=96, branches=[('main', '0b05b25', GREEN), ('rename-site', ' ', ORANGE)])
x, y = pos[' ']
c.text(x, y - 56, '991c52e', size=11, cls='f-mute', anchor='middle', font='mono')
c.text(x, y - 42, 'Merge origin/main', size=11, cls='f-mute', anchor='middle')
c.text(x + 18, y + 30, '1. resolve the conflict in', size=12, fill=ORANGE)
c.text(x + 18, y + 46, '   this merge, then push', size=12, fill=ORANGE)
x2, y2 = pos['PR merged']
c.text(850, y2 + 66, '2. the pull request merges cleanly', size=12, fill=GREEN, anchor='end')
c.text(20, 328, 'Both branches changed the same line of README.md. The merge on the branch settles it once.', size=12, cls='f-mute')
c.save('w2-conflict')
