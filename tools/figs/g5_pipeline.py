from lib import *
c = Canvas(880, 380)
c.text(20, 30, 'Push a tag, get a release: what one tag push sets off', size=17, font='hd')
# left: your computer
c.box(20, 60, 230, 150, title='Your computer', colour=LINE['g'], size=13)
c.lines(34, 120, ['git tag -a v1.1.0', '  -m "Version 1.1.0"', 'git push --follow-tags'], size=12.5, cls='f-ink', font='mono', gap=20)
c.text(34, 194, 'You only push a tag.', size=12, cls='f-mute')
# middle: workflow
c.box(300, 60, 270, 270, title='Release workflow', colour=PINK, size=13)
c.text(314, 112, "on: push: tags: ['v*']", size=12, cls='f-ink', font='mono')
steps = ['checkout the tagged commit', 'npm ci, npm test', 'npm run build', 'zip dist', 'gh release create', 'docker build and push']
for i, s in enumerate(steps):
    y = 146 + i * 27
    c.circle(324, y - 4, 7, fill=PINK if i < 4 else PURPLE)
    c.text(340, y, s, size=12.5, cls='f-ink')
c.text(314, 316, 'Tests fail? Nothing is published.', size=11.5, cls='f-mute')
c.arrow(252, 135, 296, 135, stroke=LINE['g'], sw=2.5)
# right: outputs
c.box(620, 60, 240, 150, title='Release v1.1.0', colour=BLUE, size=13)
c.lines(634, 112, ["What's Changed (notes)", 'timetable-v1.1.0.zip', 'Source code (zip)', 'Source code (tar.gz)'], size=12, cls='f-ink', gap=21)
c.box(620, 230, 240, 80, title='Container registry', colour=PURPLE, size=13)
c.text(634, 284, 'ghcr.io/mitu/timetable:v1.1.0', size=11, cls='f-ink', font='mono')
c.arrow(572, 268, 616, 135, stroke=BLUE, sw=2.5)
c.arrow(572, 295, 616, 270, stroke=PURPLE, sw=2.5)
c.text(20, 366, 'Same steps every time. The workflow needs permissions: contents: write for the release and packages: write for the image.', size=12, cls='f-mute')
c.save('g5-pipeline')
