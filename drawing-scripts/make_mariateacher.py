"""Maria and Her Teacher — new pictures for Picture books 3rd.
Maria (the same girl as in make_maria_school.py) and her teacher, Ms Lee — a new character with red
hair and glasses — through the day: chatting by the lockers, writing letters on the whiteboard,
reading under a tree, adding beads on an abacus, smiling for a photo, painting a rainbow,
washing the brushes and building a block tower.
Moving parts: eyes blink, beads slide, the camera flash twinkles, bubbles bob, the tower wobbles."""
import common, math
from b3lib import *
import kids as KD

MARIA = KD.P(style="bun", hair="#2b1a10", shirt="#7c4dff")      # as in make_maria_school.py
MSK = "#d9a066"
LEE = KD.P(style="long", hair="#c0601e", shirt="#2fb5a8")
LSK = "#f3cfa8"
GLASSES = (f'<g fill="#fff" fill-opacity=".25" stroke="{K}" stroke-width="5"><circle cx="-36" cy="-6" r="24"/><circle cx="36" cy="-6" r="24"/></g>'
           f'<path d="M-12 -8 Q0 -16 12 -8 M-60 -10 L-92 -18 M60 -10 L92 -18" fill="none" stroke="{K}" stroke-width="5"/>')

def maria(expr="happy", x=190, y=340, s=.58, arms=""):
    return KD.kid(MARIA, MSK, expr, x, y, s, arms=arms)

def lee(expr="happy", x=420, y=300, s=.68, arms=""):
    return KD.kid(LEE, LSK, expr, x, y, s, arms=arms, over=GLASSES)

def arm(d, hx, hy, who="m"):
    return KD.arm(d, MARIA["shirt"] if who == "m" else LEE["shirt"], hx, hy, MSK if who == "m" else LSK)

def room(wall="#fff1d6", floor="#c9a77a", y=470):
    return f'<rect width="600" height="600" fill="{wall}"/><rect x="-10" y="{y}" width="620" height="{620-y}" fill="{floor}" {O}/>'

def table(y=470, c="#e8b468"):
    return f'<rect x="-10" y="{y}" width="620" height="40" fill="{c}" {O}/><rect x="-10" y="{y+40}" width="620" height="90" fill="#d99a52" {O}/>'

P = {}
# cover: Maria and Ms Lee wave in the school hallway
lockers = "".join(f'<rect x="{x}" y="60" width="100" height="410" fill="{c}" {O}/><path d="M{x+20} 120 h60 M{x+20} 140 h60" stroke="{K}" stroke-width="4"/><circle cx="{x+80}" cy="270" r="7" fill="#ccc" {O4}/>' for x, c in ((0, "#2f9be1"), (100, "#ef4b3c"), (200, "#3fbf7f"), (300, "#ffd23f"), (400, "#2f9be1"), (500, "#ef4b3c")))
wave_m = part("wag", arm("M150 230 Q220 140 210 40", 210, 30), "0% 100%")
wave_l = part("wag", arm("M-150 230 Q-220 140 -210 40", -210, 30, "l"), "100% 100%")
P["cover"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 470) + lockers + maria("happy", 180, 360, .58, wave_m) + lee("happy", 420, 330, .66, wave_l))

# p3 talk: Ms Lee bends down to chat
dots = lambda x, y: part("bob", f'<g transform="translate({x} {y})"><rect x="-60" y="-34" width="120" height="68" rx="34" fill="#fff" {O}/>' + "".join(f'<circle cx="{dx}" cy="0" r="9" fill="{K}"/>' for dx in (-30, 0, 30)) + '</g>', "50% 100%")
P["p3"] = svg("#e9f6ff", room("#e9f6ff") + clockface(300, 100, 50, 9, 0) + maria("excited", 180, 360) + lee("excited", 420, 340, .62) + dots(110, 170) + dots(500, 170))

# p4 write: letters on the whiteboard
wb = f'<rect x="60" y="40" width="480" height="260" rx="12" fill="#fff" stroke="{K}" stroke-width="8"/><text x="300" y="200" text-anchor="middle" {FONT} font-size="120" fill="#2f9be1">Aa Bb</text><path d="M120 250 H480" stroke="#ff5fa2" stroke-width="6"/>'
marker = lambda x, y, c: part("wag", f'<g transform="translate({x} {y}) rotate(-40)"><rect x="-8" y="-50" width="16" height="60" rx="6" fill="{c}" {O4}/></g>', "50% 100%")
P["p4"] = svg("#f3ecff", room("#f3ecff") + wb + maria("smile", 170, 390, .55, arm("M150 230 Q200 140 190 60", 190, 50)) + marker(268, 400, "#2f9be1")
    + lee("smile", 440, 370, .62, arm("M-150 230 Q-200 140 -190 60", -190, 50, "l")) + marker(323, 398, "#ff5fa2"))

# p5 read: reading under a tree on a picnic rug
P["p5"] = svg("#e8f7ff", f'<rect width="600" height="600" fill="#e8f7ff"/>' + cloud(110, 80, .8) + f'<path d="M-10 380 Q300 350 610 380 V610 H-10 Z" fill="#8bd46a" {O}/>'
    + tree(470, 420, .9) + maria("lookdown", 190, 360, .55) + lee("smile", 410, 340, .6)
    + f'<path d="M40 600 L80 500 H520 L560 600 Z" fill="#ff8fb1" {O}/>' + part("bob", bigbook(300, 520, .85, "#3fbf7f"), "50% 100%"))

# p6 add: beads on an abacus
rows = [(3, "#ef4b3c"), (2, "#2f9be1"), (5, "#ffd23f")]
abacus = (f'<rect x="120" y="380" width="360" height="200" rx="14" fill="none" stroke="{K}" stroke-width="14"/><rect x="120" y="380" width="360" height="200" rx="14" fill="none" stroke="#c98a4b" stroke-width="7"/>'
          + "".join(f'<path d="M126 {430+i*55} H474" stroke="{K}" stroke-width="5"/>' + part("drift", "".join(f'<circle cx="{160+k*36}" cy="{430+i*55}" r="16" fill="{c}" {O4}/>' for k in range(n)), "50% 50%") for i, (n, c) in enumerate(rows)))
P["p6"] = svg("#fff6dc", room("#fff6dc") + maria("lookdown", 150, 310, .55) + lee("happy", 450, 290, .6) + abacus
)

# p7 smile: a photo for the class wall
P["p7"] = svg("#ffe9f0", room("#ffe9f0") + f'<rect x="60" y="60" width="480" height="430" rx="16" fill="#fff" {O}/><rect x="90" y="90" width="420" height="370" fill="#cfeaff"/>'
    + cloud(400, 160, .7) + f'<path d="M90 460 V380 Q300 330 510 380 V460 Z" fill="#8bd46a"/>'
    + '<g clip-path="url(#ph)">' + maria("happy", 210, 330, .5) + lee("happy", 390, 310, .55) + '</g>'
    + f'<rect x="60" y="60" width="480" height="430" rx="16" fill="none" {O}/><rect x="90" y="90" width="420" height="370" fill="none" stroke="{K}" stroke-width="5"/>'
    + part("twinkle", stars(((90, 520, 1.2), (510, 530, 1.0), (300, 560, .8)), "#fff36b")),
    '<clipPath id="ph"><rect x="90" y="90" width="420" height="370"/></clipPath>')

# p8 paint: painting a rainbow together
pal = f'<g transform="translate(470 520)"><path d="M-90 0 Q-90 -60 0 -60 Q90 -60 90 0 Q60 40 0 30 Q-50 50 -90 0 Z" fill="#e8b468" {O}/>' + "".join(f'<circle cx="{x}" cy="{y}" r="13" fill="{c}" {O4}/>' for x, y, c in ((-50, -24, "#ef4b3c"), (-14, -38, "#ffd23f"), (24, -36, "#2f9be1"), (54, -14, "#3fbf7f"))) + '</g>'
P["p8"] = svg("#e9fbe9", room("#e9fbe9") + f'<rect x="100" y="60" width="400" height="260" rx="8" fill="#fff" {O}/>'
    + f'<g>{rainbow(300, 300, 170, 22)}</g>' + maria("excited", 170, 400, .5, part("wag", arm("M150 230 Q200 140 200 50", 200, 40), "0% 100%"))
    + lee("smile", 440, 390, .55) + table(500) + pal)

# p9 clean: washing the paint brushes at the sink
sink = f'<rect x="150" y="440" width="300" height="70" rx="12" fill="#c9d1d9" {O}/><path d="M300 440 V360 H340 V380" fill="none" stroke="{K}" stroke-width="16"/><path d="M300 440 V360 H340 V380" fill="none" stroke="#9aa3ad" stroke-width="8"/>'
drip = part("drift", f'<path d="M340 390 V430" stroke="#5ac8f5" stroke-width="8"/>')
bub = part("bob", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#dff6ff" {O4}/>' for x, y, r in ((220, 420, 16), (260, 400, 11), (380, 420, 14), (410, 396, 9))))
P["p9"] = svg("#eafaf2", room("#eafaf2") + "".join(f'<rect x="{x}" y="{y}" width="58" height="40" fill="#fff" stroke="#c9d1d9" stroke-width="3"/>' for x in range(0, 600, 60) for y in range(40, 300, 42))
    + maria("happy", 150, 320, .52) + lee("happy", 450, 300, .58) + table(470, "#c9d1d9") + sink + drip + bub)

# p10 play: building a tall block tower together
blk = lambda x, y, c, w=80: f'<rect x="{x}" y="{y}" width="{w}" height="50" rx="6" fill="{c}" {O}/>'
tower = part("tilt", blk(250, 420, "#ef4b3c", 100) + blk(260, 370, "#2f9be1") + blk(270, 320, "#ffd23f", 60) + blk(260, 270, "#3fbf7f") + f'<path d="M280 270 L300 230 L320 270 Z" fill="#ff5fa2" {O}/>', "50% 100%")
P["p10"] = svg("#f3ecff", room("#f3ecff", "#7cc7ff", 470) + maria("excited", 120, 330, .5) + lee("happy", 480, 310, .55) + table(470, "#e8b468") + tower
    + blk(60, 420, "#ff9f1c", 60) + blk(480, 420, "#7c4dff", 60))

save("maria-and-her-teacher", P)
