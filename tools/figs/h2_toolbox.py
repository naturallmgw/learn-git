from lib import *
c = Canvas(900, 450)
H = LINE['h']
c.text(20, 32, 'Four questions, four tools', size=17, font='hd')
boxes = [
    (20, 56, 'Which commits match?', PURPLE, 'git log with filters: who, when, message, file',
     ['git log --author=Nadia', 'git log --since=2025-03-01', 'git log --grep="#12"', 'git log -- recipes/dal.md']),
    (460, 56, 'Which commits changed this text?', BLUE, 'the pickaxe: looks inside every diff',
     ['git log -S print-btn', '  (added or removed it)', 'git log -G "toGrams\\("', '  (changed a line with it)']),
    (20, 254, 'How did this function grow?', TEAL, 'line history: every change to those lines',
     ['git log -L :toGrams:js/units.js', 'git log -L 1,2:index.html']),
    (460, 254, 'Where is this text?', ORANGE, 'git grep: search files, now or in any commit',
     ['git grep -n TODO', 'git grep -n print-btn v1.0']),
]
for x, y, title, col, sub, cmds in boxes:
    c.box(x, y, 420, 182 if y < 100 else 150, title=title, colour=col, size=13)
    c.text(x + 14, y + 66, sub, size=12.5, cls='f-mute')
    for i, cmd in enumerate(cmds):
        mute = cmd.startswith('  ')
        c.text(x + 14, y + 96 + i * 22, cmd.strip() if not mute else cmd.strip(), size=13 if not mute else 12,
               cls='f-mute' if mute else 'f-ink', font=None if mute else 'mono')
c.text(20, 434, 'Plus: git shortlog -sn HEAD counts commits per person; --diff-filter=D finds deleted files.', size=13, cls='f-mute')
c.save('h2-toolbox')
