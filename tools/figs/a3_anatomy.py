from lib import *
c = Canvas(820, 200)
c.text(20, 30, 'Reading a command line', size=17, font='hd')
parts = [('mitu@laptop ~/notes $', 'prompt (shown for you)', GREY), ('git', 'program', GREEN), ('commit', 'subcommand', GREEN), ('-m', 'option', ORANGE), ('"Add tea"', 'argument', BLUE)]
x = 30
for text, label, col in parts:
    w = len(text) * 10.2 + 20
    c.rect(x, 62, w, 40, rx=8, cls='f-paper', stroke=col, sw=2)
    c.text(x + w / 2, 88, text, size=17, font='mono', anchor='middle', weight=700 if col != GREY else None)
    c.line(x + w / 2, 104, x + w / 2, 128, stroke=col, sw=2)
    c.text(x + w / 2, 146, label, size=13, anchor='middle', fill=col)
    x += w + 14
c.text(30, 184, 'Words are separated by spaces. Quotes keep words with spaces together as one argument.', size=13, cls='f-mute')
c.save('a3-anatomy')
