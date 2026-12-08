"""Animals Can Move — new pictures for Picture books 3rd.
A camel walking over the dunes, a horse galloping across a meadow, a snake slithering through the
grass, a rabbit hopping over the carrots, a polar bear swimming between icebergs, a bird flying over
the hills, a caterpillar crawling along a leaf, and a pond quiz (frog, fish, butterfly).
Moving parts: legs swing, tails wag, wings flap, heads nod, waves drift, question marks twinkle."""
import common, math
from b3lib import *
import animals as A

old = borrow("make_pond.py", ["frog", "lily"]) | borrow("make_spring.py", ["butterfly"]) | borrow("make_shapes.py", ["ladybug"])

def meadow(bg, gy=420, gc="#8bd46a"):
    return f'<rect width="600" height="600" fill="{bg}"/>' + cloud(120, 90, .85) + cloud(470, 70, .7) + f'<path d="M-10 {gy} Q300 {gy-40} 610 {gy} V610 H-10 Z" fill="{gc}" {O}/>'

def speed(x, y, n=3, ln=70):
    return part("drift", "".join(f'<path d="M{x} {y+i*34} h{-ln + i*14}" stroke="{K}" stroke-width="7" opacity=".55"/>' for i in range(n)))

def carrot(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("tilt", f'<path d="M0 -40 l-20 -40 M0 -40 l0 -46 M0 -40 l20 -40" stroke="#3f8f3a" stroke-width="10"/>', "50% 100%")
            + f'<path d="M-24 -40 H24 L0 40 Z" fill="#ff8a1f" {O}/><path d="M-12 -20 h10 M4 0 h8" stroke="{K}" stroke-width="4"/></g>')

def question(x, y, s=1, c="#7c4dff"):
    return part("twinkle", f'<text x="{x}" y="{y}" text-anchor="middle" {FONT} font-size="{90*s:.0f}" fill="{c}" stroke="{K}" stroke-width="4">?</text>')

P = {}
# cover: a race — rabbit, tortoise and a bird
P["cover"] = svg("#e6f6ff", meadow("#e6f6ff", 380)
    + f'<path d="M-10 470 Q300 440 610 470" fill="none" stroke="#f6d68a" stroke-width="70"/>'
    + "".join(f'<path d="M{x} 400 V300" stroke="{K}" stroke-width="7"/><path d="M{x} 300 l50 16 l-50 16 Z" fill="{c}" {O4}/>' for x, c in ((500, "#ef4b3c"), (560, "#ffd23f")))
    + tortoise(130, 525, .7) + A.rabbit(400, 470, .75, pose="run") + speed(290, 420)
    + flyer(300, 190, .6, "#ffd23f", "#fff3b0", "#e0a800"))

# p3 the camel can walk
dunes = (f'<path d="M-10 400 Q150 330 300 390 T610 380 V610 H-10 Z" fill="#f2c97a" {O}/>'
         f'<path d="M-10 470 Q200 430 400 480 T610 470 V610 H-10 Z" fill="#e8b45a" {O}/>')
P["p3"] = svg("#fff1d6", f'<rect width="600" height="600" fill="#fff1d6"/>' + sun(90, 90, 44, face=True) + dunes
    + camel(230, 550, 1.05)
    + "".join(f'<ellipse cx="{x}" cy="{y}" rx="14" ry="7" fill="#c9923e"/>' for x, y in ((60, 560), (100, 540), (20, 530))))

# p4 the horse can run
P["p4"] = svg("#e8f7ff", meadow("#e8f7ff", 400) + bush(540, 410, .7) + bush(70, 400, .6, "#5bbf4a")
    + horse(270, 550, 1.05) + speed(90, 360, 3, 80)
    + "".join(flower(x, y, .55, c, 0) for x, y, c in ((60, 560, "#ff5fa2"), (520, 570, "#ffd23f"))))

# p5 the snake can slither
P["p5"] = svg("#f0fbe6", meadow("#f0fbe6", 300, "#9ccf5a")
    + "".join(f'<path d="M{x} {y} l-8 -26 M{x} {y} l0 -30 M{x} {y} l8 -26" stroke="#3f8f3a" stroke-width="5"/>' for x, y in ((60, 360), (520, 340), (140, 560), (460, 580), (300, 330)))
    + f'<path d="M30 520 Q120 470 200 520" fill="none" stroke="#7fae4a" stroke-width="8" stroke-dasharray="4 16"/>'
    + snake(330, 460, 1.2, "#ff9f1c", "#ef4b3c") + flower(530, 540, .6, "#7c4dff") + flower(90, 430, .6, "#fff"))

# p6 the rabbit can hop
rows = "".join(carrot(x, 520, .6) for x in (110, 230, 350, 470))
P["p6"] = svg("#fdf2ff", meadow("#fdf2ff", 400)
    + f'<rect x="40" y="480" width="520" height="80" rx="30" fill="#9b6a3c" {O}/>' + rows
    + f'<path d="M90 470 Q300 160 520 420" fill="none" stroke="{K}" stroke-width="5" stroke-dasharray="14 14" opacity=".45"/>'
    + A.rabbit(300, 330, .9, pose="run"))

# p7 the polar bear can swim
P["p7"] = svg("#e3f4ff", f'<rect width="600" height="600" fill="#e3f4ff"/>' + cloud(470, 90, .8)
    + iceberg(110, 330, 1.4) + iceberg(500, 330, 1.0)
    + waves(330, "#4fb3ea", "#bfe6ff") + polarbear(300, 450, 1.15)
    + part("drift", "".join(f'<path d="M{x} 470 q20 -14 40 0" fill="none" stroke="#fff" stroke-width="7"/>' for x in (130, 420))))

# p8 the bird can fly
P["p8"] = svg("#dff1ff", f'<rect width="600" height="600" fill="#dff1ff"/>' + sun(500, 90, 40) + cloud(120, 120, 1.0) + part("drift", cloud(420, 260, .8))
    + hills(500) + tree(520, 560, .55) + flyer(260, 360, 1.15, "#7c4dff", "#e2d4ff", "#5a2fd0") + speed(110, 330, 3, 70))

# p9 the bug can crawl
leaf = (f'<path d="M30 520 Q120 260 560 300 Q470 560 30 520 Z" fill="#6cc04a" {O}/>'
        f'<path d="M40 515 Q300 400 550 305" fill="none" stroke="#3f8f3a" stroke-width="8"/>'
        + "".join(f'<path d="M{x} {y} q30 -40 60 -50" fill="none" stroke="#3f8f3a" stroke-width="5"/>' for x, y in ((150, 470), (260, 425), (370, 380))))
P["p9"] = svg("#fff9e0", f'<rect width="600" height="600" fill="#fff9e0"/>' + sun(90, 90, 36) + leaf
    + caterpillar(330, 430, 1.1) + old["ladybug"](480, 160, .7) + f'<path d="M400 140 q-60 30 -120 10" fill="none" stroke="{K}" stroke-width="5" stroke-dasharray="10 12" opacity=".4"/>')

# p10 how can these animals move? a frog, a fish and a butterfly at the pond
P["p10"] = svg("#e6f7ef", f'<rect width="600" height="600" fill="#e6f7ef"/>' + cloud(110, 80, .8)
    + f'<path d="M-10 330 Q300 300 610 330 V380 H-10 Z" fill="#8bd46a" {O}/><rect x="-10" y="370" width="620" height="240" fill="#5ac8f5" {O}/>'
    + fish(200, 500, .9, "#ff7a1a", "#ffd23f", scales=False) + old["lily"](440, 420, 1.0)
    + part("bob", old["frog"](440, 300, .9)) + f'<path d="M440 400 Q450 350 440 320" fill="none" stroke="{K}" stroke-width="5" stroke-dasharray="8 10" opacity=".5"/>'
    + old["butterfly"](170, 200, 2.0, "#ff5fa2")
    + question(300, 160, 1) + question(540, 200, .8, "#ef4b3c") + question(330, 520, .7, "#ff9f1c"))

save("animals-can-move", P)
