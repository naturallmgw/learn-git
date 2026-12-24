from lib import *
c = Canvas(900, 250)
K = LINE['k']
c.text(20, 30, 'How a blob gets its id and its file', size=17, font='hd')
def step(x, w, title, lines, colour):
    c.box(x, 60, w, 110, title=title, body=lines, colour=colour, size=12.5, mono_body=True)
step(20, 240, 'Header + content', ['blob 29\\0', 'Dal: lentils, turmeric,', 'salt\\n'], K)
step(320, 250, 'SHA-1 of all of it', ['cff9420c8f82428ddcfe', 'eed58add6c74cd229fb2', '(40 hex digits)'], BLUE)
step(630, 250, 'Stored, zlib-compressed', ['.git/objects/cf/', 'f9420c8f82428ddcfeee', 'd58add6c74cd229fb2'], TEAL)
c.arrow(262, 115, 316, 115, cls='s-mute', sw=2.5)
c.arrow(572, 115, 626, 115, cls='s-mute', sw=2.5)
c.text(20, 205, 'The header is the type, a space, the size in bytes and a zero byte (shown as \\0); then comes the content.', size=12.5, cls='f-mute')
c.text(20, 225, 'The first 2 digits of the id name the folder, the other 38 the file. The same content always gets the same id.', size=12.5, cls='f-mute')
c.save('k1-hash')
