from lib import *
c = Canvas(860, 300)
c.text(20, 30, 'The life of a file', size=17, font='hd')
states = [('Untracked', 'Git has never been told', GREY), ('Staged', 'in the next commit', BLUE), ('Unmodified', 'same as the last commit', GREEN), ('Modified', 'changed, not staged', ORANGE)]
xs = [20, 240, 460, 680]
for x, (t, s, col) in zip(xs, states):
    c.rect(x, 80, 160, 64, rx=12, cls='f-paper', stroke=col, sw=2.5)
    c.text(x + 80, 106, t, size=15, font='hd', anchor='middle')
    c.text(x + 80, 128, s, size=12, cls='f-mute', anchor='middle')
c.arrow(182, 112, 238, 112, stroke=BLUE, sw=2.5); c.text(210, 104, 'add', size=12, font='mono', anchor='middle')
c.arrow(402, 112, 458, 112, stroke=GREEN, sw=2.5); c.text(430, 104, 'commit', size=12, font='mono', anchor='middle')
c.arrow(622, 112, 678, 112, stroke=ORANGE, sw=2.5); c.text(650, 104, 'edit', size=12, font='mono', anchor='middle')
# modified -> staged (curve below)
c.path('M760 146 C760 205, 320 205, 320 148', stroke=BLUE, sw=2.5)
c.raw('<path d="M320 146 L314 158 L326 158 z" fill="%s"/>' % BLUE)
c.text(540, 212, 'git add again (stage the new version)', size=12, font='mono', anchor='middle')
# unmodified -> untracked via git rm --cached
c.path('M540 146 C540 280, 100 280, 100 148', cls='s-mute', sw=1.5, dash='4 4')
c.raw('<path d="M100 146 L94 158 L106 158 z" class="f-mute"/>')
c.text(320, 290, 'git rm --cached (stop tracking, keep the file)', size=12, cls='f-mute', anchor='middle')
c.save('a5-states')
