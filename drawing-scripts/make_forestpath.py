"""The New Forest Path — new pictures for Picture books 3rd.
Two sisters explore a new path through the woods: the path winding in under the trees, tall tree
trunks, ants carrying leaf bits over a log, a mossy rock with mushrooms, two brown birds on a branch,
a pile of old autumn leaves with a hedgehog, bluebells along the path, and their dog trotting back to them.
Moving parts: leaves drift, eyes blink, ants march, birds flap, the dog's tail wags."""
import common, math
from b3lib import *
import kids as KD

A1 = KD.P(style="long", hair="#d9a43a", shirt="#ef4b3c")
A2 = KD.P(style="braids", hair="#d9a43a", shirt="#ff8fb1", bow="#ffd23f")
SK = "#f3cfa8"

def sister(p, x, y, s, shirt, wave=False):
    return KD.fullkid(x, y, s, p, SK, wear=("shirt", "pants", "shoes"), expr="happy", wave=wave, colors=dict(shirt=shirt, pants="#3f6fb5", shoes="#7c4dff"))

def wood(bg="#dff2d8"):
    trunks = "".join(f'<rect x="{x}" y="-10" width="{w}" height="480" fill="{c}" {O}/>' for x, w, c in ((10, 60, "#8a5a33"), (500, 70, "#7a4f2a"), (130, 34, "#a8743f"), (420, 30, "#a8743f")))
    canopy = f'<path d="M-10 -10 H610 V90 Q520 150 450 100 Q380 160 300 110 Q220 160 150 100 Q70 150 -10 90 Z" fill="#4fa84a" {O}/>'
    return f'<rect width="600" height="600" fill="{bg}"/>' + trunks + canopy

def path(y0=300, c="#e8c98a"):
    return f'<path d="M260 {y0} Q330 {y0+60} 280 {y0+120} Q200 {y0+200} 300 610 H520 Q380 {y0+220} 420 {y0+130} Q470 {y0+60} 320 {y0} Z" fill="{c}" {O}/>'

def falling(pts):
    return part("drift", "".join(f'<ellipse cx="{x}" cy="{y}" rx="16" ry="8" transform="rotate({r} {x} {y})" fill="{c}" {O4}/>' for x, y, r, c in pts))

def ant(x, y, s=1, leaf=True):
    lf = f'<path d="M30 -60 Q60 -110 100 -80 Q80 -40 30 -60 Z" fill="#5bbf4a" {O4}/><path d="M40 -50 V-30" stroke="{K}" stroke-width="4"/>' if leaf else ""
    legs = "".join(f'<path d="M{lx} -30 l{-14 + i * 14} 30" stroke="{K}" stroke-width="5"/>' for i, lx in enumerate((-20, 0, 20)))
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("wag", legs, "50% 0%") + lf
            + f'<ellipse cx="-50" cy="-36" rx="30" ry="22" fill="#b8321f" {O4}/><ellipse cx="0" cy="-36" rx="18" ry="14" fill="#b8321f" {O4}/><circle cx="38" cy="-44" r="20" fill="#b8321f" {O4}/>'
            + part("blink", f'<circle cx="46" cy="-48" r="5" fill="#fff"/>') + f'<path d="M48 -62 q10 -24 26 -26" fill="none" stroke="{K}" stroke-width="4"/></g>')

def mushroom(x, y, s=1, c="#ef4b3c"):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-14" y="-50" width="28" height="50" rx="10" fill="#fff8ee" {O4}/><path d="M-50 -46 Q-50 -100 0 -100 Q50 -100 50 -46 Z" fill="{c}" {O}/><circle cx="-18" cy="-74" r="8" fill="#fff"/><circle cx="16" cy="-82" r="6" fill="#fff"/></g>'

def bluebell(x, y, s=1):
    bells = "".join(f'<path d="M{dx} {dy} q-10 4 -12 20 q12 -6 24 0 q-2 -16 -12 -20 Z" fill="#6a5acd" {O4}/>' for dx, dy in ((10, -90), (22, -66), (16, -40)))
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 Q0 -80 20 -100" fill="none" stroke="#3f8f3a" stroke-width="5"/>' + part("tilt", bells, "0% 0%") + '</g>'

P = {}
# cover: the path winds into the woods, the sisters far along it
P["cover"] = svg("#dff2d8", wood() + f'<rect x="-10" y="300" width="620" height="310" fill="#7cc75a" {O}/>' + path(300)
    + sister(A1, 340, 400, .16, "#ef4b3c") + sister(A2, 370, 405, .13, "#ff8fb1") + falling(((200, 200, 30, "#ffd23f"), (480, 260, -20, "#ff9f1c"))))

# p3 we see a new forest path: the sisters run in hand in hand
P["p3"] = svg("#dff2d8", wood() + f'<rect x="-10" y="320" width="620" height="290" fill="#7cc75a" {O}/>' + path(320)
    + sister(A1, 340, 590, .42, "#ef4b3c", "left") + sister(A2, 450, 600, .34, "#ff8fb1", "right") + f'<path d="M290 370 Q300 380 410 410" stroke="{SK}" stroke-width="0"/>')

# p4 we see big trees by the path: look up at the tall trunks
P["p4"] = svg("#e9f7e4", f'<rect width="600" height="600" fill="#e9f7e4"/>'
    + "".join(f'<path d="M{x} 610 L{x+w*.3:.0f} 0 H{x+w*.7:.0f} L{x+w} 610 Z" fill="{c}" {O}/>' for x, w, c in ((-20, 140, "#7a4f2a"), (170, 90, "#8a5a33"), (330, 120, "#7a4f2a"), (500, 130, "#8a5a33")))
    + f'<path d="M-10 -10 H610 V120 Q500 200 400 130 Q300 210 200 130 Q100 200 -10 120 Z" fill="#4fa84a" {O}/>'
    + f'<path d="M250 610 Q290 500 300 420 Q310 500 360 610 Z" fill="#e8c98a" {O}/>' + falling(((120, 300, 20, "#5bbf4a"), (460, 380, -30, "#5bbf4a"))))

# p5 we see small bugs by the path: ants carry leaf bits over a log
P["p5"] = svg("#f3ead6", f'<rect width="600" height="600" fill="#f3ead6"/>' + f'<rect x="-10" y="400" width="620" height="210" fill="#9b6a3c" {O}/>'
    + f'<rect x="-10" y="300" width="620" height="110" rx="50" fill="#a0683a" {O}/>' + "".join(f'<path d="M{x} 330 q30 10 60 0" fill="none" stroke="#7a4f2a" stroke-width="5"/>' for x in (40, 260, 470))
    + "".join(part("bob", ant(x, 310, .9), "50% 100%") for x in (120, 280, 440)) + ant(330, 520, .7, False) + mushroom(540, 600, .8))

# p6 we see green moss by the path: a soft mossy rock with mushrooms
moss_dots = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#3f8f3a"/>' for x, y, r in ((160, 330, 8), (240, 300, 6), (330, 320, 9), (420, 340, 7), (200, 380, 6), (380, 380, 8), (290, 360, 5)))
P["p6"] = svg("#e3f2dc", f'<rect width="600" height="600" fill="#e3f2dc"/>' + f'<rect x="-10" y="440" width="620" height="170" fill="#9b6a3c" {O}/>'
    + f'<path d="M80 470 Q80 300 300 270 Q520 300 520 470 Z" fill="#9aa3ad" {O}/><path d="M90 440 Q100 300 300 280 Q500 300 510 440 Q300 400 90 440 Z" fill="#6cc04a"/>' + moss_dots
    + mushroom(120, 480, .9) + mushroom(470, 480, .7, "#ff9f1c") + borrow("make_opposites.py", ["snail"])["snail"](300, 290, .4))

# p7 we see brown birds by the path: two brown birds on a branch
P["p7"] = svg("#e9f7ef", f'<rect width="600" height="600" fill="#e9f7ef"/>' + cloud(470, 90, .8)
    + f'<path d="M-10 420 Q300 360 610 400" fill="none" stroke="{K}" stroke-width="40"/><path d="M-10 420 Q300 360 610 400" fill="none" stroke="#8a5a33" stroke-width="26"/>'
    + "".join(f'<ellipse cx="{x}" cy="{y}" rx="36" ry="16" transform="rotate({r} {x} {y})" fill="#5bbf4a" {O4}/>' for x, y, r in ((70, 440, 30), (520, 430, -20), (560, 370, 40)))
    + birdie(200, 395, 1.0, "#9a6235", "#e8c9a0") + birdie(400, 388, 1.0, "#a8743f", "#f2d9b8", flip=True))

# p8 we see old leaves by the path: a crunchy pile with a hedgehog peeking
cols = ("#ffd23f", "#ff9f1c", "#ef4b3c", "#c98a4b")
pile = f'<path d="M30 560 Q60 380 260 370 Q420 380 440 560 Z" fill="#c98a4b" {O}/>' + "".join(f'<ellipse cx="{70+(i*67)%350}" cy="{400+(i*41)%150}" rx="52" ry="22" transform="rotate({(i*53)%180} {70+(i*67)%350} {400+(i*41)%150})" fill="{cols[i%4]}" {O4}/>' for i in range(26))
P["p8"] = svg("#fff3e0", f'<rect width="600" height="600" fill="#fff3e0"/>' + f'<rect x="-10" y="480" width="620" height="130" fill="#9b6a3c" {O}/>'
    + pile + hedgehog(430, 560, 1.0) + falling(((120, 180, 20, "#ff9f1c"), (300, 100, -40, "#ffd23f"), (480, 220, 60, "#ef4b3c"), (200, 280, 10, "#c98a4b"))))

# p9 we see new flowers by the path: bluebells all along the way
P["p9"] = svg("#e9f2ff", wood("#e9f2ff") + f'<rect x="-10" y="320" width="620" height="290" fill="#7cc75a" {O}/>' + path(320)
    + "".join(bluebell(x, y, .9 + (y - 380) / 400) for x, y in ((30, 420), (80, 500), (140, 580), (60, 600), (200, 440), (520, 420), (470, 500), (560, 560), (420, 600), (500, 600))))

# p10 we see our dog by the path: the dog trots back along the path
P["p10"] = svg("#dff2d8", wood() + f'<rect x="-10" y="320" width="620" height="290" fill="#7cc75a" {O}/>' + path(320)
    + sniffer(380, 590, .8, flip=True, c="#d9a25a", patch="#a8743f", head_dy=-20) + bluebell(80, 560, .9) + bluebell(560, 560, .9))

save("the-new-forest-path", P)
