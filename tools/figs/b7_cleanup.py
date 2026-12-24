from lib import *
c = Canvas(900, 520)
B = LINE['b']
c.text(20, 30, 'Before: feature/levels has seven commits, written as they happened', size=16, font='hd')
names = [('L1', 'Add level 1'), ('W', 'wip'), ('T', 'Fix typo'), ('L2', 'Add level 2'),
         ('O', 'oops forgot'), ('D', 'debug prints'), ('M', 'level select')]
cm = [('Pl', 0, 0, [], GREEN, 'Add the player')]
prev = 'Pl'
for i, (n, m) in enumerate(names):
    cm.append((n, 1 + i, 0, [prev], B, m)); prev = n
c.rail(60, 120, cm, branches=[('main', 'Pl', GREEN), ('feature/levels', 'M', B)], head='feature/levels', dx=104, ids=False, size=12)
acts = ['pick', 'fixup', 'fixup', 'pick', 'fixup', 'drop', 'reword']
for i, a in enumerate(acts):
    x = 60 + (1 + i) * 104
    col = {'pick': GREEN, 'fixup': BLUE, 'drop': RED, 'reword': PURPLE}[a]
    c.pill(x, 196, a, col, size=12)
c.text(20, 226, 'The todo list says what to do with each commit, oldest first:', size=13, cls='f-mute')
c.text(20, 246, 'fixup melts a commit into the one before it, drop removes it, reword changes its message.', size=13, cls='f-mute')
c.line(20, 270, 880, 270, cls='s-rule', sw=1.2, dash='4 5')
c.text(20, 302, 'After: git rebase -i main leaves three clean commits (new ids)', size=16, font='hd')
c.path('M60 390 H124 L204 470 H788', stroke=B, sw=7, dash='2 7', opacity=0.55)
c.rail(60, 390, [('Pl', 0, 0, [], GREEN, 'Add the player'),
                 ('A', 1.5, 0, ['Pl'], B, 'Add level 1'),
                 ('Bb', 3, 0, ['A'], B, 'Add level 2'),
                 ('C', 4.5, 0, ['Bb'], B, 'Add a level select menu')],
       branches=[('main', 'Pl', GREEN), ('feature/levels', 'C', B)], head='feature/levels', dx=104, ids=False, size=12)
# the old commits, faded, on a lower track
c.station(204, 470, B, ghost=True)
c.station(788, 470, B, ghost=True)
c.text(496, 498, 'the old seven commits: no branch points at them now (the reflog still does)', size=12, cls='f-mute', anchor='middle')
c.save('b7-cleanup')
