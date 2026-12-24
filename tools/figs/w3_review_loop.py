from lib import *
c = Canvas(900, 400)
c.text(20, 30, 'The review loop', size=17, font='hd')
bw, bh = 182, 104
def bx(x, y, title, body, colour):
    c.box(x, y, bw, bh, title=title, body=body, colour=colour, size=12)
bx(20, 70, 'Author opens PR', ['pushes a branch, writes', 'a description, requests', 'a reviewer'], ORANGE)
bx(246, 70, 'Reviewer reads', ['Files changed: comments,', 'suggestions, one review', 'with all of them'], PURPLE)
bx(472, 70, 'Verdict', ['Comment', 'Approve', 'Request changes'], BLUE)
bx(698, 70, 'Merge', ['approved, checks pass:', 'press the merge button', '(station 7\u00b72)'], GREEN)
bx(360, 262, 'Author answers', ['pushes fixes, commits', 'suggestions, replies,', 'resolves conversations'], ORANGE)
c.arrow(204, 122, 243, 122, stroke=GREY, sw=2.5)
c.arrow(430, 122, 469, 122, stroke=GREY, sw=2.5)
c.arrow(656, 122, 695, 122, stroke=GREEN, sw=3)
c.text(676, 112, 'Approve', size=11, fill=GREEN, anchor='middle', weight=700)
# request changes: down to author answers
c.path('M563 176 V312 H546', stroke=RED, sw=3)
c.arrow(556, 312, 545, 312, stroke=RED, sw=3, head=10)
c.text(576, 250, 'Request changes', size=12, fill=RED, weight=700)
c.text(576, 266, 'or questions', size=11, cls='f-mute')
# re-request review: back up
c.path('M358 312 H300 V180', stroke=PURPLE, sw=3)
c.arrow(300, 190, 300, 178, stroke=PURPLE, sw=3, head=10)
c.text(168, 250, 'Re-request review', size=12, fill=PURPLE, weight=700)
c.text(168, 266, 'reviewer looks again', size=11, cls='f-mute')
c.text(20, 392, 'Each lap is quicker than the last. Small pull requests often need only one lap.', size=12, cls='f-mute')
c.save('w3-review-loop')
