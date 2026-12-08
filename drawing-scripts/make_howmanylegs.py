"""How Many Legs? — new pictures for Picture books 3rd.
A counting book about legs, with a number badge on each page: a parade of animals, two legs (hen,
penguin, owl), four legs (cow, dog, tortoise), six legs (ladybug, bee, ant, beetle), eight legs
(spider, octopus), ten legs (a crab), many legs (a centipede), and no legs at all (fish, snake, worm).
Moving parts: legs wiggle, eyes blink, wings flap, tentacles sway, the badge twinkles."""
import common, math
from b3lib import *
import animals as A

old = borrow("make_hotcold.py", ["penguin"]) | borrow("make_birdcolors.py", ["owl"]) | borrow("make_shapes.py", ["ladybug"]) | borrow("make_pond.py", ["worm"])

def badge(n, x=525, y=75):
    fs = 56 if len(str(n)) < 3 else 34
    return part("twinkle", f'<circle cx="{x}" cy="{y}" r="48" fill="#ffd23f" stroke="{K}" stroke-width="6"/>'
                f'<text x="{x}" y="{y+fs*.35:.0f}" text-anchor="middle" {FONT} font-size="{fs}" fill="{K}">{n}</text>')

def ground(bg, gy=420, gc="#8bd46a"):
    return f'<rect width="600" height="600" fill="{bg}"/>' + cloud(110, 80, .8) + f'<path d="M-10 {gy} Q300 {gy-40} 610 {gy} V610 H-10 Z" fill="{gc}" {O}/>'

def ant(x, y, s=1, c="#3b2a22"):
    legs = ("".join(f'<path d="M{lx} -30 q{-10} 20 {-26 + i * 26} 34" fill="none" stroke="{K}" stroke-width="6"/>' for i, lx in enumerate((-20, 0, 20)))
            + "".join(f'<path d="M{lx} -34 q{6} 18 {-14 + i * 26} 30" fill="none" stroke="#6b5a50" stroke-width="5"/>' for i, lx in enumerate((-16, 4, 24))))
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("wag", legs, "50% 0%")
            + f'<ellipse cx="-50" cy="-36" rx="34" ry="24" fill="{c}" {O4}/><ellipse cx="0" cy="-36" rx="20" ry="16" fill="{c}" {O4}/><circle cx="40" cy="-44" r="22" fill="{c}" {O4}/>'
            + f'<path d="M48 -62 q10 -30 30 -30 M36 -64 q0 -30 16 -38" fill="none" stroke="{K}" stroke-width="4"/>'
            + part("blink", f'<circle cx="48" cy="-48" r="5" fill="#fff"/>') + '</g>')

def spider(x, y, s=1, c="#7c4dff"):
    legs = "".join(f'<path d="M0 0 Q{sx*60} {-50+i*28} {sx*110} {-20+i*34}" fill="none" stroke="{K}" stroke-width="8"/>' for sx in (-1, 1) for i in range(4))
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("wag", legs, "50% 50%")
            + f'<ellipse cx="0" cy="14" rx="44" ry="40" fill="{c}" {O}/><circle cx="0" cy="-34" r="28" fill="{c}" {O}/>'
            + part("blink", f'<circle cx="-10" cy="-38" r="8" fill="#fff" {O4}/><circle cx="10" cy="-38" r="8" fill="#fff" {O4}/><circle cx="-10" cy="-37" r="3" fill="{K}"/><circle cx="10" cy="-37" r="3" fill="{K}"/>')
            + f'<path d="M-8 -20 q8 6 16 0" fill="none" stroke="{K}" stroke-width="3"/></g>')

def octopus(x, y, s=1, c="#ff7a9a"):
    arms = "".join(part("wag", f'<path d="M{-56+i*16} 20 q{-10+i*3} 60 {-30+i*9} 90 q-10 14 6 18" fill="none" stroke="{K}" stroke-width="22"/><path d="M{-56+i*16} 20 q{-10+i*3} 60 {-30+i*9} 90 q-10 14 6 18" fill="none" stroke="{c}" stroke-width="12"/>', "50% 0%") for i in range(8))
    return (f'<g transform="translate({x} {y}) scale({s})">' + arms + f'<path d="M-70 30 Q-80 -110 0 -110 Q80 -110 70 30 Z" fill="{c}" {O}/>'
            + part("blink", f'<circle cx="-24" cy="-30" r="12" fill="#fff" {O4}/><circle cx="24" cy="-30" r="12" fill="#fff" {O4}/><circle cx="-22" cy="-28" r="5" fill="{K}"/><circle cx="26" cy="-28" r="5" fill="{K}"/>')
            + f'<path d="M-14 0 q14 12 28 0" fill="none" stroke="{K}" stroke-width="4"/></g>')

def crab10(x, y, s=1, c="#ef4b3c"):
    legs = "".join(f'<path d="M{sx*50} {-10+i*14} q{sx*40} -10 {sx*66} {20+i*6}" fill="none" stroke="{K}" stroke-width="10"/><path d="M{sx*50} {-10+i*14} q{sx*40} -10 {sx*66} {20+i*6}" fill="none" stroke="{c}" stroke-width="4"/>' for sx in (-1, 1) for i in range(4))
    claws = "".join(f'<path d="M{sx*40} -40 Q{sx*80} -90 {sx*110} -90" fill="none" stroke="{K}" stroke-width="16"/><path d="M{sx*40} -40 Q{sx*80} -90 {sx*110} -90" fill="none" stroke="{c}" stroke-width="8"/>'
                    f'<path d="M{sx*96} -110 Q{sx*150} -120 {sx*140} -80 Q{sx*120} -90 {sx*114} -84 Q{sx*130} -60 {sx*100} -70 Z" fill="{c}" {O4}/>' for sx in (-1, 1))
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("wag", legs, "50% 0%") + part("tilt", claws, "50% 100%")
            + f'<ellipse cx="0" cy="0" rx="74" ry="48" fill="{c}" {O}/><path d="M-20 -46 v-26 M20 -46 v-26" stroke="{K}" stroke-width="5"/>'
            + part("blink", f'<circle cx="-20" cy="-76" r="10" fill="#fff" {O4}/><circle cx="20" cy="-76" r="10" fill="#fff" {O4}/><circle cx="-20" cy="-75" r="4" fill="{K}"/><circle cx="20" cy="-75" r="4" fill="{K}"/>')
            + f'<path d="M-20 10 q20 14 40 0" fill="none" stroke="{K}" stroke-width="4"/></g>')

def centipede(x, y, s=1, c="#ff9f1c", c2="#ef4b3c", n=12):
    pts = [(-i * 38, 20 * math.sin(i * .7)) for i in range(n)]
    legs = "".join(f'<path d="M{px} {py} l-8 34 M{px} {py} l8 34" stroke="{K}" stroke-width="5"/>' for px, py in pts[1:])
    body = "".join(f'<circle cx="{px}" cy="{py:.0f}" r="24" fill="{c if i % 2 else c2}" {O4}/>' for i, (px, py) in reversed(list(enumerate(pts))))
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("wag", legs, "50% 0%") + body
            + f'<path d="M6 -20 q12 -30 30 -36 M-6 -22 q0 -34 14 -44" fill="none" stroke="{K}" stroke-width="4"/>'
            + part("blink", f'<circle cx="8" cy="-6" r="5" fill="{K}"/>') + '</g>')

P = {}
# cover: a big question mark with animals that have 2, 4, 6 and 8 legs
P["cover"] = svg("#eaf6ff", ground("#eaf6ff", 430)
    + part("twinkle", f'<text x="300" y="330" text-anchor="middle" {FONT} font-size="260" fill="#7c4dff" stroke="{K}" stroke-width="8">?</text>')
    + hen(110, 560, .8) + A.critter(470, 580, .6, "dog") + ant(290, 560, .9) + spider(470, 160, .65))

# p3 many animals have legs: a parade
P["p3"] = svg("#fff6dc", ground("#fff6dc", 420) + sun(510, 80, 36)
    + A.baby(150, 520, .75, "cow") + hen(330, 520, .7) + ant(450, 520, .6) + crab10(530, 560, .45) + beetle(250, 560, .35, "#2f9be1", 90))

# p4 two legs
P["p4"] = svg("#e8f7ff", ground("#e8f7ff", 430) + badge(2)
    + f'<path d="M420 230 H610" stroke="{K}" stroke-width="26"/><path d="M420 230 H610" stroke="#9a6235" stroke-width="14"/>' + old["owl"](500, 220, .6)
    + hen(140, 560, 1.0) + old["penguin"](340, 560, 1.2))

# p5 four legs
P["p5"] = svg("#f0fbe6", ground("#f0fbe6", 400) + badge(4)
    + A.baby(160, 500, .85, "cow") + A.critter(430, 560, .75, "dog") + tortoise(250, 580, .55))

# p6 six legs
P["p6"] = svg("#fffbe0", ground("#fffbe0", 440, "#9ccf5a") + badge(6)
    + f'<path d="M40 420 Q200 240 420 320 Q300 460 40 420 Z" fill="#6cc04a" {O}/>'
    + old["ladybug"](180, 340, .7) + ant(220, 560, 1.0) + beetle(470, 500, .7, "#2f9be1", 20) + flower(330, 440, .7, "#ff5fa2"))

# p7 eight legs
web = "".join(f'<path d="M0 0 L{math.cos(a)*230:.0f} {math.sin(a)*230:.0f}" stroke="#c9d1d9" stroke-width="3"/>' for a in [i * math.pi / 10 for i in range(6)])
P["p7"] = svg("#e9e4ff", f'<rect width="600" height="600" fill="#e9e4ff"/>' + f'<g>{web}</g>' + badge(8)
    + f'<path d="M150 0 V140" stroke="{K}" stroke-width="3"/>' + part("bob", spider(150, 200, 1.0), "50% 0%")
    + f'<rect x="-10" y="380" width="620" height="230" fill="#5ac8f5" {O}/>' + octopus(400, 430, .95)
    + part("bob", "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#dff6ff" {O4}/>' for x, y in ((520, 420), (540, 390), (300, 460)))))

# p8 ten legs: a crab on the beach
P["p8"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + sun(90, 80, 40, face=True) + badge(10)
    + f'<rect x="-10" y="230" width="620" height="110" fill="#5ac8f5" {O}/><path d="M-10 330 Q300 300 610 330 V610 H-10 Z" fill="#f6d68a" {O}/>'
    + crab10(300, 470, 1.6) + clam(90, 560, .5, "#ffb3c1"))

# p9 many legs: a centipede crawls along a log
P["p9"] = svg("#f3ead6", f'<rect width="600" height="600" fill="#f3ead6"/>' + badge("many", 515, 75)
    + f'<rect x="-10" y="430" width="620" height="180" fill="#9b6a3c" {O}/>'
    + f'<rect x="20" y="330" width="560" height="90" rx="45" fill="#a0683a" {O}/><ellipse cx="560" cy="375" rx="26" ry="45" fill="#d9a86c" {O}/>'
    + centipede(470, 310, 1.0) + caterpillar(250, 560, .8))

# p10 how many legs? a fish, a snake and a worm (none at all!)
P["p10"] = svg("#e6f7ef", f'<rect width="600" height="600" fill="#e6f7ef"/>' + cloud(110, 80, .8)
    + f'<path d="M-10 300 Q300 270 610 300 V340 H-10 Z" fill="#8bd46a" {O}/>'
    + snake(320, 250, .8, "#3fbf7f", "#ffd23f") + badge("?", 80, 200)
    + f'<rect x="-10" y="330" width="620" height="280" fill="#5ac8f5" {O}/>' + fish(220, 470, .9, "#ff7a1a", "#ffd23f") + badge("?", 400, 430)
    + f'<path d="M360 610 Q460 520 610 540 V610 Z" fill="#9b6a3c" {O}/>' + old["worm"](500, 590, .9) + badge("?", 545, 220))

save("how-many-legs", P)
