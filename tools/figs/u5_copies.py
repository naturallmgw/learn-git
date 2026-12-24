from lib import *
c = Canvas(880, 330)
R = LINE['u']
c.text(20, 30, 'Where a leaked secret can still be after you rewrite your repository', size=17, font='hd')
boxes = [
    (20, 60, 'Your old folder', ['the old commits, its reflog', 'Fix: delete it, use the', 'rewritten clone'], GREEN),
    (305, 60, 'GitHub: branches and tags', ['Fix: git push --force', '--mirror (or --all, --tags)'], GREEN),
    (590, 60, 'Teammates\' clones', ['a pull would bring it back', 'Fix: they re-clone, or reset', 'and expire their reflog'], ORANGE),
    (20, 180, 'GitHub: pull requests', ['refs/pull/N/head still point', 'at old commits, and you can\'t', 'push to them. Fix: Support'], ORANGE),
    (305, 180, 'GitHub: cached views', ['commit pages and diffs open', 'by id for a while', 'Fix: ask GitHub Support'], ORANGE),
    (590, 180, 'Forks and other copies', ['forks, CI caches, other', 'servers, downloaded zips', 'Fix: none. Rotate the secret'], R),
]
for x, y, t, body, col in boxes:
    c.box(x, y, 270, 108, title=t, body=body, colour=col, size=13)
c.text(20, 315, 'Only rotating (revoking and replacing) the secret makes every copy harmless. Do that first, then clean up.', size=13.5, cls='f-ink', weight=700)
c.save('u5-copies')
