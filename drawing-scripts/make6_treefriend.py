"""Make a Tree Friend — new pictures for Picture books 6th.
Amy (Zoe from our roster) has a tree for every mood: a tyre swing on a maple, a snack under an apple tree,
a cry beneath a weeping willow, a climb up a big oak, a think on a rock by a birch, counting pine cones,
a rest under an elm, a cardboard tree costume, and friends playing round one tree.
Moving parts: eyes blink, the swing and the willow sway (tilt), leaves drift, apples and birds bob."""
from b6lib import *

AMY = "zoe"

def maple(x, y, s=1):
    leaves = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}" {O}/>' for cx, cy, r, c in ((-110, -300, 90, "#ff8a1f"), (0, -360, 110, "#ef4b3c"), (110, -300, 90, "#ff8a1f"), (0, -250, 90, "#ffb03a")))
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-26" y="-260" width="52" height="260" fill="#8a5a33" {O}/>{leaves}<path d="M0 -240 L100 -220" stroke="{K}" stroke-width="24"/><path d="M0 -240 L100 -220" stroke="#8a5a33" stroke-width="14"/></g>'

def willow(x, y, s=1):
    strands = part("tilt", "".join(f'<path d="M{dx} -330 Q{dx + 10} -200 {dx - 6} {-60 - abs(dx) // 3}" fill="none" stroke="#7fcf6a" stroke-width="16"/>' for dx in range(-200, 220, 36)), "50% 0%")
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-30" y="-330" width="60" height="330" fill="#8a5a33" {O}/><ellipse cx="0" cy="-340" rx="220" ry="80" fill="#5bbf4a" {O}/>{strands}</g>'

def oak(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 0 Q-40 -150 -50 -260 L50 -260 Q40 -150 60 0 Z" fill="#7a4a22" {O}/>'
            f'<path d="M-40 -220 L-170 -300 M40 -220 L170 -310 M0 -240 V-330" stroke="{K}" stroke-width="40"/><path d="M-40 -220 L-170 -300 M40 -220 L170 -310 M0 -240 V-330" stroke="#7a4a22" stroke-width="28"/>'
            + "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#3f9f4a" {O}/>' for cx, cy, r in ((-190, -330, 80), (190, -340, 80), (0, -400, 110), (-90, -420, 80), (90, -420, 80))) + '</g>')

def birch(x, y, h=440, w=50):
    bark = "".join(f'<path d="M{x - w / 2} {y - k} h{w * .45:.0f}" stroke="{K}" stroke-width="6"/>' for k in range(40, h, 64))
    return f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" fill="#f4f1ea" {O}/>{bark}' + f'<circle cx="{x}" cy="{y - h}" r="80" fill="#a8dc6a" {O}/><circle cx="{x - 60}" cy="{y - h + 40}" r="50" fill="#a8dc6a" {O}/>'

def elm(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 0 L-20 -200 L-120 -320 M20 -200 L120 -320 M0 -200 V-340" fill="none" stroke="{K}" stroke-width="40"/>'
            f'<path d="M-30 0 L-20 -200 L-120 -320 M20 -200 L120 -320 M0 -200 V-340" fill="none" stroke="#8a5a33" stroke-width="28"/><rect x="-30" y="-200" width="60" height="200" fill="#8a5a33" {O}/>'
            + f'<path d="M-230 -320 Q-200 -470 0 -470 Q200 -470 230 -320 Q120 -250 0 -280 Q-120 -250 -230 -320 Z" fill="#5bbf4a" {O}/></g>')

def cone(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-26" rx="20" ry="28" fill="#a0683a" {O4}/><path d="M-16 -30 h32 M-14 -16 h28 M-12 -42 h24" stroke="#7a4a22" stroke-width="4"/></g>'

def tyre(x, y, top=0):
    """a tyre swing hanging on a rope from (x, top)"""
    return part("tilt", f'<path d="M{x} {top} V{y - 50}" stroke="{K}" stroke-width="6"/><ellipse cx="{x}" cy="{y}" rx="60" ry="56" fill="none" stroke="{K}" stroke-width="30"/><ellipse cx="{x}" cy="{y}" rx="60" ry="56" fill="none" stroke="#3d4b5c" stroke-width="20"/>', "50% 0%")

def treecostume():
    leaves = "".join(f'<circle cx="{cx}" cy="{cy}" r="56" fill="#5bbf4a" {O4}/>' for cx, cy in ((-90, -40), (90, -40), (-60, -120), (60, -120), (0, -160)))
    return leaves

def trunkbox():
    return f'<rect x="-90" y="-400" width="180" height="260" rx="12" fill="#c98a4b" {O}/><path d="M-60 -360 q10 30 0 60 M50 -320 q-10 30 0 60" fill="none" stroke="#8a5a33" stroke-width="6"/>'

def amy(x, y, s=.62, expr="happy", wave=False, over="", hat=""):
    return person(AMY, x, y, s, expr=expr, wave=wave, over=over, hat=hat)

P = {}
# cover: Amy hugs a friendly tree trunk; leaves drift around her
P["cover"] = svg("#e9f7e0", yard("#e9f7e0", 470) + oak(330, 520, 1.0) + amy(190, 590, .66, wave=True) + heart(470, 120, .6)
    + part("drift", "".join(f'<ellipse cx="{x}" cy="{y}" rx="12" ry="7" fill="#7fcf6a" {O4}/>' for x, y in ((90, 150), (540, 230), (120, 360)))))

# p3 Amy is friends with many trees: dressed as a tree she shows her class "Trees make good friends"
P["p3"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 490, None) + f'<rect x="60" y="60" width="200" height="140" rx="10" fill="#3f8f5a" stroke="#a0683a" stroke-width="12"/>' + tree(160, 190, .3)
    + amy(380, 600, .66, over=trunkbox(), hat=treecostume()) + cut_below(bust("leo", 110, 520, .4) + bust("mia", 220, 540, .4), 600, "class"))

# p4 swing: Amy swings in the tyre hanging from a big maple branch
P["p4"] = svg("#dff3ff", yard("#dff3ff", 480) + maple(200, 560, 1.0) + tyre(300, 420, 322) + cut_below(amy(300, 520, .5, expr="excited", wave=True), 440, "swinging"))

# p5 eat: under an apple tree Amy sits with a basket, crunching a red apple
P["p5"] = svg("#e9f7e0", yard("#e9f7e0", 450) + tree(330, 500, 1.2, fruit="#e53935") + cut_below(amy(230, 680, .6, expr="smile", over=apple(92, -240, 30)), 560, "eat") + basket(440, 580, .8) + apple(420, 510, 18) + apple(456, 506, 18))

# p6 cry: beneath the weeping willow's long branches Amy sits with her dog, a tear on her cheek
P["p6"] = svg("#dff0ff", yard("#dff0ff", 470) + willow(300, 600, 1.15) + cut_below(amy(230, 680, .6, expr="sad"), 580, "cry") + standdog(400, 590, .5, True, head_dy=10)
    + part("bob", '<path d="M208 350 q-6 14 0 20 q6 -6 0 -20 Z" fill="#7cc7ff" stroke="#2b2118" stroke-width="3"/>'))

# p7 climb: high in a big oak, Amy hugs a branch and grins
P["p7"] = svg("#fff1d6", yard("#fff1d6", 500) + oak(300, 600, 1.25) + amy(370, 300, .45, wave=True, expr="excited"))

# p8 think: Amy sits on a rock beside a white birch, a squirrel and a bird keeping her company
F = borrow6("make_forest.py", ["squirrel"])
P["p8"] = svg("#e6f0ff", yard("#e6f0ff", 470) + birch(420, 590, 460) + rock(260, 590, 1.8) + cut_below(amy(260, 620, .55, expr="lookup"), 520, "think")
    + F["squirrel"](110, 580, .5) + A.bird(470, 210, .3, "#8a5a33", "#ff8a4a", "#6a4a2a", flip=True) + thought(140, 120, 150, 100, text(140, 140, "?", 50, "#7c4dff"), (210, 230)))

# p9 count: cross-legged under a pine, Amy counts the cones on the ground
P["p9"] = svg("#e9f7e0", yard("#e9f7e0", 450) + pine(300, 480, 1.4) + cut_below(amy(300, 680, .62, expr="smile"), 560, "count")
    + "".join(cone(x, y, .9) for x, y in ((120, 560), (170, 590), (440, 560), (500, 590), (380, 590))) + text(470, 110, "1 2 3", 44, "#ff8a1f"))

# p10 rest: Amy lies back in the grass in the shade of a tall elm, hands behind her head
P["p10"] = svg("#dff3ff", yard("#dff3ff", 470) + elm(250, 520, 1.0) + f'<g transform="rotate(-80 330 560)">{amy(330, 560, .5, expr="sleepy")}</g>')

# p11 you can be friends with a tree: Amy peeks out of her tree costume, smiling at you
P["p11"] = svg("#e9f7e0", f'<rect width="600" height="600" fill="#e9f7e0"/>' + amy(300, 720, 1.05, expr="smile", over=trunkbox(), hat=treecostume()) + heart(110, 120, .6) + heart(490, 140, .5))

# p12 make a tree friend: kids play round one big tree — climbing, drawing and resting
P["p12"] = svg("#dff3ff", yard("#dff3ff", 460) + oak(300, 540, 1.0) + amy(460, 590, .5, wave=True) + person("leo", 140, 590, .5) + person("mia", 330, 260, .3, wave=True)
    + standdog(230, 590, .4))

save("make-a-tree-friend", P)
