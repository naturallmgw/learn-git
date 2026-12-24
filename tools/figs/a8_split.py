from lib import *
c = Canvas(880, 330)
c.text(20, 28, 'The same work, as one commit or as a story', size=17, font='hd')
c.text(20, 70, 'One commit for everything', size=14, font='hd', cls='f-mute')
c.rail(70, 120, [('a', 0, 0, [], GREY, 'Start timetable'), ('b', 2, 0, ['a'], RED, 'Update stuff')], dx=170, ids=False,
       branches=[('main', 'b', GREY)])
c.text(450, 116, '4 files, 3 unrelated changes, 1 vague message:', size=12, cls='f-mute')
c.text(450, 134, 'hard to review, impossible to undo one part', size=12, cls='f-mute')
c.text(20, 200, 'One commit per change', size=14, font='hd', cls='f-mute')
c.rail(70, 250, [('a', 0, 0, [], GREEN, 'Start timetable'), ('b', 1, 0, ['a'], GREEN, 'Fix route 5 times'),
                 ('c', 2, 0, ['b'], GREEN, 'Add CSV export'), ('d', 3, 0, ['c'], GREEN, 'Fix typo in README')], dx=200, ids=False,
       branches=[('main', 'd', GREEN)])
c.save('a8-split')
