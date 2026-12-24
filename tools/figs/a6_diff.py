from lib import *
c = Canvas(880, 425)
c.text(20, 28, 'How to read a unified diff', size=17, font='hd')
rows = [
    ('diff --git a/dal.md b/dal.md', None, 'the file being compared (a = before, b = after)'),
    ('index 06d12bc..f14cd32 100644', None, 'ids of the two versions, and the file mode'),
    ('--- a/dal.md', RED, 'lines marked - come from the old version'),
    ('+++ b/dal.md', GREEN, 'lines marked + come from the new version'),
    ('@@ -1,5 +1,6 @@', BLUE, 'a hunk: 5 old lines from line 1, 6 new lines from line 1'),
    (' # Dal', None, 'a space in front: context, unchanged'),
    ('-Serves 2.', RED, 'removed'),
    ('+Serves 4.', GREEN, 'added (a changed line is a - and a +)'),
    (' ', None, None),
    ('-1. Rinse the lentills.', RED, None),
    ('+1. Rinse the lentils.', GREEN, None),
    ('+   Soak them for an hour first.', GREEN, 'a new line, with nothing removed'),
    (' 2. Boil with water and turmeric.', None, None),
]
x, y0, lh = 20, 64, 27
c.rect(x, y0 - 20, 420, lh * len(rows) + 16, rx=10, cls='f-paper s-rule')
for i, (code, col, note) in enumerate(rows):
    y = y0 + i * lh
    if col in (RED, GREEN):
        c.rect(x + 4, y - 17, 412, lh - 3, rx=4, fill=col, stroke=col, sw=0.1, opacity=0.14)
    if col:
        c.text(x + 14, y, code.replace(' ', '\u00a0'), size=13, font='mono', fill=col, weight=700 if col == BLUE else None)
    else:
        c.text(x + 14, y, code.replace(' ', '\u00a0'), size=13, font='mono', cls='f-ink')
    if note:
        c.line(x + 428, y - 5, x + 456, y - 5, cls='s-rule', sw=1.5)
        c.text(x + 464, y, note, size=12.5, cls='f-mute')
c.save('a6-diff')
