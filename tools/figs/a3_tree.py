from lib import *
c = Canvas(880, 380)
c.text(20, 30, 'Folders are a tree, and a path is a route through it', size=17, font='hd')
nodes = [  # (label, depth, row, colour)
    ('/', 0, 0, GREY),
    ('home', 1, 1, GREY),
    ('mitu   = ~', 2, 2, GREEN),
    ('projects', 3, 3, GREEN),
    ('game', 4, 4, ORANGE),
    ('README.md', 5, 5, None),
    ('.gitignore', 5, 6, None),
    ('notes', 4, 7, GREEN),
]
X0, Y0, DX, DY = 40, 66, 34, 38
pos = {}
for label, d, r, col in nodes:
    x, y = X0 + d * DX, Y0 + r * DY
    pos[label] = (x, y)
    if col:
        c.rect(x, y - 15, 22, 18, rx=3, fill=col, stroke=col, sw=1)
        c.text(x + 30, y, label, size=14, font='mono', weight=700)
    else:
        c.rect(x + 3, y - 16, 16, 20, rx=2, cls='f-paper s-mute', sw=1.5)
        c.text(x + 30, y, label, size=14, font='mono')
def link(a, b):
    xa, ya = pos[a]; xb, yb = pos[b]
    c.path('M%g %g V%g H%g' % (xa + 11, ya + 4, yb - 6, xb), cls='s-mute', sw=1.5)
for a, b in [('/', 'home'), ('home', 'mitu   = ~'), ('mitu   = ~', 'projects'), ('projects', 'game'), ('game', 'README.md'), ('game', '.gitignore'), ('projects', 'notes')]:
    link(a, b)
c.text(352, 294, '(hidden)', size=12, cls='f-mute')
# explanations
bx = 470
c.box(bx, 50, 390, 310, title='Ways to name the game folder', body=[], colour=GREEN, size=13)
rows = [
    ('/home/mitu/projects/game', 'absolute: starts at the top, /'),
    ('~/projects/game', 'absolute, from your home folder'),
    ('game', 'relative, when you are in projects'),
    ('../game', 'relative, from inside notes'),
    ('.', 'this folder (when you are in game)'),
    ('..', 'the folder above (projects)'),
]
for i, (p, why) in enumerate(rows):
    y = 108 + i * 42
    c.text(bx + 16, y, p, size=14, font='mono', weight=700, fill=ORANGE if i < 2 else None)
    c.text(bx + 16, y + 18, why, size=12, cls='f-mute')
c.save('a3-tree')
