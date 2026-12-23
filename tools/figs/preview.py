"""Render figures to PNG for checking: python3 tools/figs/preview.py a4-first-commits [dark]  -> /tmp/figprev/<name>-<theme>.png"""
import os, re, sys, cairosvg
here = os.path.dirname(os.path.abspath(__file__)); src = os.path.join(here, '..', '..', 'src', 'figs')
T = {'light': dict(ink='#1d2027', mute='#5c6070', paper='#fffdf6', panel='#f3eee1', dot='#fffdf6', rule='#c9c0aa'),
     'dark': dict(ink='#ece8de', mute='#97a1b0', paper='#121923', panel='#1a2431', dot='#0c1118', rule='#33445a')}
theme = 'dark' if 'dark' in sys.argv else 'light'; t = T[theme]
os.makedirs('/tmp/figprev', exist_ok=True)
for name in [a for a in sys.argv[1:] if a not in ('dark', 'light')]:
    s = open(os.path.join(src, name + '.svg')).read()
    style = '<style>text{font-family:DejaVu Sans,sans-serif}.mono{font-family:DejaVu Sans Mono,monospace}.hd{font-weight:800}.f-ink{fill:%(ink)s}.f-mute{fill:%(mute)s}.f-paper{fill:%(paper)s}.f-panel{fill:%(panel)s}.f-dot{fill:%(dot)s}.s-ink{stroke:%(ink)s}.s-mute{stroke:%(mute)s}.s-rule{stroke:%(rule)s}</style><rect width="100%%" height="100%%" fill="%(paper)s"/>' % t
    s = re.sub(r'(<svg[^>]*>)', lambda m: m.group(1) + style, s, count=1)
    cairosvg.svg2png(bytestring=s.encode(), write_to='/tmp/figprev/%s-%s.png' % (name, theme), output_width=int(re.search(r'width="(\d+)"', s).group(1)) * 1.5)
    print('/tmp/figprev/%s-%s.png' % (name, theme))
