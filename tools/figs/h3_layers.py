from lib import *
c = Canvas(900, 470)
H = LINE['h']
c.text(20, 32, 'One line, four commits deep', size=17, font='hd')
c.text(20, 54, 'Line 4 of app/timetable.py today:  MAX_PERIODS\u00a0\u00a0\u00a0\u00a0= 7.  Newest commit at the top.', size=13, cls='f-mute')

rows = [
    ('Apr 15', 'Sam', 'Move the code into app/', 'timetable.py  →  app/timetable.py', 'rename', GREY,
     'blame follows the rename by itself'),
    ('Mar 3', 'Sam', 'Reformat: four-space indents, aligned constants', 'MAX_PERIODS = 7  →  MAX_PERIODS\u00a0\u00a0\u00a0\u00a0= 7', 'spaces only', ORANGE,
     'plain blame stops here: a dead end'),
    ('Feb 20', 'Nadia', 'Limit the day to seven periods', 'MAX_PERIODS = 8  →  MAX_PERIODS = 7', 'the real change', GREEN,
     'blame -w (or --ignore-rev) stops here'),
    ('Jan 5', 'Mitu Akter', 'Start the timetable', 'MAX_PERIODS = 8', 'line born', BLUE,
     'git log -L shows every layer at once'),
]
x0, y0, rh = 40, 84, 90
c.line(x0 + 14, y0 + 20, x0 + 14, y0 + 3 * rh + 20, stroke=H, sw=7)
for i, (date, who, msg, change, kind, col, note) in enumerate(rows):
    y = y0 + i * rh
    c.station(x0 + 14, y + 20, H)
    c.rect(x0 + 40, y, 520, 70, rx=10, cls='f-paper s-rule')
    c.rect(x0 + 40, y, 6, 70, rx=3, fill=col, stroke=col, sw=1)
    c.text(x0 + 58, y + 22, date + ' · ' + who, size=12, cls='f-mute')
    c.text(x0 + 58, y + 42, msg, size=14, font='hd')
    c.text(x0 + 58, y + 61, change, size=12.5, font='mono')
    pw = len(kind) * 11 * 0.62 + 14
    c.pill(x0 + 560 - 12 - pw / 2, y + 26, kind, col, size=11)
    c.text(x0 + 580, y + 40, note, size=13, cls='f-ink' if i in (1, 2) else 'f-mute')
c.text(20, 452, 'Each blame option lets Git look one layer deeper, past changes that did not really change the line.', size=13, cls='f-mute')
c.save('h3-layers')
