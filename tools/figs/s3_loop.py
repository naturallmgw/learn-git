from lib import *
c = Canvas(900, 470)
c.text(20, 30, 'Three ways a security problem reaches you, and where GitHub helps', size=17, font='hd')
xs = [100, 265, 430, 595, 760]
lanes = [
    (150, BLUE, 'Code you use: Dependabot', [
        ('dependency graph', 'reads your manifests'),
        ('Dependabot alert', 'a version you use is bad'),
        ('security update', 'a pull request bumps it'),
        ('CI and review', 'tests run on the bump'),
        ('merged', 'the alert closes'),
    ]),
    (275, PINK, 'Code you write: code scanning', [
        ('push or pull request', 'or the weekly schedule'),
        ('CodeQL scan', 'traces data, source to sink'),
        ('code scanning alert', 'on the line, in the PR'),
        ('fix on a branch', 'or accept an Autofix'),
        ('merged', 'the next scan closes it'),
    ]),
    (400, GOLD, 'Holes others find: advisories', [
        ('SECURITY.md', 'says how to report'),
        ('private report', 'only maintainers see it'),
        ('draft advisory', 'fix in a private fork'),
        ('patched release', 'tag the fixed version'),
        ('published advisory', 'with a CVE and credits'),
    ]),
]
for y, col, title, st in lanes:
    c.text(20, y - 42, title, size=14, weight=700, fill=col)
    c.path('M%g %g H%g' % (xs[0], y, xs[-1]), stroke=col, sw=7)
    for i, (a, b) in enumerate(st):
        c.station(xs[i], y, col, r=9)
        c.text(xs[i], y + 28, a, size=12.5, cls='f-ink', anchor='middle', weight=700)
        c.text(xs[i], y + 45, b, size=11.5, cls='f-mute', anchor='middle')
# the Advisory Database feeds lane 1 and is fed by lane 3
c.rect(316, 46, 228, 44, rx=8, cls='f-panel s-rule')
c.text(430, 66, 'GitHub Advisory Database', size=12.5, cls='f-ink', anchor='middle', weight=700)
c.text(430, 81, 'known holes, by package and version', size=10.5, cls='f-mute', anchor='middle')
c.arrow(345, 90, xs[1] + 6, 150 - 14, cls='s-mute', sw=2)
c.path('M%g %g H%g V%g H%g' % (xs[-1] + 14, 400, 868, 68, 560), cls='s-mute', sw=2, dash='5 4')
c.arrow(560, 68, 546, 68, cls='s-mute', sw=2)
c.text(855, 230, 'warns everyone who uses it', size=11.5, cls='f-mute', anchor='middle', rotate=-90)
c.save('s3-loop')
