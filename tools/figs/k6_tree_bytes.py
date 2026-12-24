from lib import *
K = LINE['k']
c = Canvas(900, 400)
c.text(20, 30, 'One tree entry, byte by byte', size=17, font='hd')
segs = [('100644', 'mode', 'in ASCII', 80, GREY), ("' '", 'space', '', 44, GREY), ('dal.md', 'name', 'UTF-8', 90, GREEN),
        ('\\0', 'zero', 'byte', 44, GREY), ('cf f9 42 0c 8f 82 42 8d dc fe …', 'the id: 20 raw bytes', '(not 40 hex characters)', 330, BLUE)]
x = 20
for s, lab, lab2, w, colour in segs:
    c.rect(x, 50, w, 44, rx=4, cls='f-paper', stroke=colour, sw=2)
    c.text(x + w / 2, 78, s, size=13.5, font='mono', anchor='middle', weight=700)
    c.text(x + w / 2, 114, lab, size=12, cls='f-mute', anchor='middle')
    if lab2: c.text(x + w / 2, 130, lab2, size=12, cls='f-mute', anchor='middle')
    x += w + 4
c.text(x + 8, 78, '… next entry', size=12.5, cls='f-mute')
c.text(20, 162, 'Folders use mode 40000 (no leading zero) and the id of their own tree. Entries follow each other with nothing between.', size=12.5, cls='f-mute')

c.text(20, 202, 'The sort order Git expects', size=15, font='hd')
rows = [('100644', 'README.md', '"R" is byte 82, before every lower-case letter'),
        ('100644', 'dal.md', ''),
        ('100644', 'desserts.md', '"." is byte 46'),
        ('40000', 'desserts', 'a folder: compared as "desserts/", and "/" is byte 47'),
        ('100644', 'desserts2.md', '"2" is byte 50')]
for i, (m, n, note) in enumerate(rows):
    y = 232 + i * 30
    fold = m == '40000'
    c.rect(20, y - 19, 420, 26, rx=5, cls='f-panel' if fold else 'f-paper', stroke=K if fold else None, sw=1.5)
    c.text(32, y, m, size=13, font='mono', cls='f-mute')
    c.text(110, y, n + ('/' if fold else ''), size=13, font='mono', weight=700)
    if note: c.text(456, y, note, size=12, cls='f-mute')
c.text(20, 388, 'Same files, same order, same bytes: that is why two identical folders always get the same tree id.', size=12.5, cls='f-mute')
c.save('k6-tree-bytes')
