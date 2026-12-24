from lib import *
c = Canvas(880, 400)
G = LINE['g']
c.text(20, 30, 'Anatomy of a workflow run', size=17, font='hd')
# events
c.text(20, 70, 'Events', size=13, cls='f-mute', weight=700)
ev = [('push', 110), ('pull_request', 175), ('workflow_dispatch', 240)]
for name, y in ev:
    c.pill(100, y, name, G, filled=False, size=12)
    c.arrow(170, y - 9, 236, 160 if y < 200 else 200, cls='s-mute', sw=1.8)
c.text(100, 270, 'Run workflow button', size=11, cls='f-mute', anchor='middle')
c.text(100, 288, '(manual)', size=11, cls='f-mute', anchor='middle')
# workflow box
c.box(240, 50, 380, 300, title='Workflow: .github/workflows/hello.yml', colour=G, size=12)
c.text(256, 98, 'name: Hello', size=12, font='mono', cls='f-mute')
c.text(256, 116, 'on: [push, pull_request, workflow_dispatch]', size=12, font='mono', cls='f-mute')
# job box
c.rect(256, 132, 348, 200, rx=8, cls='f-panel s-rule')
c.text(270, 156, 'Job: greet', size=14, font='hd')
c.text(270, 176, 'runs-on: ubuntu-latest', size=12, font='mono', cls='f-mute')
steps = [('Step 1', 'uses: actions/checkout@v4', 'an action'),
         ('Step 2', 'run: echo "Hello, ..."', 'a shell command'),
         ('Step 3', 'run: ls -la; git log', 'more commands')]
for i, (a, b, d) in enumerate(steps):
    y = 196 + i * 44
    c.rect(270, y, 320, 36, rx=6, cls='f-paper s-rule')
    c.text(282, y + 15, a, size=11, cls='f-mute', weight=700)
    c.text(282, y + 30, b, size=12, font='mono', cls='f-ink')
    c.text(580, y + 15, d, size=11, cls='f-mute', anchor='end')
# runner
c.box(660, 50, 200, 180, title='Runner', colour=BLUE, size=12,
      body=['a fresh virtual machine', 'for this one job', '', 'runs the steps in order', 'and records a log line', 'for everything printed'])
c.arrow(606, 180, 656, 160, stroke=BLUE, sw=2.5, label='')
# result
c.rect(660, 260, 200, 70, rx=10, cls='f-paper s-rule')
c.text(676, 284, '✓', size=18, fill=GREEN, weight=700)
c.text(700, 284, 'every step exits 0', size=12, cls='f-ink')
c.text(676, 314, '✗', size=18, fill=RED, weight=700)
c.text(700, 314, 'a step exits non-zero', size=12, cls='f-ink')
c.arrow(760, 234, 760, 256, cls='s-mute', sw=1.8)
c.text(20, 384, 'An event starts the workflow; each job gets its own runner; the steps run one after another, and the job passes only if every step does.', size=12.5, cls='f-mute')
c.save('g1-anatomy')
