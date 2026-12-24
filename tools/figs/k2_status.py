from lib import *
c = Canvas(900, 360)
c.text(20, 30, 'git status: two comparisons and a search', size=17, font='hd')
cols = [('HEAD (last commit)', ORANGE, 20), ('index (staged)', BLUE, 320), ('working tree (disk)', GREEN, 620)]
rows = ['README.md', 'goals.md', 'shopping.md', 'ideas.md']
vals = [['3258639', '049a15a', '1829bea', '—'],
        ['3258639', '049a15a', '8f8c053', '—'],
        ['3258639', 'c9d412a', '7c2bd08', 'f3d4377']]
W = 260
for k, (title, colour, x) in enumerate(cols):
    c.box(x, 56, W, 180, title=title, colour=colour, size=13)
    for i, r in enumerate(rows):
        y = 112 + i * 30
        c.text(x + 14, y, r, size=13, font='mono')
        v = vals[k][i]
        diff = (k > 0 and v != vals[k - 1][i])
        c.text(x + W - 14, y, v, size=13, font='mono', anchor='end', fill=RED if diff else None, cls='f-mute' if not diff else 'f-ink', weight=700 if diff else None)
c.arrow(282, 150, 318, 150, cls='s-mute', sw=2.5)
c.arrow(318, 150, 282, 150, cls='s-mute', sw=2.5)
c.arrow(582, 150, 618, 150, cls='s-mute', sw=2.5)
c.arrow(618, 150, 582, 150, cls='s-mute', sw=2.5)
c.text(300, 262, '1st letter: HEAD vs index', size=13, anchor='middle', font='hd')
c.text(300, 280, 'git diff --cached', size=12, anchor='middle', cls='f-mute', font='mono')
c.text(600, 262, '2nd letter: index vs disk', size=13, anchor='middle', font='hd')
c.text(600, 280, 'git diff', size=12, anchor='middle', cls='f-mute', font='mono')
c.rect(20, 298, 860, 50, rx=8, cls='f-panel s-rule')
c.text(36, 328, '$ git status -s', size=13, font='mono', cls='f-mute')
c.text(200, 328, ' M goals.md', size=13.5, font='mono', weight=700)
c.text(360, 328, 'MM shopping.md', size=13.5, font='mono', weight=700)
c.text(560, 328, '?? ideas.md', size=13.5, font='mono', weight=700)
c.text(700, 328, '(not in the index)', size=12, cls='f-mute')
c.save('k2-status')
