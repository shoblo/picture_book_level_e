"""I Love the Earth — new pictures for Picture books 3rd.
A tour of the Earth: a smiling globe, a girl planting a tree, tall pines with an owl, a flower meadow
with butterflies, green hills with sheep, snowy mountains with an eagle, a long winding river,
a deep lake with fish, the big ocean with a whale, a dry desert with a cactus, and a boy shouting
for joy on a hilltop.
Moving parts: the globe turns, butterflies flap, water drifts, the whale spouts, eyes blink."""
import common, math
from b3lib import *
import animals as A, kids as KD

old = borrow("make_spring.py", ["butterfly"]) | borrow("make_birdcolors.py", ["owl"])

def globe(x, y, r=150, face=True):
    land = (f'<path d="M{x-r*.7:.0f} {y-r*.4:.0f} q{r*.3:.0f} {-r*.3:.0f} {r*.6:.0f} {-r*.1:.0f} q{r*.2:.0f} {r*.3:.0f} {-r*.1:.0f} {r*.5:.0f} q{-r*.3:.0f} {r*.2:.0f} {-r*.5:.0f} {-r*.4:.0f} Z" fill="#5bbf4a" {O4}/>'
            f'<path d="M{x+r*.1:.0f} {y+r*.2:.0f} q{r*.4:.0f} {-r*.2:.0f} {r*.6:.0f} {r*.1:.0f} q{-r*.1:.0f} {r*.4:.0f} {-r*.4:.0f} {r*.4:.0f} q{-r*.3:.0f} {-r*.1:.0f} {-r*.2:.0f} {-r*.5:.0f} Z" fill="#5bbf4a" {O4}/>'
            f'<path d="M{x+r*.2:.0f} {y-r*.75:.0f} q{r*.3:.0f} 0 {r*.4:.0f} {r*.2:.0f} q{-r*.2:.0f} {r*.1:.0f} {-r*.4:.0f} {-r*.2:.0f} Z" fill="#5bbf4a" {O4}/>')
    f = ""
    if face:
        f = (part("blink", f'<circle cx="{x-r*.25:.0f}" cy="{y-r*.05:.0f}" r="{r*.07:.0f}" fill="{K}"/><circle cx="{x+r*.25:.0f}" cy="{y-r*.05:.0f}" r="{r*.07:.0f}" fill="{K}"/>')
             + f'<path d="M{x-r*.25:.0f} {y+r*.2:.0f} Q{x} {y+r*.45:.0f} {x+r*.25:.0f} {y+r*.2:.0f}" fill="none" stroke="{K}" stroke-width="7"/>'
             + f'<circle cx="{x-r*.45:.0f}" cy="{y+r*.15:.0f}" r="{r*.1:.0f}" fill="#ff8fa3" opacity=".7"/><circle cx="{x+r*.45:.0f}" cy="{y+r*.15:.0f}" r="{r*.1:.0f}" fill="#ff8fa3" opacity=".7"/>')
    return part("tilt", f'<circle cx="{x}" cy="{y}" r="{r}" fill="#2f9be1" {O}/>' + land + f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" {O}/>' + f, "50% 50%")

def heart(x, y, s=1, c="#ff5fa2"):
    return part("twinkle", f'<path transform="translate({x} {y}) scale({s})" d="M0 30 C-60 -10 -40 -60 0 -30 C40 -60 60 -10 0 30 Z" fill="{c}" {O4}/>')

def pine(x, y, s=1, c="#3f8f3a"):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-14" y="-40" width="28" height="44" fill="#8a5a33" {O4}/>'
            f'<path d="M-90 -40 L0 -160 L90 -40 Z M-76 -120 L0 -230 L76 -120 Z M-60 -190 L0 -290 L60 -190 Z" fill="{c}" {O}/></g>')

def sheep(x, y, s=1):
    return A.baby(x, y, s, "lamb")

def mountains(y, snow=True):
    def peak(px, h, w, c):
        cap = f'<path d="M{px-w*.22:.0f} {y-h*.78:.0f} L{px} {y-h} L{px+w*.22:.0f} {y-h*.78:.0f} L{px+w*.1:.0f} {y-h*.72:.0f} L{px} {y-h*.8:.0f} L{px-w*.1:.0f} {y-h*.72:.0f} Z" fill="#fff" {O4}/>' if snow else ""
        return f'<path d="M{px-w} {y} L{px} {y-h} L{px+w} {y} Z" fill="{c}" {O}/>' + cap
    return peak(140, 260, 200, "#8a9bb8") + peak(450, 330, 230, "#7184a6") + peak(300, 200, 170, "#9fb0cc")

P = {}
# cover: the smiling Earth among the stars, with hearts
P["cover"] = svg("#1f2a55", f'<rect width="600" height="600" fill="#1f2a55"/>'
    + stars(((70, 80, .7), (520, 90, .6), (90, 470, .5), (540, 500, .7), (300, 60, .4), (480, 300, .4)))
    + globe(300, 320, 190) + heart(110, 230, .9) + heart(500, 200, .7, "#ef4b3c") + heart(470, 520, .6, "#ffd23f"))

# p3 I love the Earth: a girl plants a little tree
GIRL = KD.P(style="long", hair="#2b2118", shirt="#ef4b3c")
can = f'<g transform="translate(420 450) rotate(20)"><path d="M-40 0 V-60 H40 V0 Z" fill="#2f9be1" {O}/><path d="M40 -40 L90 -80" stroke="{K}" stroke-width="12"/><path d="M-40 -40 Q-80 -40 -70 -10" fill="none" stroke="{K}" stroke-width="8"/></g>'
drops = part("drift", "".join(f'<path d="M{x} {y} q-6 12 0 16 q6 -4 0 -16" fill="#5ac8f5" {O4}/>' for x, y in ((340, 400), (320, 430), (350, 450))))
sapling = f'<path d="M300 520 V420" stroke="#8a5a33" stroke-width="12"/>' + "".join(f'<ellipse cx="{300+dx}" cy="{y}" rx="26" ry="12" transform="rotate({r} {300+dx} {y})" fill="#5bbf4a" {O4}/>' for dx, y, r in ((-24, 440, -30), (24, 430, 30), (0, 410, 0)))
P["p3"] = svg("#e8f7ff", f'<rect width="600" height="600" fill="#e8f7ff"/>' + sun(90, 90, 40, face=True) + cloud(470, 80, .8)
    + f'<path d="M-10 480 Q300 440 610 480 V610 H-10 Z" fill="#8bd46a" {O}/><ellipse cx="300" cy="525" rx="60" ry="16" fill="#9b6a3c" {O4}/>'
    + part("tilt", sapling, "50% 100%") + KD.kid(GIRL, "#c98a5a", "happy", 490, 360, .45) + part("tilt", can, "0% 100%") + drops)

# p4 the tall trees: a pine forest with an owl
P["p4"] = svg("#e9f7ef", f'<rect width="600" height="600" fill="#e9f7ef"/>' + cloud(300, 70, .8)
    + f'<rect x="-10" y="520" width="620" height="90" fill="#6cc04a" {O}/>'
    + pine(80, 540, 1.6, "#2f7a3a") + pine(520, 540, 1.7, "#3f8f3a") + pine(300, 540, 1.85, "#2f7a3a") + pine(190, 560, 1.2, "#4fa84a") + pine(420, 560, 1.15, "#4fa84a")
    + old["owl"](300, 390, .4))

# p5 the bright flowers: a meadow with butterflies
fl = [(60, 480, "#ef4b3c"), (150, 520, "#ffd23f"), (240, 470, "#ff5fa2"), (330, 530, "#7c4dff"), (420, 480, "#ff9f1c"), (510, 520, "#ef4b3c"), (110, 580, "#7c4dff"), (300, 590, "#ffd23f"), (480, 590, "#ff5fa2"), (560, 450, "#ffd23f")]
P["p5"] = svg("#fff6fb", f'<rect width="600" height="600" fill="#fff6fb"/>' + sun(500, 90, 40)
    + f'<path d="M-10 420 Q300 380 610 420 V610 H-10 Z" fill="#8bd46a" {O}/>' + "".join(flower(x, y, .8, c, 70) for x, y, c in fl)
    + part("bob", old["butterfly"](180, 250, 2.0, "#ff9f1c") + old["butterfly"](400, 200, 1.6, "#2f9be1")))

# p6 the green hills: rolling hills with sheep
P["p6"] = svg("#e6f6ff", f'<rect width="600" height="600" fill="#e6f6ff"/>' + sun(500, 90, 40, face=True) + part("drift", cloud(130, 100, 1.0))
    + f'<path d="M-10 330 Q150 230 320 320 T610 300 V610 H-10 Z" fill="#6cc04a" {O}/>'
    + f'<path d="M-10 430 Q200 340 400 430 T610 420 V610 H-10 Z" fill="#8bd46a" {O}/>'
    + f'<path d="M-10 520 Q300 460 610 530 V610 H-10 Z" fill="#a8e07a" {O}/>'
    + tree(470, 340, .35) + sheep(160, 470, .55) + sheep(420, 560, .6))

# p7 the high mountains: snowy peaks and an eagle
P["p7"] = svg("#dfeeff", f'<rect width="600" height="600" fill="#dfeeff"/>' + cloud(100, 90, .7)
    + mountains(470) + f'<rect x="-10" y="460" width="620" height="150" fill="#6cc04a" {O}/>'
    + pine(60, 560, .5) + pine(540, 570, .55) + pine(120, 590, .4)
    + flyer(470, 120, .45, "#8a5a33", "#f2e2cc", "#5a3418", hook=True, head="#ffffff"))

# p8 the long rivers: a river winds through the valley, a fish leaps
river = f'<path d="M260 0 Q160 120 300 220 T260 420 T340 610 H500 Q380 520 440 420 T420 220 Q300 120 340 0 Z" fill="#5ac8f5" {O}/>'
P["p8"] = svg("#e9f7ef", f'<rect width="600" height="600" fill="#9ccf5a"/>' + river
    + part("drift", "".join(f'<path d="M{x} {y} q14 -8 28 0" fill="none" stroke="#fff" stroke-width="5"/>' for x, y in ((300, 120), (330, 300), (360, 470), (420, 560))))
    + tree(100, 300, .5) + tree(520, 520, .45) + pine(90, 560, .5) + rock(500, 200, .5)
    + part("bob", fish(390, 380, .5, "#ff7a1a", "#ffd23f")))

# p9 the deep lakes: a little boat on top, fish deep down
P["p9"] = svg("#e3f2ff", f'<rect width="600" height="600" fill="#e3f2ff"/>' + mountains(230, snow=True)
    + f'<rect x="-10" y="230" width="620" height="380" fill="#4fb3ea" {O}/><rect x="-10" y="420" width="620" height="190" fill="#2f86c8"/>'
    + part("bob", f'<path d="M220 230 H380 Q360 270 330 270 H270 Q240 270 220 230 Z" fill="#ef4b3c" {O}/><path d="M300 230 V140" stroke="{K}" stroke-width="6"/><path d="M304 150 L360 220 H304 Z" fill="#fff" {O4}/>', "50% 100%")
    + fish(170, 480, .5, "#ffd23f", "#ff9f1c") + fish(430, 540, .45, "#ff5fa2", "#fff", True)
    + "".join(f'<path d="M{x} 610 Q{x-10} 560 {x+6} 520" fill="none" stroke="#3f8f3a" stroke-width="9"/>' for x in (60, 90, 540, 300)))

# p10 the big oceans: waves, a whale spout and a sailboat
whale = (f'<g transform="translate(300 400)"><path d="M-140 20 Q-150 -80 0 -80 Q120 -80 150 0 Q170 40 120 50 H-110 Q-150 50 -140 20 Z" fill="#5a7ab8" {O}/>'
         + part("wag", f'<path d="M-130 0 L-200 -50 Q-190 0 -210 30 Z" fill="#5a7ab8" {O}/>', "100% 50%")
         + part("blink", f'<circle cx="80" cy="-20" r="8" fill="{K}"/>') + f'<path d="M60 20 q30 10 60 0" fill="none" stroke="{K}" stroke-width="5"/>'
         + part("drift", f'<path d="M20 -84 q-20 -40 -40 -50 M20 -84 q0 -50 0 -60 M20 -84 q20 -40 40 -50" fill="none" stroke="#bfe6ff" stroke-width="10"/>') + '</g>')
P["p10"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + sun(510, 80, 36) + cloud(110, 90, .8)
    + waves(260, "#2f9be1", "#8fdcff") + whale
    + part("bob", f'<path d="M430 270 H530 Q520 296 500 296 H460 Q440 296 430 270 Z" fill="#ffd23f" {O4}/><path d="M480 270 V200" stroke="{K}" stroke-width="5"/><path d="M484 206 L520 260 H484 Z" fill="#fff" {O4}/>', "50% 100%"))

# p11 the dry deserts: dunes, a cactus and a lizard
cactus = f'<g transform="translate(430 470)"><rect x="-26" y="-200" width="52" height="200" rx="26" fill="#5bbf4a" {O}/><path d="M-26 -100 H-60 V-150 M26 -80 H60 V-130" fill="none" stroke="{K}" stroke-width="34"/><path d="M-26 -100 H-60 V-150 M26 -80 H60 V-130" fill="none" stroke="#5bbf4a" stroke-width="20"/></g>'
lz = borrow("make_hotcold.py", ["lizard"])["lizard"]
P["p11"] = svg("#fff1d6", f'<rect width="600" height="600" fill="#fff1d6"/>' + part("tilt", sun(120, 110, 60, face=True), "50% 50%")
    + f'<path d="M-10 400 Q150 330 300 390 T610 380 V610 H-10 Z" fill="#f2c97a" {O}/><path d="M-10 480 Q200 440 400 490 T610 480 V610 H-10 Z" fill="#e8b45a" {O}/>'
    + cactus + lz(200, 560, .8) + part("drift", f'<path d="M40 300 q20 -10 40 0 t40 0 M440 240 q20 -10 40 0 t40 0" fill="none" stroke="#f2a96b" stroke-width="5"/>'))

# p12 I love the Earth! a boy cheers on the hilltop under a rainbow
P["p12"] = svg("#e6f4ff", f'<rect width="600" height="600" fill="#e6f4ff"/>' + part("twinkle", rainbow(300, 470, 270, 22))
    + f'<path d="M-10 470 Q300 380 610 470 V610 H-10 Z" fill="#8bd46a" {O}/>'
    + KD.fullkid(300, 560, .5, KD.P(style="messy", hair="#2b2118"), "#c98a5a", wear=("shirt", "pants", "shoes"), expr="excited", wave="both", colors=dict(shirt="#ffffff"))
    + heart(120, 300, .8) + heart(480, 300, .8, "#ef4b3c") + flower(90, 560, .6, "#ffd23f", 0) + flower(520, 560, .6, "#ff5fa2", 0))

save("i-love-the-earth", P)
