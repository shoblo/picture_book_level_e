"""Animal Coverings — new pictures for Picture books 3rd.
Scales (lizard on a rock above a fish pond), feathers (hen, owl and a bluebird), shells (beach:
hermit crab, clam, snail), spines (hedgehog + puffer fish in a bowl), armor (armadillo + beetles),
fur (cat, lamb, rabbit), hair (three kids, windy day), skin (elephant, pig in mud, frog).
Moving parts: tails wag, eyes blink, wings flap, feathers drift, spines twinkle, bubbles rise."""
import common, math
from b3lib import *
import animals as A, kids as KD

old = borrow("make_hotcold.py", ["lizard"]) | borrow("make_opposites.py", ["snail"]) | borrow("make_birdcolors.py", ["owl"]) | borrow("make_pond.py", ["frog", "lily"])

def feather(x, y, rot=0, c="#ff9f1c"):
    return part("drift", f'<g transform="translate({x} {y}) rotate({rot})"><path d="M0 40 Q-24 0 0 -44 Q24 0 0 40 Z" fill="{c}" {O4}/><path d="M0 52 V-40" stroke="{K}" stroke-width="4"/></g>')

def sky_grass(bg, gy=430, gc="#8bd46a"):
    return f'<rect width="600" height="600" fill="{bg}"/>' + cloud(130, 90, .9) + cloud(470, 130, .7) + f'<path d="M-10 {gy} Q300 {gy-40} 610 {gy} V610 H-10 Z" fill="{gc}" {O}/>'

def sand(bg="#dff3ff"):
    return (f'<rect width="600" height="600" fill="{bg}"/>' + sun(510, 90, 40, face=True)
            + f'<rect x="-10" y="230" width="620" height="140" fill="#5ac8f5" {O}/>'
            + part("drift", "".join(f'<path d="M{x} {y} q20 -12 40 0 t40 0" fill="none" stroke="#fff" stroke-width="6"/>' for x, y in ((60, 280), (330, 300), (200, 330))))
            + f'<path d="M-10 360 Q300 320 610 360 V610 H-10 Z" fill="#f6d68a" {O}/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#d9b25e"/>' for x, y in ((80, 440), (300, 560), (520, 430), (240, 410), (560, 560))))

P = {}
# cover: a line-up of coverings on a sunny hill
P["cover"] = svg("#dff3ff", sky_grass("#dff3ff", 400) + sun(90, 90, 38, face=True)
    + flyer(470, 190, .7, "#2f9be1", "#cfeaff", "#1d6fb0")
    + tortoise(170, 470, .95) + hedgehog(440, 520, .95, flip=True)
    + feather(300, 140, 20, "#ff5fa2"))

# p3 scales: lizard sunning on a rock, a fish below in the pond
P["p3"] = svg("#fff6dc", f'<rect width="600" height="600" fill="#fff6dc"/>' + sun(500, 80, 38)
    + f'<path d="M-10 250 Q300 210 610 250 V330 H-10 Z" fill="#8bd46a" {O}/>'
    + rock(190, 290, 1.5, "#c9b8a2") + old["lizard"](230, 196, 1.2)
    + f'<rect x="-10" y="320" width="620" height="290" fill="#5ac8f5" {O}/>'
    + fish(330, 470, 1.25, "#3fbf7f", "#c8f0a0")
    + part("bob", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#dff6ff" {O4}/>' for x, y, r in ((470, 400, 12), (500, 360, 8), (120, 520, 10))))
    + "".join(f'<path d="M{x} 610 Q{x-10} 560 {x+6} 510" fill="none" stroke="#3f8f3a" stroke-width="10"/>' for x in (60, 90, 550)))

# p4 feathers: hen on the ground, owl in the tree, bluebird flying
P["p4"] = svg("#e8f7ff", sky_grass("#e8f7ff", 450)
    + f'<path d="M600 140 H380" stroke="{K}" stroke-width="30"/><path d="M600 140 H380" stroke="#9a6235" stroke-width="18"/>'
    + old["owl"](470, 140, .75)
    + flyer(170, 210, .65, "#2f9be1", "#cfeaff", "#1d6fb0")
    + hen(250, 530, 1.3)
    + feather(420, 330, -30, "#ffd23f") + feather(110, 380, 25, "#2f9be1") + feather(540, 400, 10, "#ef4b3c"))

# p5 shells: beach with a hermit crab, a clam and a snail
P["p5"] = svg("#dff3ff", sand() + hermit(150, 490, 1.05) + clam(470, 470, 1.0) + old["snail"](330, 580, .5)
    + "".join(f'<path transform="translate({x} {y})" d="M-20 0 Q0 -30 20 0 Z" fill="#ffb3c1" {O4}/>' for x, y in ((300, 430), (90, 590))))

# p6 spines: a hedgehog in the leaves, a puffer fish in its bowl on a stump
leaves = "".join(f'<ellipse cx="{x}" cy="{y}" rx="22" ry="11" transform="rotate({r} {x} {y})" fill="{c}" {O4}/>' for x, y, r, c in ((60, 540, 20, "#ff9f1c"), (180, 575, -30, "#ef4b3c"), (330, 560, 10, "#ffd23f"), (90, 470, -10, "#ef4b3c")))
P["p6"] = svg("#fff1d6", sky_grass("#fff1d6", 440, "#9ccf5a") + leaves
    + f'<rect x="390" y="420" width="140" height="110" rx="12" fill="#9a6235" {O}/><ellipse cx="460" cy="420" rx="70" ry="18" fill="#d9a86c" {O}/>'
    + f'<circle cx="460" cy="330" r="96" fill="#bfeaff" fill-opacity=".8" {O}/><path d="M380 290 H540" stroke="#5ac8f5" stroke-width="6"/>'
    + puffer(460, 340, .7) + hedgehog(200, 500, 1.3))

# p7 armor: an armadillo walking in the dry grass, beetles on a log
P["p7"] = svg("#fff3e0", f'<rect width="600" height="600" fill="#fff3e0"/>' + sun(90, 90, 40)
    + f'<path d="M-10 380 Q300 340 610 380 V610 H-10 Z" fill="#e8c77a" {O}/>'
    + "".join(f'<path d="M{x} 400 l-8 -30 M{x} 400 l0 -36 M{x} 400 l8 -30" stroke="#b5922e" stroke-width="5"/>' for x in (40, 560, 120))
    + f'<rect x="330" y="200" width="260" height="70" rx="35" fill="#a0683a" {O}/><ellipse cx="580" cy="235" rx="20" ry="35" fill="#d9a86c" {O}/>'
    + beetle(400, 190, .55, "#3fbf7f", 70) + beetle(510, 196, .5, "#7c4dff", 100)
    + armadillo(230, 510, 1.15))

# p8 fur: a cat, a lamb and a rabbit on the lawn
P["p8"] = svg("#eaf8e4", sky_grass("#eaf8e4", 380, "#9ccf5a")
    + A.baby(150, 500, .9, "lamb") + A.rabbit(330, 560, .6, pose="sit", fluffy=True) + A.critter(490, 560, .85, "cat", A.KITTENS[1]))

# p9 hair: three kids on a windy day
skins = ("#f3cfa8", "#c98a5a", "#8a5a3a")
P["p9"] = svg("#e6f0ff", f'<rect width="600" height="600" fill="#e6f0ff"/>' + cloud(110, 90, .9) + cloud(470, 70, .8)
    + part("drift", "".join(f'<path d="M{x} {y} q40 -16 80 0" fill="none" stroke="#fff" stroke-width="8"/>' for x, y in ((40, 200), (460, 230), (250, 150))))
    + KD.kid(KD.P(style="long", hair="#d9a43a", shirt="#ef4b3c"), skins[0], "happy", 120, 400, .75)
    + KD.kid(KD.P(style="messy", hair="#2b2118", shirt="#3fae49"), skins[2], "excited", 480, 400, .75)
    + KD.kid(KD.P(style="braids", hair="#5a2f1b", shirt="#9b6bff", bow="#ffd23f"), skins[1], "smile", 300, 470, .8))

# p10 skin: an elephant, a pig in the mud, a frog on a lily pad
P["p10"] = svg("#fdf0ff", sky_grass("#fdf0ff", 400)
    + A.sitter(485, 440, .7, "elephant")
    + f'<ellipse cx="190" cy="520" rx="170" ry="50" fill="#9b6a3c" {O}/>' + A.baby(180, 540, .85, "pig")
    + f'<ellipse cx="470" cy="545" rx="110" ry="30" fill="#5ac8f5" {O}/>' + old["lily"](470, 545, .9) + old["frog"](470, 551, .7))

save("animal-coverings", P)
