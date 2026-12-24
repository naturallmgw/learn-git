from lib import *
# The real by-hand session of the lesson: 16 commits, v1.0 (commit 4) good, main (16) bad.
c = Canvas(900, 500)
P = LINE['h']
X0, DX = 105, 32
def x(n): return X0 + (n - 1) * DX
c.text(20, 30, 'Bisect halves the suspects at every step', size=17, font='hd')
c.text(20, 52, 'Mitu\'s calculator has 16 commits. v1.0 (commit 4) works; main (commit 16) is broken.', size=13, cls='f-mute')
for n in range(1, 17):
    c.text(x(n), 86, str(n), size=11, cls='f-mute', anchor='middle', font='mono')
steps = [
    ('start', (5, 16), None, None, ['good v1.0, bad main:', '12 suspects, commits 5 to 16']),
    ('step 1', (5, 16), 10, 'skip', ['commit 10 will not even run:', 'git bisect skip']),
    ('step 2', (5, 16), 13, 'bad', ['commit 13 prints 2: bad.', 'The culprit is 13 or earlier']),
    ('step 3', (5, 13), 8, 'good', ['commit 8 prints 1001: good.', 'The culprit comes after 8']),
    ('step 4', (9, 13), 11, 'good', ['commit 11 prints 1001: good.', 'Only commit 12 is left to test']),
    ('step 5', (12, 13), 12, 'bad', ['commit 12 prints 2: bad.', 'It is the first bad commit']),
]
COL = {'good': GREEN, 'bad': RED, 'skip': GOLD}
known_good, known_bad, skipped = {4}, {16}, set()
y = 118
for label, (lo, hi), t, res, note in steps:
    c.text(20, y + 5, label, size=13, font='hd')
    c.path('M%g %g H%g' % (x(1), y, x(16)), stroke=GREY, sw=4, opacity=0.35)
    c.path('M%g %g H%g' % (x(lo), y, x(hi)), stroke=P, sw=7)
    if res == 'good': known_good.add(t)
    if res == 'bad': known_bad.add(t)
    if res == 'skip': skipped.add(t)
    for n in range(1, 17):
        if n in known_good and n <= 4 or (n in known_good and n == t): col = GREEN
        elif n in known_good: col = GREEN
        elif n in known_bad: col = RED
        elif n in skipped: col = GOLD
        elif lo <= n <= hi: col = P
        else: col = GREY
        c.station(x(n), y, col, r=6, head=(n == t))
    if t:
        c.text(x(t), y + 30, res, size=12, anchor='middle', fill=COL[res], weight=700)
    c.lines(625, y - 2, note, size=12.5, gap=17, cls='f-mute')
    y += 62
# key
ky = y - 8
for i, (lab, col) in enumerate([('a suspect', P), ('good', GREEN), ('bad', RED), ('skipped', GOLD), ('ruled out', GREY)]):
    kx = 105 + i * 130
    c.station(kx, ky, col, r=6)
    c.text(kx + 16, ky + 5, lab, size=12.5, cls='f-mute')
c.text(20, ky + 5, 'key', size=13, font='hd')
c.save('h4-halving')
