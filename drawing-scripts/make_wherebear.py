"""Where? — new pictures for Picture books 3rd.
A little brown bear has lost his way in the forest. He asks the forest animals "Where?" and thinks of
what he misses: his mother, his father, his house, his bed and his pot of honey. Deep in the trees he
cannot tell where he is, until a kind fox sits with him on a log.
Moving parts: thought bubbles bob, question marks twinkle, eyes blink, ears and tails wag, leaves drift."""
import common, math
from b3lib import *
import animals as A

old = borrow("make_pond.py", ["frog"]) | borrow("make_birdcolors.py", ["owl"]) | borrow("make_forest.py", ["fox"]) | borrow("make_trip.py", ["house"])

def question(x, y, s=1, c="#7c4dff"):
    return part("twinkle", f'<text x="{x}" y="{y}" text-anchor="middle" {FONT} font-size="{110*s:.0f}" fill="{c}" stroke="{K}" stroke-width="5">?</text>')

def cub(x, y, s=1):
    """the little brown bear (sitting) with a red and yellow striped scarf"""
    sc = (f'<g transform="translate({x} {y}) scale({s})"><path d="M-62 -196 Q0 -170 62 -196 L60 -170 Q0 -146 -60 -170 Z" fill="#ef4b3c" {O4}/>'
          f'<path d="M-30 -182 l-4 24 M0 -176 v24 M30 -182 l4 24" stroke="#ffd23f" stroke-width="8"/>'
          + part("wag", f'<path d="M30 -170 l20 70 l-34 6 Z" fill="#ef4b3c" {O4}/><path d="M36 -140 l20 -4 M42 -118 l20 -4" stroke="#ffd23f" stroke-width="7"/>', "50% 0%") + '</g>')
    return part("bob", A.sitter(x, y, s, "bear") + sc)

def think(cx, cy, r, inner, tx, ty):
    """a thought bubble at (cx, cy) with little puffs trailing down to the thinker's head at (tx, ty)"""
    puffs = "".join(f'<circle cx="{tx+(cx-tx)*f:.0f}" cy="{ty+(cy-ty)*f:.0f}" r="{rr}" fill="#fff" {O4}/>' for f, rr in ((.25, 9), (.45, 13), (.62, 17)))
    return part("bob", puffs + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff8d6" {O}/>'
                + f'<clipPath id="th{cx}{cy}"><circle cx="{cx}" cy="{cy}" r="{r-6}"/></clipPath><g clip-path="url(#th{cx}{cy})">{inner}</g>')

def honey(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 -100 Q-80 -40 -60 0 H60 Q80 -40 60 -100 Z" fill="#ffb627" {O}/>'
            f'<rect x="-50" y="-124" width="100" height="28" rx="8" fill="#c98a5a" {O}/><path d="M-60 -96 q20 30 40 0 q20 30 40 0 q20 30 40 0" fill="#ffd23f" stroke="{K}" stroke-width="5"/>'
            f'<rect x="-40" y="-64" width="80" height="34" rx="8" fill="#fff8d6" {O4}/><text x="0" y="-38" text-anchor="middle" {FONT} font-size="24" fill="#c27a1c">HONEY</text></g>')

def forest(bg="#dff3ff", g="#8bd46a", gy=440, trees=((70, .9), (530, .8))):
    return (f'<rect width="600" height="600" fill="{bg}"/>' + "".join(pine(tx, gy + 10, ts) for tx, ts in trees)
            + f'<path d="M-10 {gy} Q300 {gy-26} 610 {gy} V610 H-10 Z" fill="{g}" {O}/>')

def bear_face_bits(x, y, s, extra):
    return f'<g transform="translate({x} {y}) scale({s})">{extra}</g>'

mother = A.sitter(0, 0, 1, "bear") + bear_face_bits(0, 0, 1, f'<path d="M-40 -290 l-34 -22 v44 Z M-40 -290 l34 -22 v44 Z" fill="#ff5fa2" {O4}/><circle cx="-40" cy="-290" r="11" fill="#ff5fa2" {O4}/>')
father = A.sitter(0, 0, 1, "bear") + bear_face_bits(0, 0, 1, f'<path d="M-46 -286 Q-46 -350 0 -350 Q46 -350 46 -286 Z" fill="#2f6fd6" {O4}/><rect x="-74" y="-294" width="148" height="16" rx="8" fill="#2f6fd6" {O4}/>')
inbub = lambda g, x, y, s: f'<g transform="translate({x} {y}) scale({s})">{g}</g>'

P = {}
# cover: the little bear in the forest, a big question mark above him
P["cover"] = svg("#dff3ff", forest(trees=((70, 1), (180, .7), (440, .7), (540, 1))) + sun(300, 70, 30) + cub(300, 560, 1.05) + question(460, 250, 1.3))

# p3 "Where?" asked the little brown bear. A rabbit and a bird look on
P["p3"] = svg("#dff3ff", forest() + cloud(130, 80, .8)
    + f'<path d="M600 190 H470" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="M600 190 H470" stroke="#8a5a33" stroke-width="12" stroke-linecap="round"/>'
    + birdie(510, 180, .55, "#ffd23f", "#fff3b0", flip=True) + A.rabbit(90, 580, .55, c="#ffffff", belly="#f2f2f2")
    + cub(310, 580, 1.15) + question(170, 220, .9) + question(450, 330, .7, "#ff9f1c"))

# p4 "Where is my mother?" — by the rabbits
P["p4"] = svg("#dff3ff", forest() + A.rabbit(90, 580, .5, c="#ffffff", belly="#f2f2f2") + A.rabbit(170, 590, .35, c="#ffffff", belly="#f2f2f2")
    + cub(380, 580, .95) + think(180, 170, 110, f'<rect width="600" height="600" fill="#ffe9f0"/>' + inbub(mother, 180, 330, .78), 330, 300))

# p5 "Where is my father?" — by the pond with a frog
P["p5"] = svg("#dff3ff", forest(trees=((540, .8),)) + f'<ellipse cx="160" cy="530" rx="160" ry="40" fill="#5ac8f5" {O}/>' + old["frog"](150, 520, .5)
    + cub(400, 580, .95) + think(430, 140, 105, f'<rect width="600" height="600" fill="#e3f4ff"/>' + inbub(father, 430, 310, .78), 400, 300))

# p6 "Where is my house?" — under a tree with a bird's nest
nest = f'<path d="M-60 0 Q0 50 60 0 Z" fill="#a0683a" {O}/><path d="M-50 6 l30 10 M-10 16 l30 -6 M20 10 l30 -4" stroke="#6b4a2e" stroke-width="5"/>'
P["p6"] = svg("#dff3ff", forest(trees=()) + f'<rect x="470" y="150" width="50" height="300" fill="#8a5a33" {O}/><circle cx="500" cy="120" r="110" fill="#5bbf4a" {O}/>'
    + f'<g transform="translate(470 240)">{nest}</g>' + birdie(460, 228, .4, "#ff9f1c", "#ffe0b0") + bush(80, 470, 1)
    + cub(290, 580, .95) + think(180, 150, 110, f'<rect width="600" height="600" fill="#e9f7ef"/><rect y="200" width="600" height="400" fill="#8bd46a"/>' + old["house"](180, 210, .6), 270, 300))

# p7 "Where is my bed?" — an owl watches from its tree
P["p7"] = svg("#dff3ff", forest(trees=()) + f'<rect x="60" y="140" width="60" height="310" fill="#8a5a33" {O}/><circle cx="90" cy="110" r="100" fill="#3f8f3a" {O}/>'
    + old["owl"](90, 230, .5) + cub(330, 580, .95) + think(410, 150, 115, f'<rect width="600" height="600" fill="#efe6ff"/>' + bed(410, 210, .45), 340, 300))

# p8 "Where is my pot of honey?" — a hedgehog by the flowers
P["p8"] = svg("#dff3ff", forest() + flower(60, 590, .45, "#ff5fa2", 0) + flower(130, 600, .45, "#ffd23f", 0) + hedgehog(140, 560, .6)
    + cub(380, 580, .95) + think(200, 160, 105, f'<rect width="600" height="600" fill="#fff3d0"/>' + honey(200, 230, .8), 360, 300))

# p9 "Where am I?" — the little bear alone in the middle of the deep forest
P["p9"] = svg("#2f7a3a", f'<rect width="600" height="600" fill="#3f8f3a"/>'
    + "".join(pine(tx, ty, ts, "#2b6b33") for tx, ty, ts in ((60, 220, .9), (200, 160, .7), (420, 170, .75), (550, 230, .9), (80, 480, 1), (520, 500, 1.05)))
    + f'<ellipse cx="300" cy="420" rx="170" ry="70" fill="#8bd46a" {O}/>' + cub(300, 450, .75)
    + part("drift", "".join(f'<ellipse cx="{lx}" cy="{ly}" rx="14" ry="8" fill="#ffd23f" {O4}/>' for lx, ly in ((150, 300), (460, 330), (300, 90))))
    + question(150, 420, .8, "#ffd23f") + question(460, 430, .8, "#ffd23f"))

# p10 "I am lost. Can you help me?" — a fox sits beside him on a log
P["p10"] = svg("#dff3ff", forest() + f'<rect x="80" y="500" width="440" height="70" rx="35" fill="#a0683a" {O}/><ellipse cx="510" cy="535" rx="20" ry="35" fill="#e6c28a" {O4}/>'
    + old["fox"](200, 520, .9) + cub(380, 530, .85) + part("bob", f'<path d="M290 330 C260 300 270 270 290 286 C310 270 320 300 290 330 Z" fill="#ff5fa2" {O4}/>'))

save("where", P)
