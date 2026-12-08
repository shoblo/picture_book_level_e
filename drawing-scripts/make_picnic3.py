"""The Picnic — new pictures for Picture books 3rd.
Ted and Peg (a new brother and sister) pack a picnic basket on the kitchen table: cheese, sandwiches,
chips, soda pop, apples and cookies. A little grey mouse is hiding somewhere on every page, and in the
end he is in the basket, on the picnic rug in the park.
Moving parts: the food bobs, the mouse peeks, eyes blink, the basket lid tilts."""
import common, math
from b3lib import *
import kids as KD

TED = KD.P(style="short", hair="#1f1a17", shirt="#3fbf7f")
PEG = KD.P(style="bun", hair="#1f1a17", shirt="#ffd23f")
SK = "#8a5a3a"
mouse = borrow("make_opposites.py", ["mouse"])["mouse"]

def basket(x, y, s=1, lid=True):
    weave = "".join(f'<path d="M{-140+i*28} -110 V0" stroke="#a8742f" stroke-width="5"/>' for i in range(11)) + "".join(f'<path d="M-140 {-90+j*28} H140" stroke="#a8742f" stroke-width="5"/>' for j in range(4))
    lidp = part("tilt", f'<path d="M-150 -110 L-120 -190 H120 L150 -110 Z" fill="#d9a050" {O}/>', "0% 100%") if lid else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-110 -110 Q0 -330 110 -110" fill="none" stroke="{K}" stroke-width="16"/><path d="M-110 -110 Q0 -330 110 -110" fill="none" stroke="#d9a050" stroke-width="8"/>'
            f'<path d="M-150 -110 H150 L130 0 H-130 Z" fill="#e8b468" {O}/>{weave}<path d="M-150 -110 H150 L130 0 H-130 Z" fill="none" {O}/>{lidp}</g>')

def kitchen():
    return (f'<rect width="600" height="600" fill="#e9f6ff"/>' + "".join(f'<rect x="{x}" y="{y}" width="56" height="40" rx="6" fill="#d6ecff"/>' for x in range(20, 600, 66) for y in range(20, 360, 52))
            + f'<rect x="380" y="50" width="180" height="150" rx="10" fill="#cfeaff" {O}/><path d="M470 50 V200 M380 125 H560" stroke="{K}" stroke-width="6"/>'
            + f'<rect x="-10" y="440" width="620" height="30" fill="#ef4b3c" {O}/><rect x="-10" y="470" width="620" height="140" fill="#fff" {O}/>'
            + "".join(f'<rect x="{x}" y="{y}" width="40" height="40" fill="#ef4b3c" opacity=".35"/>' for x in range(-10, 610, 80) for y in (470, 550)) + "".join(f'<rect x="{x}" y="{y}" width="40" height="40" fill="#ef4b3c" opacity=".35"/>' for x in range(30, 610, 80) for y in (510, 590)))

def holder(who, item, side="l"):
    p, x = (TED, 160) if who == "ted" else (PEG, 160)
    if side == "r": x = 440
    hand = 200 if side == "l" else -200
    arm = KD.arm(f"M{150 if side == 'l' else -150} 230 Q{hand} 150 {hand} 60", p["shirt"], hand, 50, SK)
    return KD.kid(p, SK, "happy", x, 300, .6, arms=part("bob", f'<g transform="translate({hand} 0)">{item}</g>', "50% 100%") + arm)

def peeking(x, y, s=.4):
    return part("bob", mouse(x, y, s), "50% 100%")

cheese = f'<path d="M-80 0 L80 0 L80 -60 L-80 0 Z" fill="#ffd23f" {O}/><path d="M80 -60 L-80 0 L-60 -40 L80 -90 Z" fill="#ffe680" {O}/><circle cx="30" cy="-20" r="10" fill="#e8b800"/><circle cx="50" cy="-10" r="6" fill="#e8b800"/>'
sandwich = f'<path d="M-80 0 L80 0 L0 -110 Z" fill="#f6d68a" {O}/><path d="M-66 -14 L66 -14" stroke="#5bbf4a" stroke-width="10"/><path d="M-56 -28 L56 -28" stroke="#ef4b3c" stroke-width="8"/>'
chips = f'<path d="M-60 0 L-70 -130 L70 -130 L60 0 Z" fill="#2f9be1" {O}/><path d="M-70 -130 q20 -10 35 0 t35 0 t35 0 t35 0" fill="none" stroke="{K}" stroke-width="5"/><circle cx="0" cy="-66" r="30" fill="#ffd23f" {O4}/>'
soda = "".join(f'<g transform="translate({dx} 0)"><path d="M-22 0 V-90 Q-22 -110 -10 -120 V-140 H10 V-120 Q22 -110 22 -90 V0 Z" fill="{c}" {O4}/><rect x="-22" y="-70" width="44" height="30" fill="#fff"/></g>' for dx, c in ((-40, "#ef4b3c"), (10, "#3fbf7f"), (60, "#ff9f1c")))
apples = "".join(f'<circle cx="{dx}" cy="{dy}" r="32" fill="#e53935" {O}/><path d="M{dx} {dy-32} l4 -14" stroke="{K}" stroke-width="5"/>' for dx, dy in ((-36, -30), (36, -30), (0, -84)))
cookies = f'<ellipse cx="0" cy="-10" rx="100" ry="24" fill="#fff" {O}/>' + "".join(f'<circle cx="{dx}" cy="{dy}" r="30" fill="#d99a5b" {O4}/><circle cx="{dx-8}" cy="{dy-6}" r="5" fill="#5a3418"/><circle cx="{dx+10}" cy="{dy+6}" r="5" fill="#5a3418"/>' for dx, dy in ((-46, -24), (10, -30), (56, -22), (-10, -64)))

P = {}
# cover: the basket on a rug in the park, the mouse peeking out
P["cover"] = svg("#e8f7ff", f'<rect width="600" height="600" fill="#e8f7ff"/>' + cloud(110, 80, .8) + sun(500, 90, 40, face=True)
    + f'<path d="M-10 380 Q300 350 610 380 V610 H-10 Z" fill="#8bd46a" {O}/>' + tree(90, 400, .6)
    + f'<path d="M80 600 L140 440 H480 L540 600 Z" fill="#ef4b3c" {O}/>' + basket(310, 540, 1.1) + peeking(380, 420, .55))

# p3 Ted and Peg go on a picnic. Peg gets the basket.
P["p3"] = svg("#e9f6ff", kitchen() + KD.kid(TED, SK, "excited", 140, 310, .58) + KD.kid(PEG, SK, "happy", 450, 300, .62)
    + basket(300, 530, .7) + peeking(560, 450, .35))

# p4 Ted puts in cheese
P["p4"] = svg("#e9f6ff", kitchen() + holder("ted", cheese) + basket(430, 470, .9) + peeking(80, 450, .35))
# p5 Peg puts in sandwiches
P["p5"] = svg("#e9f6ff", kitchen() + holder("peg", sandwich, "r") + basket(170, 470, .9) + peeking(530, 450, .35))
# p6 Ted puts in chips
P["p6"] = svg("#e9f6ff", kitchen() + holder("ted", chips) + basket(430, 470, .9) + peeking(470, 300, .3))
# p7 Peg puts in soda pop
P["p7"] = svg("#e9f6ff", kitchen() + holder("peg", soda, "r") + basket(170, 470, .9) + peeking(30, 450, .3))
# p8 Ted puts in apples
P["p8"] = svg("#e9f6ff", kitchen() + holder("ted", apples) + basket(430, 470, .9) + peeking(500, 200, .3))
# p9 Peg puts in cookies
P["p9"] = svg("#e9f6ff", kitchen() + holder("peg", cookies, "r") + basket(170, 470, .9) + peeking(280, 450, .3))

# p10 Who put the mouse in the basket? Open basket on the rug, the mouse sitting on top of the food
P["p10"] = svg("#e8f7ff", f'<rect width="600" height="600" fill="#e8f7ff"/>' + cloud(110, 80, .8)
    + f'<path d="M-10 300 Q300 270 610 300 V610 H-10 Z" fill="#8bd46a" {O}/><path d="M-10 610 L60 380 H540 L610 610 Z" fill="#ef4b3c" {O}/>'
    + KD.kid(TED, SK, "scared", 110, 230, .5) + KD.kid(PEG, SK, "scared", 490, 220, .5)
    + f'<g transform="translate(300 560) scale(1.3)"><path d="M-110 -110 Q0 -240 110 -110" fill="none" stroke="{K}" stroke-width="16"/></g>'
    + apples.replace('cx="', 'cx="').join(['<g transform="translate(250 430) scale(.7)">', '</g>']) + f'<g transform="translate(350 420) scale(.6)">{soda}</g>'
    + part("bob", mouse(300, 420, .9), "50% 100%") + basket(300, 560, 1.3, lid=False)
    + part("twinkle", f'<text x="300" y="150" text-anchor="middle" {FONT} font-size="120" fill="#ff9f1c" stroke="{K}" stroke-width="5">?</text>'))

save("the-picnic", P)
