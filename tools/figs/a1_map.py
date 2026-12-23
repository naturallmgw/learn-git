from lib import *
c = Canvas(880, 360)
c.text(20, 30, 'A mental map of Git', size=17, font='hd')
# your computer
c.rect(20, 50, 470, 290, rx=14, cls='f-panel s-rule')
c.text(40, 78, 'Your computer', size=15, font='hd')
c.box(40, 92, 190, 120, title='Working folder', body=['README.md', 'shopping.md', 'ideas.md'], colour=GREEN, size=13, mono_body=True)
c.text(135, 232, 'the files you edit', size=12, cls='f-mute', anchor='middle')
c.box(260, 92, 210, 230, title='.git (the repository)', body=[], colour=GREEN, size=13)
c.rail(292, 175, [
    ('c1', 0, 0, [], GREEN),
    ('c2', 1, 0, ['c1'], GREEN),
    ('c3', 2, 0, ['c2'], GREEN),
], branches=[('main', 'c3', GREEN)], head='main', dx=58, ids=False)
c.lines(276, 222, ['every commit ever made,', 'every branch, every setting', '', 'works with no internet'], size=12, cls='f-mute')
c.arrow(232, 150, 258, 150, cls='s-mute')
c.text(135, 270, 'git add + git commit', size=12, font='mono', anchor='middle')
c.text(135, 288, 'save a snapshot into .git', size=12, cls='f-mute', anchor='middle')
# GitHub
c.rect(590, 50, 270, 290, rx=14, cls='f-panel s-rule')
c.text(610, 78, 'GitHub (a website)', size=15, font='hd')
c.box(606, 92, 238, 130, title='A copy of the repository', body=[], colour=BLUE, size=13)
c.rail(660, 175, [
    ('g1', 0, 0, [], BLUE),
    ('g2', 1, 0, ['g1'], BLUE),
    ('g3', 2, 0, ['g2'], BLUE),
], branches=[('main', 'g3', BLUE)], dx=62, ids=False)
c.lines(610, 248, ['+ pull requests, issues,', '  reviews, Actions, Pages', '+ a place to share and', '  back up your work'], size=12, cls='f-mute')
# arrows between
c.arrow(480, 140, 600, 140, stroke=BLUE, label='git push', sw=2.5)
c.arrow(600, 200, 480, 200, stroke=GREEN, label='git pull / clone', sw=2.5)
c.text(540, 260, 'only when', size=12, cls='f-mute', anchor='middle')
c.text(540, 276, 'you ask', size=12, cls='f-mute', anchor='middle')
c.save('a1-map')
