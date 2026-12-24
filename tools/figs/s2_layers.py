from lib import *
c = Canvas(900, 330)
S = LINE['s']
c.text(20, 32, 'Five chances to stop a key, from your folder to the provider', size=17, font='hd')
xs = [90, 270, 450, 630, 810]
y = 120
c.path('M%g %g H%g' % (xs[0], y, xs[3]), stroke=S, sw=7)
c.path('M%g %g H%g' % (xs[3], y, xs[4]), stroke=RED, sw=7, dash='2 7')
where = ['your folder', 'git commit', 'git push', 'on GitHub', 'too late']
title = ['.env + .gitignore', 'pre-commit scan', 'push protection', 'secret scanning', 'rotate the key']
body = [
    ['the key lives in a', 'file Git ignores, so', 'git add . skips it'],
    ['a hook (gitleaks or', 'your own) reads the', 'staged changes and', 'refuses the commit'],
    ['GitHub refuses a push', 'with a known token', 'format in it, before', 'anyone can see it'],
    ['the key got in:', 'GitHub alerts you, and', 'may tell the provider', 'for public repos'],
    ['revoke it, make a new', 'one, check the logs,', 'then clean history', '(line 4, station 5)'],
]
for i, x in enumerate(xs):
    col = RED if i == 4 else S
    c.station(x, y, col, r=10)
    c.text(x, y - 26, where[i], size=12.5, cls='f-mute', anchor='middle', font='mono')
    c.text(x, y + 40, title[i], size=14, cls='f-ink', anchor='middle', weight=700)
    for k, line in enumerate(body[i]):
        c.text(x, y + 62 + k * 18, line, size=12.5, cls='f-mute', anchor='middle')
c.rect(20, 268, 520, 46, rx=8, cls='f-panel s-rule')
c.text(34, 288, 'Layers 1 and 2 run on your computer: you set them up.', size=12.5, cls='f-ink')
c.text(34, 306, 'Layers 3 and 4 run on GitHub: turn them on in the repository.', size=12.5, cls='f-ink')
c.text(560, 288, 'Every layer misses something, so use', size=12.5, cls='f-mute')
c.text(560, 306, 'several. Only rotation undoes a leak.', size=12.5, cls='f-mute')
c.save('s2-layers')
