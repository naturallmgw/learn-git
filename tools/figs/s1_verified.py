from lib import *
c = Canvas(900, 440)
S = LINE['s']
c.text(20, 32, 'How a commit earns the Verified badge', size=17, font='hd')

# the signed commit object
c.box(20, 56, 330, 214, title='A signed commit, as Git stores it', colour=S, size=12)
rows = ['tree 6f1c...', 'parent 0a9e...', 'author Mitu Akter', '  <mitu@example.com>', 'committer Mitu Akter', '  <mitu@example.com>', 'gpgsig -----BEGIN SSH SIGNATURE-----', '  U1NIU0lH...']
for i, r in enumerate(rows):
    x = 34 + (14 if r.startswith('  ') else 0)
    hl = r.startswith('gpgsig') or r.startswith('  U1')
    c.text(x, 104 + i * 20, r.strip(), size=11.5, font='mono', cls='f-ink' if hl else 'f-mute', weight=700 if hl else None)
c.text(34, 262, 'signed with the private key in ~/.ssh', size=11.5, cls='f-mute')

# checks
c.text(400, 72, 'When it is pushed, GitHub asks three questions', size=13, weight=700, cls='f-ink')
qs = [('1', 'Does the signature match this commit?', 'a changed byte would break it'),
      ('2', 'Is the key a signing key on a GitHub account?', 'Settings > SSH and GPG keys'),
      ('3', 'Is the committer email verified on that account?', 'Settings > Emails')]
for i, (n, q, d) in enumerate(qs):
    y = 92 + i * 56
    c.circle(414, y + 14, 12, fill=S, stroke=S)
    c.text(414, y + 19, n, size=13, fill='#ffffff', anchor='middle', weight=700)
    c.text(436, y + 12, q, size=13, cls='f-ink')
    c.text(436, y + 30, d, size=11.5, cls='f-mute')
c.arrow(352, 160, 394, 160, stroke=S, sw=2.5)
# results
c.pill(470, 290, 'Verified', GREEN, size=13)
c.text(530, 285, 'all three yes', size=12.5, cls='f-mute')
c.pill(470, 322, 'Unverified', ORANGE, filled=False, size=13)
c.text(530, 317, 'signed, but a check failed', size=12.5, cls='f-mute')
c.rect(426, 334, 88, 22, rx=11, cls='f-paper s-rule', dash='3 3')
c.text(470, 350, 'no badge', size=12, cls='f-mute', anchor='middle')
c.text(530, 349, 'not signed at all (or Unverified,', size=12.5, cls='f-mute')
c.text(530, 367, 'if the author turned on vigilant mode)', size=12.5, cls='f-mute')

# the forger
c.rect(20, 292, 330, 92, rx=10, cls='f-panel s-rule')
c.text(34, 316, 'Anyone can type your name', size=13, weight=700, cls='f-ink')
c.text(34, 338, 'git -c user.name="Mitu Akter" \\', size=11.5, font='mono', cls='f-mute')
c.text(62, 356, '-c user.email=mitu@example.com commit', size=11.5, font='mono', cls='f-mute')
c.text(34, 374, 'makes a commit that says Mitu, but has no signature', size=11.5, cls='f-mute')
c.text(20, 420, 'The author line is just text. The signature is the proof, and only the private key can make it.', size=12.5, cls='f-mute')
c.save('s1-verified')
