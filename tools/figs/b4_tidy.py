from lib import *
c = Canvas(900, 560)
B = LINE['b']
def graph(y, ghost_e=False):
    return [
        ('Start', 0, 0, [], GREEN, ''),
        ('Score', 1, 0, ['Start'], GREEN, ''),
        ('Menu', 2, -1, ['Score'], B, ''),
        ('M1', 3, 0, ['Score', 'Menu'], GREEN, ''),
        ('Font', 4, 1, ['M1'], PURPLE, '', ghost_e),
        ('Lv1', 4, -1, ['M1'], BLUE, ''),
        ('Lv2', 5, -1, ['Lv1'], BLUE, ''),
        ('M2', 6, 0, ['M1', 'Lv2'], GREEN, ''),
        ('Jump', 7, 0, ['M2'], GREEN, ''),
        ('HUD', 8, 0, ['Jump'], GREEN, ''),
        ('Sound', 9, 1, ['HUD'], TEAL, ''),
    ]
c.text(20, 32, 'Before: six branch names, three of them finished long ago', size=16, font='hd')
c.rail(48, 150, graph(150), branches=[
    ('old-menu', 'Menu', GREY), ('feature/levels', 'Lv2', GREY), ('fix/jump', 'Jump', GREY),
    ('main', 'HUD', GREEN), ('experiment', 'Font', PURPLE), ('sound', 'Sound', TEAL)],
    head='main', dx=88, ids=True, msgs=False, size=12)
c.text(20, 262, 'Grey names are merged into main (git branch --merged). Purple and teal are not.', size=13, cls='f-mute')
c.line(20, 285, 880, 285, cls='s-rule', sw=1.2, dash='4 5')
c.text(20, 318, 'After: git branch -d (merged), -m (rename) and -D (throw away)', size=16, font='hd')
c.rail(48, 430, graph(430, ghost_e=True), branches=[
    ('main', 'HUD', GREEN), ('feature/sound', 'Sound', TEAL)],
    head='main', dx=88, ids=True, msgs=False, size=12)
c.text(48 + 4 * 88 + 24, 486, 'experiment deleted with -D:', size=12, cls='f-mute')
c.text(48 + 4 * 88 + 24, 502, 'no name reaches this commit now', size=12, cls='f-mute')
c.text(20, 540, 'Deleting a branch removes only the name. Merged commits stay in main\u2019s history.', size=13, cls='f-mute')
c.save('b4-tidy')
