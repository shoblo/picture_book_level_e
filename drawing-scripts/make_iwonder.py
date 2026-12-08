"""I Wonder — new pictures for Picture books 4th.
Mia wonders about animals: a ginger cat (b4lib.sitcat) that purrs, a sheep (animals.baby lamb) and its wool,
and a goldfish (b3lib.fish) asleep in its bowl. At the end the animals wonder about her.
Moving parts: eyes blink, the cat's tail wags, purr lines and Zs twinkle and drift, the fish drifts, bubbles bob."""
from b4lib import *

GINGER = [("#ff9f43", "#ffb26b"), ("#ffe0bd", "#fff1de"), ("#d9782a", "#e88a3a")]
def mia(x, y=580, s=.5, expr="happy", **k): return kid("mia", x, y, s, expr, **k)
def miab(x, y, s=.6, expr="happy", **k): return bust("mia", x, y, s, expr, **k)
def cat(x, y, s=.7, **k): return sitcat(x, y, s, GINGER, "#ef4b3c", **k)
def sheep(x, y, s=.9, flip=False): return A.baby(x, y, s, "lamb", flip)
def goldfish(x, y, s=.6, asleep=False):
    f = fish(x, y, s, "#ff9f1c", "#ffd23f")
    if asleep:   # closed eye drawn over the open one
        f += f'<g transform="translate({x} {y}) scale({s})"><circle cx="40" cy="-12" r="14" fill="#ff9f1c"/><path d="M28 -12 q12 10 24 0" fill="none" stroke="{K}" stroke-width="5"/></g>'
    return part("drift", f)

def purr(x, y):
    return part("twinkle", f'<path d="M{x} {y} q14 -10 28 0 t28 0 M{x+10} {y+24} q14 -10 28 0 t28 0" fill="none" stroke="#ef4b3c" stroke-width="5"/>')

def q(x, y, s=1, c="#7c4dff"):
    return part("bob", text(x, y, "?", 80 * s, c, extra=f'stroke="{K}" stroke-width="3"'))

P = {}
# cover: Mia lies in the grass and wonders, a cat, a sheep and a fishbowl around her
P["cover"] = svg("#dff3ff", yard("#dff3ff", 420) + sheep(470, 470, .7, True) + cat(120, 470, .55) + q(300, 120, 1.1)
    + miab(300, 430, .5, "lookup") + f'<path d="M-10 520 Q300 500 610 520 V610 H-10 Z" fill="#8bd46a" {O}/>' + flower(540, 560, .5, "#ff5fa2", 40))

# p3 I wonder about lots of things. I wonder about animals.  A bubble full of animals
inner = cat(190, 245, .36) + sheep(320, 240, .45) + goldfish(450, 165, .45)
P["p3"] = svg("#e9f7ef", yard("#e9f7ef", 470) + thought(320, 160, 400, 210, inner, (200, 330)) + mia(150, 590, .48, "lookup"))

# p4 I wonder about cats. Cats can purr.
P["p4"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 470) + rug(380, 540, 200, 40, "#7cc7ff") + cat(400, 560, .9) + purr(500, 330) + miab(160, 360, .58, "smile"))

# p5 How do cats purr?  Mia cuddles the cat and listens
P["p5"] = svg("#ffe9a8", f'<rect width="600" height="600" fill="#ffe9a8"/>' + miab(240, 330, .7, "lookup") + cat(400, 600, .85) + purr(470, 250) + q(110, 150))

# p6 I wonder about sheep. Sheep can grow wool.
P["p6"] = svg("#e6f7e0", yard("#e6f7e0", 430) + f'<path d="M0 400 H600" stroke="#a0683a" stroke-width="10"/>' + "".join(f'<rect x="{x}" y="360" width="14" height="80" fill="#a0683a"/>' for x in range(20, 600, 90))
    + sheep(420, 560, 1.05, True) + mia(100, 590, .5, "smile", wave=True))

# p7 How do sheep grow wool?  A big fluffy sheep, tufts of wool floating
tufts = part("drift", "".join(f'<circle cx="{tx}" cy="{ty}" r="{r}" fill="#fbf6ea" {O4}/>' for tx, ty, r in ((120, 140, 18), (150, 120, 14), (480, 170, 20), (510, 150, 14))))
P["p7"] = svg("#dff3ff", yard("#dff3ff", 450) + sheep(330, 580, 1.4, True) + tufts + q(520, 330))

# p8 I wonder about fish. Fish can sleep.
P["p8"] = svg("#e8f0ff", room("#e8f0ff", "#c9a77a", 470) + table(380, 600, 360, 120, "#e8b468") + fishbowl(380, 454, 1.0, goldfish(380, 340, .55))
    + miab(130, 360, .55, "lookup"))

# p9 How do fish sleep?  The goldfish asleep by the castle, Zs bubbling up
castle = f'<path d="M350 530 V440 h18 v-18 h18 v18 h24 v-18 h18 v18 h18 V530 Z" fill="#c9a2e8" {O4}/>'
zs = part("drift", "".join(text(zx, zy, "z", zs_, "#2f7de1") for zx, zy, zs_ in ((340, 240, 30), (365, 205, 38), (395, 160, 46))))
P["p9"] = svg("#d9d4ff", f'<rect width="600" height="600" fill="#d9d4ff"/>' + fishbowl(300, 560, 1.9, castle + goldfish(270, 360, .75, True) + zs) + q(80, 140, .9))

# p10 I wonder about lots of things. Do they wonder about me?  The cat, the sheep and the fish all look at Mia
inner_me = kid("mia", 300, 175, .17)
P["p10"] = svg("#e6f7e0", yard("#e6f7e0", 440) + mia(250, 590, .5, "smile") + cat(90, 580, .6) + sheep(430, 590, .7, True)
    + f'<rect x="500" y="470" width="90" height="16" rx="6" fill="#a0683a" {O4}/><path d="M512 486 V590 M578 486 V590" stroke="{K}" stroke-width="8"/>'
    + fishbowl(545, 472, .4, goldfish(545, 420, .22)) + thought(300, 120, 200, 130, inner_me, (110, 380)))

save("i-wonder", P)
