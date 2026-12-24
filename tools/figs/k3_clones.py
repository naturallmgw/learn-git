from lib import *
K = LINE['k']
c = Canvas(880, 330)
cols = [('Full clone', 'git clone URL', 'all', 'everything'),
        ('Shallow clone', 'git clone --depth 1 URL', 'shallow', 'only the newest commit'),
        ('Partial clone', 'git clone --filter=blob:none URL', 'partial', 'all history, blobs on demand')]
W = 272
for k, (title, cmd, kind, note) in enumerate(cols):
    x = 14 + k * (W + 14)
    c.rect(x, 20, W, 290, rx=10, cls='f-panel s-rule')
    c.text(x + 14, 46, title, size=16, font='hd')
    c.text(x + 14, 68, cmd, size=11, font='mono', cls='f-mute')
    # rows: commits, trees, blobs ; 5 columns oldest->newest
    rows = [('commits', 105), ('trees', 165), ('blobs', 225)]
    for name, y in rows:
        c.text(x + 14, y + 4, name, size=12, cls='f-mute')
    for i in range(1, 5):
        cx = x + 84 + i * 40
        c.line(cx - 40, 105, cx, 105, stroke=K if kind != 'shallow' else GREY, sw=4, dash=None if kind != 'shallow' else '3 5')
    for i in range(5):
        cx = x + 84 + i * 40
        newest = i == 4
        have_c = kind != 'shallow' or newest
        have_t = have_c
        have_b = kind == 'all' or newest
        if have_c:
            c.station(cx, 105, K)
        else:
            c.circle(cx, 105, 8, fill='none', stroke=GREY, sw=2)
        c.line(cx, 113, cx, 157, stroke=K if have_t else GREY, sw=1.5, dash=None if have_t else '3 4')
        # tree triangle
        tri = 'M%g %g L%g %g L%g %g z' % (cx, 157, cx - 9, 173, cx + 9, 173)
        if have_t:
            c.path(tri, stroke=K, fill=K, sw=1.5)
        else:
            c.path(tri, stroke=GREY, sw=1.5, dash='3 3')
        c.line(cx, 173, cx, 215, stroke=K if have_b else GREY, sw=1.5, dash=None if have_b else '3 4')
        if have_b:
            c.rect(cx - 9, 215, 18, 20, rx=3, fill=K, stroke=K)
        else:
            c.rect(cx - 9, 215, 18, 20, rx=3, cls='f-paper', stroke=GREY, dash='3 3')
    c.text(x + 14, 268, note, size=13, weight=700)
    extra = {'all': 'biggest download', 'shallow': 'older history is not there at all',
             'partial': 'dashed blobs fetched when needed'}[kind]
    c.text(x + 14, 290, extra, size=12, cls='f-mute')
c.save('k3-clones')
