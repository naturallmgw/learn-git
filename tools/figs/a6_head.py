from lib import *
c = Canvas(880, 320)
c.text(20, 28, 'Naming commits from where you are: HEAD, ~ and ^', size=17, font='hd')
G, O = GREEN, ORANGE
x0, dx, yS, yM = 70, 100, 118, 208
commits = [
    ('1', 0, 1, [], G), ('2', 1, 1, ['1'], G), ('3', 2, 1, ['2'], G), ('4', 3, 1, ['3'], G),
    ('5', 4, 0, ['4'], O), ('6', 5, 0, ['5'], O),
    ('7', 4, 1, ['4'], G), ('8', 6, 1, ['7', '6'], G), ('9', 7, 1, ['8'], G),
]
pos = c.rail(x0, yS, commits, branches=[('main', '9', G)], head='main', dx=dx, dy=yM - yS, ids=False, msgs=False)
main = [('1', 'HEAD~6', 'Add home page'), ('2', 'HEAD~5', 'Add a stylesheet'), ('3', 'HEAD~4', 'Add dal recipe'),
        ('4', 'HEAD~3', 'Headings green'), ('7', 'HEAD~2', 'Add README'), ('8', 'HEAD~1', 'Merge search'), ('9', 'HEAD', 'Fix typo')]
for n, ref, msg in main:
    x, y = pos[n]
    c.text(x, y + 30, ref, size=13, font='mono', anchor='middle', weight=700, fill=G if n != '9' else RED)
    c.text(x, y + 47, msg, size=11, cls='f-mute', anchor='middle')
for n, ref, msg in [('5', 'HEAD~1^2~1', 'Add search box'), ('6', 'HEAD~1^2', 'Link search')]:
    x, y = pos[n]
    c.text(x, y - 36, ref, size=13, font='mono', anchor='middle', weight=700, fill=O)
    c.text(x, y - 20, msg, size=11, cls='f-mute', anchor='middle')
c.text(20, 290, '~N walks N steps back along first parents (the line the branch was on).', size=12, cls='f-mute')
c.text(20, 308, '^2 picks a merge commit\u2019s second parent: the tip of the branch that was merged in.', size=12, cls='f-mute')
c.save('a6-head')
