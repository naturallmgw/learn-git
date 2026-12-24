from lib import *
c = Canvas(900, 400)
S = LINE['s']
c.text(20, 30, 'Exam Countdown, from first commit to version 1.0.0', size=17, font='hd')
phases = [(40, 205, 'Day 1: set up'), (205, 300, 'protect'), (300, 370, 'plan'), (370, 720, 'build, review, CI'), (720, 890, 'release')]
for x0, x1, t in phases:
    c.rect(x0 + 2, 46, x1 - x0 - 4, 24, rx=6, cls='f-panel s-rule')
    c.text((x0 + x1) / 2, 63, t, size=12, cls='f-ink', anchor='middle', weight=700)
y = 205
xs = {'init': 60, 'feat': 112, 'ci': 180, 'r1': 290, 'r6': 410, 'r7': 510, 'r8': 635, 'r9': 715, 'r10': 785}
c.path('M%g %g H%g' % (xs['init'], y, 810), stroke=S, sw=7)
labels = {'init': ('Initial', 'commit'), 'feat': ('count', 'days'), 'ci': ('CI, Pages,', 'rules'), 'r1': ('#1', 'docs'),
          'r6': ('#6', 'today'), 'r7': ('#7', 'soonest'), 'r8': ('#8', 'remember'), 'r9': ('#9', 'docs'), 'r10': ('#10', 'release')}
below = {'r6', 'r8'}  # stations whose labels would collide with a lower branch: put them above
def branch(x0, x1, yb, col, name, pts, ghost=False):
    c.path('M%g %g L%g %g H%g L%g %g' % (x0, y, x0 + 28, yb, x1 - 28, x1, y), stroke=col, sw=5)
    for px in pts:
        c.station(px, yb, col, r=6)
    c.text((x0 + x1) / 2, yb + (-14 if yb < y else 26), name, size=11, cls='f-mute', anchor='middle', font='mono')
branch(xs['ci'], xs['r1'], 150, BLUE, 'fix-readme', [250])
branch(xs['r1'], xs['r6'], 150, ORANGE, '3-today-tomorrow', [350])
branch(xs['r6'], xs['r7'], 290, PINK, '2-soonest-first', [450, 475])
branch(xs['r7'], xs['r8'], 150, PURPLE, '4-remember', [572])
branch(xs['r8'], xs['r9'], 290, TEAL, '5-docs', [675])
branch(xs['r9'], xs['r10'], 150, GREEN, 'release-1.0.0', [750])
# Mitu's branch really started at #1: drawn faded, then rebased onto #6
c.path('M%g %g L%g %g H%g' % (xs['r1'], y, xs['r1'] + 28, 290, 385), stroke=PINK, sw=5, dash='2 7', opacity=0.6)
c.text(350, 316, 'before the rebase', size=10.5, cls='f-mute', anchor='middle')
left = {'r1', 'r6', 'r8'}
right = {'r7', 'r9'}
for k, x in xs.items():
    c.station(x, y, S, r=8)
    a, b = labels[k]
    if k in left: tx, an = x - 4, 'end'
    elif k in right: tx, an = x + 4, 'start'
    else: tx, an = x, 'middle'
    c.text(tx, y + 28, a, size=11.5, cls='f-ink', anchor=an, weight=700)
    c.text(tx, y + 43, b, size=11, cls='f-mute', anchor=an)
c.pill(xs['r10'], y - 14, '⚑ v1.0.0', GREY, filled=False, size=11)
c.line(215, 160, 215, 250, cls='s-mute', sw=2, dash='4 4')
c.text(215, 266, 'ruleset on:', size=11, cls='f-mute', anchor='middle')
c.text(215, 280, 'PRs only', size=11, cls='f-mute', anchor='middle')
c.text(xs['r7'], 340, 'Nadia suggests a change', size=10.5, cls='f-mute', anchor='middle')
c.text(xs['r7'], 353, 'in review; it is committed', size=10.5, cls='f-mute', anchor='middle')
c.arrow(805, y - 8, 845, 145, cls='s-mute', sw=2)
c.text(855, 118, 'GitHub', size=12, cls='f-ink', anchor='middle', weight=700)
c.text(855, 132, 'Release', size=12, cls='f-ink', anchor='middle', weight=700)
c.arrow(805, y + 8, 845, 272, cls='s-mute', sw=2)
c.text(855, 292, 'Pages', size=12, cls='f-ink', anchor='middle', weight=700)
c.text(855, 306, 'site', size=12, cls='f-ink', anchor='middle', weight=700)
c.text(20, 388, 'Every branch reaches main through a pull request with a review and a green test check, and is squash-merged into one commit.', size=11.5, cls='f-mute')
c.save('s6-journey')
