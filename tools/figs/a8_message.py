from lib import *
c = Canvas(880, 350)
c.text(20, 28, 'The parts of a good commit message', size=17, font='hd')
lines = [
    ('Fix wrong evening times on route 5', 'subj'),
    ('', None),
    ('The timetable stored evening departures in', 'body'),
    ('12-hour form without AM or PM, so the 9:00 PM', 'body'),
    ('bus showed as 9:00 and riders came twelve', 'body'),
    ('hours early. Store every time as 24-hour and', 'body'),
    ('convert only when showing it.', 'body'),
    ('', None),
    ('Fixes #12', 'trailer'),
    ('Co-authored-by: Sam <sam@example.com>', 'trailer'),
]
x0, y0, lh = 20, 70, 27
c.rect(x0, y0 - 24, 470, lh * len(lines) + 18, rx=10, cls='f-paper s-rule')
cols = {'subj': GREEN, 'body': None, 'trailer': BLUE}
for i, (t, k) in enumerate(lines):
    y = y0 + i * lh
    if k == 'subj':
        c.text(x0 + 14, y, t, size=13, font='mono', fill=GREEN, weight=700)
    elif k == 'trailer':
        c.text(x0 + 14, y, t, size=13, font='mono', fill=BLUE)
    elif t:
        c.text(x0 + 14, y, t, size=13, font='mono', cls='f-ink')
    else:
        c.text(x0 + 14, y, '(blank line)', size=11, cls='f-mute', italic=True)
def note(i0, i1, title, rows, col):
    ya, yb = y0 + i0 * lh - 16, y0 + i1 * lh + 4
    c.path('M502 %g h8 V%g h-8' % (ya, yb), stroke=col or GREY, sw=2)
    ym = (ya + yb) / 2
    c.text(522, ym - 8 + (0 if rows else 6), title, size=14, font='hd', fill=col) if col else c.text(522, ym - 8 + (0 if rows else 6), title, size=14, font='hd')
    for j, r in enumerate(rows):
        c.text(522, ym + 10 + j * 17, r, size=12, cls='f-mute')
note(0, 0, 'Subject', ['about 50 characters, imperative,', 'capital first letter, no full stop'], GREEN)

note(2, 6, 'Body: why, not how', ['what was wrong, why this fixes it;', 'wrap lines at about 72 characters'], None)
note(8, 9, 'Trailers', ['close an issue, credit a co-author'], BLUE)
c.save('a8-message')
