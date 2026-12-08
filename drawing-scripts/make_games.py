"""Games We Play — new pictures for Picture books 3rd.
A group of friends at the park and at home: tag on the grass, baseball (bat and flying ball),
soccer (a kick toward the goal), dress-up (crown, cape, pirate hat), playing house with a teddy tea
party, hide and seek (one counts at the tree, one peeks from a bush), video games on the sofa, and a
campfire that only the grown-up looks after while the kids keep back.
Moving parts: legs and arms swing, balls fly, eyes blink, flames flicker, the TV game twinkles."""
import common, math, re
from b3lib import *
import kids as KD
from make_toys import teddy

def player(x, y, s, p, skin, shirt, pants="#3f6fb5", shoes="#2f9be1", flip=False):
    g = KD.runner(0, 0, 1, p, skin, shirt, pants, "NOBAG", shoes)
    g = re.sub(r'<rect [^>]*fill="NOBAG"[^>]*/><path [^>]*/>', "", g)
    g = re.sub(r'<path d="M-30 -418[^>]*/><path d="M-30 -418[^>]*NOBAG[^>]*/>', "", g)
    f = -1 if flip else 1
    return f'<g transform="translate({x} {y}) scale({s*f} {s})">{g}</g>'

def stander(x, y, s, p, skin, shirt, wave=False, expr="happy", pants="#3f6fb5", shoes="#ef4b3c"):
    return KD.fullkid(x, y, s, p, skin, wear=("shirt", "pants", "shoes"), expr=expr, wave=wave, colors=dict(shirt=shirt, pants=pants, shoes=shoes))

A_ = (KD.P(style="braids", hair="#2b2118", bow="#ffd23f"), "#8a5a3a", "#ff5fa2")     # Ana
B_ = (KD.P(style="messy", hair="#d9a43a"), "#f3cfa8", "#2f9be1")                     # Ben
C_ = (KD.P(style="long", hair="#5a2f1b"), "#c98a5a", "#3fbf7f")                      # Cleo
D_ = (KD.P(style="cap", cap="#ef4b3c", hair="#2b2118"), "#a8673f", "#ffd23f")         # Dev

def park(bg="#dff3ff", gy=390):
    return (f'<rect width="600" height="600" fill="{bg}"/>' + cloud(110, 80, .8) + cloud(480, 60, .7)
            + f'<path d="M-10 {gy} Q300 {gy-40} 610 {gy} V610 H-10 Z" fill="#8bd46a" {O}/>')

def ball(x, y, r=30, c="#fff", kind="soccer"):
    if kind == "soccer":
        pat = f'<path d="M{x} {y-r*.4:.0f} l{r*.38:.0f} {r*.28:.0f} l{-r*.15:.0f} {r*.45:.0f} h{-r*.46:.0f} l{-r*.15:.0f} {-r*.45:.0f} Z" fill="{K}"/>'
    else:
        pat = f'<path d="M{x-r*.6:.0f} {y-r*.7:.0f} Q{x-r*.2:.0f} {y} {x-r*.6:.0f} {y+r*.7:.0f} M{x+r*.6:.0f} {y-r*.7:.0f} Q{x+r*.2:.0f} {y} {x+r*.6:.0f} {y+r*.7:.0f}" fill="none" stroke="#ef4b3c" stroke-width="4"/>'
    return part("spin", f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {O}/>{pat}', "50% 50%")

def flames(x, y, s=1):
    return part("twinkle", f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 0 Q-80 -80 -20 -130 Q-30 -70 0 -60 Q-10 -140 40 -170 Q30 -90 70 -60 Q80 -30 60 0 Z" fill="#ff7a1a" {O}/>'
                f'<path d="M-30 0 Q-40 -50 -6 -80 Q0 -40 20 -40 Q30 -60 30 -90 Q60 -50 40 0 Z" fill="#ffd23f"/></g>', "50% 100%")

P = {}
# cover: the four friends run across the park after a ball
P["cover"] = svg("#dff3ff", park() + tree(520, 420, .5)
    + player(130, 560, .42, A_[0], A_[1], A_[2]) + player(270, 540, .44, B_[0], B_[1], B_[2])
    + player(410, 570, .42, C_[0], C_[1], C_[2]) + ball(520, 520, 32))

# p3 tag: Dev chases Ben across the grass
P["p3"] = svg("#e6f6ff", park("#e6f6ff", 400) + bush(80, 420, .7) + bush(540, 410, .6, "#5bbf4a")
    + player(190, 560, .55, D_[0], D_[1], D_[2]) + player(410, 540, .55, B_[0], B_[1], B_[2])
    + lines(110, 330, 3, 180, 40) + lines(330, 310, 3, 180, 40))

# p4 baseball: Cleo swings the bat, the ball flies off
bat = f'<g transform="translate(308 346) rotate(35)"><path d="M0 0 L0 -190" stroke="{K}" stroke-width="30"/><path d="M0 0 L0 -190" stroke="#d99a5b" stroke-width="18"/></g>'
P["p4"] = svg("#fff6e0", park("#fff6e0", 380) + f'<path d="M100 560 L300 470 L500 560 Z" fill="#e8c77a" {O}/>'
    + part("tilt", bat, "0% 100%") + stander(250, 560, .45, C_[0], C_[1], C_[2], wave=True, expr="excited")
    + ball(470, 170, 26, "#fff", "base"))

# p5 soccer: Ana kicks the ball toward the goal
goal = (f'<rect x="380" y="250" width="200" height="200" fill="none" stroke="#fff" stroke-width="12"/>'
        + "".join(f'<path d="M{x} 250 V450" stroke="#fff" stroke-width="3" opacity=".7"/>' for x in range(400, 580, 25))
        + "".join(f'<path d="M380 {y} H580" stroke="#fff" stroke-width="3" opacity=".7"/>' for y in range(270, 450, 25)))
P["p5"] = svg("#e6f6ff", park("#e6f6ff", 380) + goal + player(170, 560, .55, A_[0], A_[1], A_[2]) + ball(330, 500, 34) + lines(290, 500, 3, 180, 36))

# p6 dress-up: a crown and cape, a pirate hat, a fairy wand
crown = f'<path transform="translate(150 236)" d="M-50 0 L-50 -50 L-25 -20 L0 -60 L25 -20 L50 -50 L50 0 Z" fill="#ffd23f" {O}/>'
cape = f'<path d="M110 340 L50 545 H250 L190 340 Z" fill="#ef4b3c" {O}/>'
pirate = f'<path transform="translate(450 240)" d="M-80 0 Q0 -90 80 0 Q0 -20 -80 0 Z" fill="#2b2b2b" {O}/><circle cx="450" cy="212" r="10" fill="#fff"/>'
wand = part("wag", f'<path d="M300 420 L300 300" stroke="{K}" stroke-width="8"/>' + stars(((300, 290, 1.2),), "#ff5fa2")[0:0] + f'<path transform="translate(300 290)" d="M0 -22 L6 -7 L22 -7 L9 3 L14 19 L0 9 L-14 19 L-9 3 L-22 -7 L-6 -7 Z" fill="#ff5fa2" {O4}/>', "50% 100%")
P["p6"] = svg("#f3e9ff", f'<rect width="600" height="600" fill="#f3e9ff"/><rect x="-10" y="520" width="620" height="90" fill="#c9a77a" {O}/>'
    + f'<rect x="240" y="60" width="120" height="170" rx="60" fill="#cfeaff" {O}/>'
    + cape + stander(150, 560, .6, B_[0], B_[1], "#ffd23f") + crown
    + stander(450, 560, .6, D_[0] | {"style": "messy"}, D_[1], "#ffffff", pants="#2b2b2b") + pirate
    + wand + part("twinkle", stars(((280, 260, .4), (330, 330, .3)), "#fff36b")))

# p7 house: a tea party for teddy
cup = lambda x: f'<path d="M{x-24} 410 H{x+24} Q{x+20} 446 {x} 446 Q{x-20} 446 {x-24} 410 Z" fill="#fff" {O4}/><path d="M{x+22} 418 q16 0 12 14 q-4 8 -14 6" fill="none" stroke="{K}" stroke-width="4"/>'
pot_ = f'<path d="M270 440 Q260 370 300 366 Q340 370 330 440 Z" fill="#ff8fb1" {O}/><path d="M330 400 L370 380" stroke="{K}" stroke-width="10"/><circle cx="300" cy="358" r="10" fill="#ff8fb1" {O4}/>'
P["p7"] = svg("#fff1e0", f'<rect width="600" height="600" fill="#fff1e0"/><rect x="-10" y="480" width="620" height="130" fill="#c9a77a" {O}/>'
    + f'<rect x="60" y="60" width="160" height="130" rx="10" fill="#cfeaff" {O}/>'
    + KD.kid(C_[0], C_[1], "happy", 120, 330, .55) + teddy(480, 380, .55, "#d99a5b")
    + f'<ellipse cx="300" cy="450" rx="250" ry="40" fill="#3fbf7f" {O}/><path d="M80 450 V520 M520 450 V520" stroke="{K}" stroke-width="12"/>'
    + cup(170) + cup(430) + part("tilt", pot_, "50% 100%")
    + part("drift", f'<path d="M290 340 q-14 -20 0 -40 q14 -20 0 -40" fill="none" stroke="#fff" stroke-width="8"/>'))

# p8 hide and seek: Ben counts at the tree, Ana peeks out from the bush
P["p8"] = svg("#e9fbe9", park("#e9fbe9", 400) + tree(170, 520, 1.0)
    + stander(250, 560, .4, B_[0], B_[1], B_[2], expr="sleepy") + bush(460, 520, 1.6)
    + part("tilt", KD.kid(A_[0], A_[1], "excited", 470, 400, .4, body=False), "50% 100%") + bush(470, 560, 1.4, "#5bbf4a")
    + part("twinkle", f'<text x="300" y="250" {FONT} font-size="44" fill="#ef4b3c" stroke="{K}" stroke-width="2">1, 2, 3...</text>'))

# p9 video games: Dev and Cleo on the sofa, a racing game on the TV
tv = (f'<rect x="130" y="40" width="340" height="200" rx="14" fill="#2b3340" {O}/><rect x="150" y="58" width="300" height="164" rx="6" fill="#5ac8f5"/>'
      + f'<path d="M150 180 H450 V222 H150 Z" fill="#8bd46a"/>' + part("drift", f'<rect x="220" y="150" width="70" height="36" rx="10" fill="#ef4b3c" {O4}/><circle cx="235" cy="190" r="9" fill="{K}"/><circle cx="275" cy="190" r="9" fill="{K}"/>')
      + part("twinkle", stars(((400, 90, .5), (180, 90, .4)), "#fff36b")))
pad = lambda x, y: f'<rect x="{x-34}" y="{y-16}" width="68" height="32" rx="14" fill="#555" {O4}/><circle cx="{x+16}" cy="{y}" r="5" fill="#ef4b3c"/><path d="M{x-24} {y} h14 M{x-17} {y-7} v14" stroke="#fff" stroke-width="4"/>'
P["p9"] = svg("#e9e4ff", f'<rect width="600" height="600" fill="#e9e4ff"/><rect x="-10" y="520" width="620" height="90" fill="#b98a5e" {O}/>' + tv
    + f'<rect x="40" y="320" width="520" height="200" rx="40" fill="#ff9f1c" {O}/>'
    + KD.kid(D_[0], D_[1], "excited", 200, 390, .5) + KD.kid(C_[0], C_[1], "happy", 400, 390, .5)
    + f'<rect x="20" y="430" width="560" height="110" rx="30" fill="#ff9f1c" {O}/>'
    + part("bob", pad(220, 470) + pad(390, 470)))

# p10 not with fire: Dad looks after the campfire, the kids stay back on the log
stones = "".join(f'<ellipse cx="{350+math.cos(a)*100:.0f}" cy="{470+math.sin(a)*30:.0f}" rx="26" ry="16" fill="#9aa3ad" {O4}/>' for a in [i * math.pi / 5 for i in range(10)])
P["p10"] = svg("#2f3a66", f'<rect width="600" height="600" fill="#2f3a66"/>' + stars(((80, 70, .7), (220, 110, .5), (420, 60, .6), (540, 140, .5)))
    + f'<circle cx="500" cy="80" r="36" fill="#fff6c8" {O}/>' + f'<rect x="-10" y="380" width="620" height="230" fill="#3f7a3a" {O}/>'
    + f'<ellipse cx="350" cy="470" rx="100" ry="30" fill="#5a3a20"/>' + flames(350, 470, .85) + stones
    + KD.kid(KD.P(style="short", hair="#2b2118", shirt="#2f9be1"), "#a8673f", "smile", 525, 330, .48)
    + f'<rect x="30" y="520" width="200" height="40" rx="20" fill="#9a6235" {O}/>'
    + KD.kid(A_[0], A_[1], "lookup", 80, 470, .35) + KD.kid(B_[0], B_[1], "lookup", 180, 470, .35))

save("games-we-play", P)
