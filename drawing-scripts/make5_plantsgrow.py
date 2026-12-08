"""Where Plants Grow — new pictures for Picture books 5th.
A tour of plant homes: a glass greenhouse, outdoors and indoors side by side, roots in the soil, pots of soil,
cactus and palm in the sand, water lilies on a pond, flowers in a crack in a rock, spiky air plants perched on a
branch, and finally the three things every plant needs — water, air and sunlight — around one happy pot.
Moving parts: leaves and stems tilt, the sun's rays spin, wind swirls drift, drops fall (drift), eyes blink."""
from b5lib import *

def rosette(x, y, s=1, c="#8fd14a", tip="#ff5f7a"):
    """a spiky air plant / bromeliad"""
    leaves = "".join(f'<path d="M0 0 Q{dx * .4:.0f} {dy * .6:.0f} {dx} {dy} Q{dx * .6:.0f} {dy * .3:.0f} 0 0 Z" fill="{c}" {O4}/>' for dx, dy in ((-80, -30), (-60, -80), (-14, -100), (30, -96), (70, -70), (86, -20)))
    return part("tilt", f'<g transform="translate({x} {y}) scale({s})">{leaves}<path d="M-10 -20 L0 -70 L10 -20 Z" fill="{tip}" {O4}/></g>', "50% 100%")

def lily(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse rx="90" ry="30" fill="#5bbf4a" {O4}/>'
            + "".join(f'<path d="M0 -6 Q{dx} -60 {dx * 2} -10 Z" fill="#ffffff" {O4}/>' for dx in (-18, -6, 6, 18)) + '<circle cx="0" cy="-16" r="8" fill="#ffd23f"/></g>')

def drops(pts):
    return part("drift", "".join(f'<path d="M{dx} {dy} q-12 20 0 26 q12 -6 0 -26 Z" fill="#4fb3e8" {O4}/>' for dx, dy in pts))

def wind(x, y, s=1):
    return part("drift", f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="#9fb8d0" stroke-width="10" stroke-linecap="round">'
                f'<path d="M0 0 H120 q40 0 40 -30 q0 -26 -26 -26"/><path d="M20 40 H160 q30 0 30 24 q0 20 -20 20"/></g>')

P = {}
# cover: a glass greenhouse full of flowers, a tall cactus outside
P["cover"] = svg("#d6f0ff", hills(420, "#b5e27e", "#9fd46a") + cactus_tall(520, 560, .6)
    + f'<path d="M60 480 V280 L230 170 L400 280 V480 Z" fill="#e6f8ff" fill-opacity=".8" {O}/>' + "".join(f'<path d="M{gx} 480 V{280 - (gx - 60) * 110 / 170 if gx <= 230 else 170 + (gx - 230) * 110 / 170:.0f}" stroke="#7fa8c8" stroke-width="5"/>' for gx in (120, 180, 230, 280, 340))
    + "".join(potplant(px, 470, .45, c, flower=f) for px, c, f in ((110, "#e0763a", "#ff5fa2"), (230, "#2f9be1", "#ffd23f"), (350, "#e0763a", "#ef4b3c"))))

# p3 Plants grow in many places. They can grow outside. They can grow inside, too.  Split view: a garden outside, a window-sill pot inside
P["p3"] = svg("#cfeaff", f'<rect width="300" height="600" fill="#cfeaff"/>' + f'<rect y="430" width="300" height="170" fill="#8bd46a"/>' + tree(130, 450, .8) + flower(60, 560, .5) + flower(240, 570, .5, "#ffd23f")
    + f'<rect x="300" width="300" height="600" fill="#fff0d6"/><rect x="340" y="80" width="220" height="220" fill="#cfeaff" {O}/><path d="M450 80 V300 M340 190 H560" stroke="{K}" stroke-width="6"/>'
    + f'<rect x="320" y="300" width="260" height="24" fill="#c98a4b" {O4}/>' + potplant(450, 300, .7, "#2f9be1", flower="#ff5fa2") + f'<path d="M300 0 V600" stroke="{K}" stroke-width="10"/>')

# p4 Most plants grow in soil.  A cut-away of the soil: plants above, their roots spread below, a worm wriggles past
roots = lambda x: f'<path d="M{x} 300 V380 M{x} 330 Q{x - 40} 360 {x - 60} 420 M{x} 340 Q{x + 40} 370 {x + 50} 430 M{x} 380 Q{x - 10} 430 {x + 10} 470" fill="none" stroke="#f2e2bf" stroke-width="7" stroke-linecap="round"/>'
P["p4"] = svg("#cfeaff", f'<rect width="600" height="300" fill="#cfeaff"/>' + sun(520, 70, 34) + f'<rect y="300" width="600" height="300" fill="#8a5a33"/><path d="M0 300 H600" stroke="{K}" stroke-width="6"/>'
    + "".join(f'<circle cx="{sx}" cy="{sy}" r="6" fill="#6a4020"/>' for sx, sy in ((60, 360), (240, 520), (420, 380), (560, 500), (130, 560)))
    + roots(130) + roots(300) + roots(470) + sprouts(130, 300, 1.4, True) + flower(300, 300, .9, "#ff5fa2") + sprouts(470, 300, 1.4, True) + worm(320, 540, .8))

# p5 Some plants grow in pots. There is soil inside the pots.  a big pot of soil with a seed on top, Nina beside it, two finished pots
P["p5"] = svg("#fff0e0", f'<rect width="600" height="600" fill="#fff0e0"/><rect y="470" width="600" height="130" fill="#e6c79a"/><path d="M0 470 H600" stroke="{K}" stroke-width="5"/>'
    + potplant(90, 520, .7, "#2f9be1") + potplant(535, 520, .6, "#7c4dff", flower="#ffd23f")
    + f'<path d="M200 400 H340 L322 540 H218 Z" fill="#e0763a" {O}/><ellipse cx="270" cy="400" rx="70" ry="18" fill="#6a4020" {O}/><ellipse cx="270" cy="400" rx="8" ry="5" fill="#ffd23f"/>'
    + person("nina", 400, 590, .42))

# p6 Some plants grow in sand.  Sand dunes with a cactus and a palm tree, the sun high above
P["p6"] = svg("#ffe9b0", f'<rect width="600" height="600" fill="#ffe9b0"/>' + sun(300, 90, 44) + f'<path d="M-10 420 Q150 360 300 430 T610 400 V610 H-10 Z" fill="#f2c870" {O}/>'
    + "".join(f'<path d="M{rx} {ry} q30 -12 60 0" fill="none" stroke="#d9a84a" stroke-width="6"/>' for rx, ry in ((70, 500), (330, 540), (450, 480), (200, 570)))
    + cactus_tall(150, 470, .9) + palmtree(430, 470, .8))

# p7 Some plants grow in water.  Water lilies float on a pond; reeds at the edge
P["p7"] = svg("#4fa8c8", f'<rect width="600" height="600" fill="#5ab8d6"/>' + part("drift", "".join(f'<path d="M{x} {y} q20 -8 40 0 t40 0" fill="none" stroke="#fff" stroke-width="4" opacity=".7"/>' for x, y in ((60, 120), (380, 560), (260, 300))))
    + lily(160, 200, 1.1) + lily(420, 330, 1.4) + lily(180, 470, 1.0) + part("tilt", "".join(f'<path d="M{rx} 600 Q{rx - 10} 500 {rx + 10} 420" fill="none" stroke="#3f8f3a" stroke-width="10"/>' for rx in (540, 565, 590)), "50% 100%"))

# p8 Some plants grow on rocks.  A big grey boulder with a cushion of pink flowers in its crack
P["p8"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/><rect y="500" width="600" height="100" fill="#8bd46a"/>'
    + f'<path d="M40 520 Q20 260 200 180 Q380 120 520 250 Q600 380 560 520 Z" fill="#b8bec6" {O}/><path d="M150 330 Q300 300 440 350" fill="none" stroke="#5a6068" stroke-width="16" stroke-linecap="round"/>'
    + part("tilt", blob([(200, 320, 30), (250, 300, 34), (310, 296, 36), (370, 304, 34), (420, 320, 28)], "#5bbf4a", K, 5)
           + "".join(f'<circle cx="{fx}" cy="{fy}" r="14" fill="#ff5f8a" {O4}/>' for fx, fy in ((220, 290), (280, 270), (340, 274), (400, 290), (310, 300))), "50% 100%"))

# p9 Some plants even grow on other plants.  Spiky air plants perch along a big mossy branch
P["p9"] = svg("#cfeecf", f'<rect width="600" height="600" fill="#cfeecf"/>' + blob([(60, 40, 100), (300, 0, 90), (560, 60, 110)], "#5bbf4a", K, 6)
    + f'<path d="M-20 420 Q300 330 620 380" fill="none" stroke="{K}" stroke-width="72" stroke-linecap="round"/><path d="M-20 420 Q300 330 620 380" fill="none" stroke="#8a5a33" stroke-width="58" stroke-linecap="round"/>'
    + rosette(140, 380, 1.1) + rosette(330, 350, 1.4, "#d9e84a", "#ef4b3c") + rosette(510, 360, 1.0, "#6cc04a", "#ffb627") + part("tilt", "".join(f'<path d="M{vx} 400 q10 60 -6 120" fill="none" stroke="#3f8f3a" stroke-width="6"/>' for vx in (230, 430)), "50% 0%"))

# p10 Plants need three things to grow. They need water, air, and sunlight.  One happy pot with rain drops, a breeze and the sun around it
P["p10"] = svg("#e6f6ff", f'<rect width="600" height="600" fill="#e6f6ff"/><rect y="500" width="600" height="100" fill="#d9b48a"/>' + sun(470, 120, 56)
    + blob([(130, 110, 50), (190, 90, 56), (240, 120, 44)], "#ffffff", K, 6) + drops([(140, 190), (190, 220), (240, 190)]) + wind(40, 300, .9)
    + potplant(330, 540, 1.3, "#e0763a", flower="#ff5fa2"))

save("where-plants-grow", P)
