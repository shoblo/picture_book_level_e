"""Maria's Halloween — new pictures for Picture books 5th.
Maria (Mia as a purple cat), Emily (Zoe as a clown) and Luis (Leo as a pirate) go trick-or-treating down
their street: a spider at number 106, a friendly ghost at 108, a grinning pumpkin at 110, their own black
cat at home, Abuela's sweets, and Mama and Papa jumping out in silly green monster masks.
Everything stays friendly: smiling decorations, warm lit windows.
Moving parts: eyes blink, the spider bobs on its thread, the ghost drifts, pumpkin faces and stars twinkle,
the cat's tail wags."""
from b5lib import *


# costumes in head space (head centre 0,0, radius 98)
def cat_ears(c="#7c4dff"):
    ears = "".join(f'<path d="M{sx * 40} -80 L{sx * 76} -170 L{sx * 100} -60 Z" fill="{c}" {O}/><path d="M{sx * 52} -88 L{sx * 74} -146 L{sx * 88} -78 Z" fill="#ffb3c1"/>' for sx in (-1, 1))
    whisk = "".join(f'<path d="M{sx * 40} {wy} L{sx * 110} {wy + (wy - 30) * .4:.0f}" stroke="{K}" stroke-width="4"/>' for sx in (-1, 1) for wy in (26, 40))
    return ears + whisk + f'<path d="M-8 20 L8 20 L0 30 Z" fill="#ff5fa2" {O4}/>'

def clown():
    return (f'<circle cx="0" cy="18" r="16" fill="#ef3b2c" {O4}/><ellipse cx="0" cy="-104" rx="120" ry="20" fill="#3d4b5c" {O}/>'
            f'<path d="M-70 -110 Q-70 -190 0 -192 Q70 -190 70 -110 Z" fill="#3d4b5c" {O}/><path d="M-70 -126 H70" stroke="#2f9be1" stroke-width="16"/>' + part("twinkle", f'<circle cx="50" cy="-170" r="16" fill="#ffd23f" {O4}/>'))

def pirate():
    dots = "".join(f'<circle cx="{dx}" cy="{dy}" r="9" fill="#ffd23f"/>' for dx, dy in ((-60, -70), (-20, -90), (24, -88), (64, -66)))
    return (f'<path d="M-104 -30 Q-110 -120 0 -124 Q110 -120 104 -30 Q50 -60 0 -60 Q-50 -60 -104 -30 Z" fill="#3fbf7f" {O}/>{dots}'
            f'<path d="M100 -40 l40 20 l-10 30 Z" fill="#3fbf7f" {O4}/><path d="M-90 -40 L60 30" stroke="{K}" stroke-width="5"/><ellipse cx="38" cy="-4" rx="26" ry="22" fill="{K}"/>')

def bucket(c="#ff8a1f"):
    """a pumpkin bucket hanging from the left hand (body space)"""
    return (f'<g transform="translate(-92 -150)"><path d="M-40 -60 Q0 -110 40 -60" fill="none" stroke="{K}" stroke-width="8"/>'
            f'<path d="M-46 -60 Q-56 20 0 24 Q56 20 46 -60 Z" fill="{c}" {O}/><path d="M-24 -40 l10 -12 l10 12 Z M14 -40 l10 -12 l10 12 Z M-24 -10 Q0 10 24 -10" fill="{K}"/></g>')

MARIA = dict(shirt="#7c4dff", pants="#7c4dff", shoes="#2b2118")
EMILY = dict(shirt="#3fbf7f", pants="#2f9be1", shoes="#ef4b3c")
LUIS = dict(shirt="#ffffff", pants="#2f7de1", shoes="#2b2118")

def maria(x, y, s=.62, **k): return person("mia", x, y, s, hat=cat_ears(), over=bucket(), colors=MARIA, **k)
def emily(x, y, s=.62, **k): return person("zoe", x, y, s, hat=clown(), over=bucket("#ffd23f"), colors=EMILY, **k)
def luis(x, y, s=.62, **k): return person("leo", x, y, s, hat=pirate(), over=bucket("#ef4b3c") + "".join(f'<path d="M-66 {sy} H66" stroke="#ef3b2c" stroke-width="12"/>' for sy in (-350, -310, -270)), colors=LUIS, **k)

def kids3(x0=60, y=590, s=.56, gap=120):
    return maria(x0, y, s) + emily(x0 + gap, y, s) + luis(x0 + 2 * gap, y, s)

def frontdoor(x, y, w=190, h=330, num="106", c="#c98a4b", wall="#e8d4b0"):
    """a front door in a wall (bottom-left x,y) with a lit number plate"""
    return (f'<rect x="{x - 60}" y="{y - h - 60}" width="{w + 120}" height="{h + 60}" fill="{wall}" {O}/>'
            f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{c}" {O}/><circle cx="{x + w - 30}" cy="{y - h / 2}" r="9" fill="#ffd23f" {O4}/>'
            + "".join(f'<rect x="{x + 24}" y="{y - h + 24 + k * (h - 48) / 2:.0f}" width="{w - 48}" height="{(h - 72) / 2:.0f}" rx="8" fill="none" stroke="{K}" stroke-width="4" opacity=".4"/>' for k in range(2))
            + f'<rect x="{x + w + 10}" y="{y - h + 10}" width="70" height="40" rx="6" fill="#fff6b0" {O4}/>' + text(x + w + 45, y - h + 40, num, 26)
            + f'<rect x="{x - 20}" y="{y - 10}" width="{w + 40}" height="20" fill="#9aa3ad" {O4}/>')

def openhouse(x, y, w=260, h=360, wall="#ffe9c9", c="#c98a4b"):
    """an open door with a lit hall behind, bottom-left x,y; a grown-up stands in it"""
    return f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{wall}" {O}/><rect x="{x - 24}" y="{y - h - 20}" width="{w + 48}" height="20" fill="{c}" {O4}/><rect x="{x - 24}" y="{y - h}" width="24" height="{h}" fill="{c}" {O4}/><rect x="{x + w}" y="{y - h}" width="24" height="{h}" fill="{c}" {O4}/>'

def spider(x, y, s=1):
    legs = "".join(f'<path d="M0 0 q{sx * 30} {-20 + k * 16} {sx * 50} {-4 + k * 18}" fill="none" stroke="{K}" stroke-width="5"/>' for sx in (-1, 1) for k in range(4))
    return part("bob", f'<path d="M{x} {y - 200} V{y - 20}" stroke="{K}" stroke-width="2"/><g transform="translate({x} {y}) scale({s})">{legs}<circle r="22" fill="{K}"/><circle cx="-8" cy="-4" r="7" fill="#fff"/><circle cx="8" cy="-4" r="7" fill="#fff"/><circle cx="-8" cy="-3" r="3" fill="{K}"/><circle cx="8" cy="-3" r="3" fill="{K}"/><path d="M-8 8 Q0 14 8 8" fill="none" stroke="#fff" stroke-width="3"/></g>')

def web(x, y, r=80):
    spokes = "".join(f'<path d="M{x} {y} L{x + r * math.cos(math.radians(a)):.0f} {y + r * math.sin(math.radians(a)):.0f}" stroke="#fff" stroke-width="2"/>' for a in range(0, 360, 45))
    rings = "".join(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="none" stroke="#fff" stroke-width="2"/>' for rr in (25, 50, 75))
    return f'<g opacity=".8">{spokes}{rings}</g>'

def treatbowl(x, y, s=1, kind="candy"):
    if kind == "apples":
        inner = "".join(apple(dx, -30 - abs(dx) * .1, 20, "#ef3b2c") for dx in (-50, -16, 18, 52)) + apple(0, -58, 20, "#ef3b2c")
    elif kind == "popcorn":
        inner = blob([(dx, dy, 22) for dx, dy in ((-50, -30), (-14, -40), (24, -34), (56, -24), (0, -66), (-32, -60), (34, -60))], "#ffe9a8", w=4)
    else:
        inner = "".join(f'<rect x="{dx - 16}" y="{dy}" width="32" height="18" rx="6" fill="{c}" {O4}/>' for dx, dy, c in ((-50, -36, "#ef4b3c"), (-10, -48, "#ffd23f"), (30, -36, "#3fbf7f"), (8, -64, "#7c4dff"), (-36, -62, "#ff5fa2")))
    return f'<g transform="translate({x} {y}) scale({s})">{inner}<path d="M-90 -20 H90 Q86 40 0 44 Q-86 40 -90 -20 Z" fill="#7cc7ff" {O}/></g>'

def holding_bowl(kind):
    """a treat bowl held in both hands at the waist (body space)"""
    return treatbowl(0, -210, 1.1, kind)

def blackcat(x, y, s=.6):
    return sitcat(x, y, s, [("#ff9f43", "#3d3a44"), ("#ffe0bd", "#5a5662"), ("#d9782a", "#2b2830")], "#ff8a1f")

P = {}
# cover: the three friends in costume with their buckets under a big moon
P["cover"] = svg(NIGHT, nightsky() + moon(470, 110, 60) + f'<path d="M-10 470 Q300 440 610 470 V610 H-10 Z" fill="#4f3a7a" {O}/>' + kids3(130, 590, .6, 170)
    + jackolantern(520, 590, .55) + jackolantern(60, 600, .4))

# p3 It is Halloween. Maria, Emily, and Luis go trick or treating.  Down the street at dusk past lit houses
P["p3"] = svg(DUSK, nightsky(DUSK) + moon(90, 90, 40) + house(20, 380, 160, 130, "#f2a07b", "#3d3a44", "#ffd23f") + house(230, 360, 150, 120, "#a9c1dd", "#3d3a44", "#ffd23f")
    + house(430, 380, 160, 140, "#c9e7a0", "#3d3a44", "#ffd23f") + sidewalk(380, 60, "#8d97a3") + f'<rect y="440" width="600" height="160" fill="#5a4a7a"/>'
    + maria(140, 590, .56) + emily(300, 590, .56) + luis(450, 590, .56))

# p4 Look at Mr. Johnson's spider. Trick or treat, Mr. Johnson.  A big friendly spider dangles by door 106
P["p4"] = svg(NIGHT, nightsky() + frontdoor(300, 520, 190, 330, "106") + web(380, 200) + spider(400, 300, 1.4)
    + f'<rect y="520" width="600" height="80" fill="#5a4a7a"/>' + maria(80, 600, .5) + luis(200, 600, .5))

# p5 Thank you for the treat, Mr. Johnson.  Mr. Johnson holds out a bowl of red apples in his doorway
P["p5"] = svg("#ffe9c9", openhouse(170, 560, 260, 400) + person("grandpa", 300, 570, .74, over=holding_bowl("apples"), colors=dict(shirt="#7fd06a"))
    + f'<rect y="560" width="600" height="40" fill="#9aa3ad"/>' + text(540, 80, "106", 36, "#7a4f2a"))

# p6 Look at Mrs. Florio's ghost. Trick or treat, Mrs. Florio.  A smiling sheet ghost floats over door 108
P["p6"] = svg("#4a3a7a", nightsky("#4a3a7a") + frontdoor(70, 520, 190, 330, "108", "#7a4f2a", "#cfd9e8") + ghost(160, 170, 1.0)
    + f'<rect y="520" width="600" height="80" fill="#5a4a7a"/>' + emily(390, 600, .5) + maria(510, 600, .5, wave=True))

# p7 Thank you for the treat, Mrs. Florio.  Mrs. Florio offers a plate of popcorn balls
P["p7"] = svg("#ffefe2", openhouse(170, 560, 260, 400, "#fff4e0", "#7a4f2a") + person("aunt", 300, 570, .74, over=holding_bowl("popcorn"), colors=dict(shirt="#c9a2e8"))
    + f'<rect y="560" width="600" height="40" fill="#9aa3ad"/>' + text(60, 80, "108", 36, "#7a4f2a"))

# p8 Look at Ms. White's pumpkin. Trick or treat, Ms. White.  A huge grinning pumpkin on the step of 110
P["p8"] = svg("#2f3a6b", nightsky("#2f3a6b") + frontdoor(330, 500, 180, 320, "110", "#3fae49", "#e8d4b0")
    + f'<rect y="500" width="600" height="100" fill="#4f3a7a"/>' + jackolantern(420, 590, 1.05) + luis(100, 600, .54) + emily(220, 600, .54))

# p9 Thank you for the treat, Ms. White.  Ms. White holds a bowl of wrapped sweets
P["p9"] = svg("#e9f7ef", openhouse(170, 560, 260, 400, "#f2fbe9", "#3fae49") + person("teacher", 300, 570, .74, over=holding_bowl("candy"), colors=dict(shirt="#2f9be1"))
    + f'<rect y="560" width="600" height="40" fill="#9aa3ad"/>' + text(540, 80, "110", 36, "#3fae49"))

# p10 Look at our black cat.  At home, their black cat sits on the porch rail under the moon
P["p10"] = svg(NIGHT, nightsky() + moon(500, 100, 56) + house(60, 470, 300, 250, "#f2a07b", "#3d3a44", "#ef4b3c")
    + f'<rect x="0" y="420" width="600" height="20" fill="#c98a4b" {O4}/>' + blackcat(450, 430, .7) + f'<rect y="470" width="600" height="130" fill="#5a4a7a"/>'
    + maria(160, 600, .5) + luis(300, 600, .5))

# p11 Trick or treat, Abuela.  Abuela laughs as the three hold out their buckets in her cosy hall
P["p11"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 470) + f'<rect x="40" y="70" width="100" height="80" fill="#ffd27a" {O4}/>'
    + grandma(300, 580, .7, wave=True) + treatbowl(300, 400, .9, "candy") + maria(100, 600, .46) + emily(420, 600, .44) + luis(525, 600, .42))

# p12 Mama and Papa play a trick!  Mama and Papa pop up from behind the sofa in green monster masks — BOO!
P["p12"] = svg("#ffe9a8", room("#ffe9a8", "#c9a77a", 470) + cut_below(bust("mom", 200, 260, .6, hat=monster_mask()), 380, "mama") + cut_below(bust("uncle", 400, 250, .62, hat=monster_mask()), 380, "papa")
    + sofa(300, 560, 520, "#2f9be1", "#2a7fc0") + soundword(300, 90, "BOO!", 64, "#fff", burst="#7c4dff"))

save("marias-halloween", P)
