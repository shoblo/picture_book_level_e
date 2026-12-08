"""How Frogs Grow — new pictures for Picture books 4th.
A cartoon pond, seen from under the water: frog eggs, tadpoles hatching, tails, back legs, front legs,
froglets and grown frogs (borrowed frog from make_on.py) sitting on a lily pad and a log.
Moving parts: tadpole tails wag, eyes blink, eggs and lily pads bob, weeds sway."""
from b4lib import *

_f = borrow("make_on.py", ["frog", "limb"])
frog = _f["frog"]
froggy = borrow("make_pond.py", ["frog"])["frog"]

def lilypad(x, y, s=1, flower=False):
    f = flower and (f'<g transform="translate({x+20*s:.0f} {y-14*s:.0f}) scale({s})">' + "".join(f'<path transform="rotate({a})" d="M0 0 Q-14 -30 0 -50 Q14 -30 0 0 Z" fill="#ffb3d1" {O4}/>' for a in range(-60, 61, 30)) + '</g>') or ""
    return part("bob", f'<path transform="translate({x} {y}) scale({s})" d="M0 0 L60 -10 A70 24 0 1 1 30 -22 Z" fill="#5bbf4a" {O}/>' + f)

P = {}
# cover: a big frog sits on a lily pad, a froglet and tadpoles swim below
P["cover"] = svg("#7ccbd8", pondwater(250) + lilypad(300, 260, 2.4, True) + frog(270, 250, .75)
    + tadpole(160, 420, .55, 0, 10) + tadpole(420, 470, .5, 2, -15) + tadpole(250, 520, .45, 0, 5))

# p3 A frog lays eggs in water: the mother frog on a lily pad above, a cluster of eggs below
P["p3"] = svg("#7ccbd8", pondwater(160) + lilypad(160, 170, 1.6) + froggy(150, 165, .9) + frogeggs(330, 380, 1.3, 26, 3))

# p4 Tadpoles come out of the eggs: some eggs are empty, little tadpoles wriggle free
P["p4"] = svg("#7ccbd8", pondwater(110) + frogeggs(200, 300, 1.1, 20, 5, 9) + tadpole(380, 220, .45, 0, -20) + tadpole(440, 330, .4, 0, 15) + tadpole(330, 450, .42, 0, 30))

# p5 The tadpoles have long tails
P["p5"] = svg("#7ccbd8", pondwater(110) + tadpole(380, 200, .8, 0, -5) + tadpole(300, 330, .8, 0, 5) + tadpole(400, 450, .75, 0, -8))

# p6 The tadpoles grow back legs
P["p6"] = svg("#7ccbd8", pondwater(110) + tadpole(380, 210, .8, 1, -10) + tadpole(330, 390, .85, 1, 8))

# p7 The tadpoles grow front legs
P["p7"] = svg("#7ccbd8", pondwater(110) + tadpole(390, 220, .8, 2, -12) + tadpole(300, 400, .85, 2, 10))

# p8 The tadpoles are now froglets: little green frogs with short tails
P["p8"] = svg("#7ccbd8", pondwater(110) + tadpole(360, 230, .85, 3, -30) + tadpole(250, 410, .8, 3, -20))

# p9 The froglets grow and grow. Their tails get smaller and smaller: three froglets, each tail shorter, climbing up
P["p9"] = svg("#7ccbd8", pondwater(160) + f'<path d="M380 175 Q480 150 610 160 V230 Q480 220 380 210 Z" fill="#a98a5a" {O}/>'
    + tadpole(170, 450, .7, 3, -15, tail=70) + tadpole(290, 320, .62, 3, -30, tail=30) + froggy(470, 175, .6))

# p10 The froglets are now frogs: frogs on a log and a lily pad above the pond
P["p10"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + sun(510, 80, 36) + f'<rect y="330" width="600" height="270" fill="#7ccbd8"/>'
    + f'<path d="M-10 330 q40 -14 80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0" fill="none" stroke="#fff" stroke-width="8"/>'
    + f'<rect x="40" y="300" width="300" height="60" rx="30" fill="#a0683a" {O}/><circle cx="70" cy="330" r="22" fill="#c98a4b" {O4}/>'
    + frog(140, 310, .55) + frog(260, 312, .5) + lilypad(450, 400, 1.8) + froggy(430, 395, .8))

save("how-frogs-grow", P)
