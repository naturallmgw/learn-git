from lib import *
c = Canvas(820, 280)
B = LINE['b']
c.text(20, 30, 'Detached HEAD: HEAD points at a commit, not at a branch', size=16, font='hd')
c.rail(70, 200, [
    ('85daf82', 0, 0, [], GREEN, 'Start notes'),
    ('c48aba6', 1, 0, ['85daf82'], GREEN, 'Add shopping'),
    ('0ca15ef', 2, 0, ['c48aba6'], GREEN, 'Add tea'),
    ('d957de3', 1, -1.6, ['85daf82'], GREY, 'Try a new title'),
], branches=[('main', '0ca15ef', GREEN)], head=('detached', 'd957de3'), dx=130, dy=60)
c.box(470, 80, 330, 125, title='What to do', body=[
    'Just looking? Safe: git switch - to go back.',
    'Committed here? Name it before you leave:',
    '  git switch -c new-title',
    'Already left? git branch new-title HEAD@{1}',
], colour=B, size=13)
c.text(20, 268, 'A commit made while detached moves only HEAD. Once HEAD leaves, no name points at it.', size=13, cls='f-mute')
c.save('b1-detached')
