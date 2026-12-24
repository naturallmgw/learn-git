from lib import *
c = Canvas(900, 470)
c.text(20, 30, 'A pull request: a branch, plus a page about it', size=17, font='hd')

# left: the branches
c.text(20, 70, 'In the repository', size=13, cls='f-mute', weight=700)
c.rail(40, 250, [
    ('s', 0, 0, [], GREEN, 'Start'), ('l', 1, 0, ['s'], GREEN, 'Recipe list'),
    ('a', 2, -1.6, ['l'], ORANGE, 'Add box'), ('b', 2.9, -1.6, ['a'], ORANGE, 'As you type'), ('d', 3.8, -1.6, ['b'], ORANGE, 'Label'),
], dx=70, dy=60, ids=False, branches=[('main', 'l', GREEN), ('add-search', 'd', ORANGE)])
c.text(40, 330, 'base: main', size=12, font='mono', fill=GREEN, weight=700)
c.text(40, 350, 'compare: add-search', size=12, font='mono', fill=ORANGE, weight=700)
c.text(40, 376, 'The pull request asks for the', size=12, cls='f-mute')
c.text(40, 393, 'orange commits to join main.', size=12, cls='f-mute')
c.arrow(322, 154, 362, 154, stroke=ORANGE, sw=3)

# right: the page
X, Y, Wd = 370, 56, 510
c.rect(X, Y, Wd, 400, rx=12, cls='f-paper s-rule')
c.text(X + 18, Y + 32, 'Add search box', size=17, font='hd')
c.text(X + 168, Y + 32, '#3', size=17, cls='f-mute')
c.pill(X + 228, Y + 38, 'Open', GREEN, size=12, mono=False)
c.text(X + 18, Y + 58, 'mitu wants to merge 3 commits into main from add-search', size=12, cls='f-mute')
tabs = [('Conversation', 0), ('Commits 3', 118), ('Checks', 210), ('Files changed', 282)]
for t, dx in tabs:
    c.text(X + 18 + dx, Y + 88, t, size=12, cls='f-ink' if dx == 0 else 'f-mute', weight=700 if dx == 0 else None)
c.line(X + 18, Y + 96, X + 110, Y + 96, stroke=ORANGE, sw=3)
c.line(X + 10, Y + 98, X + Wd - 10, Y + 98, cls='s-rule', sw=1)
def card(y, h, title, lines_, col):
    c.rect(X + 18, y, Wd - 36, h, rx=8, cls='f-panel s-rule', sw=1)
    c.rect(X + 18, y, 5, h, rx=2, fill=col, stroke=col, sw=1)
    c.text(X + 34, y + 20, title, size=12, weight=700)
    for i, l in enumerate(lines_):
        c.text(X + 34, y + 38 + i * 16, l, size=11.5, cls='f-mute')
card(Y + 112, 64, 'Description', ['Adds a search box that filters recipes as you type.', 'Closes #12'], BLUE)
card(Y + 186, 46, 'Sam commented, then approved these changes', ['Screen readers need a label.  \u2192  fixed in a new push'], PURPLE)
card(Y + 242, 46, 'All checks have passed', ['tests / build: successful'], GREEN)
# merge box
c.rect(X + 18, Y + 300, Wd - 36, 82, rx=8, cls='f-panel s-rule', sw=1)
c.text(X + 34, Y + 322, 'This branch has no conflicts with the base branch', size=12, weight=700)
c.rect(X + 34, Y + 336, 190, 32, rx=6, fill=GREEN, stroke=GREEN)
c.text(X + 129, Y + 357, 'Squash and merge  \u25be', size=12.5, fill='#ffffff', anchor='middle', weight=700)
c.text(X + 236, Y + 357, 'two other ways in the ▾ menu', size=11, cls='f-mute')
c.save('w2-anatomy')
