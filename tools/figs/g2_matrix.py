from lib import *
c = Canvas(900, 380)
G = LINE['g']
c.text(20, 30, 'One push, three jobs: a matrix build', size=17, font='hd')
# the pull request
c.box(20, 60, 200, 120, title='Pull request #1', colour=G, size=12, body=['add-ci → main', '', 'new commit pushed'])
c.rail(70, 160, [('p1', 0, 0, [], G, ''), ('p2', 1, 0, ['p1'], G, '')], ids=False, dx=60)
# matrix definition
c.rect(20, 200, 200, 120, rx=8, cls='f-panel s-rule')
c.lines(34, 224, ['strategy:', '\u00a0\u00a0matrix:', '\u00a0\u00a0\u00a0\u00a0node-version:', '\u00a0\u00a0\u00a0\u00a0\u00a0\u00a0[22, 24, 26]'], size=12, font='mono', cls='f-ink', gap=17)
c.text(34, 308, 'one job per value', size=11, cls='f-mute')
# jobs
ys = [60, 160, 260]
for v, y in zip([22, 24, 26], ys):
    c.arrow(224, 140, 286, y + 40, stroke=G, sw=2)
    c.rect(290, y, 280, 84, rx=8, cls='f-paper s-rule')
    c.text(304, y + 22, 'test (%d)' % v, size=14, font='hd')
    c.text(304, y + 42, 'runner with Node.js %d' % v, size=11, cls='f-mute')
    c.text(304, y + 64, 'checkout · setup-node · npm ci · npm test', size=10.5, font='mono', cls='f-mute')
    c.text(556, y + 24, '✓', size=18, fill=GREEN, anchor='end', weight=700)
    c.arrow(572, y + 42, 626, 200, cls='s-mute', sw=1.6)
# checks box
c.box(630, 100, 250, 200, title='Checks on the PR', colour=GREEN, size=12)
for i, v in enumerate([22, 24, 26]):
    c.text(646, 160 + i * 24, '✓', size=14, fill=GREEN, weight=700)
    c.text(666, 160 + i * 24, 'CI / test (%d)' % v, size=12, font='mono', cls='f-ink')
c.text(646, 238, 'All checks have passed', size=12, cls='f-mute')
c.rect(646, 252, 140, 30, rx=6, fill=GREEN, stroke=GREEN)
c.text(716, 272, 'Merge pull request', size=11.5, fill='#ffffff', anchor='middle', weight=700)
c.text(20, 360, 'The three jobs run at once on separate runners. Each reports its own check, and required checks must all pass before merging.', size=12.5, cls='f-mute')
c.save('g2-matrix')
