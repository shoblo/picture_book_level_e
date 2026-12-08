"""Rocks — new pictures for Picture books 4th.
Leo follows rock from big to tiny: a snowy mountain, the rock it is made of, a boulder, a stone, a pebble,
sand, a dust cloud and dust on a shelf (cartoon pictures instead of photos).
Moving parts: eyes blink, clouds and dust drift, sand trickles (twinkle), the duster wags."""
from b4lib import *

def mountain(x, y, w=520, h=380, c="#8a8f9e", snow=True):
    pk = (x, y - h)
    g = f'<path d="M{x-w/2} {y} L{x-w*.1:.0f} {y-h*.7:.0f} L{pk[0]} {pk[1]} L{x+w*.18:.0f} {y-h*.6:.0f} L{x+w/2} {y} Z" fill="{c}" {O}/>'
    if snow:
        g += f'<path d="M{x-w*.17:.0f} {y-h*.62:.0f} L{pk[0]} {pk[1]} L{x+w*.12:.0f} {y-h*.66:.0f} L{x+w*.04:.0f} {y-h*.6:.0f} L{x-w*.04:.0f} {y-h*.68:.0f} L{x-w*.1:.0f} {y-h*.6:.0f} Z" fill="#fff" {O4}/>'
    return g

def stone(x, y, s=1, c="#a9a39a", spots=True):
    sp = "".join(f'<circle cx="{px}" cy="{py}" r="5" fill="#8a847a"/>' for px, py in ((-30, -20), (20, -30), (10, 10), (-10, 20))) if spots else ""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-80 10 Q-90 -50 -30 -64 Q30 -80 70 -40 Q100 0 60 30 Q0 50 -50 40 Q-76 34 -80 10 Z" fill="{c}" {O}/>{sp}</g>'

def leo(x, y=590, s=.48, expr="happy", **k): return kid("leo", x, y, s, expr, **k)
def leob(x, y, s=.6, expr="happy", **k): return bust("leo", x, y, s, expr, **k)
HANDS = arm("leo", "M-120 200 Q-80 260 -40 300", -34, 304) + arm("leo", "M120 200 Q80 260 40 300", 34, 304)   # both hands held out in front, low

P = {}
# cover: a heap of colourful rocks and pebbles, with Leo holding one up
heap = "".join(stone(px, py, ps, pc) for px, py, ps, pc in ((120, 560, .9, "#b5523a"), (250, 580, 1.0, "#7a8fb0"), (400, 570, .9, "#c9a06a"), (520, 585, .8, "#8a9e7a"),
       (190, 500, .6, "#e8c35a"), (330, 510, .7, "#c98aa8"), (460, 505, .6, "#a9a39a")))
P["cover"] = svg("#e8f0ff", f'<rect width="600" height="600" fill="#e8f0ff"/>' + leob(300, 230, .5, "excited", arms=HANDS) + stone(300, 380, .45, "#7c9cf0") + heap)

# p3 This is a mountain.
P["p3"] = svg("#cfe8ff", f'<rect width="600" height="600" fill="#cfe8ff"/>' + part("drift", cloud(110, 100, .8) + cloud(500, 140, .7))
    + mountain(300, 500, 560, 380) + mountain(80, 500, 260, 200, "#9aa3b8", False) + f'<path d="M-10 500 Q300 470 610 500 V610 H-10 Z" fill="#8bd46a" {O}/>'
    + leo(470, 580, .3, "lookup"))

# p4 A mountain is made of rock.  Leo looks at the rocky side of the mountain with a magnifying glass
cliff = f'<path d="M260 600 L330 120 Q420 60 610 90 V610 Z" fill="#9a9488" {O}/>' + "".join(f'<path d="{d}" fill="none" stroke="#6f6a60" stroke-width="5"/>' for d in ("M360 200 l60 30 l40 -10", "M340 320 l80 20 l60 -30", "M330 440 l70 10 l90 -20", "M400 520 l60 -20"))
lens = f'<circle cx="250" cy="330" r="50" fill="#dff4ff" fill-opacity=".6" stroke="{K}" stroke-width="10"/><path d="M215 365 L170 410" stroke="#a0683a" stroke-width="18"/>'
P["p4"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + cloud(130, 90, .7) + cliff + leo(130, 590, .5, "lookup", wave=True) + lens)

# p5 This is a boulder. It broke off the mountain.  Leo sits on top of a huge boulder
P["p5"] = svg("#e3f4d6", f'<rect width="600" height="600" fill="#e3f4d6"/>' + mountain(470, 420, 340, 300, "#a9a39a", False) + f'<path d="M-10 460 Q300 430 610 460 V610 H-10 Z" fill="#9fd47a" {O}/>'
    + stone(300, 540, 2.6, "#a9a39a") + leo(300, 380, .42, "excited", wave="both"))

# p6 This is a stone. It broke off the boulder.  Leo holds a stone in both hands
P["p6"] = svg("#f2ecff", f'<rect width="600" height="600" fill="#f2ecff"/>' + stone(110, 600, 1.4, "#a9a39a") + leob(300, 250, .62, "smile", arms=HANDS) + stone(300, 470, 1.0, "#b8b0a6"))

# p7 This is a pebble. It broke off the stone.  A little pebble in Leo's open hand
palm = f'<ellipse cx="300" cy="420" rx="120" ry="70" fill="{SKINS["brown"]}" {O}/>' + "".join(f'<ellipse cx="{fx}" cy="{fy}" rx="24" ry="44" fill="{SKINS["brown"]}" {O}/>' for fx, fy in ((200, 360), (250, 330), (310, 320), (370, 340)))
P["p7"] = svg("#fff4e0", f'<rect width="600" height="600" fill="#fff4e0"/><rect x="230" y="460" width="140" height="160" fill="{SKINS["brown"]}" {O}/>' + palm + stone(300, 400, .45, "#8a9e7a") + stars([(380, 300, .8)]))

# p8 This is sand. It broke off the pebble.  Sand trickles through Leo's fingers onto a sandy beach
trickle = part("twinkle", "".join(f'<circle cx="{290+((i*37) % 24)-12}" cy="{380+i*13}" r="4" fill="#d9b45a"/>' for i in range(14)))
P["p8"] = svg("#cfeeff", f'<rect width="600" height="600" fill="#cfeeff"/>' + sun(510, 80, 36) + f'<path d="M-10 480 Q300 440 610 480 V610 H-10 Z" fill="#f2d79a" {O}/>'
    + f'<ellipse cx="300" cy="560" rx="70" ry="20" fill="#e8c88a" {O4}/>' + leo(220, 590, .48, "lookup", wave=True) + trickle)

# p9 This is dust.  A dust cloud blows across the dry ground
dust = part("drift", "".join(f'<circle cx="{dx}" cy="{dy}" r="{dr}" fill="#d9c09a" opacity=".8"/>' for dx, dy, dr in ((220, 380, 90), (330, 330, 110), (430, 400, 80), (280, 450, 70), (380, 260, 70))))
P["p9"] = svg("#fff1d6", f'<rect width="600" height="600" fill="#fff1d6"/>' + sun(90, 80, 34) + f'<path d="M-10 480 Q300 460 610 480 V610 H-10 Z" fill="#d9b47a" {O}/>' + dust
    + bush(520, 500, .7, "#9a9a4a"))

# p10 Dust is the tiniest piece of rock. Dust is everywhere.  Leo wipes dust off a shelf
shelf = f'<rect x="60" y="300" width="480" height="20" fill="#a0683a" {O}/>' + "".join(f'<rect x="{bx}" y="220" width="40" height="80" rx="4" fill="{c}" {O4}/>' for bx, c in ((80, "#ef4b3c"), (126, "#2f9be1"), (172, "#ffd23f")))
dots = part("drift", "".join(f'<circle cx="{px}" cy="{py}" r="3" fill="#b8a888"/>' for px, py in ((300, 280), (330, 260), (360, 290), (400, 270), (430, 250), (460, 285), (500, 265))))
duster = part("wag", f'<g transform="translate(335 265) rotate(-20)"><rect x="-8" y="0" width="16" height="90" rx="6" fill="#a0683a" {O4}/>' + "".join(f'<path d="M0 0 l{dx} -50" stroke="#ff8fb1" stroke-width="14"/>' for dx in (-30, -15, 0, 15, 30)) + '</g>', "50% 100%")
P["p10"] = svg("#e8f0ff", room("#e8f0ff", "#c9a77a", 470) + shelf + dots + leo(300, 590, .5, "smile", wave=True) + duster)

save("rocks", P)
