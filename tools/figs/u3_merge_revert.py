from lib import *
c = Canvas(900, 320)
R = LINE['u']; O = ORANGE
c.text(20, 30, 'Reverting a merge undoes its changes, not the merge itself', size=17, font='hd')
pos = c.rail(90, 200, [
    ('X', 0, 0, [], R, 'Remove dark theme'),
    ('F1', 1, -1.6, ['X'], O, 'Add bus fares'),
    ('F2', 2, -1.6, ['F1'], O, 'Add train fares'),
    ('M', 3, 0, ['X', 'F2'], R, 'Merge fares'),
    ('R', 4, 0, ['M'], R, 'Revert -m 1'),
    ('F3', 5, -1.6, ['F2'], O, 'Explain fares'),
    ('M2', 6, 0, ['R', 'F3'], R, 'Merge again'),
], branches=[('fares', 'F3', O)], dx=110, dy=60)
x, y = pos['M2']
c.pill(x + 78, y + 9, 'HEAD → main', R, size=12)
c.text(20, 284, 'The second merge starts from the merge base F2, so it brings only F3. The fares from F1 and F2 stay removed,', size=13, cls='f-mute')
c.text(20, 304, 'because R took them out. To get them back: revert R (the revert of the revert) before merging again.', size=13, cls='f-mute')
c.save('u3-merge-revert')
