"""Clouds — new pictures for Picture books 5th.
Kids look up at clouds shaped like things: a bunny, a snowman, a whale, a pie, a sheep, a mountain and a
thick grey blanket, then run home in the rain.  Every page has a different place to look from (a hill,
a beach, a lake, a kitchen window, a farm, a city roof, a playground, a street).
Moving parts: clouds drift, eyes blink, the whale's spout and rain drops bob, the sun and stars twinkle."""
from b5lib import *

SHADE = "#d6e6f7"

def cl(circles, cls="drift"):
    return part(cls, blob(circles, "#ffffff", shade=SHADE))

def bunny_cloud(x, y, s=1):
    """a sitting bunny: round body, a head on the right and two long ears made of small puffs"""
    body = [(0, 40, 72), (-70, 56, 48), (60, 60, 46), (-120, 40, 30)]
    head = [(90, -40, 52), (60, -20, 36)]
    ears = [(70 + i * 4, -96 - i * 24, 20) for i in range(4)] + [(110 + i * 12, -92 - i * 22, 20) for i in range(4)]
    eye = f'<circle cx="{x + 110 * s:.0f}" cy="{y - 46 * s:.0f}" r="{8 * s:.0f}" fill="#b7cbe0"/>'
    return cl([(x + a * s, y + b * s, r * s) for a, b, r in body + head + ears]) + eye

def snowman_cloud(x, y, s=1):
    c = [(0, 80, 90), (-70, 100, 50), (70, 100, 50), (0, -40, 62), (0, -130, 46), (-40, -40, 36), (40, -40, 36)]
    return cl([(x + a * s, y + b * s, r * s) for a, b, r in c]) + f'<g transform="translate({x} {y}) scale({s})" fill="#b7cbe0"><circle cx="-16" cy="-138" r="7"/><circle cx="16" cy="-138" r="7"/><path d="M-20 -112 Q0 -98 20 -112" fill="none" stroke="#b7cbe0" stroke-width="5"/></g>'

def whale_cloud(x, y, s=1):
    c = [(0, 0, 80), (-80, 10, 70), (80, 10, 70), (-150, 20, 52), (150, 30, 44), (-40, -50, 56), (50, -46, 52), (220, 40, 30), (250, 0, 30), (250, 70, 26)]
    g = cl([(x + a * s, y + b * s, r * s) for a, b, r in c])
    spout = part("bob", f'<g transform="translate({x} {y}) scale({s})">' + blob([(-90, -150, 20), (-120, -170, 22), (-60, -170, 22), (-90, -110, 12)], "#ffffff", shade=SHADE) + '</g>')
    face = f'<g transform="translate({x} {y}) scale({s})"><circle cx="-130" cy="0" r="9" fill="#b7cbe0"/><path d="M-170 30 Q-130 54 -90 36" fill="none" stroke="#b7cbe0" stroke-width="6"/></g>'
    return spout + g + face

def pie_cloud(x, y, s=1):
    dome = [(-120, 0, 44), (-60, -30, 56), (0, -44, 62), (60, -30, 56), (120, 0, 44), (0, 0, 60)]
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-180 30 H180 L150 100 H-150 Z" fill="#ffffff" {O}/><path d="M-150 100 H150" stroke="{SHADE}" stroke-width="10"/></g>'
    return part("drift", g + blob([(x + a * s, y + b * s, r * s) for a, b, r in dome], "#ffffff", shade=SHADE)
                + f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 -60 q20 -30 40 0 M10 -80 q20 -30 40 0" fill="none" stroke="#b7cbe0" stroke-width="6"/></g>')

def sheep_cloud(x, y, s=1):
    wool = ring_circles(0, 0, 130, 70, 46, 11) + [(0, 0, 90)]
    head = [(170, -40, 44), (150, -80, 26)]
    legs = "".join(f'<rect x="{lx}" y="50" width="26" height="80" rx="12" fill="#ffffff" {O4}/>' for lx in (-100, -50, 40, 90))
    g = f'<g transform="translate({x} {y}) scale({s})">{legs}{blob(wool + head, "#ffffff", shade=SHADE)}<circle cx="180" cy="-50" r="7" fill="#b7cbe0"/></g>'
    return part("drift", g)

def mountain_cloud(x, y, s=1):
    c = []
    for row in range(6):
        n = 6 - row
        for i in range(n):
            c.append(((i - (n - 1) / 2) * 70, -row * 60, 52 - row * 3))
    return cl([(x + a * s, y + b * s, r * s) for a, b, r in c])

def blanket_cloud(y0=40, rows=3):
    c = []
    for r in range(rows):
        for i in range(8):
            c.append((i * 86 - 20 + (r % 2) * 40, y0 + r * 44, 56))
    g = part("drift", blob(c, "#aab4c3", shade="#8d98a8"))
    folds = "".join(f'<path d="M{fx} {y0 + 30} q30 30 60 10" fill="none" stroke="#7d8898" stroke-width="5"/>' for fx in (60, 260, 460))
    return g + folds

def raincloud(x, y, s=1):
    return part("drift", blob([(x + a * s, y + b * s, r * s) for a, b, r in [(0, 0, 70), (-80, 16, 52), (80, 16, 52), (-40, -40, 50), (40, -36, 48)]], "#8d98a8", shade="#6f7a8a"))

def drops(pts):
    return part("bob", "".join(f'<path d="M{dx} {dy} q8 16 0 22 q-8 -6 0 -22" fill="#5aa9e6" stroke="{K}" stroke-width="2.5"/>' for dx, dy in pts))

def sailboat(x, y, s=1, c="#ef4b3c"):
    return part("bob", f'<g transform="translate({x} {y}) scale({s})"><path d="M-90 0 H90 L60 40 H-60 Z" fill="{c}" {O}/><path d="M0 0 V-170" stroke="{K}" stroke-width="7"/>'
                f'<path d="M6 -160 L90 -20 H6 Z" fill="#fff" {O}/><path d="M-6 -130 L-70 -20 H-6 Z" fill="#ffd23f" {O}/></g>')

def sheep(x, y, s=1, flip=False):
    f = -1 if flip else 1
    wool = blob(ring_circles(0, -70, 60, 34, 24, 9) + [(0, -70, 44)], "#ffffff")
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">' + "".join(f'<rect x="{lx}" y="-50" width="14" height="50" fill="{K}"/>' for lx in (-40, -16, 16, 36))
            + wool + f'<ellipse cx="72" cy="-84" rx="26" ry="20" fill="#3b3030" {O4}/>' + part("blink", f'<circle cx="80" cy="-88" r="5" fill="#fff"/>') + '</g>')

def pie(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-80 0 H80 L66 30 H-66 Z" fill="#c9d1d9" {O}/>'
            f'<path d="M-80 0 Q-70 -50 0 -54 Q70 -50 80 0 Z" fill="#f2c46a" {O}/><path d="M-40 -30 l10 10 M0 -40 v14 M40 -30 l-10 10" stroke="{K}" stroke-width="5"/>'
            + part("bob", '<path d="M-20 -70 q-10 -20 0 -40 M20 -70 q10 -20 0 -40" fill="none" stroke="#fff" stroke-width="6" opacity=".9"/>') + '</g>')

def swing(x, top, h=220, seat="#ef4b3c", who=""):
    return (f'<path d="M{x - 40} {top} V{top + h} M{x + 40} {top} V{top + h}" stroke="{K}" stroke-width="5"/>'
            f'<rect x="{x - 56}" y="{top + h}" width="112" height="18" rx="6" fill="{seat}" {O4}/>' + who)

def lookup(who, x, y, s=.8, **k):
    """a roster kid with one hand up, pointing at the sky"""
    return person(who, x, y, s, wave=True, **k)

P = {}
# cover: Sam and Mia on a grassy hill point at a bunny cloud
P["cover"] = svg("#a9dcff", sun(520, 80, 38) + bunny_cloud(290, 250, .95) + smallcloud(90, 90, .8)
    + f'<path d="M-20 600 Q300 380 620 600 Z" fill="#8bd46a" {O}/>' + lookup("sam", 120, 590, .46) + lookup("mia", 470, 590, .46) + flower(520, 580, .8, "#ffd23f", 60))

# p3 Big white clouds fill the blue sky.  A picnic on a meadow under a sky full of big clouds
P["p3"] = svg("#7cc7ff", cl([(120, 120, 60), (180, 100, 70), (240, 130, 50), (160, 150, 50)]) + cl([(420, 180, 56), (480, 160, 70), (540, 190, 50)])
    + cl([(300, 280, 40), (350, 270, 50), (400, 290, 36)])
    + f'<path d="M-10 440 Q300 410 610 440 V610 H-10 Z" fill="#8bd46a" {O}/>' + f'<path d="M150 560 L450 560 L500 480 L200 480 Z" fill="#ef6f6c" {O}/>'
    + basket(320, 520, .7) + lookup("zoe", 120, 590, .6) + bowlfood(420, 520, .5, "#ffd23f", "#ef4b3c"))

# p4 Look at the puffy clouds. I see a snowman.  At the beach, Leo points at a snowman cloud
P["p4"] = svg("#bfe6ff", snowman_cloud(330, 200, .95) + f'<rect y="400" width="600" height="80" fill="#5ab8e6"/>' + waves(430, "#7fcff0", "#9fe0f8")
    + f'<path d="M-10 470 Q300 450 610 470 V610 H-10 Z" fill="#f2d79a" {O}/>' + umbrella(500, 470, 1, "#ff5fa2", "#fff") + lookup("leo", 160, 590, .62)
    + f'<path d="M300 560 q20 -40 40 0 Z" fill="#ffb86b" {O4}/>')

# p5 Look at the jumbo clouds. A whale is what I see.  A whale cloud over a lake with a little sailboat
P["p5"] = svg("#9fd8ff", whale_cloud(300, 210, 1.0) + f'<path d="M0 360 Q150 320 300 350 T600 340 V420 H0 Z" fill="#6cc04a" {O}/>'
    + f'<rect y="400" width="600" height="200" fill="#3f9be0"/><path d="M0 400 H600" stroke="{K}" stroke-width="6"/>' + waves(500, "#5ab8f0", "#8fd0ff") + sailboat(220, 470, .9)
    + bust("jack", 470, 470, .5) + f'<path d="M380 520 H600 V600 H360 Z" fill="#a0683a" {O}/>')

# p6 Look at the round clouds. I see a creamy pie.  From the kitchen window a pie cloud floats above a real pie on the sill
P["p6"] = svg("#fff1d6", f'<rect x="60" y="40" width="480" height="380" rx="16" fill="#9fd8ff" {O}/>' + pie_cloud(300, 200, .95)
    + f'<path d="M300 40 V420" stroke="{K}" stroke-width="10"/><rect x="40" y="410" width="520" height="34" rx="8" fill="#e8b468" {O}/>'
    + f'<path d="M60 40 Q120 200 80 420 L60 420 Z M540 40 Q480 200 520 420 L540 420 Z" fill="#ff8fb1" {O4}/>' + pie(170, 410, .8)
    + f'<rect y="444" width="600" height="160" fill="#e8b468"/>' + cut_below(bust("mia", 440, 420, .5), 444, "miacut"))

# p7 Do you see the fuzzy clouds? A sheep is what I see.  A sheep cloud above a farm field where a real sheep looks up
P["p7"] = svg("#a9dcff", sheep_cloud(270, 180, .95) + hills(400) + "".join(f'<rect x="{fx}" y="430" width="16" height="70" fill="#a0683a" {O4}/>' for fx in range(20, 600, 70))
    + f'<path d="M0 450 H600" stroke="{K}" stroke-width="14"/><path d="M0 450 H600" stroke="#c98a4b" stroke-width="6"/>' + sheep(200, 570, 1.1) + lookup("nina", 450, 590, .58))

# p8 Look at the very tall clouds. I see a mountain.  A tower of cloud over the city roofs
P["p8"] = svg("#8fcbff", mountain_cloud(320, 330, .85) + building(0, 600, 130, 190, "#7fa7c9") + building(140, 600, 110, 150, "#f2a07b")
    + building(380, 600, 100, 170, "#a9c1dd") + building(490, 600, 110, 220, "#c9a2e8") + f'<rect x="250" y="500" width="130" height="100" fill="#ffd27a" {O}/>'
    + lookup("sam", 62, 412, .3))

# p9 Look at the darker clouds. I see a thick blanket.  A grey blanket of cloud over a playground; Zoe on the swing
P["p9"] = svg("#c3cfdc", blanket_cloud(40) + f'<path d="M-10 460 Q300 440 610 460 V610 H-10 Z" fill="#8bbd6a" {O}/>'
    + f'<path d="M120 200 L100 470 M480 200 L500 470 M110 200 H490" stroke="{K}" stroke-width="18"/><path d="M120 200 L100 470 M480 200 L500 470 M110 200 H490" stroke="#ef4b3c" stroke-width="8"/>'
    + part("wag", swing(220, 206, 200, "#ffd23f") + cut_below(bust("zoe", 220, 330, .42), 410, "zoecut"), "50% 0%") + swing(380, 206, 200, "#2f9be1"))

# p10 It's starting to rain. Let's go inside.  Two kids run home under an umbrella as the rain begins
rainpts = [(x, y) for x in range(30, 600, 70) for y in (210 + (x % 3) * 30, 320 + (x % 2) * 40)]
P["p10"] = svg("#9aa9b9", raincloud(160, 110, 1.1) + raincloud(440, 90, 1.2) + drops(rainpts) + house(390, 480, 170, 150, "#ffd27a", "#ef6f6c", "#2f9be1")
    + f'<rect y="480" width="600" height="120" fill="#7d8794"/>' + puddle(150, 560, 110, 22) + runkid("leo", 160, 590, .5) + runkid("mia", 280, 590, .5)
    + umbrella(230, 300, .9, "#ffd23f", "#ef4b3c"))

save("clouds", P)
