from lib import *
K = LINE['k']
c = Canvas(900, 530)
c.text(20, 30, 'Names, objects and the index in .git', size=17, font='hd')

def ref(y, path, val, colour):
    c.rect(20, y, 260, 50, rx=8, cls='f-paper s-rule')
    c.raw('<rect x="20" y="%g" width="6" height="50" rx="3" fill="%s"/>' % (y, colour))
    c.text(36, y + 20, path, size=12.5, cls='f-mute', font='mono')
    c.text(36, y + 40, val, size=13.5, font='mono', weight=700)

ref(60, '.git/HEAD', 'ref: refs/heads/main', RED)
ref(134, 'refs/heads/main', 'e69d50d2f170c1f4…', ORANGE)
ref(194, 'refs/heads/ideas', 'a276bf6432bfe839…', ORANGE)
ref(254, 'refs/tags/v1.0', '9d8bb466978b5efd…', GREY)
ref(314, 'refs/tags/v0.1', 'e8b68bef16e32e14…', GREY)
c.arrow(150, 111, 150, 132, stroke=RED, sw=2.5, head=8)
c.text(160, 126, 'symbolic ref: names a branch', size=11.5, cls='f-mute')

# the commits, newest at the top
X = 740
ys = {'e69d50d': 159, 'a276bf6': 219, 'e8b68be': 339, 'efc0db5': 399}
msgs = {'e69d50d': 'Add goals', 'a276bf6': 'Add tea', 'e8b68be': 'Add shopping list', 'efc0db5': 'Start notes'}
c.line(X, 159, X, 399, stroke=K, sw=7)
for n, y in ys.items():
    c.station(X, y, K)
    c.text(X + 20, y - 2, n, size=12.5, font='mono', weight=700)
    c.text(X + 20, y + 15, msgs[n], size=12, cls='f-mute')
c.text(X - 20, 100, 'commit objects', size=13, cls='f-mute', anchor='middle', font='hd')
c.text(X - 20, 118, '(newest at the top)', size=11.5, cls='f-mute', anchor='middle')

c.arrow(282, 159, 726, 159, stroke=ORANGE, sw=2.5)
c.arrow(282, 219, 726, 219, stroke=ORANGE, sw=2.5)
c.arrow(282, 339, 726, 339, stroke=GREY, sw=2.5)
# annotated tag: ref -> tag object -> commit
c.rect(380, 252, 200, 56, rx=8, cls='f-panel s-rule')
c.text(392, 274, 'tag object 9d8bb46', size=12.5, font='mono', weight=700)
c.text(392, 293, 'tagger, message', size=12, cls='f-mute')
c.arrow(282, 279, 376, 279, stroke=GREY, sw=2.5)
c.arrow(582, 270, 727, 226, stroke=GREY, sw=2.5)
c.text(596, 300, 'peel: v1.0^{}', size=11.5, cls='f-mute', font='mono')

# index and working tree
c.box(20, 400, 420, 112, title='index  (.git/index)', colour=BLUE, size=12.5, mono_body=True,
      body=['100644 3258639… 0  README.md', '100644 049a15a… 0  goals.md', '100644 1946df5… 0  shopping.md'])
c.box(560, 440, 320, 72, title='working tree', colour=GREEN, size=12.5, body=['your files, on disk'])
c.arrow(556, 470, 444, 470, stroke=GREEN, sw=2.5)
c.text(500, 462, 'git add', size=11.5, cls='f-mute', anchor='middle', font='mono')
c.arrow(444, 494, 556, 494, stroke=BLUE, sw=2.5)
c.text(500, 510, 'git restore', size=11.5, cls='f-mute', anchor='middle', font='mono')
c.text(276, 425, 'the next commit, as a list', size=11.5, cls='f-mute')
c.save('k2-refs')
