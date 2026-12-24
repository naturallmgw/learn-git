from lib import *
c = Canvas(900, 450)
G = LINE['g']
c.text(20, 32, 'One repository, three places to work on it', size=17, font='hd')

# the repository
c.box(20, 60, 250, 300, title='mitu/timetable', colour=G, size=12)
files = ['.devcontainer/', '  devcontainer.json', '.github/', '  copilot-instructions.md', 'src/time.js', 'package.json', 'README.md']
for i, f in enumerate(files):
    x = 34 + (16 if f.startswith('  ') else 0)
    c.text(x, 112 + i * 22, f.strip(), size=12, font='mono', cls='f-ink' if i in (0, 1) else 'f-mute', weight=700 if i == 1 else None)
c.text(34, 290, 'devcontainer.json says what', size=12, cls='f-mute')
c.text(34, 308, 'the project needs: an image,', size=12, cls='f-mute')
c.text(34, 326, 'tools, ports, setup commands', size=12, cls='f-mute')

rows = [
    (60, 'github.dev', BLUE, 'press . on the repository page',
     ['an editor in your browser tab', 'no terminal, nothing runs', 'free; commits straight to GitHub']),
    (180, 'Codespaces', PINK, 'Code > Codespaces > Create codespace',
     ['a container on a cloud machine,', 'built from devcontainer.json', 'terminal and ports; billed for time and storage']),
    (300, 'Dev Containers on your computer', ORANGE, 'VS Code: Reopen in Container',
     ['the same container, run by Docker', 'on your own machine', 'free, but you install Docker']),
]
for y, title, col, how, body in rows:
    c.rect(340, y, 540, 100, rx=10, cls='f-paper s-rule')
    c.rect(340, y, 8, 100, rx=4, fill=col, stroke=col, sw=1)
    c.text(362, y + 26, title, size=15, font='hd')
    c.text(866, y + 26, how, size=11.5, cls='f-mute', anchor='end', font='mono')
    for k, b in enumerate(body):
        c.text(362, y + 52 + k * 18, b, size=12.5, cls='f-mute')
c.arrow(272, 96, 336, 96, stroke=BLUE, sw=2.2)
c.text(304, 88, 'reads', size=12, cls='f-mute', anchor='middle')
c.arrow(272, 130, 336, 225, stroke=PINK, sw=2.2)
c.arrow(272, 132, 336, 345, stroke=ORANGE, sw=2.2)
c.text(20, 436, 'Copilot works in all three editors. Whatever it writes, you review, stage and commit, and the commit is yours.', size=12.5, cls='f-mute')
c.save('g7-places')
