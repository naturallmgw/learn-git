from lib import *
c = Canvas(900, 380)
T = LINE['w']
c.text(20, 30, 'A submodule is a pointer to a commit in another repository', size=17, font='hd')
# parent repo tree
c.box(20, 50, 400, 250, title='mitu/timetable: a commit\'s tree', colour=T, size=13)
rows = [('100644 blob', '.gitmodules', None), ('100644 blob', 'README.md', None), ('100644 blob', 'index.html', None), ('040000 tree', 'vendor/', None), ('160000 commit', '  ui-kit  →  a70b622', BLUE)]
for i, (kind, name, col) in enumerate(rows):
    y = 108 + i * 30
    c.text(36, y, kind, size=12, font='mono', cls='f-mute')
    if col:
        c.rect(150, y - 17, 250, 24, rx=6, fill='none', stroke=col, sw=2)
        c.text(160, y, name, size=12.5, font='mono', fill=col, weight=700)
    else:
        c.text(160, y, name, size=12.5, font='mono')
c.text(36, 270, 'a gitlink: just a commit id, no files', size=12, cls='f-mute')
c.text(36, 288, '.gitmodules says where to fetch it from', size=12, cls='f-mute')
# submodule repo graph
c.box(470, 50, 410, 250, title='nadia/ui-kit', colour=BLUE, size=13)
pos = c.rail(520, 200, [('s1', 0, 0, [], BLUE, 'buttons'), ('s2', 1, 0, ['s1'], BLUE, 'cards'), ('s3', 2, 0, ['s2'], BLUE, 'dark mode'), ('s4', 3, 0, ['s3'], BLUE, 'wider buttons')],
             branches=[('main', 's4', BLUE)], tags=[('v1.0', 's2'), ('v1.1', 's4')], ids=False, dx=100)
c.arrow(400, 228, pos['s2'][0] - 10, pos['s2'][1] + 4, stroke=BLUE, sw=2.5, curve=0.12)
c.text(560, 280, 'Nadia\'s new commits change nothing in', size=12, cls='f-mute')
c.text(560, 296, 'timetable until Mitu moves the pointer.', size=12, cls='f-mute')
# gitmodules
c.rect(20, 316, 860, 52, rx=8, cls='f-panel s-rule', sw=1)
c.text(36, 338, '.gitmodules', size=12, font='mono', weight=700)
c.text(150, 338, '[submodule "vendor/ui-kit"]   path = vendor/ui-kit', size=12, font='mono', cls='f-mute')
c.text(150, 356, 'url = https://github.com/nadia/ui-kit.git', size=12, font='mono', cls='f-mute')
c.save('w7-gitlink')
