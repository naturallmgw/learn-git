from lib import *
c = Canvas(900, 400)
c.text(20, 30, 'GitHub\u2019s main after each merge button (newest at the top)', size=17, font='hd')
G, O = GREEN, ORANGE
top, gap = 108, 50

def col(x, title, sub):
    c.text(x, 64, title, size=14, font='hd')
    c.text(x, 82, sub, size=11, cls='f-mute')

def track(x, y1, y2, colour):
    c.path('M%g %g V%g' % (x, y1, y2), stroke=colour, sw=7)

def st(x, y, colour, label, merge=False, mono_id=None):
    c.station(x, y, colour, merge=merge)
    c.text(x + 22, y + 4, label, size=11.5)

# 1. merge commit
x = 30
col(x, 'Create a merge commit', 'branch commits kept, plus a merge commit')
mx, bx = x + 12, x + 42
ys = [top + i * gap for i in range(6)]
track(mx, ys[0], ys[5], G)
yR = ys[4] + 12
c.path('M%g %g L%g %g V%g L%g %g' % (mx, yR, bx, yR - 30, ys[0] + 30, mx, ys[0]), stroke=O, sw=7)
c.station(mx, ys[0], G, merge=True); c.text(mx + 22, ys[0] + 4, 'Merge pull request #3 from', size=11.5)
c.text(mx + 22, ys[0] + 19, 'mitu/add-search', size=11.5)
for i, m in enumerate(['Label the search box', 'Search as you type', 'Add search box']):
    yy = ys[1] + 8 + i * 45
    c.station(bx, yy, O); c.text(bx + 20, yy + 4, m, size=11.5, cls='f-mute')
st(mx, ys[4] + 12, G, '  Add recipe list'); st(mx, ys[5], G, '  Start recipe site')

# 2. squash
x = 330
col(x, 'Squash and merge', 'one new commit for the whole pull request')
mx = x + 12
track(mx, ys[0], ys[2] + 30, G)
st(mx, ys[0], G, 'Add search box (#3)')
c.text(mx + 22, ys[0] + 20, '* Add search box', size=11, cls='f-mute')
c.text(mx + 22, ys[0] + 35, '* Search as you type', size=11, cls='f-mute')
c.text(mx + 22, ys[0] + 50, '* Label the search box', size=11, cls='f-mute')
st(mx, ys[1] + 30, G, 'Add recipe list'); st(mx, ys[2] + 30, G, 'Start recipe site')
c.text(x, ys[3] + 34, 'The branch\u2019s 3 commits stay on the', size=11.5, cls='f-mute')
c.text(x, ys[3] + 50, 'branch only. Delete it with git branch -D.', size=11.5, cls='f-mute')

# 3. rebase
x = 620
col(x, 'Rebase and merge', 'each commit copied onto main, new ids')
mx = x + 12
track(mx, ys[0], ys[4], G)
for i, m in enumerate(['Label the search box', 'Search as you type', 'Add search box', 'Add recipe list', 'Start recipe site']):
    st(mx, ys[i], G, m)
c.text(x, ys[5] + 4, 'Straight line, every commit kept.', size=11.5, cls='f-mute')
c.line(310, 60, 310, 390, cls='s-rule', sw=1.2, dash='4 5')
c.line(600, 60, 600, 390, cls='s-rule', sw=1.2, dash='4 5')
c.save('w2-merge-buttons')
