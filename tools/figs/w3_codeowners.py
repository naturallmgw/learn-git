from lib import *
c = Canvas(890, 334)
c.text(20, 30, 'CODEOWNERS: the last matching line wins', size=17, font='hd')
# file on the left
c.box(20, 54, 330, 250, title='.github/CODEOWNERS', colour=TEAL, size=12)
rows = [('*', '@mitu'), ('*.js', '@sam'), ('/styles/', '@rafi @nadia'), ('/docs/', '@recipe-club/writers'), ('/generated/', '(no owner)')]
for i, (p, o) in enumerate(rows):
    y = 112 + i * 36
    c.text(34, y, str(i + 1), size=11, cls='f-mute', font='mono')
    c.text(56, y, p, size=13, font='mono', weight=700)
    c.text(170, y, o, size=13, font='mono', fill=TEAL if o[0] == '@' else None, cls='f-mute')
# files on the right
c.text(400, 72, 'File changed in a pull request', size=12, cls='f-mute', weight=700)
c.text(612, 72, 'Matching lines \u2192 owner', size=12, cls='f-mute', weight=700)
files = [('README.md', '1', '@mitu'), ('src/timer.js', '1, 2', '@sam'), ('styles/main.css', '1, 3', '@rafi @nadia'),
         ('styles/menu.js', '1, 2, 3', '@rafi @nadia'), ('docs/setup.md', '1, 4', '@recipe-club/writers'), ('generated/app.js', '1, 2, 5', 'none needed')]
for i, (f, m, o) in enumerate(files):
    y = 104 + i * 36
    c.rect(392, y - 20, 486, 30, rx=6, cls='f-panel s-rule', sw=1)
    c.text(404, y, f, size=12.5, font='mono')
    c.text(612, y, m, size=12, cls='f-mute', font='mono')
    c.text(676, y, '\u2192 ' + o, size=12, font='mono', fill=TEAL if o[0] == '@' else None, cls='f-mute', weight=700)
c.text(20, 326, 'styles/menu.js matches *.js too, but line 3 comes later, so Rafi and Nadia own it.', size=12, cls='f-mute')
c.save('w3-codeowners')
