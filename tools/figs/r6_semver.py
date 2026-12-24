from lib import *
c = Canvas(820, 250)
c.text(20, 30, 'Semantic versioning: MAJOR.MINOR.PATCH', size=17, font='hd')
parts = [('2', 'MAJOR', RED, ['Breaking change: code or saves', 'that worked with 1.x may not', 'work any more.']),
         ('4', 'MINOR', BLUE, ['New feature, nothing breaks.', 'Resets PATCH to 0.']),
         ('1', 'PATCH', GREEN, ['Bug fix only, nothing new,', 'nothing breaks.'])]
x0 = 60
c.text(x0 - 30, 120, 'v', size=56, cls='f-mute', font='mono', weight=700)
for i, (n, name, col, words) in enumerate(parts):
    x = x0 + i * 250
    c.text(x + 20, 120, n, size=56, fill=col, font='mono', weight=700)
    if i < 2:
        c.text(x + 62, 120, '.', size=56, cls='f-mute', font='mono', weight=700)
    c.text(x + 20, 150, name, size=14, fill=col, weight=700)
    c.lines(x + 20, 175, words, size=12, cls='f-mute')
c.text(20, 238, 'From 2.4.1: a fix gives 2.4.2, a new feature 2.5.0, a breaking change 3.0.0.', size=13, cls='f-ink')
c.save('r6-semver')
