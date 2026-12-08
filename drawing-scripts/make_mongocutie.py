"""Mongo and Cutie — new pictures for Picture books 4th.
Mongo is a big, gentle brown-and-white dog (b3lib.sniffer, recoloured). Grandma (b4lib.grandma) comes for lunch
with Cutie, a tiny ginger kitten who is not cute at all to Mongo: she pounces, he runs, he hides, and Mom saves him.
Moving parts: eyes blink, tails wag, heads tilt, worry drops and motion lines bob and twinkle."""
from b4lib import *

GINGER = [("#ff9f43", "#ffb26b"), ("#ffe0bd", "#fff1de"), ("#d9782a", "#e88a3a")]
def cutie(x, y, s=.35, **k): return sitcat(x, y, s, GINGER, "#ff5fa2", **k)
def cutie_run(x, y, s=.32, flip=False): return sidecat(x, y, s, "#ffb26b", "#fff1de", "#e88a3a", "#ff5fa2", "run", flip)
def mongo(x, y, s=.8, flip=False, head_dy=0): return sniffer(x, y, s, flip, c="#fff8ee", patch="#a8643a", head_dy=head_dy)
def mongo_run(x, y, s=.75, flip=False):
    g = A.baby(0, 0, 1, "pup", flip)
    g = A.recolor(g, [("#f0c890", "#fff8ee"), ("#8a5a33", "#a8643a"), ("#fbe8cc", "#f3eee6"), ("#d9ad74", "#e6e0d6")])
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'
def mom(x, y=590, s=.62, expr="smile", **k): return kid("mom", x, y, s, expr, colors=dict(pants="#2f7de1", shoes="#7a4a3a"), **k)

def house(wall="#e3f1ff"):
    return room(wall, "#d9b07a", 470, window=(60, 70))

def worry(x, y):
    return part("bob", f'<path d="M{x} {y} q-12 20 0 28 q12 -8 0 -28 Z" fill="#bfe6ff" stroke="#2f7de1" stroke-width="3"/>')

def carrier(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 -120 Q0 -170 40 -120" fill="none" stroke="{K}" stroke-width="12"/>'
            f'<rect x="-80" y="-120" width="160" height="120" rx="20" fill="#ff8fb1" {O}/><rect x="-50" y="-96" width="100" height="70" rx="10" fill="#fff" {O4}/>'
            + "".join(f'<path d="M{bx} -96 V-26" stroke="{K}" stroke-width="4"/>' for bx in (-26, 0, 26)) + '</g>')

P = {}
# cover: Mongo lies with a worried look while tiny Cutie sits on his back
P["cover"] = svg("#e3f1ff", house() + rug(300, 550, 240, 46, "#ffb627") + mongo(300, 560, .9, head_dy=50) + cutie(250, 440, .3) + worry(470, 360))

# p3 Grandma comes for lunch.  At the front door, with a cat carrier
door = f'<rect x="380" y="130" width="180" height="340" fill="#fff" {O}/><rect x="390" y="140" width="160" height="330" fill="#bde3a0"/>'
P["p3"] = svg("#e3f1ff", house() + door + grandma(460, 590, .56, "smile", wave=True) + carrier(320, 590, .8) + mongo(150, 590, .55, head_dy=-20))

# p4 Cutie comes with her.  Out of the carrier hops a little kitten
P["p4"] = svg("#e3f1ff", house() + grandma(490, 590, .56, "happy") + carrier(360, 590, .75) + cutie(235, 590, .4) + mongo(85, 590, .42, head_dy=-30))

# p5 Mom tells Mongo to play nice with Cutie.  Mom leans down and wags a finger
P["p5"] = svg("#fff4e0", house("#fff4e0") + mom(160, 590, .62, "smile", wave=True) + mongo(400, 590, .62, head_dy=-20) + cutie(560, 590, .3))

# p6 Cutie does not play nice with Mongo!  Cutie leaps at his nose
pounce = f'<g transform="translate(470 340) rotate(-25)">' + cutie_run(0, 0, .4) + '</g>'
P["p6"] = svg("#ffefe6", house("#ffefe6") + mongo(250, 590, .78, head_dy=-40) + pounce + worry(250, 320)
    + part("twinkle", f'<path d="M420 260 l-20 -20 M450 240 l-6 -26 M480 250 l10 -22" stroke="{K}" stroke-width="5"/>'))

# p7 Mongo tries to run.  Cutie chases him
P["p7"] = svg("#e9f7ef", house("#e9f7ef") + mongo_run(380, 590, .8) + cutie_run(130, 590, .4)
    + part("drift", f'<path d="M200 470 h60 M190 500 h80" stroke="{K}" stroke-width="6"/>'))

# p8 Mongo tries to hide.  Under the table, but his tail sticks out — and Cutie is on top
tbl = f'<rect x="120" y="300" width="360" height="30" rx="8" fill="#a0683a" {O}/><rect x="140" y="330" width="20" height="260" fill="#8a5a33" {O}/><rect x="440" y="330" width="20" height="260" fill="#8a5a33" {O}/>'
cloth = f'<path d="M110 300 H490 L486 560 Q300 580 114 560 Z" fill="#7cc7ff" {O}/>' + "".join(f'<circle cx="{x}" cy="{y}" r="10" fill="#fff"/>' for x in range(150, 470, 60) for y in (340, 400, 460, 520))
P["p8"] = svg("#e3f1ff", house() + tbl + mongo(455, 590, .62, head_dy=30) + cloth + cutie(300, 300, .35))

# p9 Help is here! Mom is back!  She scoops Cutie up
held = cutie(232, 445, .28)
P["p9"] = svg("#fff4e0", house("#fff4e0") + mom(200, 590, .62, "happy") + held + mongo(450, 590, .62, head_dy=-30) + heart(450, 230, .6))

# p10 Mongo never wants to play with Cutie again!  Mongo flops on his bed; Cutie naps on Grandma's lap
bedd = f'<ellipse cx="420" cy="560" rx="170" ry="40" fill="#7c4dff" {O}/>'
P["p10"] = svg("#e3f1ff", house() + grandma(120, 590, .55, "smile") + cutie(122, 470, .26) + bedd + mongo(420, 570, .62, head_dy=60) + worry(560, 400))

save("mongo-and-cutie", P)
