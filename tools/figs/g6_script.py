from lib import *
c = Canvas(880, 390)
P = LINE['g']
c.text(20, 30, './new-task.sh "Sort classes by start time"', size=16, font='mono', weight=700, cls='f-ink')
steps = [('1', 'gh issue create', 'issue #42 opened', P),
         ('2', 'git switch -c 42-sort-…', 'from newest main', GREEN),
         ('3', 'git commit --allow-empty', 'a first commit', GREEN),
         ('4', 'git push -u origin', 'branch on GitHub', GREEN),
         ('5', 'gh pr create --draft', 'body: Closes #42', P)]
w = 158
for i, (n, cmd, res, col) in enumerate(steps):
    x = 20 + i * (w + 14)
    c.rect(x, 60, w, 112, rx=10, cls='f-paper s-rule')
    c.rect(x, 60, w, 6, rx=3, fill=col)
    c.circle(x + 22, 92, 13, fill=col)
    c.text(x + 22, 97, n, size=13, anchor='middle', fill='#fff', weight=700)
    c.text(x + 42, 97, 'gh' if col == P else 'git', size=13, font='hd', fill=col)
    c.text(x + 12, 128, cmd, size=10.5, font='mono', cls='f-ink')
    c.text(x + 12, 154, res, size=12, cls='f-mute')
    if i < 4:
        c.arrow(x + w + 1, 116, x + w + 13, 116, stroke=GREY, sw=2, head=6)
# result line
c.rail(70, 270, [('m1', 0, 0, [], GREEN, ''), ('m2', 1, 0, ['m1'], GREEN, ''), ('f1', 2, 1, ['m2'], P, '')],
       branches=[('main', 'm2', GREEN), ('42-sort-classes-by-start-time', 'f1', P)], ids=False, dx=120, dy=56)
c.box(470, 240, 380, 74, title='Draft pull request', body=['42-sort-classes-by-start-time → main, closes issue #42'], colour=P, size=12)
c.text(20, 376, 'One command, five steps: GitHub gets an issue, a branch named after it and a draft PR linked back.', size=13, cls='f-mute')
c.save('g6-script')
