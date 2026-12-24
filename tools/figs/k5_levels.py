from lib import *
K = LINE['k']
c = Canvas(900, 440)
c.text(20, 30, 'Config: read in order, the last value wins', size=16, font='hd')
layers = [
    ('system', '/etc/gitconfig', 'every user', GREY),
    ('global', '~/.gitconfig', 'all your repositories', BLUE),
    ('includeIf', '~/.gitconfig-work', 'only repos under ~/work/', PURPLE),
    ('local', '.git/config', 'this repository', GREEN),
    ('command line', 'git -c key=value', 'one command', ORANGE),
]
for i, (name, f, who, col) in enumerate(layers):
    y = 52 + i * 62
    ind = 24 if name == 'includeIf' else 0
    c.rect(20 + ind, y, 330 - ind, 50, rx=8, cls='f-paper s-rule')
    c.rect(20 + ind, y, 8, 50, rx=3, fill=col)
    c.text(40 + ind, y + 21, name, size=14, weight=700)
    c.text(40 + ind, y + 40, f, size=12, font='mono', cls='f-mute')
    c.text(340, y + 21, who, size=12, cls='f-mute', anchor='end')
c.arrow(372, 60, 372, 350, stroke=K, sw=3)
c.text(384, 200, 'later', size=12, cls='f-mute')
c.text(384, 216, 'wins', size=12, cls='f-mute')
c.text(20, 385, 'user.email = mitu@example.com (global)', size=12, font='mono', cls='f-mute')
c.text(20, 405, 'user.email = mitu@school.example (local)', size=12, font='mono')
c.text(20, 425, 'git commit uses the local one', size=12, cls='f-mute')

x0 = 450
c.text(x0, 30, 'Hooks: scripts Git runs at fixed moments', size=16, font='hd')
steps = [
    ('git commit', None, 0),
    ('pre-commit', 'checks what is staged', 1),
    ('prepare-commit-msg', 'fills in the message', 1),
    ('commit-msg', 'checks the message ($1)', 1),
    ('commit is made', None, 0),
    ('post-commit', 'can only report', 2),
    ('git push', None, 0),
    ('pre-push', 'checks what will be sent', 1),
    ('server: pre-receive', 'can refuse the push', 3),
]
y = 52
for name, note, kind in steps:
    if kind == 0:
        c.text(x0, y + 17, name, size=14, weight=700, font='mono')
        y += 32
        continue
    col = {1: K, 2: GREY, 3: RED}[kind]
    c.rect(x0 + 16, y, 200, 30, rx=15, fill=col, stroke=col)
    c.text(x0 + 116, y + 20, name, size=12, fill='#ffffff', anchor='middle', weight=700, font='mono')
    c.text(x0 + 228, y + 20, note, size=12, cls='f-mute')
    if kind in (1, 3):
        c.text(x0 + 228, y + 20 + 0, '', size=12)
    y += 40
c.text(x0, y + 14, 'Brown and red hooks stop the action if they exit non-zero;', size=12, cls='f-mute')
c.text(x0, y + 31, '--no-verify skips client hooks, never the server\'s.', size=12, cls='f-mute')
c.save('k5-levels')
