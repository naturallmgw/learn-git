from lib import *
c = Canvas(880, 350)
c.text(20, 28, 'Three areas, and the commands that move work between them', size=17, font='hd')
W, H, Y = 200, 140, 95
xs = [20, 350, 680]
titles = [('Working tree', 'the files in your folder', ORANGE), ('Staging area', 'the next commit, packed', BLUE), ('Repository', 'commits saved in .git', GREEN)]
for x, (t, sub, col) in zip(xs, titles):
    c.box(x, Y, W, H, title=t, body=[sub], colour=col, size=13)
c.lines(34, Y + 86, ['README.md  edited', 'ideas.md   new'], size=12, font='mono')
c.lines(364, Y + 86, ['README.md  staged'], size=12, font='mono')
c.rail(730, Y + 96, [('c1', 0, 0, [], GREEN), ('c2', 1, 0, ['c1'], GREEN), ('c3', 2, 0, ['c2'], GREEN)], dx=48, ids=False)
# forward arrows
c.arrow(224, Y + 42, 346, Y + 42, stroke=BLUE, sw=2.5)
c.text(285, Y + 32, 'git add', size=13, font='mono', anchor='middle')
c.arrow(554, Y + 42, 676, Y + 42, stroke=GREEN, sw=2.5)
c.text(615, Y + 32, 'git commit', size=13, font='mono', anchor='middle')
# back arrows
c.arrow(346, Y + 100, 224, Y + 100, cls='s-mute', sw=2)
c.arrow(676, Y + 100, 554, Y + 100, cls='s-mute', sw=2)
c.lines(285, Y + 162, ['git restore', '(throw away edits)'], size=12, font='mono', cls='f-mute', anchor='middle')
c.lines(615, Y + 162, ['git restore --staged', '(unstage)'], size=12, font='mono', cls='f-mute', anchor='middle')
# git commit -a, over the top
c.arrow(120, Y - 2, 780, Y - 2, stroke=GREEN, sw=2, dash='5 4', curve=-0.075, label=None)
c.text(450, 58, 'git commit -a  (tracked files only: add and commit in one go)', size=12, font='mono', anchor='middle', fill=GREEN)
# diff brackets
yb = 296
c.path('M120 %g v8 H442 v-8' % yb, cls='s-mute', sw=1.5)
c.text(281, yb + 30, 'git diff', size=13, font='mono', anchor='middle')
c.path('M458 %g v8 H780 v-8' % yb, cls='s-mute', sw=1.5)
c.text(619, yb + 30, 'git diff --staged', size=13, font='mono', anchor='middle')
c.save('a5-areas')
