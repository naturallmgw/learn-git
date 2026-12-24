from lib import *
c = Canvas(880, 380)
c.text(20, 30, 'REST: many addresses. GraphQL: one address, your own query', size=17, font='hd')
# REST
c.text(20, 66, 'REST', size=15, font='hd', fill=BLUE)
eps = ['GET repos/mitu/timetable', 'GET repos/mitu/timetable/issues', 'GET repos/mitu/timetable/releases']
for i, e in enumerate(eps):
    y = 84 + i * 62
    c.rect(20, y, 250, 40, rx=8, cls='f-paper s-rule')
    c.text(32, y + 25, e, size=11.5, font='mono', cls='f-ink')
    c.arrow(272, y + 20, 330, y + 20, stroke=BLUE, sw=2)
    c.rect(334, y, 92, 40, rx=8, fill=BLUE, opacity=0.15)
    c.text(380, y + 17, '{ … 90', size=11, anchor='middle', font='mono', cls='f-ink')
    c.text(380, y + 32, 'fields }', size=11, anchor='middle', font='mono', cls='f-ink')
c.text(20, 290, '3 calls, each answer in a fixed', size=12, cls='f-mute')
c.text(20, 306, 'shape with every field', size=12, cls='f-mute')
# GraphQL
gx = 470
c.text(gx, 66, 'GraphQL', size=15, font='hd', fill=PINK)
q = ['POST graphql', 'repository(owner, name) {', '  stargazerCount', '  issues(states: OPEN)', '    { totalCount }', '  releases(last: 3)', '    { nodes { tagName } }', '}']
c.rect(gx, 84, 230, 186, rx=8, cls='f-paper s-rule')
for i, l in enumerate(q):
    c.text(gx + 12, 106 + i * 21, l, size=11.5, font='mono', cls='f-ink', weight=700 if i == 0 else None)
c.arrow(gx + 232, 177, gx + 268, 177, stroke=PINK, sw=2)
c.rect(gx + 272, 120, 120, 114, rx=8, fill=PINK, opacity=0.15)
for i, l in enumerate(['{ "data": {', ' stars: 12,', ' open: 4,', ' tags: [3] }}']):
    c.text(gx + 282, 142 + i * 22, l, size=11, font='mono', cls='f-ink')
c.text(gx, 290, '1 call, the answer shaped like', size=12, cls='f-mute')
c.text(gx, 306, 'the query: only what you asked for', size=12, cls='f-mute')
c.text(20, 356, 'Both are signed in as you through gh api; pick REST for quick reads and changes, GraphQL to combine data.', size=13, cls='f-mute')
c.save('g6-api')
