from lib import *
c = Canvas(860, 380)
R = LINE['u']
c.text(20, 30, 'Two ways to undo commit C', size=17, font='hd')
c.text(20, 70, 'git reset --hard HEAD~1', size=15, font='mono', cls='f-ink', weight=700)
c.text(20, 90, 'rewrites history: C leaves main', size=13, cls='f-mute')
c.rail(330, 90, [
    ('A', 0, 0, [], R, 'Add bus'),
    ('B', 1, 0, ['A'], R, 'Add train'),
    ('C', 2, 0, ['B'], R, 'Bad change', True),
], branches=[('main', 'B', R)], head='main', dx=130)
c.text(640, 84, 'push: rejected unless', size=13, cls='f-mute')
c.text(640, 101, 'you force it', size=13, cls='f-mute')
c.line(20, 170, 840, 170, cls='s-rule', sw=1)
c.text(20, 230, 'git revert HEAD', size=15, font='mono', cls='f-ink', weight=700)
c.text(20, 250, 'adds to history: C stays,', size=13, cls='f-mute')
c.text(20, 267, 'a new commit undoes it', size=13, cls='f-mute')
c.rail(330, 250, [
    ('A', 0, 0, [], R, 'Add bus'),
    ('B', 1, 0, ['A'], R, 'Add train'),
    ('C', 2, 0, ['B'], R, 'Bad change'),
    ("C'", 3, 0, ['C'], GREEN, 'Revert "Bad change"'),
], branches=[('main', "C'", GREEN)], head='main', dx=130)
c.text(330, 340, "C' holds the opposite of C's changes, so the files end up as they were at B.", size=13, cls='f-mute')
c.text(330, 360, 'push: an ordinary fast-forward; teammates just pull.', size=13, cls='f-mute')
c.save('u3-revert-vs-reset')
