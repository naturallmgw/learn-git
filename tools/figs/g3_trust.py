from lib import *
c = Canvas(900, 430)
G = LINE['g']
c.text(20, 32, 'A deploy with an approval gate and no stored password', size=17, font='hd')

# row 1: what happens on GitHub
c.text(20, 66, 'On GitHub', size=12.5, cls='f-mute', weight=700)
# 1 push
c.box(20, 78, 190, 118, title='1  Push to main', colour=G, size=12,
      body=['starts the Release', 'workflow; tests run', 'first, as usual'])
# 2 job waits
c.box(250, 78, 250, 118, title='2  Job: deploy', colour=G, size=12,
      body=['environment: production', 'waits before it starts:', 'Mitu must approve'])
# 3 approve
c.box(540, 78, 340, 118, title='3  Review deployments', colour=GOLD, size=12,
      body=['a required reviewer presses', 'Approve and deploy. Only now does', 'the job get a runner and the', "environment's variables and secrets"])
c.arrow(212, 137, 246, 137, stroke=G, sw=2.5)
c.arrow(502, 137, 536, 137, stroke=G, sw=2.5)

# row 2: proving who it is
c.text(880, 236, 'Proving who it is (OIDC)', size=12.5, cls='f-mute', weight=700, anchor='end')
c.box(20, 248, 290, 128, title='4  GitHub signs a token', colour=BLUE, size=12,
      body=['the job asks for it (id-token: write)', 'sub: repo:mitu/timetable:', '', 'valid for minutes, this job only'])
c.text(70, 248 + 26 + 12 * 1.6 + 2 * 12 * 1.45, 'environment:production', size=12, cls='f-mute')
c.box(350, 248, 260, 128, title='5  AWS checks it', colour=ORANGE, size=12,
      body=['is the signature GitHub\'s?', 'does sub match the role\'s', 'trust policy exactly?', 'yes: keys that expire in an hour'])
c.box(650, 248, 230, 128, title='6  Deploy', colour=GREEN, size=12,
      body=['aws s3 sync dist/ ...', 'runs with the short-lived', 'keys; they die with', 'the job'])
c.arrow(700, 198, 165, 244, cls='s-mute', sw=1.8, curve=0.06)
c.arrow(312, 312, 346, 312, stroke=BLUE, sw=2.5)
c.arrow(612, 312, 646, 312, stroke=ORANGE, sw=2.5)

c.rect(20, 390, 860, 30, rx=8, cls='f-panel s-rule')
c.text(34, 410, 'Nothing long-lived is stored: no AWS key in Secrets, nothing to leak or rotate. GitHub vouches for the job; AWS decides what it may do.', size=12, cls='f-ink')
c.save('g3-trust')
