from lib import *
c = Canvas(900, 470)
G = LINE['g']
c.text(20, 32, 'Two ways from a repository to a website', size=17, font='hd')

# repository
c.box(20, 60, 190, 290, title='Repository', colour=G, size=13)
c.lines(36, 116, ['index.html', 'style.css', '404.html', 'docs/ …', 'src/ …', '.github/', '\u00a0\u00a0workflows/'], size=12.5, font='mono', cls='f-ink')
c.text(36, 290, 'push to main', size=12.5, cls='f-mute')
c.text(36, 308, 'starts a deploy', size=12.5, cls='f-mute')

# lane 1: from a branch
def step(x, y, w, title, sub, col):
    c.rect(x, y, w, 58, rx=9, cls='f-paper s-rule')
    c.rect(x, y, 5, 58, rx=2, fill=col, stroke=col, sw=1)
    c.text(x + 14, y + 24, title, size=13, font='hd')
    c.text(x + 14, y + 44, sub, size=11.5, cls='f-mute')
c.text(232, 88, 'Source: Deploy from a branch', size=13.5, font='hd', fill=BLUE)
step(232, 100, 170, 'main  /  or  /docs', 'files as they are', BLUE)
step(418, 100, 222, 'pages build and deployment', 'Jekyll, unless .nojekyll', BLUE)
c.arrow(402, 129, 416, 129, stroke=BLUE, sw=2.5)
# lane 2: GitHub Actions
c.text(232, 218, 'Source: GitHub Actions', size=13.5, font='hd', fill=ORANGE)
step(232, 230, 128, 'checkout', 'your workflow', ORANGE)
step(374, 230, 120, 'build', 'npm run build', ORANGE)
step(508, 230, 116, 'upload', 'dist/ as artifact', ORANGE)
c.arrow(360, 259, 372, 259, stroke=ORANGE, sw=2.5)
c.arrow(494, 259, 506, 259, stroke=ORANGE, sw=2.5)
c.arrow(210, 140, 230, 130, stroke=BLUE, sw=2.5)
c.arrow(210, 240, 230, 258, stroke=ORANGE, sw=2.5)

# site
c.box(660, 60, 220, 290, title='Live site', colour=GREEN, size=13)
c.arrow(640, 129, 658, 150, stroke=BLUE, sw=2.5)
c.arrow(624, 259, 658, 240, stroke=ORANGE, sw=2.5)
c.text(636, 312, 'then deploy-pages publishes it', size=11.5, cls='f-mute', anchor='end')
c.lines(676, 118, ['Static files only:', 'HTML, CSS, JS,', 'pictures, fonts.', 'No server code,', 'no database.'], size=12.5, cls='f-mute')
c.text(676, 236, 'HTTPS for free', size=12.5, cls='f-ink')
c.text(676, 256, 'custom 404.html', size=12.5, cls='f-ink')
c.text(676, 276, 'your own domain', size=12.5, cls='f-ink')

# url table
c.box(20, 370, 860, 86, title=None, size=13)
rows = [('Repository mitu/mitu.github.io', 'https://mitu.github.io/', 'user site: one per account, at the root'),
        ('Repository mitu/recipes', 'https://mitu.github.io/recipes/', 'project site: under the repository name'),]
for i, (a, b, n) in enumerate(rows):
    y = 400 + i * 30
    c.text(36, y, a, size=12.5, font='mono')
    c.text(330, y, '→', size=14, cls='f-mute')
    c.text(356, y, b, size=12.5, font='mono', fill=GREEN)
    c.text(640, y, n, size=12, cls='f-mute')
c.save('g4-routes')
