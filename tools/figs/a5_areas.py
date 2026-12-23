from lib import *
c = Canvas(880, 380)
c.text(20, 30, 'Three areas, and the commands that move work between them', size=17, font='hd')
W, H, Y = 210, 130, 80
xs = [20, 335, 650]
titles = [('Working tree', 'the files in your folder', ORANGE), ('Staging area', 'the next commit, being packed', BLUE), ('Repository', 'commits in .git', GREEN)]
for x, (t, sub, col) in zip(xs, titles):
    c.box(x, Y, W, H, title=t, body=[sub], colour=col, size=13)
c.lines(34, Y + 84, ['README.md (edited)', 'ideas.md (new)'], size=12, font='mono')
c.lines(349, Y + 84, ['README.md (staged)'], size=12, font='mono')
c.rail(700, Y + 92, [('c1', 0, 0, [], GREEN), ('c2', 1, 0, ['c1'], GREEN)], dx=60, ids=False)
# forward arrows
c.arrow(236, Y + 40, 329, Y + 40, stroke=BLUE, sw=2.5)
c.text(282, Y + 30, 'git add', size=13, font='mono', anchor='middle')
c.arrow(551, Y + 40, 644, Y + 40, stroke=GREEN, sw=2.5)
c.text(597, Y + 30, 'git commit', size=13, font='mono', anchor='middle')
# back arrows
c.arrow(329, Y + 105, 236, Y + 105, cls='s-mute', sw=2)
c.lines(236, Y + 158, ['git restore --staged', '(unstage)'], size=12, font='mono', cls='f-mute')
c.arrow(644, Y + 105, 551, Y + 105, cls='s-mute', sw=2)
c.lines(470, Y + 158, ['git restore <file>  (throw away edits in the working', 'tree: the staged version comes back)'], size=12, font='mono', cls='f-mute')
# diff brackets
yb = 318
c.path('M%g %g v8 H%g v-8' % (125, yb, 430), cls='s-mute', sw=1.5)
c.text(277, yb + 28, 'git diff', size=13, font='mono', anchor='middle')
c.path('M%g %g v8 H%g v-8' % (450, yb, 755), cls='s-mute', sw=1.5)
c.text(600, yb + 28, 'git diff --staged', size=13, font='mono', anchor='middle')
c.text(20, 238, 'git commit -a', size=13, font='mono', fill=GREEN)
c.text(20, 256, 'stages every tracked file,', size=12, cls='f-mute')
c.text(20, 272, 'then commits', size=12, cls='f-mute')
c.save('a5-areas')
