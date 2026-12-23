from lib import *
c = Canvas(880, 400)
c.text(20, 28, 'Where each undo command copies from, and to', size=17, font='hd')
Y = 95
c.box(30, Y, 210, 150, 'Working tree', ['your folder: the', 'files you edit'], colour=LINE['u'])
c.box(345, Y, 210, 150, 'Staging area', ['the next commit,', 'as staged so far'], colour=ORANGE)
c.box(655, Y, 210, 150, 'HEAD', ['the last commit'], colour=GREEN)
c.box(655, 290, 210, 90, 'Any older commit', ['HEAD~2, a tag, an id'], colour=GREY)
c.rect(46, Y + 88, 178, 48, rx=8, cls='f-panel s-rule', dash='4 3')
c.text(58, Y + 108, 'untracked files', size=13, cls='f-ink', font='mono')
c.text(58, Y + 126, 'in no other area', size=12, cls='f-mute')
# HEAD -> staging
c.arrow(655, 165, 558, 165, stroke=GREEN, sw=2.5)
c.text(606, 140, 'restore', size=12, anchor='middle', font='mono', cls='f-ink')
c.text(606, 155, '--staged', size=12, anchor='middle', font='mono', cls='f-ink')
# staging -> working
c.arrow(345, 165, 243, 165, stroke=ORANGE, sw=2.5)
c.text(294, 155, 'restore', size=12, anchor='middle', font='mono', cls='f-ink')
# -SW curve
c.path('M760 %g C760 48 135 48 135 %g' % (Y - 2, Y - 8), stroke=GREEN, sw=2, dash='5 4')
c.raw('<path d="M135 %g L129 %g L141 %g z" fill="%s"/>' % (Y - 2, Y - 12, Y - 12, GREEN))
c.text(448, 56, 'restore -SW  (both areas from HEAD)', size=12, anchor='middle', font='mono', cls='f-mute')
# older -> working
c.path('M655 335 H170 V249', stroke=GREY, sw=2.5)
c.raw('<path d="M170 247 L164 258 L176 258 z" fill="%s"/>' % GREY)
c.text(410, 326, 'restore --source=REV', size=12, anchor='middle', font='mono', cls='f-ink')
c.text(410, 355, '(add -SW to stage it too)', size=12, anchor='middle', cls='f-mute')
# clean
c.arrow(46, Y + 112, 22, 300, stroke=RED, sw=2.5)
c.text(14, 322, 'git clean -f', size=12, font='mono', cls='f-ink')
c.text(14, 339, 'deletes them', size=12, cls='f-mute')
c.save('u1-restore-map')
