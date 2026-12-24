from lib import *
c = Canvas(880, 430)
R = LINE['u']
c.text(20, 30, 'Deleting the file adds a commit. Rewriting removes it from every commit.', size=17, font='hd')
def key(x, y):
    c.circle(x, y, 7, fill='none', stroke=GOLD, sw=2.5)
    c.line(x + 7, y, x + 22, y, stroke=GOLD, sw=2.5)
    c.line(x + 17, y, x + 17, y + 6, stroke=GOLD, sw=2.5)
    c.line(x + 22, y, x + 22, y + 6, stroke=GOLD, sw=2.5)
c.text(20, 70, 'git rm config.env, then commit', size=14, font='mono', cls='f-ink', weight=700)
pos = c.rail(80, 130, [
    ('449775c', 0, 0, [], R, 'Start'),
    ('b8dc59c', 1, 0, ['449775c'], R, 'Add bus times'),
    ('217b844', 2, 0, ['b8dc59c'], R, 'Add live arrivals'),
    ('632d61f', 3, 0, ['217b844'], R, 'Add ferry times'),
    ('41d8f9b', 4, 0, ['632d61f'], R, 'Remove config.env'),
], branches=[('main', '41d8f9b', R)], head='main', dx=150)
for n in ('217b844', '632d61f'):
    x, y = pos[n]; key(x - 12, y - 30)
c.text(80, 200, 'The key is still inside two commits. Anyone who clones can run git show 217b844:config.env.', size=13, cls='f-mute')
c.line(20, 225, 860, 225, cls='s-rule', sw=1)
c.text(20, 262, 'git filter-repo --invert-paths --path config.env', size=14, font='mono', cls='f-ink', weight=700)
G = GREEN
pos2 = c.rail(80, 320, [
    ('449775c', 0, 0, [], G, 'Start'),
    ('b8dc59c', 1, 0, ['449775c'], G, 'Add bus times'),
    ('9eb6664', 2, 0, ['b8dc59c'], G, 'Add live arrivals'),
    ('7c25072', 3, 0, ['9eb6664'], G, 'Add ferry times'),
], branches=[('main', '7c25072', G)], head='main', dx=150)
c.text(620, 314, '"Remove config.env" became', size=12.5, cls='f-mute')
c.text(620, 331, 'empty, so it was dropped', size=12.5, cls='f-mute')
c.text(80, 390, 'Commits before the leak keep their ids. Every commit from the leak onwards gets a new id,', size=13, cls='f-mute')
c.text(80, 408, 'so everyone with a copy has a different history from now on: this is why you must force-push.', size=13, cls='f-mute')
c.save('u5-history')
