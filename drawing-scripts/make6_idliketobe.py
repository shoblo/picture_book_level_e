"""I'd Like to Be — new pictures for Picture books 6th.
Zoe tries on a dream job or dream character on every page: clown, basketball player, gardener, mermaid,
cowboy, ballerina, artist, pirate, astronaut, zookeeper and musician — each with its own costume (hats,
props and overlays drawn on our roster girl) and its own little scene — and finally everything at once.
Moving parts: eyes blink, the ball, bubbles and notes bob, stars and sparkles twinkle, the lasso spins."""
from b6lib import *

ZOE = "zoe"
monkey_on = lambda: monkey(70, -380, .28)

def zoe(x, y, s=.72, hat="", over="", under="", wave=False, expr="happy", colors=None, wear=("shirt", "pants", "shoes")):
    return person(ZOE, x, y, s, expr=expr, hat=hat, over=over, under=under, wave=wave, colors=colors, wear=wear)

# ---- costumes: hats in head coordinates, overlays in body coordinates ----
def clownwig():
    return "".join(f'<circle cx="{cx}" cy="{cy}" r="34" fill="{c}" {O4}/>' for cx, cy, c in ((-96, -30, "#ef4b3c"), (96, -30, "#ef4b3c"), (-80, -80, "#ff8a1f"), (80, -80, "#ff8a1f"), (0, -110, "#ffd23f"))) + f'<circle cx="0" cy="20" r="20" fill="#ef3b2c" {O4}/>'
def ruffle():
    return f'<path d="M-80 -380 l20 20 l20 -20 l20 20 l20 -20 l20 20 l20 -20 l20 20 l20 -20 l-10 34 H-70 Z" fill="#fff" {O4}/>' + "".join(f'<circle cx="0" cy="{y}" r="10" fill="{c}" {O4}/>' for y, c in ((-320, "#2f9be1"), (-280, "#3fbf7f")))
def jersey():
    return f'<path d="M-60 -380 H60 L66 -250 H-66 Z" fill="#ef4b3c" {O}/><path d="M-30 -380 Q0 -350 30 -380" fill="none" stroke="#fff" stroke-width="8"/>' + text(0, -290, "7", 50, "#fff")
def gardenhat():
    return strawhat("#f2c46a", "#3fbf7f")
def wateringcan(hx=92, hy=-226):
    return (f'<g transform="translate({hx} {hy})"><rect x="-10" y="-20" width="80" height="60" rx="10" fill="#3fbf7f" {O4}/><path d="M70 -10 L120 -50" stroke="{K}" stroke-width="14"/><path d="M70 -10 L120 -50" stroke="#3fbf7f" stroke-width="7"/>'
            f'<path d="M10 -20 Q30 -60 50 -20" fill="none" stroke="{K}" stroke-width="8"/></g>' + part("bob", f'<path d="M{hx + 124} {hy - 40} l10 30 M{hx + 134} {hy - 46} l14 26" stroke="#7cc7ff" stroke-width="6"/>'))
def mermaidtail(c="#3fbf7f"):
    return (f'<path d="M-66 -250 Q-70 -110 -20 -40 Q0 -10 20 -40 Q70 -110 66 -250 Z" fill="{c}" {O}/>' + "".join(f'<path d="M{x - 14} {y} q14 14 28 0" fill="none" stroke="#2f9f6a" stroke-width="4"/>' for x, y in ((-30, -200), (10, -200), (-10, -160), (20, -130), (-20, -120), (0, -90)))
            + part("wag", f'<path d="M0 -30 Q-80 -10 -90 30 Q-40 20 0 0 Q40 20 90 30 Q80 -10 0 -30 Z" fill="{c}" {O}/>', "50% 0%"))
def seaweed(x, y, h=200):
    return part("tilt", f'<path d="M{x} {y} q-30 -{h / 4} 0 -{h / 2} q30 -{h / 4} 0 -{h / 2}" fill="none" stroke="#2f9f6a" stroke-width="16"/>', "50% 100%")
def cowboyhat(c="#a0683a"):
    return f'<ellipse cx="0" cy="-60" rx="160" ry="30" fill="{c}" {O}/><path d="M-80 -60 Q-90 -170 0 -150 Q90 -170 80 -60 Z" fill="{c}" {O}/><path d="M-84 -80 H84" stroke="#ef4b3c" stroke-width="12"/>'
def lasso(hx=128, hy=-478):
    return f'<path d="M{hx} {hy} L{hx + 20} {hy - 40}" stroke="#c9a25a" stroke-width="8"/>' + part("spin", f'<ellipse cx="{hx + 30}" cy="{hy - 70}" rx="80" ry="26" fill="none" stroke="#c9a25a" stroke-width="10"/>', "50% 50%")
def vestbandana():
    return f'<path d="M-66 -372 L-26 -376 L-20 -250 H-66 Z M66 -372 L26 -376 L20 -250 H66 Z" fill="#7a4a22" {O}/><path d="M-40 -382 L0 -330 L40 -382 Z" fill="#ef4b3c" {O4}/>'
def tutu():
    return f'<path d="M-130 -250 Q0 -280 130 -250 L110 -200 Q0 -170 -110 -200 Z" fill="#ffb3d1" {O}/><path d="M-100 -230 Q0 -210 100 -230" fill="none" stroke="#fff" stroke-width="6"/>'
def bun_bow():
    return f'<circle cx="0" cy="-120" r="36" fill="#c0582b" {O4}/><path d="M-30 -120 L-60 -140 V-100 Z M30 -120 L60 -140 V-100 Z" fill="#ff5fa2" {O4}/>'
def beret(c="#ef4b3c"):
    return f'<ellipse cx="-10" cy="-86" rx="110" ry="40" fill="{c}" {O}/><circle cx="10" cy="-124" r="10" fill="{c}" {O4}/>'
def palette(hx=-92, hy=-226):
    return (f'<g transform="translate({hx} {hy})"><path d="M-60 -20 Q-70 -70 0 -66 Q70 -60 60 0 Q40 30 0 20 Q-20 0 -40 20 Q-70 20 -60 -20 Z" fill="#e8c48a" {O4}/>'
            + "".join(f'<circle cx="{cx}" cy="{cy}" r="9" fill="{c}"/>' for cx, cy, c in ((-30, -40, "#ef4b3c"), (0, -46, "#ffd23f"), (28, -34, "#2f9be1"), (36, -8, "#3fbf7f"))) + '</g>')
def brush(hx=92, hy=-226):
    return f'<path d="M{hx} {hy} L{hx + 70} {hy - 120}" stroke="{K}" stroke-width="12"/><path d="M{hx} {hy} L{hx + 70} {hy - 120}" stroke="#a0683a" stroke-width="6"/><path d="M{hx + 66} {hy - 114} l14 -24" stroke="#7c4dff" stroke-width="14"/>'
def piratehat(patch=True):
    """a black tricorn with a white badge; patch=True adds the eye patch and its strap"""
    g = f'<path d="M-130 -60 Q0 -40 130 -60 Q110 -180 0 -160 Q-110 -180 -130 -60 Z" fill="{K}"/><circle cx="0" cy="-110" r="18" fill="#fff"/><path d="M-12 -110 h24 M0 -122 v24" stroke="{K}" stroke-width="4"/>'
    return g + (f'<path d="M-70 -14 L60 -50" stroke="{K}" stroke-width="5"/><ellipse cx="34" cy="-4" rx="22" ry="18" fill="{K}"/>' if patch else "")
def sword(hx=92, hy=-226):
    return f'<path d="M{hx} {hy} L{hx + 40} {hy - 200}" stroke="{K}" stroke-width="16"/><path d="M{hx} {hy} L{hx + 40} {hy - 200}" stroke="#d7dde3" stroke-width="9"/><path d="M{hx - 24} {hy - 20} L{hx + 26} {hy - 8}" stroke="#ffd23f" stroke-width="12"/>'
def piratecoat():
    return f'<path d="M-70 -380 H70 L80 -200 H-80 Z" fill="#c0302a" {O}/><path d="M-20 -380 V-200 M20 -380 V-200" stroke="#ffd23f" stroke-width="6"/><path d="M-80 -260 H80" stroke="{K}" stroke-width="14"/>'
def helmet():
    return f'<circle cx="0" cy="0" r="140" fill="#dff3ff" fill-opacity=".45" {O}/><path d="M-80 -80 q30 -30 70 -36" fill="none" stroke="#fff" stroke-width="12"/><rect x="-60" y="120" width="120" height="30" rx="10" fill="#d7dde3" {O4}/>'
def spacesuit():
    return (f'<path d="M-80 -390 H80 L84 -230 H-84 Z" fill="#f2f2f2" {O}/><rect x="-36" y="-350" width="72" height="50" rx="8" fill="#3d4b5c" {O4}/>'
            + "".join(f'<circle cx="{cx}" cy="-325" r="7" fill="{c}"/>' for cx, c in ((-18, "#ef4b3c"), (0, "#ffd23f"), (18, "#3fbf7f"))) + f'<path d="M-60 -250 H60" stroke="#2f9be1" stroke-width="10"/>')
def safarihat():
    return f'<ellipse cx="0" cy="-60" rx="140" ry="26" fill="#c9a77a" {O}/><path d="M-80 -60 Q-80 -150 0 -150 Q80 -150 80 -60 Z" fill="#c9a77a" {O}/><path d="M-82 -76 H82" stroke="#7a5a3a" stroke-width="10"/>'
def trumpet(hx=92, hy=-226):
    return (f'<g transform="translate({hx - 60} {hy - 150}) rotate(-20)"><rect x="0" y="-10" width="130" height="20" rx="8" fill="#ffd23f" {O4}/><path d="M130 -10 L190 -40 V40 L130 10 Z" fill="#ffd23f" {O4}/>'
            + "".join(f'<rect x="{50 + k * 20}" y="-30" width="10" height="22" fill="#e0b020" {O4}/>' for k in range(3)) + '</g>')

def stage(bg, floor="#c98a4b"):
    beams = "".join(f'<path d="M{x} -10 L{x - 110} 600 H{x + 110} Z" fill="#fff6c8" opacity=".3"/>' for x in (150, 450))
    return f'<rect width="600" height="600" fill="{bg}"/>{beams}<rect y="490" width="600" height="110" fill="{floor}" {O}/>'

P = {}
# cover: Zoe in a cowboy hat, astronaut patch and a star wand, dreaming of everything
P["cover"] = svg("#e6e0ff", stage("#e6e0ff") + part("twinkle", stars([(80, 100, 1.2), (520, 90, 1), (480, 260, .7), (110, 300, .7)], "#ffd23f"))
    + zoe(300, 590, .8, hat=cowboyhat(), wave=True, expr="excited"))

# p3 clown: a big rainbow wig, red nose and ruffled collar under a circus tent
tent = "".join(f'<path d="M{x} 600 L300 40 L{x + 100} 600 Z" fill="{c}"/>' for x, c in ((-100, "#ef4b3c"), (0, "#fff"), (100, "#ef4b3c"), (200, "#fff"), (300, "#ef4b3c"), (400, "#fff"), (500, "#ef4b3c")))
P["p3"] = svg("#fff4e0", f'<rect width="600" height="600" fill="#fff4e0"/>' + f'<g opacity=".35">{tent}</g>' + f'<rect y="500" width="600" height="100" fill="#ffd23f" {O}/>'
    + zoe(300, 590, .78, hat=clownwig(), over=ruffle(), wave=True, expr="excited", colors=dict(shirt="#7c4dff", pants="#ef4b3c")) + balloons([(90, 140, "#2f9be1"), (510, 160, "#3fbf7f")], None))

# p4 basketball player: a long-legged leap toward the hoop, ball in hand
hoop = f'<rect x="440" y="60" width="140" height="100" rx="8" fill="#fff" {O}/><rect x="480" y="100" width="60" height="40" fill="none" stroke="#ef4b3c" stroke-width="6"/><ellipse cx="510" cy="168" rx="46" ry="10" fill="none" stroke="#ff8a1f" stroke-width="8"/><path d="M470 170 L490 220 H530 L550 170" fill="none" stroke="#fff" stroke-width="4"/>'
P["p4"] = svg("#ffe9c9", f'<rect width="600" height="600" fill="#ffe9c9"/><rect y="500" width="600" height="100" fill="#e8b468" {O}/>' + hoop
    + zoe(260, 560, .8, over=jersey(), wave=True, colors=dict(pants="#2f9be1")) + part("bob", f'<circle cx="370" cy="150" r="34" fill="#ff8a1f" {O}/><path d="M336 150 H404 M370 116 V184" stroke="{K}" stroke-width="4"/>'))

# p5 gardener: straw hat, watering can and a row of bright flowers
P["p5"] = svg("#e9f7e0", yard("#e9f7e0", 450) + soilbed(300, 570, 560, 60) + part("tilt", "".join(flower(x, 530, .7, c, 70) for x, c in ((70, "#ef4b3c"), (500, "#ffd23f"), (560, "#ff5fa2"))), "50% 100%")
    + zoe(260, 560, .75, hat=gardenhat(), over=wateringcan()) + sun(510, 90, 36, True))

# p6 mermaid: a shimmering green tail, long hair and bubbles under the sea
P["p6"] = svg("#5ab8e6", sea("#5ab8e6", "#2f86d0") + seabed(520) + seaweed(70, 560, 260) + seaweed(530, 560, 220) + bubbles([(130, 200, 1), (470, 150, 1), (420, 260, .7)])
    + zoe(300, 540, .78, over=mermaidtail(), expr="smile", wear=("shirt",)) + littlefish(480, 380, .6) + clam(150, 540, .5))

# p7 cowboy: hat, vest and a spinning lasso on the open range
range_ = f'<rect width="600" height="600" fill="#ffe2b0"/><path d="M-10 440 Q300 400 610 440 V610 H-10 Z" fill="#e8b04f" {O}/>' + cactus_tall(510, 470, .5) + sun(90, 90, 40, True)
P["p7"] = svg("#ffe2b0", range_ + zoe(280, 580, .74, hat=cowboyhat(), over=vestbandana() + lasso(), wave=True, colors=dict(pants="#3f6fb5")))

# p8 ballerina: on tiptoe in a pink tutu, a bow in her bun, under the stage lights
P["p8"] = svg("#f7d9ff", stage("#f7d9ff", "#c9a2e8") + part("twinkle", stars([(110, 120, .8), (490, 110, .8)], "#fff36b"))
    + zoe(300, 580, .78, hat=bun_bow(), over=tutu(), wave=True, expr="smile", colors=dict(shirt="#ffb3d1", pants="#ffd9e8", shoes="#ff5fa2")))

# p9 artist: a red beret, a paint palette and a long brush at the easel
easel = (f'<path d="M420 590 L470 200 L520 590 M470 200 V590" fill="none" stroke="#a0683a" stroke-width="12"/><rect x="380" y="220" width="180" height="150" fill="#fff" {O}/>'
         f'<path d="M400 340 Q470 270 540 340" fill="none" stroke="#3fbf7f" stroke-width="10"/><circle cx="500" cy="260" r="22" fill="#ffd23f" {O4}/>')
P["p9"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 490, None) + easel + zoe(220, 590, .74, hat=beret(), over=palette() + brush()))

# p10 pirate: tricorn hat, eye patch, red coat and a long sword on a ship's deck
deck = (f'<rect width="600" height="600" fill="#bfe6ff"/><rect y="420" width="600" height="180" fill="#c98a4b" {O}/>' + "".join(f'<path d="M0 {y} H600" stroke="#a0683a" stroke-width="5"/>' for y in (470, 520, 570))
        + f'<rect x="470" y="60" width="16" height="360" fill="#7a4a22" {O4}/><path d="M486 80 Q580 160 486 260 Z" fill="#fff" {O}/><path d="M478 60 h50 l-10 14 l10 14 h-50 Z" fill="{K}"/>')
P["p10"] = svg("#bfe6ff", deck + zoe(240, 590, .76, hat=piratehat(), over=piratecoat() + sword(), expr="happy", colors=dict(pants="#3d2a24")))

# p11 astronaut: a bubble helmet and white spacesuit floating among the stars
P["p11"] = svg("#2c3a6b", nightsky("#2c3a6b") + moon(500, 110, 50) + part("twinkle", stars([(80, 80, .8), (220, 200, .6), (540, 330, .7), (90, 420, .6)], "#fff36b"))
    + f'<g transform="rotate(-10 300 330)">{zoe(300, 560, .72, hat=helmet(), over=spacesuit(), colors=dict(pants="#f2f2f2", shoes="#9aa3ad"))}</g>')

# p12 zookeeper: a safari hat and a clever little monkey riding on her shoulder
P["p12"] = svg("#e9f7e0", yard("#e9f7e0", 450) + tree(80, 480, .7) + f'<rect x="380" y="380" width="200" height="90" fill="none"/>'
    + zoe(300, 590, .75, hat=safarihat(), colors=dict(shirt="#c9a77a", pants="#7a6a52")) + monkey(386, 300, .3) + palmtree(530, 500, .5))

# p13 musician: a golden trumpet and music notes floating over a little stage
P["p13"] = svg("#ffe0e8", stage("#ffe0e8", "#c98a4b") + zoe(270, 580, .76, over=trumpet(), colors=dict(shirt="#3d4b5c", pants="#3d4b5c"))
    + notes([(430, 140, 1.1), (520, 230, .9), (380, 260, .8)]))

# p14 everything I can be: Zoe beams in the middle of all her costumes and props, twinkling
props = (f'<g transform="translate(90 120) scale(.5)">{cowboyhat()}</g><g transform="translate(510 120) scale(.5)">{beret()}</g><g transform="translate(90 330) scale(.45)">{piratehat(patch=False)}</g>'
         + f'<g transform="translate(510 320) scale(.45)">{safarihat()}</g>' + f'<circle cx="130" cy="500" r="30" fill="#ff8a1f" {O}/>' + flower(480, 540, .6, "#ff5fa2", 60))
P["p14"] = svg("#fff6c8", f'<rect width="600" height="600" fill="#fff6c8"/><circle cx="300" cy="320" r="220" fill="#ffe08a"/>' + props
    + zoe(300, 590, .78, hat=clownwig(), wave=True, expr="excited") + part("twinkle", stars([(300, 60, 1.2), (200, 90, .6), (400, 90, .6)], "#ff8a1f")))

save("id-like-to-be", P)
