from lib import *
c = Canvas(860, 320)
c.text(20, 30, 'A release branch: fix main first, then copy the fix across', size=17, font='hd')
pos = c.rail(70, 120, [
    ('1224948', 0, 0, [], GREEN, 'Start'), (' ', 1.3, 0, ['1224948'], GREEN, ''),
    ('fbe00e5', 2.8, 0, [' '], GREEN, 'Add dark mode'), ('fbe12cb', 4.3, 0, ['fbe00e5'], GREEN, 'Add week view'),
    ('d860847', 5.8, 0, ['fbe12cb'], GREEN, 'Fix total'),
    ('1ad4850', 5.8, 1.7, [' '], PURPLE, 'Fix total (copy)'),
], dx=100, dy=70, branches=[('main', 'd860847', GREEN), ('release/1.4', '1ad4850', PURPLE)], tags=[('v1.4.0', ' ')])
c.pill(pos['1ad4850'][0] + 70, pos['1ad4850'][1] + 9, '\u2691 v1.4.1', GREY, filled=False, size=11)
xa, ya = pos[' ']
c.text(xa - 12, ya + 25, 'adf65a6', size=11, cls='f-mute', anchor='end', font='mono')
c.text(xa - 12, ya + 39, 'Release 1.4.0', size=11, cls='f-mute', anchor='end')
x, y = pos['d860847']
c.arrow(x + 16, y + 44, x + 16, pos['1ad4850'][1] - 40, stroke=PURPLE, sw=2.5, dash='6 4')
c.text(x + 28, (y + pos['1ad4850'][1]) / 2 + 6, 'git cherry-pick -x', size=12, font='mono', fill=PURPLE)
c.text(20, 310, 'Users on 1.4 get the fix as 1.4.1 without the new, less-tested features. main keeps everything.', size=12, cls='f-mute')
c.save('w1-release')
