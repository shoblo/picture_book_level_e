"""All Kinds of Farms — new pictures for Picture books 6th.
A red-barn farm: a black-and-white cow with a tall glass of milk, a cheese-and-butter board, a fluffy sheep
beside a kid in a woolly hat and mittens, hens and an egg breakfast, an apple orchard, a fruit basket,
tall sugarcane with a cake, cotton plants and a washing line, and a farm breakfast table to finish.
Moving parts: eyes blink, tails wag, the sheep's wool bobs, hens peck (tilt), clothes on the line sway."""
from b6lib import *
import fruits as FR

sheep = borrow6("make5_clouds.py", ["sheep"])["sheep"]
cow = lambda x, y, s=1, flip=False: A.baby(x, y, s, "cow", flip)

def barn(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-120 0 V-150 L-140 -150 L-80 -240 H80 L140 -150 H120 V0 Z" fill="#e0453a" {O}/>'
            f'<path d="M-50 0 V-100 H50 V0 M-50 -100 L50 0 M50 -100 L-50 0" fill="#fff" stroke="{K}" stroke-width="6"/>'
            f'<rect x="-26" y="-200" width="52" height="40" fill="#fff6c8" {O4}/><path d="M-140 -150 L-80 -240 H80 L140 -150" fill="none" stroke="#fff" stroke-width="10"/></g>')

def field(sky="#d9f0ff", gy=420, gc="#9ad66a"):
    return f'<rect width="600" height="600" fill="{sky}"/>' + hills(gy - 40, "#b8e48a", "#9ad66a") + f'<path d="M-10 {gy} Q300 {gy - 20} 610 {gy} V610 H-10 Z" fill="{gc}" {O}/>'

def glass(x, y, s=1, fill="#ffffff"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-46 -150 L-38 0 H38 L46 -150 Z" fill="#e6f4ff" {O}/>'
            f'<path d="M-43 -110 L-37 -6 H37 L43 -110 Z" fill="{fill}"/><path d="M-46 -150 L-38 0 H38 L46 -150" fill="none" {O}/><path d="M-26 -90 V-30" stroke="#dfeaf3" stroke-width="8"/></g>')

def cheese(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-80 0 V-60 L60 -100 L80 -60 V0 Z" fill="#ffd23f" {O}/><path d="M-80 -60 L80 -60" stroke="{K}" stroke-width="5"/>'
            + "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#f2b81f" stroke="{K}" stroke-width="3"/>' for cx, cy, r in ((-40, -30, 12), (20, -24, 9), (50, -40, 7), (-10, -76, 6))) + '</g>')

def butterdish(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="90" ry="22" fill="#fff" {O}/>'
            f'<path d="M-56 -6 V-46 L-30 -60 H64 V-20 L40 -6 Z" fill="#fff36b" {O4}/><path d="M-56 -46 H40 L64 -60 M40 -46 V-6" fill="none" stroke="{K}" stroke-width="4"/></g>')

def milkjug(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 0 Q-50 -80 -30 -120 L-34 -150 H34 L30 -120 Q50 -80 40 0 Z" fill="#fff" {O}/>'
            f'<rect x="-30" y="-170" width="60" height="24" rx="6" fill="#2f9be1" {O4}/><path d="M-30 -70 H30" stroke="#2f9be1" stroke-width="10"/></g>')

def eggs_basket(x, y, s=1):
    e = "".join(f'<ellipse cx="{ex}" cy="{ey}" rx="22" ry="28" fill="{c}" {O4}/>' for ex, ey, c in ((-40, -80, "#fff8ea"), (0, -92, "#f2d3a6"), (40, -80, "#fff8ea"), (-18, -70, "#f2d3a6"), (22, -68, "#fff8ea")))
    return f'<g transform="translate({x} {y}) scale({s})">{e}</g>' + basket(x, y, s)

def friedegg(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 0 Q-70 -40 -20 -44 Q10 -70 40 -40 Q76 -30 60 8 Q30 34 -10 26 Q-56 30 -60 0 Z" fill="#fff" {O4}/><circle cx="0" cy="-10" r="22" fill="#ffc21a" {O4}/></g>'

def cane(x, y, h=420, s=1):
    joints = "".join(f'<path d="M{x - 12} {y - k} h24" stroke="{K}" stroke-width="5"/>' for k in range(60, h, 70))
    leaves = "".join(f'<path d="M{x} {y - k} q{d * 70} -30 {d * 110} 10" fill="none" stroke="#5aa02a" stroke-width="12"/>' for k, d in ((150, 1), (250, -1), (340, 1), (h - 20, -1)))
    return f'<rect x="{x - 12}" y="{y - h}" width="24" height="{h}" rx="10" fill="#b5d65a" {O4}/>{joints}{leaves}'

def sugarbowl(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 -60 Q-70 0 0 0 Q70 0 70 -60 Z" fill="#7cc7ff" {O}/>'
            f'<path d="M-66 -60 Q-30 -96 0 -84 Q40 -100 66 -60 Z" fill="#fff" {O4}/><rect x="-14" y="-40" width="28" height="22" rx="4" fill="#fff" {O4}/></g>')

def cottonbush(x, y, s=1):
    bolls = "".join(f'<g transform="translate({bx} {by})">' + "".join(f'<circle cx="{dx}" cy="{dy}" r="14" fill="#fff" {O4}/>' for dx, dy in ((-10, 0), (10, 0), (0, -12))) + '</g>' for bx, by in ((-40, -120), (30, -150), (-10, -190), (50, -90)))
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-190 M0 -100 L-40 -120 M0 -130 L30 -150 M0 -170 L-10 -190 M0 -70 L50 -90" fill="none" stroke="#6b8f3a" stroke-width="9"/>{bolls}</g>'

def line_clothes(y, items):
    return f'<path d="M-10 {y} Q300 {y + 30} 610 {y}" fill="none" stroke="{K}" stroke-width="4"/>' + part("tilt", items, "50% 0%")

def pants(x, y, s=1, c="#3f6fb5"):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 0 H40 L50 150 H10 L0 50 L-10 150 H-50 Z" fill="{c}" {O4}/><path d="M-40 14 H40" stroke="{K}" stroke-width="4"/></g>'

def sock(x, y, s=1, c="#ff8a1f"):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-16 0 H16 V90 Q16 110 40 112 Q50 130 30 134 H-6 Q-16 130 -16 110 Z" fill="{c}" {O4}/><path d="M-16 16 H16" stroke="#fff" stroke-width="8"/></g>'

def tee(x, y, s=1, c="#ffd23f"):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 0 L-80 24 L-64 60 L-44 50 V130 H44 V50 L64 60 L80 24 L40 0 Q0 20 -40 0 Z" fill="{c}" {O4}/></g>'

def wool_hat(c="#7c4dff"):
    return (f'<path d="M-104 -30 Q-108 -150 0 -152 Q108 -150 104 -30 Z" fill="{c}" {O}/><rect x="-112" y="-50" width="224" height="40" rx="16" fill="#ffd23f" {O4}/>'
            f'<circle cx="0" cy="-164" r="28" fill="#ffd23f" {O4}/>')

def mittens():
    return "".join(f'<g transform="translate({sx * 92} -226)"><rect x="-24" y="-30" width="48" height="60" rx="22" fill="#ef4b3c" {O4}/><ellipse cx="{sx * -22}" cy="-8" rx="12" ry="18" fill="#ef4b3c" {O4}/></g>' for sx in (-1, 1))

P = {}
# cover: the red barn with a cow, a sheep and a hen out front, an apple tree at the side
P["cover"] = svg("#d9f0ff", field() + barn(300, 420, 1.1) + tree(520, 440, .7, fruit="#e53935") + cow(150, 520, .8) + sheep(430, 520, .6) + hen(560, 560, .5, True))

# p3 cows and milk: a cow grazes by the silo; a giant glass of milk stands in the grass
P["p3"] = svg("#d9f0ff", field("#d9f0ff", 430) + f'<rect x="60" y="180" width="80" height="250" rx="40" fill="#d7dde3" {O}/><path d="M60 230 H140" stroke="{K}" stroke-width="5"/>' + barn(190, 430, .7)
    + cow(270, 540, 1.0) + glass(520, 570, 1.3))

# p4 cheese and butter: milk jug, a cheese wedge and butter on a kitchen board
P["p4"] = svg("#fff1d6", f'<rect width="600" height="600" fill="#fff1d6"/>' + "".join(f'<rect x="{x}" y="{y}" width="80" height="80" fill="#ffe2a8"/>' for x in range(0, 600, 160) for y in range(0, 380, 160))
    + f'<rect y="380" width="600" height="220" fill="#d99a5a" {O}/>' + milkjug(130, 420, 1.2) + arrow(250, 330, 90) + cheese(370, 450, 1.3) + butterdish(470, 540, 1.1))

# p5 sheep and wool: a woolly sheep, a ball of yarn, and Zoe in a knitted hat and mittens
yarn = f'<circle cx="300" cy="500" r="50" fill="#7c4dff" {O}/><path d="M260 480 Q300 440 340 480 M256 510 Q300 470 344 510 M270 536 Q300 510 330 536" fill="none" stroke="#b39bff" stroke-width="6"/><path d="M340 520 Q380 560 420 540" fill="none" stroke="#7c4dff" stroke-width="6"/>'
P["p5"] = svg("#e6f7d8", field("#e6f7d8", 400) + part("bob", sheep(160, 470, 1.0)) + yarn
    + person("zoe", 470, 590, .7, hat=wool_hat(), over=mittens(), expr="happy"))

# p6 chickens and eggs: two hens peck by a basket of eggs; a fried egg breakfast on a plate
P["p6"] = svg("#fff6dc", field("#fff6dc", 400, "#c9e07a") + hen(140, 460, .8) + part("tilt", hen(330, 430, .6, True), "50% 90%")
    + eggs_basket(470, 500, 1.0) + f'<ellipse cx="200" cy="550" rx="130" ry="34" fill="#fff" {O}/>' + friedegg(180, 548, .9) + friedegg(260, 552, .6))

# p7 apples: an orchard row of apple trees; Leo picks an apple and takes a crunchy bite
P["p7"] = svg("#dff7e6", field("#dff7e6", 450) + tree(110, 470, .75, fruit="#e53935") + tree(300, 450, .6, fruit="#e53935") + tree(500, 470, .8, fruit="#e53935")
    + basket(420, 580, .8) + apple(400, 500, 20) + apple(440, 496, 20) + person("leo", 230, 590, .6, wave=True) + apple(306, 306, 20))

# p8 other fruits: a basket brimming with fruit — strawberries, oranges, pears, cherries — and a glass of juice
fr = "".join(FR.fruit(k, fx, fy, s) for k, fx, fy, s in (("pear", 200, 360, .5), ("orange", 400, 360, .5), ("apple", 300, 340, .55), ("strawberry", 160, 410, .45), ("cherry", 440, 410, .45), ("lime", 300, 420, .45)))
P["p8"] = svg("#fff0f5", f'<rect width="600" height="600" fill="#fff0f5"/><rect y="440" width="600" height="160" fill="#ffd0e0" {O}/>' + basket(300, 540, 2.0, "#e0a85a") + fr + glass(510, 560, .9, "#ffb627"))

# p9 sugarcane: tall cane stalks, a sugar bowl, and a sweet layer cake
P["p9"] = svg("#f4ffe6", field("#f4ffe6", 470, "#b8e48a") + cane(70, 520, 470) + cane(140, 520, 420) + cane(210, 520, 450)
    + sugarbowl(340, 540, 1.1) + cake(480, 560, .85) + part("twinkle", stars([(360, 400, .7), (500, 330, .6)], "#ffd23f")))

# p10 cotton: cotton bushes in a row; a shirt, pants and socks dry on the line
P["p10"] = svg("#e8f4ff", field("#e8f4ff", 470, "#c9e07a") + "".join(cottonbush(x, 560, .9) for x in (60, 190, 320, 450, 570))
    + line_clothes(90, tee(150, 100, .9, "#ff5fa2") + pants(300, 104, .9) + sock(430, 104, .9) + sock(490, 106, .9, "#3fbf7f")))

# p11 what came from a farm?  A breakfast table full of farm food, with Sam wondering
P["p11"] = svg("#fff6dc", f'<rect width="600" height="600" fill="#fff6dc"/>' + text(300, 90, "?", 80, "#7c4dff", extra=f'stroke="{K}" stroke-width="3"')
    + cut_below(bust("sam", 300, 250, .7, expr="lookup"), 380, "farmq") + table(300, 600, 560, 220, "#e8b468", "#ff9fc0")
    + glass(130, 380, .7) + cheese(240, 370, .6) + friedegg(350, 362, .7) + FR.fruit("apple", 460, 330, .4) + tee(520, 300, .4, "#7c4dff"))

save("all-kinds-of-farms", P)
