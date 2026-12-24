from lib import *
c = Canvas(900, 400)
P = LINE['h']
c.text(20, 30, 'Two ways to send a change as text', size=17, font='hd')
def lane(y, title, a, cmd1, mid_title, mid_body, cmd2, b, colour):
    c.text(20, y - 12, title, size=14, font='hd', fill=colour)
    c.box(20, y, 200, 110, title=a[0], body=a[1:], colour=colour, size=13)
    c.box(350, y, 200, 110, title=mid_title, body=mid_body, colour=GREY, size=13)
    c.box(680, y, 200, 110, title=b[0], body=b[1:], colour=colour, size=13)
    c.arrow(222, y + 55, 346, y + 55, stroke=colour, sw=2.5)
    c.text(284, y + 47, cmd1, size=12.5, font='mono', anchor='middle', cls='f-ink')
    c.arrow(552, y + 55, 676, y + 55, stroke=colour, sw=2.5)
    c.text(614, y + 47, cmd2, size=12.5, font='mono', anchor='middle', cls='f-ink')
lane(80, 'Commits: format-patch and am', ['Mitu: commits', 'on night-mode', '2 commits'], 'git format-patch', '.patch files', ['one per commit, like an', 'email: author, date,', 'message and diff'], 'git am', ['Rafi: commits', 'same authors, messages', 'and dates; new ids'], P)
lane(260, 'Changes only: diff and apply', ['Mitu: an edit', 'not committed', '(or any two commits)'], 'git diff > f', 'a .diff file', ['just the diff:', 'no author and', 'no message'], 'git apply', ['Rafi: changed files', 'in the working tree;', 'nothing committed'], TEAL)
c.save('h5-patchflow')
