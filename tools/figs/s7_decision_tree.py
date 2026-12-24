from lib import *
c = Canvas(900, 560)
S = LINE['s']
c.text(20, 32, 'Which rescue? Ask three questions, in this order', size=17, font='hd')


def q(x, y, w, s):
    """A question as a rounded, outlined pill."""
    c.rect(x, y, w, 40, rx=20, cls='f-paper', stroke=S, sw=2.5)
    c.text(x + w / 2, y + 26, s, size=14.5, cls='f-ink', anchor='middle', weight=700)


def ans(x, y, w, h, title, colour, rows):
    c.box(x, y, w, h, title=title, colour=colour, size=13)
    for i, (cmd, what) in enumerate(rows):
        yy = y + 58 + i * 38
        c.text(x + 14, yy, cmd, size=12.5, font='mono', cls='f-ink', weight=700)
        c.text(x + 14, yy + 16, what, size=12, cls='f-mute')


# start
c.rect(330, 52, 240, 38, rx=8, fill=S, stroke=S)
c.text(450, 77, 'Something went wrong', size=15, fill='#ffffff', anchor='middle', weight=700)
c.text(450, 110, 'first: git status, git log --oneline --all, git reflog', size=12, cls='f-mute', anchor='middle', font='mono')
c.arrow(450, 118, 450, 140, cls='s-mute')

# Q1
q(300, 142, 300, '1. Is the work committed?')
c.arrow(300, 162, 228, 162, cls='s-mute')
c.text(264, 154, 'no', size=12.5, cls='f-mute', anchor='middle')
ans(20, 120, 205, 160, 'Not committed yet', LINE['a'], [
    ('git restore FILE', 'throw away an edit'),
    ('git restore --staged', 'unstage (keep the edit)'),
    ('git stash / stash pop', 'put work aside, get it back'),
])
c.arrow(450, 182, 450, 222, cls='s-mute')
c.text(462, 206, 'yes', size=12.5, cls='f-mute')

# Q2
q(270, 224, 360, '2. Has anyone else got it? (pushed)')
c.arrow(630, 244, 672, 244, cls='s-mute')
c.text(651, 236, 'yes', size=12.5, cls='f-mute', anchor='middle')
ans(675, 200, 210, 160, 'Shared: add a commit', LINE['u'], [
    ('git revert ID', 'undo a commit with a new one'),
    ('git revert -m 1 MERGE', 'undo a whole merge'),
    ('git pull --rebase', 'push rejected? then push'),
])
c.arrow(450, 264, 450, 304, cls='s-mute')
c.text(462, 288, 'no', size=12.5, cls='f-mute')

# Q3
q(270, 306, 360, '3. Can git log still show it?')
c.arrow(450, 346, 450, 384, cls='s-mute')
c.text(462, 368, 'no: it seems lost', size=12.5, cls='f-mute')
c.arrow(270, 326, 228, 326, cls='s-mute')
c.text(249, 318, 'yes', size=12.5, cls='f-mute', anchor='middle')
ans(20, 300, 205, 246, 'Local: rewrite freely', LINE['b'], [
    ('git commit --amend', 'fix the last commit'),
    ('git reset --soft/--hard', 'move the branch back'),
    ('git branch NEW + reset', 'commits on the wrong branch'),
    ('git rebase -i', 'tidy older commits'),
    ('git switch -c NAME', 'save detached HEAD work'),
])
ans(250, 386, 400, 160, 'Lost: find it, then point a name at it', LINE['h'], [
    ('git reflog   (or git reflog BRANCH)', 'every place HEAD has been, with ids'),
    ('ORIG_HEAD', 'where you were before reset, merge or rebase'),
    ('git reset --hard ID  /  git branch NAME ID', 'move back to it, or give it a branch'),
])
c.text(675, 400, 'Committed work is rarely lost', size=12.5, cls='f-ink', weight=700)
lines_ = ['for weeks the reflog remembers', 'every commit HEAD visited', '(30 days by default for commits', 'on no branch). Work you never', 'committed or stashed is the', 'only thing Git cannot bring back.']
for i, t in enumerate(lines_):
    c.text(675, 420 + i * 18, t, size=12.5, cls='f-mute')
c.save('s7-decision-tree')
