from lib import *
c = Canvas(880, 330)
T = LINE['w']
c.text(20, 30, 'A protected main: one way in', size=17, font='hd')
# main line
c.rail(560, 200, [('a1', 0, 0, [], GREEN, ''), ('a2', 1, 0, ['a1'], GREEN, ''), ('a3', 2, 0, ['a2'], GREEN, '')],
       branches=[('main', 'a3', GREEN)], ids=False, dx=110)
# gate
c.rect(470, 120, 46, 160, rx=8, fill=T, opacity=0.18)
c.rect(470, 120, 46, 160, rx=8, cls='f-paper', stroke=T, sw=2.5)
c.text(493, 146, 'rules', size=12, anchor='middle', fill=T, weight=700)
for i, t in enumerate(['reviews', 'checks', 'threads']):
    c.text(493, 178 + i * 22, '✓', size=15, anchor='middle', fill=GREEN, weight=700)
# allowed path: pull request
c.box(40, 160, 300, 80, title='Pull request (feature → main)', body=['approved, checks green, threads resolved'], colour=GREEN, size=12)
c.arrow(342, 200, 466, 200, stroke=GREEN, sw=3, label='merge button')
# refused
rows = [('git push origin main', 74), ('git push --force', 112), ('git push --delete main', 270)]
for t, y in rows:
    c.text(40, y, t, size=13, font='mono', cls='f-ink')
    c.path('M%g %g L460 %g' % (40 + len(t) * 8.2 + 10, y - 4, 140 if y < 200 else 262), stroke=RED, sw=2.5, dash='5 5')
    c.text(452, (140 if y < 200 else 262) + 4, '✕', size=18, anchor='end', fill=RED, weight=700)
c.text(20, 316, 'Direct, force and delete pushes to main are refused by GitHub; changes arrive only through pull requests that pass the rules.', size=13, cls='f-mute')
c.save('w4-guard')
