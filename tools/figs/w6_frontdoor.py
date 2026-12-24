from lib import *
c = Canvas(900, 470)
T = LINE['w']
c.text(20, 30, 'A repository\'s front door', size=17, font='hd')
# page frame
c.rect(20, 48, 640, 405, rx=10, cls='f-paper s-rule', sw=1.5)
c.text(36, 74, 'mitu / timetable', size=15, font='mono', weight=700)
c.pill(250, 80, 'Public', GREY, filled=False, size=11)
# file list
files = ['.github/', 'docs/', 'CODE_OF_CONDUCT.md', 'CONTRIBUTING.md', 'LICENSE', 'README.md', 'index.html']
c.rect(36, 90, 608, 150, rx=8, cls='f-panel s-rule', sw=1)
for i, f in enumerate(files):
    col = i % 2
    c.text(52 + col * 300, 114 + (i // 2) * 30, ('▸ ' if f.endswith('/') else '• ') + f, size=12.5, font='mono',
           cls='f-ink' if f in ('README.md', 'LICENSE', 'CONTRIBUTING.md', 'CODE_OF_CONDUCT.md') else 'f-mute')
# readme panel
c.rect(36, 252, 608, 188, rx=8, cls='f-paper', stroke=T, sw=2)
c.text(52, 274, 'README.md', size=12, font='mono', cls='f-mute')
c.text(52, 304, 'Timetable', size=20, font='hd')
c.text(52, 326, 'A small web app that shows your school week at a glance.', size=12.5, cls='f-mute')
for k, (lab, val, colr) in enumerate([('tests', 'passing', GREEN), ('license', 'MIT', BLUE)]):
    x = 52 + k * 130
    c.rect(x, 338, 50, 18, rx=3, fill='#555c66', stroke='#555c66', sw=1)
    c.text(x + 25, 351, lab, size=10.5, fill='#ffffff', anchor='middle')
    c.rect(x + 50, 338, 60, 18, rx=3, fill=colr, stroke=colr, sw=1)
    c.text(x + 80, 351, val, size=10.5, fill='#ffffff', anchor='middle')
c.rect(52, 366, 150, 62, rx=6, cls='f-panel s-rule', sw=1)
c.text(127, 401, 'screenshot', size=11.5, cls='f-mute', anchor='middle')
c.lines(222, 384, ['## Features', '## Quick start', '## Usage   ## Contributing   ## License'], size=12, font='mono', cls='f-mute', gap=18)
# sidebar
c.box(680, 48, 200, 190, title='About', colour=T, size=12.5,
      body=['School week at a glance.', '', '⚖ MIT license', '♡ Code of conduct', '✎ Contributing', '☆ 12 stars'])
c.text(690, 305, 'GitHub fills this from', size=12.5, cls='f-mute')
c.text(690, 323, 'your files: it reads the', size=12.5, cls='f-mute')
c.text(690, 341, 'licence and links the', size=12.5, cls='f-mute')
c.text(690, 359, 'community files.', size=12.5, cls='f-mute')
c.arrow(676, 395, 650, 395, cls='s-mute')
c.text(690, 390, 'README.md is shown', size=12.5, cls='f-mute')
c.text(690, 408, 'under the file list.', size=12.5, cls='f-mute')
c.save('w6-frontdoor')
