"""Tiny SVG toolkit for Branch Line figures.

Each figure is a Python script in tools/figs/ (named after the figure, e.g. a4_three_commits.py)
that builds a Canvas and calls save('a4-three-commits'). Run `python3 tools/figs/build.py` to
run every script; the SVGs land in src/figs/ and lessons show them with
<Fig name="a4-three-commits" caption="..." />.

Colours: text and outlines use classes that follow the light and dark themes:
  fill: f-ink (main text), f-mute (secondary), f-paper (page), f-panel (soft box), f-dot (station centre)
  stroke: s-ink, s-mute, s-rule
Line colours (LINE['b'] etc.) and PAL are fixed hex colours that read well on both themes.
Fonts: class 'hd' (headings), 'mono' (code, ids).
"""
import os, html

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'src', 'figs')
LINE = {'a': '#2e9b4f', 'b': '#e8772e', 'r': '#2b6cd4', 'u': '#d23f44', 'h': '#7d4cc0', 'k': '#9a6233', 'w': '#159a94', 'g': '#c43f8a', 's': '#b88a12'}
PAL = ['#2e9b4f', '#e8772e', '#2b6cd4', '#c43f8a', '#7d4cc0', '#159a94', '#b88a12', '#d23f44', '#9a6233']
GREEN, ORANGE, BLUE, PINK, PURPLE, TEAL, GOLD, RED, BROWN = PAL
GREY = '#8a8f99'


def esc(s):
    return html.escape(str(s), quote=True)


class Canvas:
    def __init__(self, w, h):
        self.w, self.h, self.items = w, h, []

    def raw(self, s):
        self.items.append(s)
        return self

    def text(self, x, y, s, size=14, cls='f-ink', anchor='start', weight=None, font=None, fill=None, italic=False, rotate=None):
        a = ['x="%g"' % x, 'y="%g"' % y, 'font-size="%g"' % size]
        c = cls + ((' ' + font) if font else '')
        if fill:
            a.append('fill="%s"' % fill)
            c = (font or '')
        if c.strip():
            a.append('class="%s"' % c.strip())
        if anchor != 'start':
            a.append('text-anchor="%s"' % anchor)
        if weight:
            a.append('font-weight="%s"' % weight)
        if italic:
            a.append('font-style="italic"')
        if rotate is not None:
            a.append('transform="rotate(%g %g %g)"' % (rotate, x, y))
        return self.raw('<text %s>%s</text>' % (' '.join(a), esc(s)))

    def lines(self, x, y, rows, size=14, gap=None, **kw):
        """Several lines of text, one under the other."""
        gap = gap or size * 1.35
        for i, r in enumerate(rows):
            self.text(x, y + i * gap, r, size=size, **kw)
        return self

    def rect(self, x, y, w, h, rx=8, fill=None, stroke=None, cls=None, sw=1.5, dash=None, opacity=None):
        a = ['x="%g" y="%g" width="%g" height="%g" rx="%g"' % (x, y, w, h, rx)]
        c = cls or ''
        if fill: a.append('fill="%s"' % fill)
        elif not cls: c += ' f-panel'
        if stroke: a.append('stroke="%s" stroke-width="%g"' % (stroke, sw))
        elif not cls: c += ' s-rule'; a.append('stroke-width="%g"' % sw)
        if dash: a.append('stroke-dasharray="%s"' % dash)
        if opacity is not None: a.append('opacity="%g"' % opacity)
        if c.strip(): a.append('class="%s"' % c.strip())
        return self.raw('<rect %s/>' % ' '.join(a))

    def box(self, x, y, w, h, title=None, body=(), colour=None, size=14, mono_body=False, rx=10):
        """A rounded panel with an optional coloured title bar."""
        self.rect(x, y, w, h, rx=rx, cls='f-paper s-rule', sw=1.5)
        if colour:
            self.raw('<path d="M%g %g h%g v%g h%g z" fill="%s"/>' % (x + rx, y, w - 2 * rx, 6, -(w - 2 * rx), colour))
            self.raw('<rect x="%g" y="%g" width="%g" height="6" rx="3" fill="%s"/>' % (x, y, w, colour))
        ty = y + 26
        if title:
            self.text(x + 14, ty, title, size=size + 2, font='hd')
            ty += size * 1.6
        for i, b in enumerate(body):
            self.text(x + 14, ty + i * size * 1.45, b, size=size, cls='f-mute' if not mono_body else 'f-ink', font='mono' if mono_body else None)
        return self

    def line(self, x1, y1, x2, y2, stroke=None, cls=None, sw=2, dash=None, cap='round'):
        a = ['x1="%g" y1="%g" x2="%g" y2="%g" stroke-width="%g" stroke-linecap="%s"' % (x1, y1, x2, y2, sw, cap)]
        if stroke: a.append('stroke="%s"' % stroke)
        else: a.append('class="%s"' % (cls or 's-mute'))
        if dash: a.append('stroke-dasharray="%s"' % dash)
        return self.raw('<line %s/>' % ' '.join(a))

    def path(self, d, stroke=None, cls=None, sw=2, fill='none', dash=None, opacity=None):
        a = ['d="%s" fill="%s" stroke-width="%g" stroke-linecap="round" stroke-linejoin="round"' % (d, fill, sw)]
        if stroke: a.append('stroke="%s"' % stroke)
        elif cls: a.append('class="%s"' % cls)
        if dash: a.append('stroke-dasharray="%s"' % dash)
        if opacity is not None: a.append('opacity="%g"' % opacity)
        return self.raw('<path %s/>' % ' '.join(a))

    def circle(self, cx, cy, r, fill=None, stroke=None, cls=None, sw=2):
        a = ['cx="%g" cy="%g" r="%g" stroke-width="%g"' % (cx, cy, r, sw)]
        if fill: a.append('fill="%s"' % fill)
        if stroke: a.append('stroke="%s"' % stroke)
        if cls: a.append('class="%s"' % cls)
        return self.raw('<circle %s/>' % ' '.join(a))

    def arrow(self, x1, y1, x2, y2, stroke=None, cls='s-mute', sw=2, head=9, dash=None, label=None, lsize=13, curve=0):
        """A straight (or gently curved) arrow with an optional label at its middle."""
        import math
        if curve:
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            dx, dy = x2 - x1, y2 - y1
            cx, cy = mx - dy * curve, my + dx * curve
            self.path('M%g %g Q%g %g %g %g' % (x1, y1, cx, cy, x2, y2), stroke=stroke, cls=None if stroke else cls, sw=sw, dash=dash)
            ang = math.atan2(y2 - cy, x2 - cx)
            lx, ly = (x1 + 2 * cx + x2) / 4, (y1 + 2 * cy + y2) / 4
        else:
            self.line(x1, y1, x2, y2, stroke=stroke, cls=cls, sw=sw, dash=dash)
            ang = math.atan2(y2 - y1, x2 - x1)
            lx, ly = (x1 + x2) / 2, (y1 + y2) / 2
        p1 = (x2 - head * math.cos(ang - 0.45), y2 - head * math.sin(ang - 0.45))
        p2 = (x2 - head * math.cos(ang + 0.45), y2 - head * math.sin(ang + 0.45))
        d = 'M%g %g L%g %g L%g %g z' % (x2, y2, p1[0], p1[1], p2[0], p2[1])
        if stroke: self.raw('<path d="%s" fill="%s"/>' % (d, stroke))
        else: self.raw('<path d="%s" class="%s"/>' % (d, cls.replace('s-', 'f-')))
        if label:
            self.text(lx, ly - 7, label, size=lsize, cls='f-mute', anchor='middle')
        return self

    def pill(self, x, y, s, colour, filled=True, size=12, dashed=False, mono=True):
        """A branch-name label centred on x, sitting with its bottom at y."""
        w = len(s) * size * 0.62 + 14
        h = size + 7
        if filled:
            self.rect(x - w / 2, y - h, w, h, rx=h / 2, fill=colour, stroke=colour, sw=1.5)
            self.text(x, y - 5.5, s, size=size, fill='#ffffff', anchor='middle', font='mono', weight=700)
        else:
            self.rect(x - w / 2, y - h, w, h, rx=h / 2, cls='f-paper', stroke=colour, sw=1.5, dash='3 2' if dashed else None)
            self.text(x, y - 5.5, s, size=size, cls='f-ink', anchor='middle', font='mono', weight=700)
        return self

    def station(self, x, y, colour, r=8, merge=False, ghost=False, head=False):
        if merge:
            self.rect(x - 10, y - 10, 20, 20, rx=10, cls='f-dot', stroke=colour, sw=4.5)
        else:
            self.raw('<circle cx="%g" cy="%g" r="%g" class="f-dot" stroke="%s" stroke-width="4.5"%s/>' % (x, y, r, colour, ' stroke-dasharray="3 3" opacity="0.55"' if ghost else ''))
        if head:
            self.raw('<circle cx="%g" cy="%g" r="%g" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="3 3"/>' % (x, y, r + 6, colour))
        return self

    def rail(self, x0, y0, commits, branches=(), dx=80, dy=60, head=None, ids=True, msgs=True, tags=(), remotes=(), size=12):
        """A commit graph drawn as a railway map.

        commits: list of dicts or tuples (name, col, row, parents, colour[, message]):
          name    a short id shown under the station (also used to refer to it)
          col,row grid position (col * dx, row * dy from x0, y0)
          parents list of names; the first parent's track is drawn in this commit's colour,
                  other parents (merges) in that parent's colour
          colour  line colour of this station
          message optional words under the id
        branches: (label, commit name, colour) pills stacked above the station
        head:     name of the branch label that HEAD points to (drawn as 'HEAD → name'),
                  or ('detached', commit name)
        tags:     (label, commit name) flags; remotes: (label, commit name, colour) dashed pills
        Returns a dict of station positions.
        """
        pos, col = {}, {}
        norm = []
        for c in commits:
            if isinstance(c, dict):
                c = (c['name'], c['col'], c['row'], c.get('parents', []), c.get('colour', GREEN), c.get('msg', ''), c.get('ghost', False))
            c = tuple(c) + ('', False)[len(c) - 5:] if len(c) < 7 else tuple(c)
            name, cx, rw, parents, colour, msg, ghost = c[:7]
            pos[name] = (x0 + cx * dx, y0 + rw * dy)
            col[name] = colour
            norm.append((name, parents, colour, msg, ghost))
        for name, parents, colour, msg, ghost in norm:
            x2, y2 = pos[name]
            for k, p in enumerate(parents):
                x1, y1 = pos[p]
                c = colour if k == 0 else col[p]
                if y1 == y2:
                    d = 'M%g %g H%g' % (x1, y1, x2)
                elif k == 0:
                    bx = min(x2 - 8, x1 + abs(y2 - y1))
                    d = 'M%g %g L%g %g H%g' % (x1, y1, bx, y2, x2)
                else:
                    mx = max(x1 + 8, x2 - abs(y2 - y1))
                    d = 'M%g %g H%g L%g %g' % (x1, y1, mx, x2, y2)
                self.path(d, stroke=c, sw=7, dash='2 7' if ghost else None, opacity=0.55 if ghost else None)
        for name, parents, colour, msg, ghost in norm:
            x, y = pos[name]
            hd = (isinstance(head, tuple) and head[1] == name) or (isinstance(head, str) and any(b[0] == head and b[1] == name for b in branches))
            self.station(x, y, colour, merge=len(parents) > 1, ghost=ghost, head=hd)
            if ids:
                self.text(x, y + 26, name, size=size - 1, cls='f-mute', anchor='middle', font='mono')
            if msgs and msg:
                self.text(x, y + 26 + size * 1.2, msg, size=size - 1, cls='f-mute', anchor='middle')
        stack = {}
        def put(n):
            k = stack.get(n, 0); stack[n] = k + 1
            return pos[n][1] - 18 - k * (size + 9)
        for t, n in tags:
            yy = put(n); self.pill(pos[n][0], yy, '⚑ ' + t, GREY, filled=False, size=size - 1)
        for t, n, c in remotes:
            yy = put(n); self.pill(pos[n][0], yy, t, c, filled=False, dashed=True, size=size - 1)
        for b, n, c in branches:
            yy = put(n)
            self.pill(pos[n][0], yy, ('HEAD → ' if head == b else '') + b, c, size=size)
        if isinstance(head, tuple):
            yy = put(head[1]); self.pill(pos[head[1]][0], yy, 'HEAD', RED, filled=False, size=size)
        return pos

    def svg(self):
        return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">' % (self.w, self.h, self.w, self.h)
                + ''.join(self.items) + '</svg>')

    def save(self, name):
        os.makedirs(OUT, exist_ok=True)
        with open(os.path.join(OUT, name + '.svg'), 'w', encoding='utf8') as f:
            f.write(self.svg())
        return self
