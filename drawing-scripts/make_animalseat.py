"""What Animals Eat — new pictures for Picture books 4th.
A cow munches grass, birds crunch seeds, a panda (a recoloured animals.sitter bear) munches bamboo leaves,
a frog (make_on.py) zaps a bug, a monkey (sitter ape) slurps a mango, a seal gulps a fish — and a goat
(animals.baby kid) eats everything, even Leo's sock, shoe and book.
Moving parts: eyes blink, tails wag, the frog's tongue and bug bob, seeds and the fish bob."""
from b4lib import *

_f = borrow("make_on.py", ["frog", "limb"])
frog = _f["frog"]

def field(sky="#dff3ff", gy=430, gc="#8bd46a"):
    return yard(sky, gy, gc)

def panda(x, y, s=1):
    g = A.sitter(0, 0, 1, "bear")
    g = A.recolor(g, [("#8a5a33", "#ffffff"), ("#c48a5a", "#f2f2f2"), ("#5e3a1f", "#2b2b2b")])
    # panda markings: black ears, and black patches slipped in under the (blinking) eyes
    for ex in (-58, 58):
        g = g.replace(f'<circle cx="{ex}" cy="-284" r="26" fill="#ffffff"', f'<circle cx="{ex}" cy="-284" r="26" fill="#2b2b2b"')
    eyes_at = g.index('<g class="blink"')
    patches = '<ellipse cx="-26" cy="-242" rx="20" ry="24" fill="#2b2b2b" transform="rotate(-25 -26 -242)"/><ellipse cx="26" cy="-242" rx="20" ry="24" fill="#2b2b2b" transform="rotate(25 26 -242)"/>'
    g = g[:eyes_at] + patches + g[eyes_at:]
    g = g.replace('<circle cx="-24" cy="-244" r="9" fill="#2b2118"/><circle cx="24" cy="-244" r="9" fill="#2b2118"/>', '<circle cx="-24" cy="-244" r="9" fill="#ffffff"/><circle cx="24" cy="-244" r="9" fill="#ffffff"/><circle cx="-24" cy="-244" r="5" fill="#2b2118"/><circle cx="24" cy="-244" r="5" fill="#2b2118"/>')
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'

def bamboo(x, y, h=420):
    leaves = "".join(f'<path d="M{x} {y-h*k:.0f} q40 -30 70 -10 q-30 20 -70 10 Z" fill="#6cc04a" {O4}/>' for k in (.4, .6, .8))
    return f'<rect x="{x-10}" y="{y-h}" width="20" height="{h}" fill="#9ccf5a" {O4}/>' + "".join(f'<path d="M{x-10} {y-h*k:.0f} h20" stroke="{K}" stroke-width="4"/>' for k in (.25, .5, .75)) + leaves

def seal(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-200 0 Q-190 -60 -80 -80 Q20 -100 80 -170 Q120 -200 150 -170 Q170 -130 120 -60 Q80 0 -40 0 Z" fill="#8f9aa8" {O}/>'
            + part("wag", f'<path d="M-200 0 L-260 -40 L-250 20 Z" fill="#7d8896" {O4}/>', "100% 50%")
            + f'<path d="M20 -40 L60 20 L-10 0 Z" fill="#7d8896" {O4}/>' + part("blink", f'<circle cx="120" cy="-160" r="8" fill="{K}"/>')
            + f'<ellipse cx="150" cy="-140" rx="10" ry="7" fill="{K}"/><path d="M140 -130 l40 10 M140 -126 l40 20" stroke="{K}" stroke-width="2"/></g>')

def goat(x, y, s=1, flip=False):
    return A.baby(x, y, s, "kid", flip)

def sock(x, y, s=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-20 -60 H20 V10 Q20 30 50 30 V50 H-10 Q-20 50 -20 30 Z" fill="#ff5fa2" {O}/><path d="M-20 -48 H20" stroke="#fff" stroke-width="8"/></g>'

P = {}
# cover: a goat, a cow and a panda each with something to eat
P["cover"] = svg("#dff3ff", field() + bamboo(500, 560, 360) + panda(480, 580, .45) + A.baby(170, 580, .55, "cow") + goat(330, 590, .45, True)
    + sock(275, 520, .6, -30))

# p3 Cows like to eat grass. Munch, munch.
tufts = "".join(f'<path d="M{tx} 560 l-10 -30 l10 14 l6 -34 l6 34 l10 -14 l-10 30 Z" fill="#5bbf4a" {O4}/>' for tx in (420, 470, 520, 120))
P["p3"] = svg("#dff3ff", field() + tufts + A.baby(300, 580, .95, "cow") + text(480, 220, "munch", 46, "#3f8f3a"))

# p4 Birds like to eat seeds. Crunch, crunch.
seeds = part("bob", "".join(f'<ellipse cx="{sx}" cy="{sy}" rx="7" ry="4" fill="#c9a24a" {O4}/>' for sx, sy in ((250, 560), (290, 570), (330, 555), (370, 572), (410, 560), (300, 540))))
P["p4"] = svg("#e8f7ff", field("#e8f7ff") + seeds + birdie(200, 560, .9, "#ffd23f", "#fff6b0") + birdie(450, 560, .9, "#ef6f4c", "#ffd9c9", True) + text(320, 220, "crunch", 46, "#c98a3a"))

# p5 Pandas like to eat leaves. Munch, munch.
P["p5"] = svg("#e6f7e0", field("#e6f7e0") + bamboo(110, 600, 460) + bamboo(500, 600, 420) + panda(300, 590, .8)
    + f'<path d="M305 425 q40 -30 70 -10 q-30 20 -70 10 Z" fill="#6cc04a" {O4}/>')

# p6 Frogs like to eat bugs. Zap, zap.  The frog's tongue shoots out to a fly
tongue = part("wag", f'<path d="M330 400 Q420 330 480 300" fill="none" stroke="#ff6f91" stroke-width="12"/>', "0% 100%")
bug = part("bob", f'<g transform="translate(490 290)"><ellipse rx="14" ry="10" fill="#3d4450" {O4}/><ellipse cx="-6" cy="-12" rx="8" ry="12" fill="#dff4ff" {O4}/><ellipse cx="8" cy="-12" rx="8" ry="12" fill="#dff4ff" {O4}/></g>')
P["p6"] = svg("#dff3ff", field("#dff3ff", 450) + f'<ellipse cx="300" cy="540" rx="200" ry="50" fill="#5ac8f5" {O}/>' + frog(280, 530, 1.0) + tongue + bug + text(470, 180, "zap!", 56, "#3f8f3a"))

# p7 Monkeys like to eat fruit. Slurp, slurp.  A monkey on a branch with a mango
branch = f'<path d="M-10 480 Q300 450 610 490" fill="none" stroke="{K}" stroke-width="40"/><path d="M-10 480 Q300 450 610 490" fill="none" stroke="#8a5a33" stroke-width="28"/>'
P["p7"] = svg("#e6f7e0", f'<rect width="600" height="600" fill="#e6f7e0"/>' + tree(520, 620, 1.3) + branch + A.sitter(290, 470, .7, "ape") + part("bob", B3.banana(340, 330, .5, -20)))

# p8 Seals like to eat fish. Gulp, gulp.
fishy = part("bob", fish(470, 200, .5, "#ff9f1c", "#ffd23f"))
P["p8"] = svg("#cfeeff", f'<rect width="600" height="600" fill="#cfeeff"/>' + f'<rect y="420" width="600" height="180" fill="#5ac8f5"/>' + f'<path d="M60 430 H520 L540 470 H40 Z" fill="#eef4fa" {O}/>' + seal(280, 440, 1.0) + fishy)

# p9 Goats like to eat everything. Hey, stop! That's my sock.  Leo pulls one end, the goat chews the other
P["p9"] = svg("#e6f7e0", field("#e6f7e0") + goat(380, 590, .9, True) + sock(270, 430, .8, -80) + kid("leo", 140, 590, .48, "mad", wave=True))

# p10 Hey, stop! That's my shoe. Hey, stop! That's my book.
book = f'<g transform="translate(250 470) rotate(-20)"><rect x="-50" y="-40" width="100" height="80" rx="6" fill="#ef4b3c" {O}/><rect x="-40" y="-30" width="80" height="60" fill="#fff" {O4}/></g>'
P["p10"] = svg("#fff4d6", field("#fff4d6") + goat(390, 590, .9, True) + sneaker(260, 420, .6, "#2f9be1", -20) + book + kid("leo", 120, 590, .48, "scared", wave="both"))

save("what-animals-eat", P)
