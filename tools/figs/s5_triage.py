from lib import *
c = Canvas(790, 420)
S = LINE['s']
c.text(20, 30, 'Triage: every new issue gets a decision, not a silence', size=17, font='hd')
y0 = 205
# the main line: issue arrives, gets read
c.path('M%g %g H%g' % (90, y0, 330), stroke=S, sw=7)
c.station(90, y0, S, r=9)
c.text(90, y0 + 30, 'opened with a form', size=12.5, cls='f-ink', anchor='middle', weight=700)
c.text(90, y0 + 47, 'label: triage', size=11.5, cls='f-mute', anchor='middle', font='mono')
c.station(250, y0, S, r=9)
c.text(250, y0 + 30, 'read it, try to', size=12.5, cls='f-ink', anchor='middle', weight=700)
c.text(250, y0 + 47, 'reproduce it', size=12.5, cls='f-ink', anchor='middle', weight=700)
c.text(250, y0 + 66, 'within a week', size=11.5, cls='f-mute', anchor='middle')
dests = [
    (65, ORANGE, 'needs more information', 'label needs: more info; the stale', 'workflow closes it if nobody answers'),
    (135, PURPLE, 'a question, not a bug', 'Convert to discussion, so the', 'answer helps the next person too'),
    (205, GREY, 'duplicate', 'comment Duplicate of #N and close;', 'the original gets the reactions'),
    (275, RED, 'not planned', 'thank them, say why, close as', 'not planned (a saved reply helps)'),
    (345, GREEN, 'accepted', 'bug or enhancement, plus good first', 'issue or help wanted, a milestone'),
]
jx, ex = 330, 520
for y, col, title, l1, l2 in dests:
    dy = abs(y - y0)
    if dy:
        c.path('M%g %g L%g %g H%g' % (jx, y0, jx + 40 + dy * 0.25, y, ex), stroke=col, sw=7)
    else:
        c.path('M%g %g H%g' % (jx, y0, ex), stroke=col, sw=7)
    c.station(ex, y, col, r=9)
    c.text(ex + 22, y - 8, title, size=13.5, cls='f-ink', weight=700)
    c.text(ex + 22, y + 9, l1, size=11.5, cls='f-mute')
    c.text(ex + 22, y + 24, l2, size=11.5, cls='f-mute')
c.station(jx, y0, S, r=9)
c.rect(20, 310, 330, 96, rx=8, cls='f-panel s-rule')
c.text(34, 332, 'Files that sort issues before you see them', size=12.5, cls='f-ink', weight=700)
c.lines(34, 352, ['issue forms add labels and ask the right questions;', 'config.yml sends questions to Discussions and', 'security reports to private reporting'], size=11.5, cls='f-mute', gap=17)
c.save('s5-triage')
