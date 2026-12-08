"""What Has These Feet? — new pictures for Picture books 3rd.
A guessing book: a close-up of some feet, then the whole animal. Orange webbed feet on a stone (a duck),
big wrinkly grey feet (an elephant with her calf), soft striped paws (a tiger in the snow), and no feet
at all — just a fin in the waves (a shark).
Moving parts: question marks twinkle, toes wiggle, eyes blink, tails wag, waves drift."""
import common, math
from b3lib import *
import animals as A

old = borrow("make_pond.py", ["duck"])

def question(x, y, s=1, c="#7c4dff"):
    return part("twinkle", f'<text x="{x}" y="{y}" text-anchor="middle" {FONT} font-size="{110*s:.0f}" fill="{c}" stroke="{K}" stroke-width="5">?</text>')

def webfoot(x, y, s=1):
    return part("wag", f'<g transform="translate({x} {y}) scale({s})"><path d="M-10 -200 V-60" stroke="{K}" stroke-width="30"/><path d="M-10 -200 V-60" stroke="#ff8a1f" stroke-width="18"/>'
                f'<path d="M-10 -70 L-110 30 Q-80 50 -55 30 Q-35 60 -5 40 Q25 60 45 30 Q75 50 95 30 Z" fill="#ff8a1f" {O}/>'
                f'<path d="M-10 -60 L-70 24 M-10 -60 L-5 34 M-10 -60 L60 26" stroke="#d96a10" stroke-width="5"/></g>', "50% 0%")

def elefoot(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-90 0 V-400 H90 V0 Q0 20 -90 0 Z" fill="#9aa3ad" {O}/>'
            + "".join(f'<path d="M-90 {yy} q90 16 180 0" fill="none" stroke="#7a838d" stroke-width="5"/>' for yy in (-300, -220, -150, -90))
            + part("wag", "".join(f'<ellipse cx="{tx}" cy="-12" rx="24" ry="18" fill="#e6e1d8" {O4}/>' for tx in (-50, 0, 50)), "50% 100%") + '</g>')

def tigerpaw(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 0 Q-80 -60 -60 -300 H60 Q80 -60 70 0 Z" fill="#ff9f1c" {O}/>'
            + "".join(f'<path d="M-60 {yy} q30 14 50 0 M10 {yy+20} q30 -10 50 6" fill="none" stroke="{K}" stroke-width="9"/>' for yy in (-260, -190, -120))
            + f'<ellipse cx="0" cy="-20" rx="80" ry="40" fill="#fff3e0" {O}/>'
            + part("twinkle", "".join(f'<path d="M{cx} 14 q4 16 -6 24" fill="none" stroke="#fff" stroke-width="7"/><path d="M{cx} 14 q4 16 -6 24" fill="none" stroke="{K}" stroke-width="2"/>' for cx in (-44, -14, 16, 46)))
            + '</g>')

P = {}
# cover: three trails of footprints in the sand meet a big question mark
dprint = lambda x, y, r: f'<path transform="translate({x} {y}) rotate({r})" d="M0 -20 L-18 10 Q0 4 18 10 Z" fill="#c99a4b"/>'
eprint = lambda x, y: f'<ellipse cx="{x}" cy="{y}" rx="26" ry="20" fill="#c99a4b"/>'
tprint = lambda x, y: f'<ellipse cx="{x}" cy="{y}" rx="14" ry="12" fill="#c99a4b"/>' + "".join(f'<circle cx="{x+dx}" cy="{y-16}" r="5" fill="#c99a4b"/>' for dx in (-12, -4, 4, 12))
P["cover"] = svg("#fff1d6", f'<rect width="600" height="600" fill="#fff1d6"/>' + sun(510, 80, 36) + f'<rect x="-10" y="200" width="620" height="410" fill="#f6d68a" {O}/>'
    + "".join(dprint(60 + i * 60, 560 - i * 40, 40) for i in range(4)) + "".join(eprint(540 - i * 70, 560 - i * 50) for i in range(4))
    + "".join(tprint(300 + (i % 2) * 30, 590 - i * 50) for i in range(4)) + question(300, 380, 1.6))

# p3 what kind of animal has these feet? orange webbed feet on a stone in the pond
P["p3"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#5ac8f5"/>' + rock(300, 600, 3.2, "#9aa3ad")
    + webfoot(220, 470, 1.1) + webfoot(390, 480, 1.1) + question(520, 160, 1, "#ff9f1c"))

# p4 a duck has these little feet
P["p4"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + cloud(110, 80, .8)
    + f'<path d="M-10 420 Q300 390 610 420 V610 H-10 Z" fill="#5ac8f5" {O}/>' + rock(300, 500, 1.8, "#9aa3ad")
    + webfoot(270, 450, .35) + webfoot(330, 452, .35) + old["duck"](300, 400, 1.5))

# p5 what kind of animal has these feet? huge grey wrinkly feet
P["p5"] = svg("#f3ead6", f'<rect width="600" height="600" fill="#f3ead6"/><rect x="-10" y="520" width="620" height="90" fill="#d9b97a" {O}/>'
    + elefoot(170, 560, 1.15) + elefoot(430, 560, 1.15) + question(300, 130, .8))

# p6 an elephant has these big feet: mother and calf on the savanna
P["p6"] = svg("#ffe9c4", f'<rect width="600" height="600" fill="#ffe9c4"/>' + sun(500, 90, 40)
    + f'<path d="M-10 400 Q300 370 610 400 V610 H-10 Z" fill="#e8c77a" {O}/>'
    + A.sitter(230, 560, .8, "elephant") + A.sitter(460, 570, .45, "elephant"))

# p7 what kind of animal has these feet? soft striped paws with claws
P["p7"] = svg("#eef3f8", f'<rect width="600" height="600" fill="#eef3f8"/><rect x="-10" y="500" width="620" height="110" fill="#fff" {O}/>'
    + tigerpaw(190, 515, 1.1) + tigerpaw(410, 515, 1.1) + question(300, 160, 1, "#ff9f1c"))

# p8 a tiger has these soft feet: walking in the snow
P["p8"] = svg("#e6f0fa", f'<rect width="600" height="600" fill="#e6f0fa"/>' + pine(80, 420, .8, "#2f7a3a") + pine(540, 400, .7, "#2f7a3a")
    + f'<path d="M-10 420 Q300 390 610 420 V610 H-10 Z" fill="#fff" {O}/>'
    + part("drift", "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#fff" {O4}/>' for x, y in ((100, 120), (220, 200), (380, 90), (500, 180), (300, 260), (160, 300))))
    + bigcat(290, 560, 1.15, "tiger") + "".join(f'<ellipse cx="{x}" cy="{y}" rx="14" ry="8" fill="#c9d6e3"/>' for x, y in ((60, 580), (110, 560), (520, 590))))

# p9 what kind of animal has no feet? just a fin in the waves
P["p9"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + cloud(120, 90, .8) + sun(500, 90, 36)
    + part("drift", f'<path d="M250 320 L300 200 L350 320 Z" fill="#8f9aa8" {O}/>') + waves(310, "#2f9be1", "#8fdcff") + question(470, 280, 1))

# p10 a shark has no feet
P["p10"] = svg("#2f86c8", f'<rect width="600" height="600" fill="#2f86c8"/>'
    + part("drift", "".join(f'<path d="M{x} {y} q20 -10 40 0" fill="none" stroke="#8fdcff" stroke-width="5"/>' for x, y in ((60, 100), (400, 140), (250, 520))))
    + shark(310, 320, 1.15) + fish(90, 500, .35, "#ffd23f", "#ff9f1c", True) + fish(510, 520, .3, "#ff5fa2", "#fff")
    + part("bob", "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#dff6ff" {O4}/>' for x, y in ((540, 260), (560, 220)))))

save("what-has-these-feet", P)
