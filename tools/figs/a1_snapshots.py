from lib import *
c = Canvas(860, 315)
c.text(20, 30, 'Two ways to keep old versions', size=17, font='hd')
c.box(20, 50, 340, 250, title='Copying files by hand', body=[], colour=RED, size=13)
names = ['essay.docx', 'essay_v2.docx', 'essay_final.docx', 'essay_final_2.docx', 'essay_FINAL_really.docx', 'essay_Sam_edits.docx']
for i, n in enumerate(names):
    c.rect(40, 94 + i * 28, 22, 20, rx=3, cls='f-paper s-rule')
    c.text(72, 109 + i * 28, n, size=13, font='mono')
c.text(190, 284, 'Which one is the latest? What changed? Why?', size=12, cls='f-mute', anchor='middle')
c.box(400, 50, 440, 250, title='Git: one folder, a history of snapshots', body=[], colour=GREEN, size=13)
c.rail(450, 150, [
    ('a1f3c20', 0, 0, [], GREEN, 'Start essay'),
    ('7d0e9b1', 1, 0, ['a1f3c20'], GREEN, 'Add intro'),
    ('3c88e4a', 2, 0, ['7d0e9b1'], GREEN, "Sam's edits"),
    ('e05b7f2', 3, 0, ['3c88e4a'], GREEN, 'Final draft'),
], branches=[('main', 'e05b7f2', GREEN)], head='main', dx=110)
c.lines(420, 228, ['Still one file, essay.docx. Each commit keeps the whole folder', 'as it was, with a message, an author and a time.', 'You can go back to any of them in seconds.'], size=12, cls='f-mute')
c.save('a1-snapshots')
