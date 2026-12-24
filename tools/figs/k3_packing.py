from lib import *
K = LINE['k']
c = Canvas(880, 450)
c.text(20, 30, 'Before: loose objects', size=16, font='hd')
c.text(20, 52, 'one zlib file per object in .git/objects/', size=13, cls='f-mute')
# a stack of loose files, each a whole copy
for i in range(6):
    y = 72 + i * 52
    c.rect(20, y, 300, 42, rx=6, cls='f-paper s-rule')
    c.rect(20, y, 8, 42, rx=3, fill=K)
    c.text(40, y + 18, 'objects/%s/…' % ['fc', 'b7', 'dc', '71', 'a9', '2b'][i], size=12, font='mono')
    c.text(40, y + 34, 'timetable.txt, version %d: whole file' % (13 - i), size=12, cls='f-mute')
    c.text(310, y + 26, '~1 KB', size=12, anchor='end', font='mono')
c.text(170, 395, '… and 7 more whole copies', size=13, cls='f-mute', anchor='middle')
c.text(170, 425, '52 files, 208 KiB on disk', size=14, anchor='middle', weight=700)

c.arrow(340, 220, 420, 220, label='git gc', stroke=K, sw=3)

x0 = 440
c.text(x0, 30, 'After: one packfile', size=16, font='hd')
c.text(x0, 52, 'pack-….pack holds the objects, pack-….idx finds them', size=13, cls='f-mute')
c.rect(x0, 72, 420, 300, rx=10, cls='f-panel s-rule')
# whole base
c.rect(x0 + 20, 92, 180, 52, rx=6, fill=K, stroke=K)
c.text(x0 + 110, 113, 'one version, whole', size=13, fill='#ffffff', anchor='middle', weight=700)
c.text(x0 + 110, 132, '8755 → 1011 bytes', size=12, fill='#ffffff', anchor='middle', font='mono')
# chain of deltas
labels = [('Δ 33 B', 'depth 1'), ('Δ 28 B', 'depth 2'), ('Δ 47 B', 'depth 3'), ('Δ 27 B', 'depth 4')]
yy = 170
prev = (x0 + 110, 144)
for i, (a, b) in enumerate(labels):
    bx = x0 + 40 + i * 92
    c.rect(bx, yy + i * 0, 80, 44, rx=6, cls='f-paper', stroke=K, sw=2)
    c.text(bx + 40, yy + 19, a, size=12, anchor='middle', font='mono', weight=700)
    c.text(bx + 40, yy + 35, b, size=11, cls='f-mute', anchor='middle')
    if i == 0:
        c.arrow(bx + 40, yy, x0 + 90, 146, stroke=K, sw=2, head=7)
    else:
        c.arrow(bx, yy + 22, bx - 12, yy + 22, stroke=K, sw=2, head=7)
c.text(x0 + 20, 245, 'A delta says: take the base, change these bytes.', size=12, cls='f-mute')
c.text(x0 + 20, 263, 'Chains can be long (here up to 9; pack.depth caps them).', size=12, cls='f-mute')
# idx
c.rect(x0 + 20, 285, 380, 70, rx=6, cls='f-paper s-rule')
c.text(x0 + 34, 306, '.idx: sorted ids → offsets in the .pack', size=13, weight=700)
c.text(x0 + 34, 326, '71a671e…  3173', size=12, font='mono', cls='f-mute')
c.text(x0 + 34, 343, 'dcdcda1…  2162', size=12, font='mono', cls='f-mute')
c.text(x0 + 230, 335, 'jump straight to it', size=12, cls='f-mute')
c.text(x0 + 210, 400, '52 objects in 1 pack, about 7 KiB', size=14, anchor='middle', weight=700)
c.text(x0 + 210, 425, 'whole snapshots, stored as small changes', size=13, anchor='middle', cls='f-mute')
c.save('k3-packing')
