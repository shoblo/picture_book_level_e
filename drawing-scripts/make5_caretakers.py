"""Caretakers — new pictures for Picture books 5th.
Grown-ups from the roster in work clothes: a gardener with a watering can, a road worker with a SLOW sign,
a babysitter with two babies, a dentist, a vet with a puppy, a doctor with Jack, and firefighters and police
in front of their stations.  Moving parts: eyes blink, water drops bob, the sign tilts, the puppy's tail wags,
lights twinkle, flowers sway."""
from b5lib import *

def wateringcan(x, y, s=1, c="#2f9be1"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 -60 H50 L44 20 H-44 Z" fill="{c}" {O}/>'
            f'<path d="M44 -30 L110 -80 L120 -70 L52 -10 Z" fill="{c}" {O}/><ellipse cx="118" cy="-78" rx="14" ry="20" fill="{c}" {O4} transform="rotate(-40 118 -78)"/>'
            f'<path d="M-40 -60 Q0 -120 40 -60" fill="none" stroke="{K}" stroke-width="14"/><path d="M-40 -60 Q0 -120 40 -60" fill="none" stroke="{c}" stroke-width="6"/>'
            + part("bob", "".join(f'<path d="M{130 + i * 14} {-60 + i * 22} q4 10 0 16 q-6 -4 0 -16" fill="#7cc7ff" stroke="{K}" stroke-width="2"/>' for i in range(4))) + '</g>')

def slowsign(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-6" y="-150" width="12" height="150" fill="#9aa3ad" {O4}/>'
            + part("tilt", f'<path d="M0 -250 L70 -180 L0 -110 L-70 -180 Z" fill="#ffd23f" {O}/><text x="0" y="-170" text-anchor="middle" {FONT} font-size="30" fill="{K}">SLOW</text>', "50% 100%") + '</g>')

def digger(x, y, s=1, c="#ffb627"):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-120" y="-40" width="240" height="40" rx="20" fill="#3d4b5c" {O}/>'
            + "".join(part("spin", f'<circle cx="{wx}" cy="-20" r="14" fill="#9aa3ad" {O4}/><path d="M{wx - 10} -20 H{wx + 10}" stroke="{K}" stroke-width="4"/>') for wx in (-90, -30, 30, 90))
            + f'<rect x="-100" y="-130" width="150" height="90" rx="8" fill="{c}" {O}/><rect x="-80" y="-180" width="80" height="60" rx="6" fill="#cfeaff" {O}/>'
            + f'<path d="M50 -110 L150 -190 L210 -120" fill="none" stroke="{K}" stroke-width="30"/><path d="M50 -110 L150 -190 L210 -120" fill="none" stroke="{c}" stroke-width="18"/>'
            + f'<path d="M190 -130 L250 -110 L230 -60 Q190 -70 180 -100 Z" fill="#9aa3ad" {O}/></g>')

def baby(x, y, s=1, blanket="#ff9fc0", skin="#f3cfa8", awake=True):
    """a baby wrapped in a blanket, head at x,y"""
    face = (part("blink", f'<circle cx="-14" cy="-2" r="5" fill="{K}"/><circle cx="14" cy="-2" r="5" fill="{K}"/>') if awake
            else f'<path d="M-20 -2 q6 6 12 0 M8 -2 q6 6 12 0" fill="none" stroke="{K}" stroke-width="4"/>')
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 10 Q-70 120 0 130 Q70 120 60 10 Q30 -10 0 -10 Q-30 -10 -60 10 Z" fill="{blanket}" {O}/>'
            f'<circle cx="0" cy="0" r="42" fill="{skin}" {O}/><path d="M-4 -40 q8 -16 18 -6" fill="none" stroke="{K}" stroke-width="5"/>' + face
            + f'<path d="M-10 18 Q0 26 10 18" fill="none" stroke="{K}" stroke-width="4"/><circle cx="-26" cy="14" r="7" fill="#ff8f8f" opacity=".5"/><circle cx="26" cy="14" r="7" fill="#ff8f8f" opacity=".5"/>'
            f'<path d="M-50 40 Q0 60 50 40" fill="none" stroke="#fff" stroke-width="6" opacity=".7"/></g>')

def rattle(x, y, s=1):
    return part("wag", f'<g transform="translate({x} {y}) scale({s})"><rect x="-6" y="0" width="12" height="50" rx="5" fill="#ffd23f" {O4}/><circle cx="0" cy="-16" r="22" fill="#7c4dff" {O4}/><circle cx="-6" cy="-22" r="6" fill="#fff"/></g>', "50% 100%")

def dentchair(x, y, s=1, c="#3fbf7f"):
    """the front of a dentist's chair; a bust placed behind it looks seated"""
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-20" y="-80" width="40" height="80" fill="#9aa3ad" {O}/><rect x="-80" y="-14" width="160" height="16" rx="6" fill="#9aa3ad" {O4}/>'
            f'<path d="M-140 -220 Q-150 -90 -110 -80 H110 Q150 -90 140 -220 Z" fill="{c}" {O}/><rect x="-170" y="-220" width="50" height="22" rx="10" fill="{c}" {O}/><rect x="120" y="-220" width="50" height="22" rx="10" fill="{c}" {O}/></g>')

def bib(x, y, s=1):
    return f'<path transform="translate({x} {y}) scale({s})" d="M-70 0 H70 L60 70 Q0 90 -60 70 Z" fill="#ffffff" {O}/>'

def tooth(x, y, s=1, cls="bob"):
    return part(cls, f'<path transform="translate({x} {y}) scale({s})" d="M-40 -40 Q-50 -70 -20 -70 Q0 -60 20 -70 Q50 -70 40 -40 Q36 0 26 30 Q18 40 12 20 Q0 4 -12 20 Q-18 40 -26 30 Q-36 0 -40 -40 Z" fill="#fff" {O4}/>'
                f'<g transform="translate({x} {y}) scale({s})"><circle cx="-12" cy="-40" r="5" fill="{K}"/><circle cx="12" cy="-40" r="5" fill="{K}"/><path d="M-12 -24 Q0 -14 12 -24" fill="none" stroke="{K}" stroke-width="4"/></g>')

def exambed(x, y, w=300, c="#7cc7ff"):
    """a doctor's couch seen from the front, legs to y; a bust behind it sits on it"""
    l = x - w / 2
    return (f'<rect x="{l + 20}" y="{y - 120}" width="20" height="120" fill="#9aa3ad" {O4}/><rect x="{l + w - 40}" y="{y - 120}" width="20" height="120" fill="#9aa3ad" {O4}/>'
            f'<rect x="{l}" y="{y - 170}" width="{w}" height="60" rx="14" fill="{c}" {O}/><rect x="{l + 10}" y="{y - 184}" width="{w - 20}" height="22" rx="10" fill="#fff" {O4}/>')

def firetruck(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-220" y="-150" width="330" height="120" rx="10" fill="#ef3b2c" {O}/>'
            f'<path d="M110 -150 H180 Q220 -150 220 -100 V-30 H110 Z" fill="#ef3b2c" {O}/><rect x="130" y="-136" width="70" height="50" rx="6" fill="#cfeaff" {O4}/>'
            f'<path d="M-200 -170 H90 M-200 -190 H90 M-180 -190 V-170 M-120 -190 V-170 M-60 -190 V-170 M0 -190 V-170 M60 -190 V-170" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-200 -80 H100" stroke="#fff" stroke-width="10"/>' + part("twinkle", f'<rect x="150" y="-168" width="40" height="18" rx="6" fill="#4fb3ff" {O4}/>')
            + "".join(part("spin", f'<circle cx="{wx}" cy="-30" r="32" fill="#3d4b5c" {O}/><circle cx="{wx}" cy="-30" r="12" fill="#d7dde3"/><path d="M{wx - 20} -30 H{wx + 20}" stroke="{K}" stroke-width="4"/>') for wx in (-150, 140)) + '</g>')

FIRE = dict(shirt="#ffd23f", pants="#ffd23f", shoes="#2b2118")
POLICE = dict(shirt="#4a78c2", pants="#24407a", shoes="#2b2118")
DOC = dict(shirt="#7cc7ff")

def stripes():
    return '<path d="M-66 -300 H66 M-62 -270 H62" stroke="#c9d1d9" stroke-width="10"/>'

def ring(cx, cy, r, inner, bg, cid):
    return in_circle(f'<rect x="{cx - r}" y="{cy - r}" width="{2 * r}" height="{2 * r}" fill="{bg}"/>' + inner, cx, cy, r, cid) + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{K}" stroke-width="7"/>'

P = {}
# cover: a firefighter, a vet holding a puppy and a gardener wave in front of the town
P["cover"] = svg("#dff3ff", yard("#dff3ff", 470, "#8bd46a") + building(10, 470, 120, 220, "#f2a07b") + building(460, 470, 130, 250, "#9bb7d4")
    + person("leo", 140, 570, .78, hat=firehelmet(), over=stripes(), colors=FIRE, wave=True)
    + person("grandpa", 300, 570, .8, over=coat() + stethoscope(), colors=DOC) + fluffy(300, 400, .48)
    + person("uncle", 460, 570, .78, hat=strawhat(), wave=True) + flower(560, 560, .8, "#ff5fa2", 70))

# p3 Caretakers take care of things.  Four round frames — doctor, firefighter, gardener, police officer — round a big heart
P["p3"] = svg("#fff1d6", heart(300, 300, 2.4, "#ff6b8a", "twinkle")
    + ring(150, 150, 110, bust("aunt", 150, 168, .62, hat=scrubcap()), "#cfeaff", "c1")
    + ring(450, 150, 110, bust("leo", 450, 172, .62, hat=firehelmet()), "#ffe066", "c2")
    + ring(150, 450, 110, bust("uncle", 150, 470, .62, hat=strawhat()), "#c8f0b8", "c3")
    + ring(450, 450, 110, bust("mom", 450, 472, .62, hat=policecap()), "#d9d4ff", "c4"))

# p4 This gardener is a caretaker. He takes care of gardens.  He waters a row of flowers by a fence
P["p4"] = svg("#e9f7ef", yard("#e9f7ef", 440, "#8bd46a") + sun(80, 80, 36) + "".join(f'<rect x="{fx}" y="320" width="22" height="130" fill="#fff" {O4}/>' for fx in range(10, 600, 60))
    + f'<path d="M0 350 H600 M0 400 H600" stroke="{K}" stroke-width="20"/><path d="M0 350 H600 M0 400 H600" stroke="#fff" stroke-width="10"/>'
    + person("uncle", 190, 570, .82, hat=strawhat()) + wateringcan(290, 360, .85)
    + part("tilt", "".join(flower(fx, 560, .9, c, 90) for fx, c in ((390, "#ff5fa2"), (450, "#ffd23f"), (510, "#ef4b3c"), (570, "#7c4dff"))), "50% 100%"))

# p5 This road worker is a caretaker. She takes care of the roads.  She holds a SLOW sign by the cones while a digger works
P["p5"] = svg("#cfeaff", f'<rect y="360" width="600" height="240" fill="#8bd46a"/>' + road(430, "#6d7682", "#ffd23f", 170) + digger(150, 420, .7)
    + person("nina", 380, 590, .78, hat=hardhat("#ff8a1f"), over=vest()) + slowsign(500, 590, .9) + cone(80, 590, .8) + cone(250, 590, .8))

# p6 This babysitter is a caretaker. She takes care of babies.  In the nursery she rocks one baby, another plays with a rattle
P["p6"] = svg("#ffe9f0", room("#ffe9f0", "#c9a77a", 470, (420, 90)) + rug(380, 540, 200, 40, "#ffd23f")
    + person("mom", 200, 570, .8, over=baby(20, -330, 1.0)) + baby(420, 480, .8, "#7cc7ff") + rattle(500, 500, .9)
    + "".join(f'<rect x="{bx}" y="510" width="44" height="44" rx="6" fill="{c}" {O4}/>' for bx, c in ((300, "#ef4b3c"), (520, "#3fbf7f"))))

# p7 This dentist is a caretaker. He takes care of teeth.  Sam grins in the chair; a happy tooth poster on the wall
P["p7"] = svg("#e8f0ff", room("#e8f0ff", "#b9c3cf", 470) + f'<rect x="40" y="60" width="130" height="150" rx="10" fill="#fff" {O}/>' + tooth(105, 150, 1.1)
    + cut_below(bust("sam", 360, 250, .62, expr="excited"), 470, "samcut") + bib(360, 300, .9) + dentchair(360, 570, 1)
    + person("dad", 140, 580, .8, hat=facemask(), over=coat(), colors=DOC)
    + f'<path d="M210 360 L290 320" stroke="#9aa3ad" stroke-width="10"/><circle cx="296" cy="316" r="10" fill="#c9d1d9" {O4}/>')

# p8 This vet is a caretaker. He takes care of animals.  He listens to a puppy on the table; a cat waits in a basket
P["p8"] = svg("#dff7f0", room("#dff7f0", "#c9a77a", 470) + table(330, 580, 300, 170, "#c9d1d9")
    + fluffy(330, 384, .72) + person("grandpa", 130, 580, .8, over=coat() + stethoscope(), colors=DOC)
    + f'<path d="M200 330 Q260 300 300 320" fill="none" stroke="{K}" stroke-width="7"/><circle cx="304" cy="322" r="14" fill="#c9d1d9" {O4}/>'
    + basket(520, 580, .9) + sitcat(520, 520, .5))

# p9 This doctor is a caretaker. She takes care of people.  Jack sits on the couch while the doctor checks his heart
P["p9"] = svg("#fff4e0", room("#fff4e0", "#9fc7a0", 470, (60, 80)) + cut_below(bust("jack", 230, 250, .6), 410, "jackcut") + exambed(230, 590, 320)
    + person("aunt", 450, 580, .82, hat=scrubcap(), over=coat() + stethoscope(), colors=DOC)
    + f'<path d="M370 330 Q320 340 270 340" fill="none" stroke="{K}" stroke-width="7"/><circle cx="262" cy="340" r="14" fill="#c9d1d9" {O4}/>' + heart(150, 120, .6))

# p10 These firefighters and police officers are caretakers...  Two firefighters and two police officers in front of the fire truck
P["p10"] = svg("#ffe2c6", f'<rect y="0" width="600" height="600" fill="#ffe2c6"/>' + building(0, 470, 200, 300, "#c96b5b") + building(400, 470, 200, 280, "#7fa7c9")
    + f'<rect y="470" width="600" height="130" fill="#b9c3cf"/>' + firetruck(300, 420, .9)
    + person("leo", 70, 590, .54, hat=firehelmet(), over=stripes(), colors=FIRE) + person("zoe", 175, 590, .54, hat=firehelmet(), over=stripes(), colors=FIRE)
    + person("dad", 425, 590, .54, hat=policecap(), over=badge(), colors=POLICE) + person("teacher", 530, 590, .54, hat=policecap(), over=badge(), colors=POLICE))

save("caretakers", P)
