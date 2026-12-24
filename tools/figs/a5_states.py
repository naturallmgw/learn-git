from lib import *
c = Canvas(880, 300)
c.text(20, 28, 'The life of a file', size=17, font='hd')
states = [('Untracked', 'Git has never been told', GREY), ('Staged', 'goes in the next commit', BLUE), ('Unmodified', 'same as the last commit', GREEN), ('Modified', 'changed, not staged', ORANGE)]
xs = [20, 245, 470, 695]
Y = 120
for x, (t, s, col) in zip(xs, states):
    c.rect(x, Y, 165, 64, rx=12, cls='f-paper', stroke=col, sw=2.5)
    c.text(x + 82.5, Y + 27, t, size=15, font='hd', anchor='middle')
    c.text(x + 82.5, Y + 48, s, size=12, cls='f-mute', anchor='middle')
my = Y + 32
for x0, lab, col in [(185, 'add', BLUE), (410, 'commit', GREEN), (635, 'edit', ORANGE)]:
    c.arrow(x0 + 2, my, x0 + 58, my, stroke=col, sw=2.5)
    c.text(x0 + 30, my - 9, lab, size=12, font='mono', anchor='middle')
# modified -> staged, curve below
c.path('M777 %g C777 252, 327 252, 327 %g' % (Y + 66, Y + 70), stroke=BLUE, sw=2.5)
c.raw('<path d="M327 %g L321 %g L333 %g z" fill="%s"/>' % (Y + 65, Y + 77, Y + 77, BLUE))
c.text(552, 256, 'git add again: stage the new version', size=12, font='mono', anchor='middle')
# unmodified -> untracked, curve above
c.path('M552 %g C552 58, 102 58, 102 %g' % (Y - 2, Y - 6), cls='s-mute', sw=1.8, dash='5 4')
c.raw('<path d="M102 %g L96 %g L108 %g z" class="f-mute"/>' % (Y - 1, Y - 13, Y - 13))
c.text(327, 64, 'git rm --cached: stop tracking, keep the file', size=12, font='mono', anchor='middle', cls='f-mute')
c.save('a5-states')
