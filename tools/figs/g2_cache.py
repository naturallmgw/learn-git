from lib import *
c = Canvas(860, 300)
G = LINE['g']
c.text(20, 30, 'How the dependency cache saves time', size=17, font='hd')
c.box(20, 56, 250, 150, title='Key', colour=G, size=12, body=["the runner's OS plus a hash", 'of package-lock.json'])
c.text(34, 150, 'same lock file → same key', size=11.5, cls='f-ink')
c.text(34, 170, 'changed lock file → new key', size=11.5, cls='f-ink')
# hit
c.box(330, 56, 240, 100, title='Cache hit', colour=GREEN, size=12, body=['restore ~/.npm in seconds', 'npm ci installs from it'])
c.box(330, 176, 240, 100, title='Cache miss', colour=ORANGE, size=12, body=['npm ci downloads everything', 'cache saved at the end of the job'])
c.arrow(272, 110, 326, 100, stroke=GREEN, sw=2.2, label='found')
c.arrow(272, 150, 326, 216, stroke=ORANGE, sw=2.2, label='')
c.text(318, 236, 'not found', size=12, cls='f-mute', anchor='end')
c.box(630, 56, 210, 220, title='Rules', colour=BLUE, size=11.5, body=['saved per repository', 'read by later runs on the', 'same branch or the', 'default branch', '', 'unused entries expire;', 'oldest go first when full'])
c.text(20, 292, 'setup-node with cache: npm does all of this for you; actions/cache lets you choose the folder and the key yourself.', size=12.5, cls='f-mute')
c.save('g2-cache')
