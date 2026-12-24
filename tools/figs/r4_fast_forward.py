from lib import *
c = Canvas(900, 415)
c.text(20, 30, 'GitHub only accepts a push that moves its branch forward', size=17, font='hd')

def panel(x, title, colour, note):
    c.box(x, 50, 280, 355, title=title, colour=colour)
    c.lines(x + 14, 350, note, size=12, cls='f-mute')

# 1: rejected
panel(15, '1. Your push is rejected', RED, ['GitHub\u2019s main is not an ancestor', 'of yours: moving it would drop', 'Sam\u2019s commit.'])
c.text(29, 112, 'GitHub', size=12, cls='f-mute', weight=700)
c.rail(50, 165, [('A', 0, 0, [], GREY, ''), ('B', 1, 0, ['A'], GREY, ''), ('S', 2, 0, ['B'], ORANGE, 'Sam')],
       branches=[('main', 'S', ORANGE)], dx=70, ids=True)
c.text(29, 225, 'Yours', size=12, cls='f-mute', weight=700)
c.rail(50, 280, [('A', 0, 0, [], GREY, ''), ('B', 1, 0, ['A'], GREY, ''), ('M', 2, 0, ['B'], BLUE, 'Mitu')],
       branches=[('main', 'M', BLUE)], dx=70)
c.text(265, 168, '\u2717', size=26, fill=RED, anchor='end', weight=700)

# 2: integrate, then fast-forward
panel(310, '2. Pull, then push', GREEN, ['After git pull --rebase your main', 'contains S, so the push only adds', 'commits: a fast-forward.'])
c.text(324, 112, 'Yours, after the pull', size=12, cls='f-mute', weight=700)
c.rail(345, 165, [('A', 0, 0, [], GREY, ''), ('B', 1, 0, ['A'], GREY, ''), ('S', 2, 0, ['B'], ORANGE, 'Sam'), ('M\u2032', 3, 0, ['S'], BLUE, 'Mitu')],
       branches=[('main', 'M\u2032', BLUE)], dx=62)
c.text(324, 225, 'GitHub, after the push', size=12, cls='f-mute', weight=700)
c.rail(345, 280, [('A', 0, 0, [], GREY, ''), ('B', 1, 0, ['A'], GREY, ''), ('S', 2, 0, ['B'], ORANGE, 'Sam'), ('M\u2032', 3, 0, ['S'], BLUE, 'Mitu')],
       branches=[('main', 'M\u2032', BLUE)], dx=62)
c.text(560, 228, '\u2713', size=26, fill=GREEN, anchor='end', weight=700)

# 3: force
panel(605, '3. git push --force', GOLD, ['Force moves GitHub\u2019s main to', 'yours anyway. S is no longer on', 'any branch on GitHub.'])
c.text(619, 112, 'GitHub, after a force push', size=12, cls='f-mute', weight=700)
c.rail(650, 205, [('A', 0, 0, [], GREY, ''), ('B', 1, 0, ['A'], GREY, ''), ('S', 2, -1, ['B'], ORANGE, 'lost', True), ('M', 2.8, 0, ['B'], BLUE, 'Mitu')],
       branches=[('main', 'M', BLUE)], dx=72, dy=70)
c.lines(619, 272, ['Sam\u2019s next pull or push will', 'show (forced update) or be', 'rejected, and the work is only', 'in clones that still have it.'], size=12, cls='f-ink')
c.save('r4-fast-forward')
