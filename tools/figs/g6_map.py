from lib import *
c = Canvas(880, 360)
P = LINE['g']
c.text(20, 30, 'Two tools, one GitHub', size=17, font='hd')
# your computer
c.rect(20, 56, 330, 250, rx=12, cls='f-panel s-rule')
c.text(36, 82, 'Your computer', size=14, font='hd')
c.box(40, 100, 290, 80, title='git', body=['commit, branch, merge, rebase'], colour=GREEN, size=12)
c.box(40, 200, 290, 80, title='gh', body=['issues, PRs, runs, releases, api'], colour=P, size=12)
# github
c.rect(540, 56, 320, 250, rx=12, cls='f-panel s-rule')
c.text(556, 82, 'GitHub', size=14, font='hd')
c.box(560, 100, 280, 80, title='Repository', body=['commits, branches, tags'], colour=GREEN, size=12)
c.box(560, 200, 280, 80, title='REST + GraphQL API', body=['everything else about it'], colour=P, size=12)
c.arrow(332, 140, 556, 140, stroke=GREEN, sw=3, label='push, fetch (Git protocol)')
c.arrow(332, 240, 556, 240, stroke=P, sw=3, label='HTTPS calls to api.github.com')
c.arrow(700, 196, 700, 184, stroke=GREY, sw=2, head=7)
c.text(712, 192, 'the API reads the repo too', size=11, cls='f-mute')
c.arrow(185, 196, 185, 184, stroke=GREY, sw=2, head=7)
c.text(197, 192, 'gh pr checkout runs git', size=11, cls='f-mute')
c.text(20, 340, 'Git moves commits; gh handles the rest of GitHub. gh api lets you make any API call yourself.', size=13, cls='f-mute')
c.save('g6-map')
