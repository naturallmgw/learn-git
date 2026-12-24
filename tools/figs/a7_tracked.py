from lib import *
c = Canvas(880, 240)
c.text(20, 28, '.gitignore only affects untracked files', size=17, font='hd')
W, Y, H = 250, 60, 140
steps = [
    ('1. Committed by mistake', ['db.sqlite is in the last', 'commit, so Git tracks it.', 'Every change shows up', 'in git status.'], RED),
    ('2. Add it to .gitignore', ['Nothing changes: Git still', 'tracks it, because ignore', 'rules never apply to', 'tracked files.'], ORANGE),
    ('3. Untrack it, then commit', ['git rm --cached db.sqlite.', 'Now it is untracked, so the', 'ignore rule applies. The file', 'stays in your folder.'], GREEN),
]
xs = [20, 315, 610]
for x, (t, body, col) in zip(xs, steps):
    c.box(x, Y, W, H, title=t, body=body, colour=col, size=13)
c.arrow(272, Y + 75, 313, Y + 75, cls='s-mute', sw=2)
c.arrow(567, Y + 75, 608, Y + 75, cls='s-mute', sw=2)
c.text(20, 228, 'Older commits still hold the file. If it was a secret and you pushed it, change the secret.', size=12.5, cls='f-mute')
c.save('a7-tracked')
