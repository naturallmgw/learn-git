from lib import *
c = Canvas(860, 360)
c.text(20, 30, 'Three levels of Git settings', size=17, font='hd')
rows = [
    ('--system', 'Every user on this computer', ['Linux/macOS: /etc/gitconfig', 'Windows: C:\\Program Files\\Git\\etc\\gitconfig'], GREY),
    ('--global', 'You, in every repository', ['~/.gitconfig  (your home folder)', 'Windows: C:\\Users\\mitu\\.gitconfig'], BLUE),
    ('--local', 'This one repository only', ['.git/config  inside the repository', '(the default when you are in a repo)'], GREEN),
]
for i, (flag, who, files, col) in enumerate(rows):
    y = 52 + i * 96
    c.rect(20 + i * 30, y, 560 - i * 30, 84, rx=12, cls='f-paper s-rule')
    c.rect(20 + i * 30, y, 10, 84, rx=4, fill=col, stroke=col, sw=1)
    c.text(44 + i * 30, y + 28, flag, size=16, font='mono', weight=700)
    c.text(160 + i * 30, y + 28, who, size=14, font='hd')
    c.lines(160 + i * 30, y + 52, files, size=12, cls='f-mute', font='mono')
c.arrow(620, 70, 620, 320, cls='s-mute', sw=3, head=12)
c.lines(640, 100, ['Git reads all three,', 'top to bottom.'], size=13)
c.lines(640, 160, ['When the same setting', 'appears twice, the', 'later (closer) one wins.'], size=13, cls='f-mute')
c.lines(640, 250, ['Example: user.email set', 'in --global and --local', '= the local one is used', 'in that repository.'], size=13, cls='f-mute')
c.save('a2-levels')
