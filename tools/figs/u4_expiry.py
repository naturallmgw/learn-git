from lib import *
c = Canvas(860, 300)
R = LINE['u']
c.text(20, 30, 'How long Git keeps a reflog entry (defaults)', size=17, font='hd')
x0, x1 = 60, 820
def day(d): return x0 + (x1 - x0) * d / 100
def bar(y, days, colour, label, sub):
    c.rect(day(0), y, day(days) - day(0), 26, rx=13, fill=colour, stroke=colour, sw=1)
    c.text(day(0) + 14, y + 18, label, size=13, fill='#ffffff', weight=700)
    if days > 60:
        c.text(day(days) - 14, y + 18, sub, size=12.5, fill='#ffffff', anchor='end')
    else:
        c.text(day(days) + 10, y + 18, sub, size=12.5, cls='f-mute')
bar(70, 90, GREEN, 'still on a branch (reachable)', '90 days: gc.reflogExpire')
bar(130, 30, R, 'on no branch', '30 days: gc.reflogExpireUnreachable')
# axis
ay = 190
c.line(x0, ay, x1, ay, cls='s-mute', sw=1.5)
for d in (0, 14, 30, 60, 90):
    c.line(day(d), ay - 5, day(d), ay + 5, cls='s-mute', sw=1.5)
    c.text(day(d), ay + 22, ('%d days' % d) if d else 'today', size=12, cls='f-mute', anchor='middle')
c.text(x0, 245, 'After an entry expires, git gc may delete a commit that nothing else can reach', size=13, cls='f-ink')
c.text(x0, 265, '(loose objects get another 2 weeks: gc.pruneExpire). Uncommitted edits never had an entry at all.', size=13, cls='f-mute')
c.save('u4-expiry')
