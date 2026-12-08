"""Community Helpers — new pictures for Picture books 5th.
Helpers out in the town: a police officer helping kids cross, a construction worker carrying a plank,
a doctor outside the clinic, a teacher helping at a desk, a firefighter bringing a kitten down a ladder,
a baker with fresh bread, and a search dog in her orange vest.
Moving parts: eyes blink, the whistle and flags bob, the traffic light twinkles, the dog's tail wags,
steam drifts off the bread, leaves sway."""
from b5lib import *

FIRE = dict(shirt="#ffd23f", pants="#ffd23f", shoes="#2b2118")
POLICE = dict(shirt="#4a78c2", pants="#24407a", shoes="#2b2118")
SCRUBS = dict(shirt="#5fb3e8", pants="#5fb3e8", shoes="#ffffff")

def stripes():
    return '<path d="M-66 -300 H66 M-62 -270 H62" stroke="#c9d1d9" stroke-width="10"/>'

def plank(x, y, w=360, rot=-8):
    return f'<g transform="translate({x} {y}) rotate({rot})"><rect x="{-w / 2}" y="-14" width="{w}" height="28" rx="4" fill="#d99a52" {O}/><path d="M{-w / 2 + 30} 0 H{w / 2 - 40}" stroke="#a0683a" stroke-width="3"/></g>'

def bricks(x, y, cols=5, rows=4, c="#e0734f"):
    g = ""
    for r in range(rows):
        for i in range(cols):
            g += f'<rect x="{x + i * 60 + (r % 2) * 30}" y="{y - (r + 1) * 30}" width="60" height="30" fill="{c}" stroke="{K}" stroke-width="4"/>'
    return g

def scaffold(x, y, w=200, h=300):
    g = f'<path d="M{x} {y} V{y - h} M{x + w} {y} V{y - h}" stroke="{K}" stroke-width="12"/><path d="M{x} {y} V{y - h} M{x + w} {y} V{y - h}" stroke="#9aa3ad" stroke-width="6"/>'
    for k in range(1, 4):
        yy = y - k * h / 3
        g += f'<rect x="{x - 10}" y="{yy - 10}" width="{w + 20}" height="18" fill="#d99a52" {O4}/>'
    return g

def crossing(y=470, h=130):
    return (f'<rect x="-10" y="{y}" width="620" height="{h}" fill="#6d7682" {O}/>'
            + "".join(f'<rect x="{x}" y="{y + 10}" width="40" height="{h - 20}" fill="#ffffff"/>' for x in range(20, 600, 80)))

def trafficlight(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-6" y="-200" width="12" height="200" fill="#3d4b5c" {O4}/>'
            f'<rect x="-30" y="-310" width="60" height="140" rx="14" fill="#3d4b5c" {O}/><circle cx="0" cy="-284" r="14" fill="#7a2a2a"/><circle cx="0" cy="-240" r="14" fill="#7a6a2a"/>'
            + part("twinkle", f'<circle cx="0" cy="-196" r="15" fill="#3fdc6a" {O4}/>') + '</g>')

def ladder(x1, y1, x2, y2, w=50):
    import math as m
    dx, dy = x2 - x1, y2 - y1; L = m.hypot(dx, dy); nx, ny = -dy / L * w / 2, dx / L * w / 2
    g = f'<path d="M{x1 + nx:.0f} {y1 + ny:.0f} L{x2 + nx:.0f} {y2 + ny:.0f} M{x1 - nx:.0f} {y1 - ny:.0f} L{x2 - nx:.0f} {y2 - ny:.0f}" stroke="{K}" stroke-width="14"/>'
    g += f'<path d="M{x1 + nx:.0f} {y1 + ny:.0f} L{x2 + nx:.0f} {y2 + ny:.0f} M{x1 - nx:.0f} {y1 - ny:.0f} L{x2 - nx:.0f} {y2 - ny:.0f}" stroke="#c9d1d9" stroke-width="6"/>'
    for k in range(1, int(L // 50)):
        t = k * 50 / L; cx, cy = x1 + dx * t, y1 + dy * t
        g += f'<path d="M{cx + nx:.0f} {cy + ny:.0f} L{cx - nx:.0f} {cy - ny:.0f}" stroke="{K}" stroke-width="6"/>'
    return g

def bread(x, y, s=1, kind="loaf"):
    if kind == "roll":
        b = f'<ellipse cx="0" cy="0" rx="34" ry="24" fill="#d99a52" {O4}/><path d="M-16 -8 q8 8 0 16 M4 -12 q8 8 0 18" fill="none" stroke="#a0683a" stroke-width="4"/>'
    elif kind == "baguette":
        b = f'<rect x="-90" y="-16" width="180" height="32" rx="16" fill="#e8b468" {O4}/>' + "".join(f'<path d="M{bx} -10 l16 18" stroke="#a0683a" stroke-width="4"/>' for bx in (-60, -20, 20, 60))
    else:
        b = f'<path d="M-60 20 Q-70 -40 0 -44 Q70 -40 60 20 Z" fill="#d99a52" {O4}/><path d="M-30 -20 l10 20 M0 -30 l10 20 M30 -20 l10 20" stroke="#a0683a" stroke-width="5"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'

def steam(x, y):
    return part("drift", f'<path d="M{x} {y} q-12 -20 0 -40 t0 -40 M{x + 30} {y} q-12 -20 0 -40 t0 -40" fill="none" stroke="#fff" stroke-width="7" opacity=".85"/>')

def kitten(x, y, s=1):
    return sitcat(x, y, s, [("#ff9f43", "#ffb26b"), ("#ffe0bd", "#fff1de"), ("#d9782a", "#e88a3a")], "#ff5fa2")

def searchvest(x, y, s=1):
    """an orange search vest laid over b3lib.sniffer(x, y, s)'s back"""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-80 -160 Q0 -186 80 -160 L76 -96 Q0 -80 -76 -96 Z" fill="#ff8a1f" {O}/>'
            f'<path d="M-76 -140 Q0 -158 78 -140 M-76 -112 Q0 -128 76 -112" fill="none" stroke="#fff36b" stroke-width="10"/></g>')

def treekit(x, y):
    return (f'<path d="M{x} {y} V{y - 260}" stroke="{K}" stroke-width="46"/><path d="M{x} {y} V{y - 260}" stroke="#a0683a" stroke-width="32"/>'
            f'<path d="M{x} {y - 200} L{x - 120} {y - 300}" stroke="{K}" stroke-width="30"/><path d="M{x} {y - 200} L{x - 120} {y - 300}" stroke="#a0683a" stroke-width="18"/>'
            + part("tilt", blob([(x - 60, y - 380, 90), (x + 60, y - 380, 80), (x, y - 450, 80), (x - 140, y - 340, 60)], "#5bbf4a", shade="#3f9f3a"), "50% 100%"))

P = {}
# cover: on Main Street a baker, a police officer and the search dog say hello
P["cover"] = svg("#dff3ff", building(0, 440, 150, 260, "#f2a07b") + building(450, 440, 150, 300, "#a9c1dd")
    + shop(160, 440, 280, 280, "#fff1d6", "#ff8fb1", "BREAD", door="#ef4b3c") + sidewalk(440, 160, "#d7dde3")
    + person("grandpa", 150, 580, .72, hat=chefhat(), over=apron() + scarf(), colors=dict(shirt="#ffffff", pants="#3d4b5c"))
    + person("mom", 440, 580, .72, hat=policecap(), over=badge(), colors=POLICE, wave=True) + sniffer(300, 590, .6) + searchvest(300, 590, .6))

# p3 Who are the helpers in our community? Let's meet some of them.  A bird's-eye town: school, clinic, bakery, fire station
P["p3"] = svg("#8bd46a", f'<path d="M0 290 H600 M300 0 V600" stroke="#6d7682" stroke-width="70"/><path d="M0 290 H600 M300 0 V600" stroke="#ffd23f" stroke-width="5" stroke-dasharray="24 20"/>'
    + building(40, 230, 200, 150, "#ffd27a", roof=50) + text(140, 220, "SCHOOL", 26) + building(360, 230, 200, 160, "#cfeaff") + heart(460, 105, .55, "#ef4b3c", "twinkle")
    + building(40, 540, 200, 150, "#ffb3c1") + bread(140, 510, .8) + building(360, 540, 200, 170, "#ef6f6c") + f'<rect x="410" y="450" width="100" height="90" fill="#ffd23f" {O4}/>'
    + runkid("mia", 300, 470, .32) + thought(480, 300, 120, 70, text(480, 316, "?", 54, "#7c4dff"), (330, 330)))

# p4 This is a police officer. She is an important helper.  She blows her whistle so Jack and Zoe can cross the street
P["p4"] = svg("#e8f0ff", building(0, 470, 170, 300, "#c9a2e8") + building(430, 470, 170, 330, "#7fa7c9") + crossing(470)
    + trafficlight(540, 470, .9) + person("mom", 160, 590, .8, hat=policecap(), over=badge(), colors=POLICE, wave=True)
    + part("bob", f'<g transform="translate(160 590) scale(.8)"><circle cx="0" cy="-440" r="10" fill="#c9d1d9" {O4}/></g>')
    + kid("jack", 340, 580, .55) + kid("zoe", 450, 580, .55))

# p5 This is a construction worker. He is an important helper.  He carries a plank past the scaffolding and a brick wall
P["p5"] = svg("#ffe9c9", scaffold(360, 470, 200, 330) + bricks(330, 470, 5, 5) + f'<rect y="470" width="600" height="130" fill="#c9a27a"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>'
    + person("dad", 200, 590, .84, hat=hardhat(), over=f'<g transform="translate(60 -232)">{plank(0, 0, 400, 0)}</g>', colors=dict(shirt="#c9d1d9", pants="#3f6fb5", shoes="#a0683a"))
    + cone(520, 590, .8))

# p6 This is a doctor. She is an important helper.  Outside the clinic with her clipboard, waving to a family
P["p6"] = svg("#e9f7ef", yard("#e9f7ef", 470, "#8bd46a") + building(260, 470, 340, 330, "#ffffff", "#cfeaff") + heart(430, 112, .8, "#ef4b3c", "twinkle")
    + person("teacher", 170, 590, .86, hat=scrubcap("#5fb3e8"), over=stethoscope() + f'<rect x="40" y="-300" width="70" height="90" rx="6" fill="#a0683a" {O4}/><rect x="50" y="-288" width="50" height="66" fill="#fff"/>', colors=SCRUBS)
    + kid("sam", 470, 590, .5, wave=True))

# p7 This is a teacher. He is an important helper.  He leans over to help Mia read at her desk
P["p7"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 470) + f'<rect x="40" y="70" width="300" height="170" rx="10" fill="#3f8f5a" {O}/>'
    + text(190, 170, "A b c 1 2 3", 40, "#fff") + cut_below(bust("mia", 230, 320, .5), 420, "miadesk") + desk(260, 590)
    + bigbook(340, 426, .32) + person("uncle", 450, 590, .86, colors=dict(shirt="#7c4dff", pants="#3d4b5c")))

# p8 This is a firefighter. He is an important helper.  Up a ladder he brings a kitten down from a tree
P["p8"] = svg("#dff3ff", yard("#dff3ff", 480, "#8bd46a") + treekit(420, 520) + ladder(180, 590, 330, 230)
    + kitten(330, 236, .45) + person("dad", 220, 470, .62, hat=firehelmet(), over=stripes(), colors=FIRE, wave=True) + bush(560, 560, .8))

# p9 This is a baker. He is an important helper.  Behind the counter he holds out a tray of hot loaves
P["p9"] = svg("#ffe9d6", room("#ffe9d6", "#c9a77a", 470) + "".join(f'<rect x="{sx}" y="{sy}" width="180" height="16" fill="#a0683a" {O4}/>' for sx, sy in ((30, 160), (30, 260), (390, 160), (390, 260)))
    + "".join(bread(bx, by, .6, k) for bx, by, k in ((80, 140, "loaf"), (160, 140, "roll"), (120, 240, "baguette"), (440, 140, "roll"), (520, 140, "loaf"), (480, 240, "baguette")))
    + person("grandpa", 300, 560, .8, hat=chefhat(), over=apron() + scarf(), colors=dict(shirt="#ffffff", pants="#3d4b5c"))
    + f'<rect x="160" y="300" width="280" height="22" rx="6" fill="#c9d1d9" {O}/>' + bread(220, 290, .6) + bread(300, 290, .6, "roll") + bread(380, 290, .6) + steam(150, 120)
    + f'<rect x="0" y="440" width="600" height="160" fill="#ef8f6b" {O}/><path d="M0 480 H600" stroke="#fff" stroke-width="10"/>')

# p10 This is a service dog. She is an important helper, too.  The search dog stands proud in her orange vest on a forest path
P["p10"] = svg("#e9f7ef", f'<rect width="600" height="600" fill="#cfeaff"/>' + pine(80, 470, 1.1) + pine(520, 460, 1.2) + pine(420, 430, .8)
    + f'<path d="M-10 440 Q300 420 610 440 V610 H-10 Z" fill="#8bd46a" {O}/><path d="M200 600 Q260 520 300 440 H340 Q340 520 420 600 Z" fill="#d9b47a"/>'
    + sniffer(300, 560, 1.0, head_dy=-20) + searchvest(300, 560, 1.0) + heart(470, 200, .6))

save("community-helpers", P)
