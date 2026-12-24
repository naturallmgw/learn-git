from lib import *
c = Canvas(900, 560)
P = LINE['h']
c.text(20, 30, 'Ranges: which commits does git log list?', size=17, font='hd')
def panel(y0, title, sub, hot):
    c.text(20, y0, title, size=15, font='mono', cls='f-ink', weight=700)
    c.text(20, y0 + 20, sub, size=12.5, cls='f-mute')
    def col(n): return P if n in hot else GREY
    pos = c.rail(380, y0 + 30, [
        ('C', 0, 0.4, [], GREY, 'older'),
        ('D', 1, 0.4, ['C'], GREY, 'base'),
        ('E', 2, -0.1, ['D'], col('E'), 'Fix ferry'),
        ('F1', 2, 0.9, ['D'], col('F1'), 'Add fare table'),
        ('F2', 3, 0.9, ['F1'], col('F2'), 'Add discount'),
    ], branches=[], dx=120, dy=60, size=12)
    x, y = pos['E']; c.pill(x + 70, y + 8, 'main', P, filled=False, size=11)
    x, y = pos['F2']; c.pill(x + 70, y + 8, 'fares', P, filled=False, size=11)
panel(80, 'git log main..fares', 'in fares, not in main', {'F1', 'F2'})
panel(250, 'git log fares..main', 'in main, not in fares', {'E'})
panel(420, 'git log main...fares', 'in either one, but not both', {'E', 'F1', 'F2'})
for yy in (225, 395):
    c.line(20, yy, 880, yy, cls='s-rule', sw=1)
c.text(20, 140, 'git diff main..fares compares', size=12, cls='f-mute')
c.text(20, 156, 'the two tips, E with F2', size=12, cls='f-mute')
c.text(20, 480, 'git diff main...fares compares', size=12, cls='f-mute')
c.text(20, 496, 'the base D with F2: only what', size=12, cls='f-mute')
c.text(20, 512, 'fares changed', size=12, cls='f-mute')
c.save('h1-ranges')
