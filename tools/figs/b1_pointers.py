from lib import *
c = Canvas(880, 270)
B = LINE['b']
c.text(20, 30, 'After git branch idea', size=16, font='hd')
c.text(20, 50, 'two names, one commit', size=13, cls='f-mute')
c.rail(60, 170, [
    ('85daf82', 0, 0, [], GREEN, 'Start notes'),
    ('c48aba6', 1, 0, ['85daf82'], GREEN, 'Add shopping'),
    ('0ca15ef', 2, 0, ['c48aba6'], GREEN, 'Add tea'),
], branches=[('idea', '0ca15ef', B), ('main', '0ca15ef', GREEN)], head='main', dx=110)
c.line(420, 20, 420, 225, cls='s-rule', sw=1.5, dash='4 5')
c.text(450, 30, 'After git switch idea, then a commit', size=16, font='hd')
c.text(450, 50, 'idea moves forward; main stays put', size=13, cls='f-mute')
c.rail(490, 170, [
    ('85daf82', 0, 0, [], GREEN, 'Start notes'),
    ('c48aba6', 1, 0, ['85daf82'], GREEN, 'Add shopping'),
    ('0ca15ef', 2, 0, ['c48aba6'], GREEN, 'Add tea'),
    ('74840f2', 3, 0, ['0ca15ef'], B, 'Add ideas'),
], branches=[('main', '0ca15ef', GREEN), ('idea', '74840f2', B)], head='idea', dx=110)
c.text(20, 255, 'A branch is a label on a commit. HEAD names the label that moves when you commit.', size=13, cls='f-mute')
c.save('b1-pointers')
