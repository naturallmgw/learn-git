from lib import *
c = Canvas(900, 330)
c.text(20, 30, 'One project, three layouts of the same items', size=17, font='hd')
items = [('#12 Crash on empty list', 'Done', PURPLE), ('#14 Exam dates', 'In Progress', GOLD), ('#15 Dark mode', 'Todo', GREY), ('Draft: share link', 'Todo', GREY)]

# table
x, y, w = 20, 55, 280
c.box(x, y, w, 250, title='Table', colour=LINE['w'], size=13)
c.text(x + 14, y + 62, 'Title', size=11, cls='f-mute', weight=700)
c.text(x + 190, y + 62, 'Status', size=11, cls='f-mute', weight=700)
for i, (t, s, col) in enumerate(items):
    yy = y + 88 + i * 34
    c.line(x + 10, yy - 20, x + w - 10, yy - 20, cls='s-rule', sw=1)
    c.text(x + 14, yy, t, size=11.5)
    c.text(x + 190, yy, s, size=11.5, fill=col, weight=700)
c.text(x + 14, y + 232, 'like a spreadsheet: sort, filter, group', size=11, cls='f-mute')

# board
x = 310
c.box(x, y, 300, 250, title='Board', colour=LINE['w'], size=13)
for j, (colname, col) in enumerate([('Todo', GREY), ('In Progress', GOLD), ('Done', PURPLE)]):
    cx = x + 12 + j * 96
    c.text(cx + 4, y + 62, colname, size=11, fill=col, weight=700)
    k = 0
    for t, s, cc in items:
        if s == colname:
            c.rect(cx, y + 74 + k * 52, 88, 44, rx=6, cls='f-panel s-rule', sw=1)
            words = t.split(' ', 1)
            short = {'#12': 'Empty list', '#14': 'Exam dates', '#15': 'Dark mode', 'Draft:': 'Share link'}[words[0]]
            c.text(cx + 6, y + 92 + k * 52, words[0], size=10.5, font='mono')
            c.text(cx + 6, y + 108 + k * 52, short, size=10.5)
            k += 1
c.text(x + 14, y + 232, 'columns from a field; drag cards across', size=11, cls='f-mute')

# roadmap
x = 620
c.box(x, y, 260, 250, title='Roadmap', colour=LINE['w'], size=13)
for k, lab in enumerate(['Jan', 'Feb', 'Mar']):
    c.text(x + 20 + k * 80, y + 62, lab, size=11, cls='f-mute', weight=700)
    c.line(x + 16 + k * 80, y + 70, x + 16 + k * 80, y + 210, cls='s-rule', sw=1, dash='3 4')
bars = [(0, 60, PURPLE, '#12'), (40, 110, GOLD, '#14'), (120, 110, GREY, '#15'), (170, 60, GREY, 'Draft')]
for i, (s, ln, col, lab) in enumerate(bars):
    by = y + 86 + i * 32
    c.rect(x + 16 + s, by, ln, 20, rx=6, fill=col, stroke=col, sw=1)
    c.text(x + 22 + s, by + 14, lab, size=11, fill='#ffffff', weight=700)
c.text(x + 14, y + 232, 'bars from start and end date fields', size=11, cls='f-mute')
c.save('w5-views')
