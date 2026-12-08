"""Polly Gets Out — new pictures for Picture books 5th.
Polly the red-and-green parrot slips out of her cage and flies over the neighbourhood — trees, roofs, the path,
the pond, the playground, the flower beds, the children — until a cat on a shed roof sends her squawking home.
Some pages look down from Polly's height (roofs and paths from above), others look up at her in the sky.
Moving parts: wings flap, eyes blink, the cat's tail wags, ripples drift, flowers tilt, the sun twinkles."""
from b5lib import *

RED, GREEN, YEL, BLUE = "#e8322a", "#3fbf4a", "#ffd23f", "#2f9be1"

def polly(x, y, s=1, flip=False, fly=True, rot=0):
    """Polly the parrot, side view facing right. fly=True: wings spread and flapping; False: perched (feet at y)"""
    f = -1 if flip else 1
    tail = f'<path d="M-60 10 L-170 50 L-160 30 L-180 20 L-60 -10 Z" fill="{RED}" {O}/><path d="M-120 30 L-170 44" stroke="{BLUE}" stroke-width="8"/>'
    if fly:
        wings = (part("flap", f'<path d="M-10 -20 Q-40 -140 -150 -170 Q-120 -110 -110 -80 Q-70 -40 -10 -10 Z" fill="{GREEN}" {O}/><path d="M-40 -60 Q-90 -120 -140 -150" fill="none" stroke="{YEL}" stroke-width="10"/><path d="M-60 -40 Q-110 -90 -146 -110" fill="none" stroke="{BLUE}" stroke-width="8"/>', "100% 100%")
                 + part("flapR", f'<path d="M10 0 Q-20 100 -120 130 Q-90 80 -84 60 Q-50 30 10 20 Z" fill="{GREEN}" {O}/><path d="M-20 40 Q-60 90 -110 118" fill="none" stroke="{YEL}" stroke-width="8"/>', "100% 0%"))
        feet = ""
    else:
        wings = f'<path d="M-50 -60 Q10 -80 30 -20 Q10 30 -60 20 Z" fill="{GREEN}" {O}/><path d="M-40 0 Q0 -10 20 -10" fill="none" stroke="{YEL}" stroke-width="8"/>'
        feet = f'<path d="M-10 30 V56 M10 30 V56" stroke="#9aa3ad" stroke-width="8"/>'
    body = f'<ellipse cx="0" cy="0" rx="76" ry="46" fill="{RED}" {O}/>' if fly else f'<path d="M-60 30 Q-80 -60 0 -80 Q60 -70 50 0 Q40 40 -60 30 Z" fill="{RED}" {O}/>'
    hx, hy = (70, -30) if fly else (30, -90)
    head = (f'<circle cx="{hx}" cy="{hy}" r="38" fill="{RED}" {O}/><ellipse cx="{hx + 6}" cy="{hy - 4}" rx="16" ry="14" fill="#fff" {O4}/>'
            + part("blink", f'<circle cx="{hx + 8}" cy="{hy - 4}" r="6" fill="{K}"/>')
            + f'<path d="M{hx + 26} {hy - 14} Q{hx + 66} {hy - 10} {hx + 52} {hy + 26} Q{hx + 40} {hy + 10} {hx + 28} {hy + 14} Z" fill="#ffe9a8" {O4}/>')
    g = (tail + wings + body + head + feet) if fly else (tail + body + wings + head + feet)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s * f} {s})">{g}</g>'

def cage(x, y, s=1, open_=True, inner=""):
    """a domed birdcage on a stand, bottom at x,y"""
    bars = "".join(f'<path d="M{bx} -60 V-280" stroke="#c9a24a" stroke-width="6"/>' for bx in range(-90, 100, 30))
    door = (f'<path d="M30 -70 L110 -60 V-180 L30 -190" fill="none" stroke="#c9a24a" stroke-width="7"/>' if open_ else f'<rect x="-30" y="-180" width="60" height="110" fill="none" stroke="#c9a24a" stroke-width="7"/>')
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-60" stroke="#a0683a" stroke-width="16"/><rect x="-60" y="-10" width="120" height="16" rx="6" fill="#a0683a" {O4}/>'
            f'<ellipse cx="0" cy="-60" rx="110" ry="20" fill="#c9a24a" {O}/>' + inner + bars
            + f'<path d="M-100 -270 Q0 -400 100 -270" fill="none" stroke="#c9a24a" stroke-width="7"/><path d="M-100 -280 H100" stroke="#c9a24a" stroke-width="7"/><circle cx="0" cy="-350" r="12" fill="none" stroke="#c9a24a" stroke-width="6"/>'
            + door + '</g>')

def roof_top(x, y, w=150, h=110, c="#8a7a6a"):
    """a house roof seen from above: two slopes"""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {O}/><path d="M{x} {y + h / 2} H{x + w}" stroke="{K}" stroke-width="5"/><path d="M{x} {y} L{x + 20} {y + h / 2} L{x} {y + h} M{x + w} {y} L{x + w - 20} {y + h / 2} L{x + w} {y + h}" fill="none" stroke="{K}" stroke-width="3" opacity=".5"/>'

def treetop(x, y, r=50, c="#4fb34a"):
    return blob([(x, y, r), (x - r * .6, y + r * .3, r * .7), (x + r * .6, y + r * .3, r * .7), (x, y - r * .5, r * .7)], c, shade="#3f9f3a")

def topview_path(d, w=40):
    return f'<path d="{d}" fill="none" stroke="{K}" stroke-width="{w + 10}"/><path d="{d}" fill="none" stroke="#d9c39a" stroke-width="{w}"/>'

def pondtop(cx, cy, rx=180, ry=110):
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#5ab8e6" {O}/>'
            + part("drift", "".join(f'<path d="M{cx + dx - 30} {cy + dy} q15 -8 30 0 t30 0" fill="none" stroke="#fff" stroke-width="4"/>' for dx, dy in ((-60, -30), (40, 10), (-20, 50)))))

def playground(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 L20 -200 H180 L200 0" fill="none" stroke="{K}" stroke-width="14"/><path d="M0 0 L20 -200 H180 L200 0" fill="none" stroke="#ef4b3c" stroke-width="7"/>'
            + part("wag", f'<path d="M70 -200 V-60 M130 -200 V-60" stroke="{K}" stroke-width="4"/><rect x="56" y="-64" width="88" height="14" rx="6" fill="{YEL}" {O4}/>', "50% 0%")
            + f'<path d="M240 0 V-160 M290 0 V-160" stroke="{K}" stroke-width="10"/><path d="M290 -160 Q380 -140 420 0" fill="none" stroke="{K}" stroke-width="26"/><path d="M290 -160 Q380 -140 420 0" fill="none" stroke="{BLUE}" stroke-width="16"/></g>')

def flowerbed(x0, x1, y, cols=("#ef4b3c", "#ff5fa2", "#ffd23f", "#7c4dff", "#ff8a1f")):
    return part("tilt", "".join(flower(fx, y - (k % 2) * 30, .8, cols[k % len(cols)], 80) for k, fx in enumerate(range(x0, x1, 45))), "50% 100%")

def shed(x, y, w=170, h=150, c="#7fa7c9"):
    return (f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{c}" {O}/><path d="M{x - 14} {y - h} L{x + w / 2} {y - h - 50} L{x + w + 14} {y - h} Z" fill="#5f7fa9" {O}/>'
            f'<rect x="{x + 40}" y="{y - 110}" width="90" height="110" fill="#fff" {O4}/><path d="M{x + 40} {y - 110} L{x + 130} {y} M{x + 130} {y - 110} L{x + 40} {y}" stroke="{c}" stroke-width="6"/>')

def ginger(x, y, s=.5, flip=False):
    return sidecat(x, y, s, "#ffb26b", "#fff1de", "#e88a3a", "#7c4dff", "crouch", flip)

P = {}
# cover: Polly soars over treetops and roofs in a clear blue sky
P["cover"] = svg("#a9dcff", sun(520, 80, 36) + polly(270, 200, 1.0, rot=-8) + house(60, 600, 150, 110, "#ffd27a", "#8a7a6a") + house(380, 600, 170, 120, "#fff1c9", "#8a7a6a")
    + "".join(treetop(tx, 560, 60) for tx in (20, 260, 560)))

# p3 Polly got out of her cage. She flew out the door.  The cage door hangs open; Polly zooms out of the open front door
P["p3"] = svg("#e3f0e3", room("#e3f0e3", "#c9a77a", 480) + f'<rect x="60" y="120" width="180" height="360" fill="#a9dcff" {O}/>' + sun(150, 190, 28) + treetop(150, 380, 50)
    + f'<path d="M240 120 L300 100 V500 L240 480 Z" fill="#e8d4b0" {O}/>' + cage(450, 590, 1.0) + polly(170, 300, .55, flip=True, rot=10))

# p4 Polly flew over the trees. She saw some houses.  Looking up: Polly above the treetops, roofs peeking between
P["p4"] = svg("#bfe6ff", smallcloud(470, 90) + polly(260, 170, .9, rot=-6) + house(120, 600, 140, 110, "#ffd27a", "#8a7a6a") + house(380, 600, 150, 120, "#ffb3c1", "#8a7a6a")
    + "".join(treetop(tx, ty, 70) for tx, ty in ((40, 520), (280, 540), (560, 520), (480, 580))))

# p5 Polly flew over the houses. She saw a path.  From above: grey roofs, gardens and a winding path; Polly's shadow
P["p5"] = svg("#a8dd7a", topview_path("M600 80 Q420 140 380 300 T200 600", 46) + roof_top(60, 100, 180, 130) + roof_top(60, 330, 160, 120, "#a0683a")
    + treetop(470, 470, 60) + treetop(540, 300, 45) + polly(330, 250, 1.1, rot=-20))

# p6 Polly flew over the path. She saw a pond.  From above: the path curls past a blue pond
P["p6"] = svg("#a8dd7a", topview_path("M0 120 Q200 180 300 120 T600 160", 46) + pondtop(380, 420, 200, 120) + treetop(90, 440, 60) + treetop(560, 330, 40)
    + polly(220, 300, 1.0, rot=-30))

# p7 Polly flew over the pond. She saw a playground.  Polly skims the pond; the playground on the far bank
P["p7"] = svg("#cfeaff", f'<path d="M-10 330 Q300 300 610 330 V420 H-10 Z" fill="#8bd46a" {O}/>' + playground(250, 380, .7) + treetop(80, 330, 60)
    + f'<rect y="420" width="600" height="180" fill="#5ab8e6"/><path d="M0 420 H600" stroke="{K}" stroke-width="6"/>' + waves(500, "#7fcff0", "#9fe0f8")
    + polly(250, 170, .85, rot=-4))

# p8 Polly flew over the playground. She saw some flowers.  Over the swings and slide towards a bright flower bed
P["p8"] = svg("#dff3ff", yard("#dff3ff", 430, "#8bd46a", clouds=False) + playground(40, 470, .75) + flowerbed(360, 600, 560)
    + treetop(560, 380, 60) + polly(340, 150, .8, rot=6))

# p9 Polly flew over the flowers. She saw some children.  Children wave from among the flower beds
P["p9"] = svg("#e9f7ef", yard("#e9f7ef", 420, "#8bd46a") + flowerbed(20, 300, 600) + kid("mia", 380, 590, .44, wave=True) + kid("leo", 480, 590, .42, wave="both")
    + polly(230, 200, .8, rot=-10))

# p10 Polly flew over the children. She saw a cat.  Kids point up; a ginger cat waits on the shed roof
P["p10"] = svg("#cfeaff", yard("#cfeaff", 440, "#8bd46a") + treetop(330, 380, 80) + shed(400, 520) + ginger(480, 330, .45, flip=True)
    + cut_below(kid("zoe", 120, 700, .55, wave=True), 600, "z10") + cut_below(kid("sam", 230, 720, .5), 600, "s10") + polly(200, 160, .8, rot=-6))

# p11 "Squawk," said Polly. Polly flew back home.  Close-up: the cat leaps, Polly squawks and flaps away
P["p11"] = svg("#a9dcff", f'<rect y="440" width="600" height="160" fill="#7fa7c9"/>' + soundword(430, 110, "SQUAWK!", 46, "#fff", burst=RED)
    + sidecat(450, 580, .8, "#ffb26b", "#fff1de", "#e88a3a", "#7c4dff", "run", True) + polly(170, 260, 1.0, flip=True, rot=-14))

# p12 Polly flew into her cage. Phew! Polly was safe.  Back inside, Polly perches in the closed cage, a heart above
P["p12"] = svg("#e3f0e3", room("#e3f0e3", "#c9a77a", 480) + f'<rect x="420" y="100" width="140" height="180" fill="#fff" stroke="#c98a4b" stroke-width="14"/>'
    + flower(490, 240, .7, "#ff5fa2", 60) + cage(260, 590, 1.1, open_=False, inner=f'<path d="M-70 -150 H70" stroke="#a0683a" stroke-width="8"/>' + polly(0, -205, .7, fly=False))
    + heart(260, 90, .6) + text(450, 380, "Phew!", 52, "#3fbf4a", extra=f'stroke="{K}" stroke-width="3"'))

save("polly-gets-out", P)
