"""Country Animals — new pictures for Picture books 6th.
Out past the city: a family walks a country lane, a deer nibbles twigs, a robin feeds chicks, a squirrel
nibbles a nut, geese and ducks paddle on the lake, a raccoon washes an apple in the stream, a fox races
through the field, a cow grazes, a mouse climbs a wheat stalk, and Leo searches with binoculars.
Moving parts: eyes blink, tails wag, wings flap, grass and wheat sway (tilt), water drifts."""
from b6lib import *

F = borrow6("make_forest.py", ["squirrel"])
F.update(borrow6("make_opposites.py", ["mouse"]))
squirrel, mouse = F["squirrel"], F["mouse"]

def country(sky="#e3f4ff", gy=420, gc="#a8dc6a"):
    return f'<rect width="600" height="600" fill="{sky}"/>' + hills(gy - 50, "#c6e98e", "#a8dc6a") + f'<path d="M-10 {gy} Q300 {gy - 24} 610 {gy} V610 H-10 Z" fill="{gc}" {O}/>'

def railfence(y, c="#c98a4b"):
    return "".join(f'<rect x="{x}" y="{y - 100}" width="18" height="110" fill="{c}" {O4}/>' for x in range(20, 600, 110)) + f'<path d="M-10 {y - 80} H610 M-10 {y - 40} H610" stroke="{K}" stroke-width="16"/><path d="M-10 {y - 80} H610 M-10 {y - 40} H610" stroke="{c}" stroke-width="8"/>'

def robin(x, y, s=.5, flip=False, flapping=False):
    return A.bird(x, y, s, "#8a6a52", "#ff8a4a", "#6a4a2a", beak="#ffd23f", flip=flip, flapping=flapping)

def wheat(x, y, h=300, rot=0):
    ears = "".join(f'<ellipse cx="{(-12 if k % 2 else 12)}" cy="{-h + 20 + k * 22}" rx="12" ry="20" fill="#f2c46a" {O4} transform="rotate({(-25 if k % 2 else 25)} {(-12 if k % 2 else 12)} {-h + 20 + k * 22})"/>' for k in range(7))
    return f'<g transform="translate({x} {y}) rotate({rot})"><path d="M0 0 V{-h}" stroke="{K}" stroke-width="10"/><path d="M0 0 V{-h}" stroke="#d9a84a" stroke-width="5"/>{ears}</g>'

def nut(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="6" rx="18" ry="20" fill="#b5793f" {O4}/><path d="M-20 -4 Q0 -24 20 -4 Z" fill="#7a4a22" {O4}/></g>'

def binoculars():
    return f'<g transform="translate(0 -440)"><circle cx="-30" cy="0" r="30" fill="#3d4b5c" {O}/><circle cx="30" cy="0" r="30" fill="#3d4b5c" {O}/><circle cx="-30" cy="0" r="14" fill="#7cc7ff"/><circle cx="30" cy="0" r="14" fill="#7cc7ff"/></g>'

P = {}
# cover: a deer and a fox meet by the rail fence at the edge of the field
P["cover"] = svg("#e3f4ff", country() + sun(510, 90, 40, True) + railfence(470) + deer(210, 550, 1.0) + fox(470, 560, .9, sit=True) + robin(90, 380, .35))

# p3 people in the country: Mom and Jack walk a dirt lane past the rail fence, a cow and a robin nearby
P["p3"] = svg("#e3f4ff", country("#e3f4ff", 400) + f'<path d="M180 600 Q260 480 300 400 H340 Q360 480 460 600 Z" fill="#d9b47a"/>' + railfence(430)
    + A.baby(100, 470, .55, "cow") + person("mom", 290, 580, .55, wave=True) + person("jack", 400, 590, .45) + robin(520, 330, .3, True))

# p4 deer: a deer stretches up to nibble twigs from a low branch
P["p4"] = svg("#e9f7e0", country("#e9f7e0", 460) + f'<rect x="440" y="80" width="60" height="420" fill="#a0683a" {O}/>'
    + f'<path d="M450 290 Q380 300 300 330 M360 304 l-10 -40 M330 318 l-40 -20" fill="none" stroke="{K}" stroke-width="16"/><path d="M450 290 Q380 300 300 330 M360 304 l-10 -40 M330 318 l-40 -20" fill="none" stroke="#a0683a" stroke-width="8"/>'
    + part("tilt", "".join(f'<ellipse cx="{x}" cy="{y}" rx="16" ry="9" fill="#5bbf4a" {O4}/>' for x, y in ((350, 262), (290, 296), (300, 336), (380, 290))), "50% 50%")
    + f'<circle cx="470" cy="80" r="110" fill="#7fcf6a" {O}/>' + deer(130, 580, 1.15) + bush(540, 570, .9))

# p5 robins: a robin brings a worm to three hungry chicks in a nest on a branch
chicks = "".join(f'<g transform="translate({x} 330)"><circle r="28" fill="#c9a27a" {O4}/><path d="M-12 -18 L0 -52 L12 -18 Z" fill="#ffd23f" {O4}/>' + part("blink", '<circle cx="-12" cy="-6" r="5" fill="#2b2118"/><circle cx="12" cy="-6" r="5" fill="#2b2118"/>') + '</g>' for x in (230, 300, 370))
P["p5"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/><circle cx="90" cy="100" r="120" fill="#7fcf6a" {O}/><circle cx="520" cy="80" r="110" fill="#7fcf6a" {O}/>'
    + f'<path d="M-10 420 Q300 380 610 430" fill="none" stroke="{K}" stroke-width="42"/><path d="M-10 420 Q300 380 610 430" fill="none" stroke="#a0683a" stroke-width="30"/>'
    + chicks + f'<path d="M190 340 Q300 420 410 340 Q400 400 300 404 Q200 400 190 340 Z" fill="#b5793f" {O}/><path d="M200 360 L400 368 M210 384 L390 376" stroke="#7a4a22" stroke-width="5"/>'
    + robin(470, 280, .55, True, True) + worm(392, 250, .4))

# p6 squirrels: a squirrel sits on an oak branch nibbling a nut; acorns hang beside it
P["p6"] = svg("#fff1d6", f'<rect width="600" height="600" fill="#fff1d6"/><circle cx="300" cy="80" r="200" fill="#8fd06a" {O}/>'
    + f'<rect x="60" y="0" width="70" height="600" fill="#a0683a" {O}/><path d="M100 420 L600 380" stroke="{K}" stroke-width="50"/><path d="M100 420 L600 380" stroke="#a0683a" stroke-width="36"/>'
    + squirrel(330, 392, 1.1) + nut(270, 300, 1.2) + nut(470, 450, 1.0) + nut(520, 470, .9))

# p7 geese and ducks: on a blue lake two geese and a pair of ducks glide past the reeds
reeds = part("tilt", "".join(f'<path d="M{x} 600 V{y}" stroke="#5a8a3a" stroke-width="8"/><rect x="{x - 8}" y="{y - 40}" width="16" height="44" rx="8" fill="#8a5a33" {O4}/>' for x, y in ((40, 380), (70, 420), (560, 390), (530, 430))), "50% 100%")
P["p7"] = svg("#e3f4ff", country("#e3f4ff", 330) + f'<rect y="340" width="600" height="260" fill="#5ab8e6"/>' + part("drift", '<path d="M120 420 q20 -10 40 0 M420 560 q20 -10 40 0" fill="none" stroke="#fff" stroke-width="6"/>')
    + duck(170, 440, .9, c="#a8988a", head="#2b2b2b") + duck(330, 410, .7, c="#a8988a", head="#2b2b2b") + duck(330, 540, .8, True) + duck(470, 520, .7, True, c="#c9a27a", head="#a0683a") + reeds)

# p8 raccoons: by a stream, a raccoon rinses an apple between its paws
P["p8"] = svg("#e9f7e0", country("#e9f7e0", 380) + f'<path d="M-10 470 Q300 430 610 480 V610 H-10 Z" fill="#5ab8e6" {O}/>' + rock(470, 520, 1.4)
    + part("drift", '<path d="M60 540 q20 -10 40 0 M200 580 q20 -10 40 0" fill="none" stroke="#fff" stroke-width="6"/>')
    + biped(270, 540, .95, "raccoon", ((-40, -150), (40, -150)), "look", held=apple(0, -150, 26)) + part("bob", '<circle cx="220" cy="430" r="8" fill="#fff" stroke="#2b2118" stroke-width="2"/><circle cx="330" cy="410" r="6" fill="#fff" stroke="#2b2118" stroke-width="2"/>'))

# p9 foxes: two foxes race through the long grass of a summer field
P["p9"] = svg("#fff4d6", country("#fff4d6", 420, "#c9e07a") + fox(220, 500, 1.1) + fox(440, 560, .8)
    + part("tilt", "".join(f'<path d="M{x} 600 q-10 -50 6 -90" fill="none" stroke="#7fb83a" stroke-width="8"/>' for x in range(20, 600, 45)), "50% 100%"))

# p10 cows: a cow grazes in a field with a red barn far behind
P["p10"] = svg("#e3f4ff", country() + f'<path d="M430 330 V260 L470 220 L510 260 V330 Z" fill="#e0453a" {O4}/>' + A.baby(290, 560, 1.25, "cow")
    + part("tilt", "".join(f'<path d="M{x} 600 l-6 -30 M{x + 10} 600 v-36" stroke="#5fb34a" stroke-width="6"/>' for x in range(30, 600, 70)), "50% 100%"))

# p11 mice: a little mouse clings to a swaying wheat stalk under a blue sky
P["p11"] = svg("#cfe9ff", f'<rect width="600" height="600" fill="#cfe9ff"/>' + cloud(130, 120, .8) + cloud(480, 90, .6)
    + part("tilt", wheat(120, 640, 420, -6) + wheat(470, 640, 380, 8), "50% 100%") + wheat(300, 640, 300) + mouse(330, 420, 1.3)
    + f'<rect y="560" width="600" height="40" fill="#e8c46a"/>')

# p12 what animals do you see?  Leo peers through binoculars; a robin, a squirrel and a deer hide around the field
P["p12"] = svg("#e3f4ff", country("#e3f4ff", 440) + tree(500, 450, .7) + robin(470, 230, .3, True) + squirrel(430, 470, .4) + deer(110, 530, .45, True)
    + person("leo", 300, 590, .65, over=binoculars()) + text(510, 110, "?", 80, "#7c4dff", extra=f'stroke="{K}" stroke-width="3"'))

save("country-animals", P)
