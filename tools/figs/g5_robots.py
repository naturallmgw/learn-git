from lib import *
c = Canvas(880, 420)
c.text(20, 30, 'release-please: commits pick the version, a pull request ships it', size=17, font='hd')
G, P = GREEN, PINK
pos = c.rail(70, 120, [
    ('a', 0, 0, [], G, 'release 1.1.0'),
    ('b', 1.4, 0, ['a'], G, 'fix: sort by time'),
    ('c', 2.8, 0, ['b'], G, 'feat: search'),
    ('d', 4.2, 0, ['c'], G, 'docs: typo'),
    ('r', 5.5, 1.6, ['d'], P, ''),
    ('m', 7.3, 0, ['d', 'r'], G, ''),
], dx=90, dy=70, ids=False, branches=[('main', 'm', G)], tags=[('v1.1.0', 'a'), ('v1.2.0', 'm')])
x, y = pos['r']
c.text(x - 50, y - 6, 'release PR:  chore(main): release 1.2.0', size=12, cls='f-ink', anchor='end', font='mono')
c.text(x - 50, y + 14, 'bumps package.json, adds the 1.2.0 part of CHANGELOG.md', size=11.5, cls='f-mute', anchor='end')
mx, my = pos['m']
c.lines(mx - 6, my + 34, ['PR merged:', 'tag v1.2.0 and the', 'GitHub Release appear'], size=11.5, cls='f-mute', gap=16)
# rules
y0 = 300
rules = [('fix:', 'PATCH', '1.1.0 → 1.1.1', GREEN), ('feat:', 'MINOR', '1.1.0 → 1.2.0', BLUE), ('feat!: or BREAKING CHANGE:', 'MAJOR', '1.1.0 → 2.0.0', RED)]
xs = [20, 300, 580]
for (k, part, ex, col), x0 in zip(rules, xs):
    c.rect(x0, y0, 270, 70, rx=10, cls='f-paper', stroke=col, sw=2)
    c.text(x0 + 14, y0 + 27, k, size=12.5, cls='f-ink', font='mono', weight=700)
    c.text(x0 + 14, y0 + 53, part, size=13, fill=col, font='mono', weight=700)
    c.text(x0 + 256, y0 + 53, ex, size=12.5, cls='f-mute', anchor='end')
c.text(20, 404, 'The biggest change since the last tag wins. docs:, chore: and test: alone release nothing.', size=12, cls='f-mute')
c.save('g5-robots')
