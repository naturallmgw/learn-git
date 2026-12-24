from lib import *
c = Canvas(900, 470)
B = LINE['b']
c.text(20, 30, 'Before: feature/levels has seven commits, written as they happened', size=16, font='hd')
names = [('L1', 'Add level 1'), ('W', 'wip'), ('T', 'Fix typo'), ('L2', 'Add level 2'),
         ('O', 'oops forgot'), ('D', 'debug prints'), ('M', 'level select')]
cm = [('Pl', 0, 0, [], GREEN, 'Add the player')]
prev = 'Pl'
for i, (n, m) in enumerate(names):
    cm.append((n, 1 + i, 0, [prev], B, m)); prev = n
c.rail(50, 120, cm, branches=[('main', 'Pl', GREEN), ('feature/levels', 'M', B)], head='feature/levels', dx=108, ids=False, size=12)
# what happens to each
acts = ['pick', 'fixup', 'fixup', 'pick', 'fixup', 'drop', 'reword']
for i, a in enumerate(acts):
    x = 50 + (1 + i) * 108
    col = {'pick': GREEN, 'fixup': BLUE, 'drop': RED, 'reword': PURPLE}[a]
    c.pill(x, 196, a, col, size=12)
c.text(20, 222, 'The todo list says what to do with each commit, oldest first:', size=13, cls='f-mute')
c.text(20, 240, 'fixup folds a commit into the one above it, drop removes it, reword changes its message.', size=13, cls='f-mute')
c.line(20, 262, 880, 262, cls='s-rule', sw=1.2, dash='4 5')
c.text(20, 294, 'After: git rebase -i main leaves three clean commits', size=16, font='hd')
c.rail(50, 390, [('Pl', 0, 0, [], GREEN, 'Add the player'),
                 ('A', 1.4, 0, ['Pl'], B, 'Add level 1'),
                 ('Bb', 2.8, 0, ['A'], B, 'Add level 2'),
                 ('C', 4.2, 0, ['Bb'], B, 'Add a level select menu'),
                 ('L1', 1, 1, [], B, '', True), ('M', 7, 1, ['L1'], B, '', True)],
       branches=[('main', 'Pl', GREEN), ('feature/levels', 'C', B)], head='feature/levels', dx=108, dy=48, ids=False, size=12)
c.text(50 + 7 * 108 - 60, 470 - 18, 'old commits (faded)', size=12, cls='f-mute', anchor='middle')
c.save('b7-cleanup')
