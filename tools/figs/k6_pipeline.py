from lib import *
K = LINE['k']
c = Canvas(900, 350)
c.text(20, 30, 'mygit: four commands, and what each one touches', size=17, font='hd')
cols = [
    ('mygit init', GREY, ['makes objects/ and refs/', 'writes .git/HEAD:', 'ref: refs/heads/main']),
    ('mygit add FILES', GREEN, ['stores each file as', 'a blob in objects/', 'lists mode, id, path', 'in .git/mygit-index']),
    ('mygit commit -m', BROWN, ['1. index → trees', '2. trees + parent + who', '    → a commit object', '3. its id is written', '    to refs/heads/main']),
    ('mygit log', ORANGE, ['reads refs/heads/main', 'prints that commit', 'moves to its first parent', 'stops at the root']),
]
W, X0, GAP = 196, 20, 18
for i, (title, colour, body) in enumerate(cols):
    x = X0 + i * (W + GAP)
    c.box(x, 56, W, 186, colour=colour, size=12.5)
    c.text(x + 14, 84, title, size=14, font='mono', weight=700)
    c.lines(x + 14, 116, body, size=12.5, gap=21, cls='f-mute')
    if i < 3:
        c.arrow(x + W + 2, 150, x + W + GAP - 2, 150, cls='s-mute', sw=2.5, head=7)
c.rect(20, 262, 860, 74, rx=8, cls='f-panel s-rule')
c.text(36, 286, 'Every object is stored the same way:', size=13, font='hd')
c.text(36, 308, "data = type + ' ' + size in bytes + '\\0' + content", size=12.5, font='mono')
c.text(36, 326, "id = sha1(data);  file = objects/id[:2]/id[2:], holding zlib.compress(data)", size=12.5, font='mono')
c.save('k6-pipeline')
