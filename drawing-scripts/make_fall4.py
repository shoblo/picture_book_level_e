"""Fall — new pictures for Picture books 4th (RAZ level C).
Zoe (red hair, green top, now in a cosy scarf) and a squirrel spend the fall outdoors:
orange pumpkins and moon, red apples and leaves, brown grass, yellow corn, white frost and every colour at once.
Moving parts: leaves drift, eyes blink, the squirrel's tail wags (borrowed squirrel), stars and frost twinkle,
corn tassels wag, Zoe's breath cloud bobs."""
from b4lib import *

def zoe(x, y=580, s=.5, scarf="#ef4b3c", **k):
    sc = (f'<path d="M-70 96 Q0 130 70 96 L76 120 Q0 156 -76 120 Z" fill="{scarf}" {O}/>'
          f'<path d="M30 120 L40 210 L70 206 L56 116 Z" fill="{scarf}" {O}/>')
    return kid("zoe", x, y, s, hat=sc, **k)

def pile(x, y, s=1):
    cols = ("#ef4b3c", "#ff9f1c", "#ffd23f", "#c9541c")
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-130 0 Q-110 -90 0 -100 Q110 -90 130 0 Z" fill="#e8873a" {O}/>'
            + "".join(leaf(lx, ly, .5, r, cols[i % 4]) for i, (lx, ly, r) in enumerate(((-80, -30, 20), (-30, -70, -30), (30, -60, 40), (80, -24, -10), (0, -20, 80)))) + '</g>')

def fall_tree(x, y, s=1, cols=("#ef4b3c", "#ff9f1c", "#ffd23f")):
    blobs = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{cols[i % len(cols)]}" {O}/>' for i, (cx, cy, r) in enumerate(
        ((-110, -230, 80), (0, -290, 95), (110, -230, 80), (-60, -170, 75), (60, -170, 75), (0, -210, 70))))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-26 0 L-16 -170 Q-60 -220 -80 -240 M16 -170 Q60 -220 80 -240" fill="none" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-26 0 L-16 -180 H16 L26 0 Z" fill="#9a6235" {O}/>' + blobs + '</g>')

def orange_moon(x, y, r):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ff9f43" {O}/>'
            f'<circle cx="{x-r*.35:.0f}" cy="{y-r*.2:.0f}" r="{r*.16:.0f}" fill="#f08a2a"/><circle cx="{x+r*.3:.0f}" cy="{y+r*.3:.0f}" r="{r*.22:.0f}" fill="#f08a2a"/><circle cx="{x+r*.25:.0f}" cy="{y-r*.4:.0f}" r="{r*.1:.0f}" fill="#f08a2a"/>')

def haybale(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-90" y="-90" width="180" height="90" rx="20" fill="#e8c35a" {O}/>'
            f'<path d="M-60 -90 V0 M60 -90 V0" stroke="#b98a2a" stroke-width="8"/><path d="M-70 -60 h20 M-20 -40 h30 M20 -70 h24" stroke="#c9a24a" stroke-width="5"/></g>')

P = {}
# cover: Zoe kicks up a pile of leaves under a bright fall tree, leaves float down
P["cover"] = svg("#fff1d6", yard("#fff1d6", 450, "#d9b45a") + fall_tree(390, 470, .9) + pile(170, 520, .9) + zoe(180, 560, .45, wave="both")
    + falling_leaves([(90, 120, .6, 20, "#ef4b3c"), (230, 80, .5, -30, "#ff9f1c"), (300, 200, .5, 60, "#ffd23f"), (520, 380, .5, 10, "#ef4b3c")]))

# p3 In fall, things turn orange. In fall, pumpkins turn orange.  A pumpkin patch with curly vines
vine = f'<path d="M-10 470 q80 -40 150 0 t150 0 t150 0 t170 0" fill="none" stroke="#3f8f3a" stroke-width="8"/>'
P["p3"] = svg("#ffe8cc", yard("#ffe8cc", 400, "#b9874a") + vine + pumpkin(130, 470, .9) + pumpkin(330, 520, 1.25) + pumpkin(500, 460, .7)
    + squirrel(470, 420, .6) + falling_leaves([(120, 150, .5, 30, "#ff9f1c"), (420, 110, .5, -20, "#ff9f1c")]))

# p4 In fall, the moon turns orange.  A big orange moon over the hills, an owl on a branch
P["p4"] = svg("#2b2f5a", f'<rect width="600" height="600" fill="#2b2f5a"/>' + orange_moon(380, 200, 120) + stars([(90, 90, .8), (200, 60, .6), (540, 360, .6), (130, 230, .5), (560, 70, .5)])
    + hills(450, "#5a4a7a", "#463a66") + f'<path d="M-10 300 Q80 290 170 320" fill="none" stroke="{K}" stroke-width="22"/><path d="M-10 300 Q80 290 170 320" fill="none" stroke="#5a3a24" stroke-width="12"/>'
    + owl(110, 300, .55))

# p5 In fall, things turn red. In fall, apples turn red.  Zoe picks apples into a basket
P["p5"] = svg("#e6f7e0", yard("#e6f7e0", 450) + tree(330, 480, 1.25, "#5bbf4a", "#e53935") + basket(470, 570, .9)
    + apple(440, 490, 16) + apple(480, 486, 16) + apple(510, 494, 15) + zoe(170, 580, .5, wave=True))

# p6 In fall, leaves turn red.  Red leaves let go of a branch and drift down; the squirrel catches one
branch = f'<path d="M610 120 Q400 100 250 170" fill="none" stroke="{K}" stroke-width="30"/><path d="M610 120 Q400 100 250 170" fill="none" stroke="#8a5a33" stroke-width="18"/>'
on_branch = "".join(leaf(lx, ly, .8, r, c) for lx, ly, r, c in ((520, 150, 160, "#ef4b3c"), (440, 140, 200, "#d9302a"), (360, 160, 170, "#ef4b3c"), (290, 190, 210, "#c62828")))
P["p6"] = svg("#ffefe6", yard("#ffefe6", 480, "#c9a05a", False) + branch + on_branch
    + falling_leaves([(150, 250, .9, 30, "#ef4b3c"), (320, 320, .8, -40, "#d9302a"), (480, 300, .9, 70, "#ef4b3c"), (220, 420, .7, 10, "#c62828")])
    + squirrel(430, 560, .8))

# p7 In fall, things turn brown. In fall, grass turns brown.  A field of brown grass with a hay bale and a rake
tufts = "".join(tuft(tx, ty, ts) for tx, ty, ts in ((40, 600, 1.2), (120, 560, 1), (200, 600, 1.3), (300, 570, 1), (380, 600, 1.2), (470, 560, 1), (560, 600, 1.3), (90, 500, .8), (520, 500, .8), (250, 490, .7)))
rake = f'<g transform="translate(150 470) rotate(20)"><rect x="-6" y="-260" width="12" height="260" rx="5" fill="#c98a4a" {O4}/><path d="M-50 0 H50" stroke="{K}" stroke-width="10"/>' + "".join(f'<path d="M{rx} 0 v24" stroke="{K}" stroke-width="6"/>' for rx in range(-44, 50, 16)) + '</g>'
P["p7"] = svg("#fff3dc", yard("#fff3dc", 420, "#c9a05a") + haybale(400, 470, 1.2) + rake + squirrel(400, 380, .5) + tufts)

# p8 In fall, things turn yellow. In fall, corn turns yellow.  A row of tall corn, a mouse peeking out
P["p8"] = svg("#fff9d6", yard("#fff9d6", 470, "#c9a05a") + sun(520, 80, 40) + cornstalk(90, 600, 470, .95) + cornstalk(230, 600, 520, 1.0)
    + cornstalk(370, 600, 480, .95) + cornstalk(510, 600, 440, .9) + part("bob", mouse(300, 580, .45)))

# p9 In fall, things turn white. In fall, frost turns things white.  A frosty morning: white grass, frosty pumpkin, Zoe's breath
frostgrass = "".join(tuft(tx, ty, ts, "#eef6ff") for tx, ty, ts in ((40, 600, 1.1), (140, 570, 1), (260, 600, 1.2), (440, 600, 1.2), (560, 580, 1)))
P["p9"] = svg("#dcecff", yard("#dcecff", 440, "#e6f0fa", False) + pumpkin(440, 520, 1.0) + "".join(f'<circle cx="{fx}" cy="{fy}" r="7" fill="#ffffff" stroke="#bcd6f0" stroke-width="2"/>' for fx, fy in ((380, 470), (410, 456), (450, 452), (490, 460), (520, 474), (430, 480), (470, 476)))
    + zoe(190, 580, .5, scarf="#2f9be1") + part("bob", f'<circle cx="270" cy="300" r="22" fill="#fff" {O4}/><circle cx="300" cy="286" r="16" fill="#fff" {O4}/>')
    + frostgrass + frostflakes([(80, 100, 1.2), (220, 70, .9), (380, 120, 1.4), (520, 80, 1.0), (560, 260, .8)], "#ffffff"))

# p10 In fall, things turn many colors!  Everything at once: the bright tree, pumpkins, apples, corn and Zoe
P["p10"] = svg("#fff1d6", yard("#fff1d6", 450, "#b9874a") + fall_tree(300, 470, .95, ("#ef4b3c", "#ff9f1c", "#ffd23f", "#c9541c")) + cornstalk(560, 600, 420, .8)
    + pumpkin(110, 540, .8) + basket(260, 580, .7) + apple(235, 506, 13) + apple(265, 500, 13) + apple(290, 508, 12)
    + zoe(420, 590, .44, wave=True) + falling_leaves([(80, 160, .5, 20, "#ef4b3c"), (520, 160, .5, -30, "#ffd23f"), (160, 340, .5, 60, "#ff9f1c")]))

save("fall", P)
