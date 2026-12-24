from lib import *
c = Canvas(900, 472)
c.text(20, 30, 'One pull request, three merge buttons', size=17, font='hd')
c.line(450, 50, 450, 462, cls='s-rule', sw=1.2, dash='4 5')
c.line(20, 264, 880, 264, cls='s-rule', sw=1.2, dash='4 5')

def head(x, y, t, sub):
    c.text(x, y, t, size=14, font='hd')
    c.text(x, y + 18, sub, size=11, cls='f-mute')

dx = 66
# before
head(30, 66, 'Before: the pull request', 'add-search has 3 commits; main moved on by 1')
c.rail(50, 212, [
    ('1086ba1', 0, 0, [], GREEN, 'Start'), ('1a09f0d', 1.4, 0, ['1086ba1'], GREEN, 'Index'),
    ('9b8fe47', 2.2, -1.3, ['1086ba1'], ORANGE, 'box'), ('e52be1e', 3.2, -1.3, ['9b8fe47'], ORANGE, 'button'),
    ('2b9bafc', 4.2, -1.3, ['e52be1e'], ORANGE, 'label'),
], branches=[('main', '1a09f0d', GREEN), ('add-search', '2b9bafc', ORANGE)], dx=dx, dy=52, size=11)

# merge commit
head(470, 66, 'Create a merge commit', 'all 3 commits kept, joined by a 2-parent commit')
c.rail(490, 212, [
    ('1086ba1', 0, 0, [], GREEN, 'Start'), ('1a09f0d', 1.4, 0, ['1086ba1'], GREEN, 'Index'),
    ('9b8fe47', 1.6, -1.3, ['1086ba1'], ORANGE, 'box'), ('e52be1e', 2.6, -1.3, ['9b8fe47'], ORANGE, 'button'),
    ('2b9bafc', 3.6, -1.3, ['e52be1e'], ORANGE, 'label'),
    ('a63dc7a', 5, 0, ['1a09f0d', '2b9bafc'], GREEN, 'Merge'),
], branches=[('main', 'a63dc7a', GREEN)], dx=dx, dy=52, size=11)

# squash
head(30, 292, 'Squash and merge', 'one new commit with all the changes; straight line')
c.rail(50, 388, [
    ('1086ba1', 0, 0, [], GREEN, 'Start'), ('1a09f0d', 1.4, 0, ['1086ba1'], GREEN, 'Index'),
    ('ff443ad', 2.8, 0, ['1a09f0d'], GREEN, 'Add search (#7)'),
], branches=[('main', 'ff443ad', GREEN)], dx=dx, dy=52, size=11)
c.text(50, 452, 'The branch\u2019s own 3 commits are not in main.', size=11, cls='f-mute')

# rebase
head(470, 292, 'Rebase and merge', 'each commit copied onto main (new ids); straight line')
c.rail(490, 388, [
    ('1086ba1', 0, 0, [], GREEN, 'Start'), ('1a09f0d', 1.4, 0, ['1086ba1'], GREEN, 'Index'),
    ('53522b9', 2.6, 0, ['1a09f0d'], GREEN, 'box'), ('d53fd33', 3.8, 0, ['53522b9'], GREEN, 'button'),
    ('63c192b', 5, 0, ['d53fd33'], GREEN, 'label'),
], branches=[('main', '63c192b', GREEN)], dx=dx, dy=52, size=11)
c.save('w1-policies')
