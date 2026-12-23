from lib import *
c = Canvas(880, 330)
B = LINE['b']
c.text(20, 30, 'Both branches changed the same line', size=17, font='hd')
c.rail(70, 200, [
    ('a648359', 0, 0, [], GREEN, 'Start timetable'),
    ('2e4626e', 1.6, 0, ['a648359'], GREEN, 'Computing'),
    ('3a9ba52', 1.6, -1.3, ['a648359'], B, 'Lab day'),
], branches=[('main', '2e4626e', GREEN), ('sam-wednesday', '3a9ba52', B)], head='main', dx=110, dy=80)
c.path('M262 200 C300 200 310 170 346 170', stroke=GREY, sw=3, dash='4 6')
c.path('M262 96 C300 96 310 170 346 170', stroke=GREY, sw=3, dash='4 6')
c.text(318, 236, 'git merge', size=12, cls='f-mute', anchor='middle', font='mono')
# the paused merge: the file with markers
c.rect(350, 70, 500, 220, rx=10, cls='f-paper s-rule')
c.rect(350, 70, 500, 30, rx=10, fill=RED)
c.text(366, 91, 'timetable.txt while the merge is paused', size=13, fill='#ffffff', weight=700)
rows = [('Monday: Maths', 'f-mute'), ('Tuesday: Physics', 'f-mute'), ('<<<<<<< HEAD', None), ('Wednesday: Computing', None),
        ('=======', None), ('Wednesday: Chemistry lab', None), ('>>>>>>> sam-wednesday', None), ('Thursday: English', 'f-mute')]
for i, (t, cls) in enumerate(rows):
    y = 124 + i * 21
    if t.startswith('Wednesday: Comp'): c.rect(362, y - 15, 476, 20, rx=4, fill=GREEN, opacity=0.18)
    if t.startswith('Wednesday: Chem'): c.rect(362, y - 15, 476, 20, rx=4, fill=B, opacity=0.2)
    c.text(370, y, t, size=13, cls=cls or 'f-ink', font='mono', weight=700 if t[0] in '<=>' else None)
c.text(680, 166, 'ours (main)', size=12, fill=GREEN, weight=700)
c.text(680, 208, 'theirs (the branch)', size=12, fill=B, weight=700)
c.text(20, 316, 'Edit the file to what it should say, delete the markers, git add it, then git merge --continue.', size=13, cls='f-mute')
c.save('b3-conflict')
