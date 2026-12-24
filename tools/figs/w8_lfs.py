from lib import *
c = Canvas(900, 500)
W = LINE['w']
c.text(20, 32, 'Git LFS: small pointers in Git, big files beside it', size=17, font='hd')

# left: Git history with pointer files
c.box(20, 56, 430, 250, title='Git history (every clone gets all of it)', colour=W, size=13)
pos = c.rail(70, 150, [('622101b', 0, 0, [], W, 'Start'), ('abc5c14', 2, 0, ['622101b'], W, 'Brighter'), ('20d52a5', 4, 0, ['abc5c14'], W, 'Flowers')],
             dx=75, branches=[('main', '20d52a5', W)], head='main', size=12)
ptr = [('oid d978…', '20d52a5'), ('oid cbb1…', 'abc5c14'), ('oid ad8c…', '622101b')]
for i, (o, n) in enumerate([('ad8c…', '622101b'), ('cbb1…', 'abc5c14'), ('d978…', '20d52a5')]):
    x, y = pos[n]
    c.rect(x - 52, y + 50, 104, 46, rx=6, cls='f-panel s-rule')
    c.text(x, y + 67, 'grass.png', size=11, anchor='middle', font='mono')
    c.text(x, y + 85, 'pointer: ' + o, size=10.5, cls='f-mute', anchor='middle', font='mono')
c.text(40, 292, 'Each version of grass.png in Git is a 132-byte text file.', size=12.5, cls='f-mute')

# right: the LFS store
c.box(520, 56, 360, 250, title='LFS store on GitHub (big files)', colour=GOLD, size=13)
blocks = [('ad8c…', 'grass v1', 3.0), ('cbb1…', 'grass v2', 3.0), ('d978…', 'grass v3', 3.0), ('a63b…', 'sky', 2.0), ('c319…', 'jump', 1.0)]
for i, (o, label, mb) in enumerate(blocks):
    y = 104 + i * 38
    w = 66 * mb
    c.rect(540, y, w, 28, rx=5, fill=GOLD, stroke=GOLD, sw=1, opacity=0.85 if i == 2 or i > 2 else 0.45)
    c.text(548, y + 19, label, size=12, fill='#ffffff', font='mono', weight=700)
    c.text(540 + w + 10, y + 19, '%s  %.1f MB' % (o, mb), size=12, cls='f-mute', font='mono')
# the newest pointer names grass v3 in the store
x, y = pos['20d52a5']
c.arrow(x + 52, y + 73, 536, 118 + 2 * 38, cls='s-mute', sw=1.5, dash='4 4')
c.text(40, 272, 'The oid in each pointer names one file in the LFS store.', size=12.5, cls='f-mute')

# bottom: working folder
c.box(20, 336, 860, 120, title='Your working folder', colour=BLUE, size=13)
files = [('player.gd', '61 B', 'plain Git'), ('grass.png', '3.0 MB', 'v3 from LFS'), ('sky.png', '2.0 MB', 'from LFS'), ('jump.wav', '1.0 MB', 'from LFS')]
for i, (f, s, note) in enumerate(files):
    x = 44 + i * 206
    c.rect(x, 386, 186, 50, rx=8, cls='f-paper s-rule')
    c.text(x + 12, 407, f, size=13, font='mono')
    c.text(x + 12, 426, s + ('  ·  ' + note if note else ''), size=12, cls='f-mute')
c.arrow(700, 306, 700, 382, stroke=GOLD, sw=2.5)
c.text(688, 362, 'clone and checkout download only the versions they need', size=12, cls='f-mute', anchor='end')
c.text(20, 486, 'git push uploads new big files to the LFS store; Git itself only ever sees the pointers.', size=13, cls='f-mute')
c.save('w8-lfs')
