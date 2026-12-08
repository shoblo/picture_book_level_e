"""Places Plants and Animals Live — new pictures for Picture books 6th.
A tour of habitats, one scene each: a hot desert with cactus, lizard and roadrunner sun; an ocean of kelp,
fish and an urchin; steep mountains with a mountain goat; flat grassy plains with an elephant and a lion
under an acacia; a fresh river with an otter and fish; a dripping rainforest with a toucan and a monkey;
the treeless tundra with an arctic fox; and the whole world as a globe ringed with animals.
Moving parts: eyes blink, tails wag, kelp and grass sway, water drifts, sun and stars twinkle."""
from b6lib import *

B = borrow6("make5_tongues.py", ["acacia", "eye"])
B.update(borrow6("make5_nolily.py", ["lizard"]))
B.update(borrow6("make_farm3.py", ["goat"]))
lizard, acacia, goat = B["lizard"], B["acacia"], B["goat"]

def arcticfox(x, y, s=1, sit=False):
    return A.recolor(fox(x, y, s, sit=sit), [("#e8742a", "#f2f4f8"), ("#fff8ee", "#ffffff")])

def toucan(x, y, s=.5, flip=False):
    return A.bird(x, y, s, "#2b2b3b", "#fff6c8", "#1d1d28", beak="#ff8a1f", flip=flip)

def otter(x, y, s=1, flip=False):
    """an otter floating on its back, holding a shell"""
    f = -1 if flip else 1
    g = (f'<ellipse cx="0" cy="0" rx="110" ry="40" fill="#8a5a33" {O}/><ellipse cx="-10" cy="-6" rx="70" ry="24" fill="#c9a27a"/>'
         + f'<circle cx="110" cy="-20" r="40" fill="#8a5a33" {O}/><ellipse cx="124" cy="-10" rx="20" ry="14" fill="#c9a27a"/><circle cx="134" cy="-16" r="6" fill="{K}"/>'
         + part("blink", f'<circle cx="104" cy="-32" r="6" fill="{K}"/><circle cx="124" cy="-36" r="6" fill="{K}"/>') + f'<circle cx="86" cy="-50" r="10" fill="#8a5a33" {O4}/>'
         + f'<path d="M-30 -34 q20 -20 40 0" fill="#fff" {O4}/>' + part("wag", f'<path d="M-110 0 Q-160 10 -180 -10" stroke="{K}" stroke-width="24" fill="none"/><path d="M-110 0 Q-160 10 -180 -10" stroke="#8a5a33" stroke-width="14" fill="none"/>', "100% 50%"))
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{g}</g>'

def kelp(x, y, h=420):
    return part("tilt", f'<path d="M{x} {y} q-30 -{h / 4} 0 -{h / 2} q30 -{h / 4} 0 -{h / 2}" fill="none" stroke="#5a8a2a" stroke-width="18"/>'
                + "".join(f'<ellipse cx="{x + (14 if k % 2 else -14)}" cy="{y - k * 60 - 40}" rx="26" ry="12" fill="#7fb83a" {O4} transform="rotate({30 if k % 2 else -30} {x} {y - k * 60 - 40})"/>' for k in range(int(h // 60))), "50% 100%")

def vines(xs):
    return part("tilt", "".join(f'<path d="M{x} -10 q20 120 -10 240" fill="none" stroke="#3f8f3a" stroke-width="10"/>' + "".join(f'<ellipse cx="{x + 8}" cy="{yy}" rx="14" ry="8" fill="#5bbf4a" {O4}/>' for yy in range(40, 220, 50)) for x in xs), "50% 0%")

def raindrops(n=18, seed=3):
    random.seed(seed)
    return part("bob", "".join(f'<path d="M{random.randint(20, 580)} {random.randint(20, 300)} l-6 18" stroke="#7cc7ff" stroke-width="6"/>' for _ in range(n)))

P = {}
# cover: a big globe ringed with a cactus, a fish, a mountain goat, an elephant, a toucan and an arctic fox
P["cover"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + globe(300, 300, 150)
    + cactus_tall(90, 200, .35) + littlefish(500, 130, .8, "#ff8a1f") + goat(110, 560, .35) + A.sitter(500, 580, .5, "elephant") + toucan(460, 300, .3, True) + arcticfox(300, 590, .5, sit=True))

# p3 desert: tall cacti, a lizard on a warm rock and a blazing sun over the dunes
P["p3"] = svg("#ffe7b0", f'<rect width="600" height="600" fill="#ffe7b0"/>' + sun(500, 100, 56, True) + f'<path d="M-10 380 Q200 320 400 370 Q520 340 610 380 V610 H-10 Z" fill="#f2c46a" {O}/>'
    + cactus_tall(120, 470, .7) + cactus_tall(480, 430, .45) + rock(330, 560, 1.6) + lizard(330, 500, .8))

# p4 ocean: kelp forest, a bright orange fish and a purple urchin on the sea floor
P["p4"] = svg("#5ab8f0", sea() + kelp(80, 600) + kelp(200, 620, 360) + kelp(520, 600) + seabed(540) + fish(330, 280, .8, "#ff7a1a", "#ffd23f")
    + urchin(420, 515, .7) + bubbles([(380, 160, 1), (400, 110, .7)]))

# p5 mountains: tall, steep peaks; a mountain goat balances on a ledge
P["p5"] = svg("#cfe6ff", f'<rect width="600" height="600" fill="#cfe6ff"/><path d="M-20 600 L180 90 L300 330 L420 60 L640 600 Z" fill="#8fa3c0" {O}/>'
    + f'<path d="M150 167 L180 90 L210 160 Q195 150 180 170 Q165 150 150 167 Z M390 137 L420 60 L452 130 Q436 120 420 140 Q404 120 390 137 Z" fill="#fff" {O4}/>'
    + f'<path d="M200 420 H380 L360 450 H220 Z" fill="#b8b0a6" {O}/>' + goat(290, 420, .55) + pine(60, 600, .6) + pine(540, 600, .6))

# p6 plains: flat golden grass to the horizon, an elephant and a lion resting under an acacia
P["p6"] = svg("#fff0c0", f'<rect width="600" height="600" fill="#fff0c0"/><rect y="380" width="600" height="220" fill="#d9c46a"/><path d="M0 380 H600" stroke="{K}" stroke-width="5"/>'
    + acacia(150, 400, .8) + A.sitter(420, 560, 1.0, "elephant") + A.sitter(150, 560, .7, "lion") + part("tilt", "".join(f'<path d="M{x} 600 l-6 -40 M{x + 8} 600 l4 -44" stroke="#b8a04a" stroke-width="6"/>' for x in range(10, 600, 50)), "50% 100%"))

# p7 rivers: a clear river winds between green banks; an otter floats and fish swim by
P["p7"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#9ad66a"/>' + f'<path d="M-10 250 Q200 200 300 300 T610 330 V520 Q400 500 300 470 T-10 470 Z" fill="#5ab8e6" {O}/>'
    + part("drift", '<path d="M100 330 q20 -10 40 0 M440 420 q20 -10 40 0" fill="none" stroke="#fff" stroke-width="6"/>') + otter(300, 370, .9)
    + fish(140, 420, .35, "#9aa3ad", "#dfe5ec") + fish(470, 360, .3, "#9aa3ad", "#dfe5ec", flip=True) + tree(80, 230, .5) + tree(530, 600, .6))

# p8 rainforest: hanging vines, raindrops, a toucan on a branch and a monkey peeking
P["p8"] = svg("#d6f5d0", f'<rect width="600" height="600" fill="#d6f5d0"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {O}/>' for x, y, r, c in ((60, 60, 120, "#3f9f4a"), (540, 40, 130, "#5bbf4a"), (300, -40, 140, "#4aaf4a")))
    + vines((150, 260, 420)) + f'<path d="M-10 360 L420 330" stroke="{K}" stroke-width="30"/><path d="M-10 360 L420 330" stroke="#8a5a33" stroke-width="18"/>'
    + toucan(300, 330, .55) + monkey(470, 590, .7) + raindrops() + f'<rect y="560" width="600" height="40" fill="#5a8a2a"/>')

# p9 tundra: a cold, treeless plain of snow and low moss; an arctic fox pads across
P["p9"] = svg("#e3f0ff", f'<rect width="600" height="600" fill="#e3f0ff"/><path d="M-20 360 L120 260 L240 340 L380 250 L620 360 Z" fill="#c7d3e3" {O}/>'
    + f'<rect y="360" width="600" height="240" fill="#f6f8fc"/><path d="M0 360 H600" stroke="{K}" stroke-width="5"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="40" ry="10" fill="#a8b88a" opacity=".6"/>' for x, y in ((80, 420), (300, 520), (500, 450)))
    + arcticfox(320, 520, 1.1) + part("twinkle", "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#fff" stroke="{K}" stroke-width="2"/>' for x, y in ((60, 80), (200, 160), (420, 90), (540, 200)))))

# p10 all around the world: the globe, with each habitat's animal around it
P["p10"] = svg("#fff6dc", f'<rect width="600" height="600" fill="#fff6dc"/>' + globe(300, 300, 130) + "".join(f'<circle cx="{x}" cy="{y}" r="70" fill="{c}" {O}/>' for x, y, c in ((90, 100, "#ffe7b0"), (510, 100, "#5ab8f0"), (90, 500, "#d6f5d0"), (510, 500, "#f6f8fc")))
    + lizard(90, 120, .45) + fish(510, 100, .35, "#ff7a1a", "#ffd23f") + toucan(90, 500, .3) + arcticfox(510, 540, .38, sit=True))

save("places-plants-and-animals-live", P)
