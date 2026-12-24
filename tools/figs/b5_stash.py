from lib import *
c = Canvas(900, 432)
B = LINE['b']
c.text(20, 30, 'Stash: park your changes on a siding, do something else, bring them back', size=16, font='hd')
panels = [
    (20, '1. git stash push -u', True, False, ['week.txt: clean', 'colours.css: (stashed)'], 'Changes saved as a stash commit;', 'the folder matches Add Thursday.'),
    (315, '2. fix main, come back', True, True, ['week.txt: clean', 'colours.css: (stashed)'], 'main gets its fix. The stash waits,', 'still hanging off Add Thursday.'),
    (610, '3. git stash pop', False, True, ['week.txt: modified', 'colours.css: untracked'], 'Changes are back in the folder', 'and the stash entry is dropped.'),
]
for x, title, has_stash, has_fix, files, n1, n2 in panels:
    c.rect(x, 50, 270, 365, rx=12, cls='f-panel s-rule', sw=1.2)
    c.text(x + 16, 80, title, size=15, font='hd')
    cm = [('Start', 0, 0, [], GREEN, ''), ('Thu', 1, 0, ['Start'], B, '')]
    br = [('feature/friday', 'Thu', B)]
    if has_fix:
        cm.append(('Fix', 2, -1, ['Start'], GREEN, ''))
        br.append(('main', 'Fix', GREEN))
    if has_stash:
        cm.append(('WIP', 2, 1, ['Thu'], GREY, ''))
    c.rail(x + 40, 250, cm, branches=br, head='feature/friday', dx=88, dy=58, size=12, ids=False)
    if has_stash:
        c.pill(x + 40 + 2 * 88 - 10, 345, 'stash@{0}', GREY, filled=False, size=11)
    c.rect(x + 16, 352, 238, 50, rx=8, cls='f-paper s-rule', sw=1)
    c.text(x + 28, 372, files[0], size=12, font='mono')
    c.text(x + 28, 392, files[1], size=12, font='mono')
    c.text(x + 16, 108, n1, size=12, cls='f-mute')
    c.text(x + 16, 124, n2, size=12, cls='f-mute')
c.save('b5-stash')
