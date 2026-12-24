from lib import *
c = Canvas(880, 300)
T = LINE['w']
c.text(20, 30, 'A merge queue', size=17, font='hd')
c.rail(60, 230, [('m1', 0, 0, [], GREEN, ''), ('m2', 1, 0, ['m1'], GREEN, '')], branches=[('main', 'm2', GREEN)], ids=False, dx=90)
y0 = 70
items = [('#12', GREEN, 'passes: merged'), ('#13', RED, 'fails: removed'), ('#14', GREEN, 'passes: merged')]
for i, (n, col, txt) in enumerate(items):
    x = 260 + i * 190
    c.rect(x, y0, 170, 110, rx=10, cls='f-paper', stroke=col, sw=2)
    c.text(x + 14, y0 + 28, 'PR ' + n, size=15, font='hd')
    c.text(x + 14, y0 + 52, 'tested on top of', size=12, cls='f-mute')
    c.text(x + 14, y0 + 70, 'main' + ''.join(' + ' + items[j][0] for j in range(i) if j != 1 or i == 1), size=12, font='mono')
    c.text(x + 14, y0 + 96, txt, size=12, fill=col, weight=700)
c.arrow(780, 200, 260, 220, cls='s-mute', dash='4 5', curve=-0.08, label='merged in order')
c.text(20, 288, 'Each pull request is tested with main and the ones queued ahead of it, so main never breaks when several merge at once.', size=13, cls='f-mute')
c.save('w4-queue')
