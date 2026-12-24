from lib import *
c = Canvas(880, 365)
c.text(20, 30, 'Three common open source licences, in one line each', size=17, font='hd')
cols = [('MIT', GREEN, 'short and permissive'), ('Apache-2.0', BLUE, 'permissive, with patents'), ('GPL-3.0', PURPLE, 'copyleft: share alike')]
rows = [('Use it, even in paid products', 'yyy'), ('Change it and share it', 'yyy'), ('Keep the copyright and licence notice', 'yyy'),
        ('Says you get a patent licence', 'nyy'), ('Mark the files you changed', 'nyy'),
        ('Give out changed copies? Share their source, same licence', 'nny')]
x0, y0 = 360, 70
for j, (name, col, sub) in enumerate(cols):
    x = x0 + j * 170
    c.rect(x, y0 - 22, 150, 50, rx=8, fill=col, stroke=col, sw=1)
    c.text(x + 75, y0, name, size=15, fill='#ffffff', anchor='middle', weight=700)
    c.text(x + 75, y0 + 18, sub, size=11, fill='#ffffff', anchor='middle')
for i, (lab, v) in enumerate(rows):
    y = y0 + 62 + i * 36
    c.line(20, y - 22, 860, y - 22, cls='s-rule', sw=1)
    c.text(24, y, lab, size=13)
    for j, ch in enumerate(v):
        x = x0 + j * 170 + 75
        if ch == 'y':
            c.text(x, y + 1, '✓', size=18, anchor='middle', fill=cols[j][1], weight=700)
        else:
            c.text(x, y, '–', size=16, anchor='middle', cls='f-mute')
c.text(20, 352, 'Every one of them also says: no warranty. Without any licence, nobody else may legally reuse your code.', size=12.5, cls='f-mute')
c.save('w6-licences')
