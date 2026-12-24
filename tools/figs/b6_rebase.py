from lib import *
c = Canvas(900, 700)
B = LINE['b']
base = [('Start', 0, 0, [], GREEN, ''), ('Index', 1, 0, ['Start'], GREEN, ''),
        ('Soup', 2, 0, ['Index'], GREEN, ''), ('Lassi', 3, 0, ['Soup'], GREEN, '')]
c.text(20, 30, 'Before: main and feature/search have both moved on', size=16, font='hd')
c.rail(60, 110, base + [('Search', 2, 1, ['Index'], B, ''), ('Style', 3, 1, ['Search'], B, '')],
       branches=[('main', 'Lassi', GREEN), ('feature/search', 'Style', B)], head='feature/search', dx=95, dy=75)
c.text(560, 165, 'Search and Style were made on top of Index.', size=13, cls='f-mute')
c.text(560, 185, 'Soup and Lassi arrived on main afterwards.', size=13, cls='f-mute')
c.line(20, 230, 880, 230, cls='s-rule', sw=1.2, dash='4 5')
c.text(20, 262, 'git merge main: join the two lines with a merge commit', size=16, font='hd')
c.rail(60, 340, base + [('Search', 2, 1, ['Index'], B, ''), ('Style', 3, 1, ['Search'], B, ''),
                        ('Merge', 4.2, 1, ['Style', 'Lassi'], B, '')],
       branches=[('main', 'Lassi', GREEN), ('feature/search', 'Merge', B)], head='feature/search', dx=95, dy=75)
c.text(560, 395, 'History stays exactly as it happened,', size=13, cls='f-mute')
c.text(560, 415, 'plus one extra commit with two parents.', size=13, cls='f-mute')
c.line(20, 470, 880, 470, cls='s-rule', sw=1.2, dash='4 5')
c.text(20, 502, 'git rebase main: replay Search and Style on top of Lassi', size=16, font='hd')
c.rail(60, 580, base + [('Search', 2, 1, ['Index'], B, '', True), ('Style', 3, 1, ['Search'], B, '', True),
                        ("Search'", 4, 0, ['Lassi'], B, ''), ("Style'", 5, 0, ["Search'"], B, '')],
       branches=[('main', 'Lassi', GREEN), ('feature/search', "Style'", B)], head='feature/search', dx=95, dy=75)
c.text(560, 640, 'New copies with new ids: one straight line.', size=13, cls='f-mute')
c.text(560, 660, 'The old commits (faded) are left behind.', size=13, cls='f-mute')
c.save('b6-rebase')
