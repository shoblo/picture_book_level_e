"""On the Farm — new pictures for Picture books 3rd.
A dog peeks out of its kennel, a cow stands in her stall in the barn, a pig rolls in the mud, a hen sits
on her eggs in the hay, a goat leaps in a corn field, a duck paddles on the pond, a sheep stands on a
round hill, and all the animals gather by the barn.
Moving parts: tails wag, eyes blink, the duck bobs, mud splats twinkle, the goat bounces."""
import common, math
from b3lib import *
import animals as A

old = borrow("make_farm.py", ["barn"]) | borrow("make_pond.py", ["duck", "lily"])

def farmsky(bg="#dff3ff", gy=400, gc="#8bd46a"):
    return f'<rect width="600" height="600" fill="{bg}"/>' + sun(510, 80, 36) + cloud(120, 80, .8) + f'<path d="M-10 {gy} Q300 {gy-40} 610 {gy} V610 H-10 Z" fill="{gc}" {O}/>'

def fence(y, c="#fff8ee"):
    return (f'<rect x="-10" y="{y-70}" width="620" height="14" fill="{c}" {O4}/><rect x="-10" y="{y-36}" width="620" height="14" fill="{c}" {O4}/>'
            + "".join(f'<rect x="{x}" y="{y-90}" width="20" height="90" fill="{c}" {O4}/>' for x in range(10, 600, 80)))

def bale(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-90" y="-70" width="180" height="70" rx="10" fill="#f6d68a" {O}/>' + "".join(f'<path d="M{dx} -64 v58" stroke="#d9b25e" stroke-width="5"/>' for dx in (-60, -30, 0, 30, 60)) + f'<path d="M-90 -46 H90 M-90 -22 H90" stroke="#c98a4b" stroke-width="5"/></g>'

def corn(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-200" stroke="{K}" stroke-width="12"/><path d="M0 0 V-200" stroke="#3f8f3a" stroke-width="6"/>'
            f'<path d="M0 -60 Q-60 -90 -70 -40 Q-30 -60 0 -60 Z M0 -120 Q60 -150 70 -100 Q30 -120 0 -120 Z" fill="#5bbf4a" {O4}/>'
            f'<ellipse cx="18" cy="-150" rx="14" ry="34" fill="#ffd23f" {O4}/></g>')

def goat(x, y, s=1, flip=False):
    return A.baby(x, y, s, "kid", flip)

def kennel(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-160 0 V-200 L0 -320 L160 -200 V0 Z" fill="#ef4b3c" {O}/>'
            f'<path d="M-190 -190 L0 -340 L190 -190" fill="none" stroke="{K}" stroke-width="26"/><path d="M-190 -190 L0 -340 L190 -190" fill="none" stroke="#7a4f2a" stroke-width="14"/>'
            f'<path d="M-90 0 V-120 Q-90 -190 0 -190 Q90 -190 90 -120 V0 Z" fill="#3d2a1e" {O}/>'
            f'<rect x="-60" y="-260" width="120" height="40" rx="8" fill="#fff8ee" {O4}/><text x="0" y="-230" text-anchor="middle" {FONT} font-size="30" fill="{K}">REX</text></g>')

P = {}
# cover: the farm — barn, fence, a hen, a sheep and a pig
P["cover"] = svg("#dff3ff", farmsky() + old["barn"](430, 400, .8) + fence(470)
    + A.baby(140, 540, .7, "lamb") + hen(320, 560, .7) + A.baby(470, 590, .6, "pig", True))

# p3 a dog is in a house: Rex peeks out of his kennel
P["p3"] = svg("#e8f7ff", farmsky("#e8f7ff", 430) + kennel(300, 560, 1.15)
    + f'<g transform="translate(300 500)">' + ahead("dog", 0, 0, .95) + '</g>'
    + f'<g transform="translate(110 560) rotate(-20)"><rect x="-40" y="-10" width="80" height="20" rx="10" fill="#fff" {O4}/><circle cx="-40" cy="-10" r="13" fill="#fff" {O4}/><circle cx="-40" cy="10" r="13" fill="#fff" {O4}/><circle cx="40" cy="-10" r="13" fill="#fff" {O4}/><circle cx="40" cy="10" r="13" fill="#fff" {O4}/></g>'
    + f'<ellipse cx="500" cy="560" rx="50" ry="18" fill="#2f9be1" {O}/>')

# p4 a cow is in a barn: inside, in her stall with hay
inside = (f'<rect width="600" height="600" fill="#b8321f"/>' + "".join(f'<path d="M{x} 0 V600" stroke="#9a2a1a" stroke-width="6"/>' for x in range(40, 600, 70))
          + f'<rect x="200" y="60" width="200" height="140" fill="#cfeaff" {O}/><path d="M300 60 V200 M200 130 H400" stroke="{K}" stroke-width="8"/>'
          + f'<rect x="-10" y="470" width="620" height="140" fill="#e8c77a" {O}/>' + "".join(f'<path d="M{x} 480 l-10 -20 M{x+10} 478 l6 -22" stroke="#c99a3a" stroke-width="5"/>' for x in range(20, 600, 70)))
P["p4"] = svg("#b8321f", inside + f'<rect x="-10" y="330" width="620" height="22" fill="#c98a4b" {O}/>' + A.baby(300, 560, 1.25, "cow")
    + f'<rect x="-10" y="400" width="620" height="22" fill="#c98a4b" {O}/>' + bale(510, 600, .8))

# p5 a pig is in the mud: rolling on its back, mud flying
splat = part("twinkle", "".join(f'<path transform="translate({x} {y})" d="M0 -14 q10 -4 14 6 q8 10 -2 16 q-8 8 -16 -2 q-8 -10 4 -20 Z" fill="#7a5230" {O4}/>' for x, y in ((120, 250), (480, 220), (200, 180), (420, 320))))
P["p5"] = svg("#e9f6ff", farmsky("#e9f6ff", 400) + fence(420, "#f0c890")
    + f'<ellipse cx="300" cy="510" rx="260" ry="70" fill="#7a5230" {O}/>'
    + part("tilt", f'<g transform="translate(320 420) rotate(170) translate(-320 -420)">' + A.baby(320, 520, 1.0, "pig") + '</g>', "50% 50%")
    + splat)

# p6 a chicken is in the hay: a hen sits on her nest of eggs
P["p6"] = svg("#fff6dc", farmsky("#fff6dc", 420) + bale(150, 470, 1.1) + bale(460, 480, 1.0)
    + f'<ellipse cx="300" cy="520" rx="180" ry="50" fill="#f6d68a" {O}/>' + "".join(f'<path d="M{x} 520 l-14 -30 M{x} 520 l14 -30" stroke="#d9b25e" stroke-width="5"/>' for x in range(140, 470, 30))
    + "".join(f'<ellipse cx="{x}" cy="525" rx="22" ry="28" fill="#fff8ee" {O4}/>' for x in (230, 370)) + hen(300, 520, 1.2))

# p7 a goat is in a field: leaping among the corn
P["p7"] = svg("#e8f7ff", farmsky("#e8f7ff", 400) + "".join(corn(x, 560, 1.1) for x in (60, 520, 570))
    + part("bob", goat(300, 470, 1.15), "50% 100%") + corn(140, 600, 1.0) + corn(440, 600, .95))

# p8 a duck is on a pond
P["p8"] = svg("#dff3ff", farmsky("#dff3ff", 330) + f'<ellipse cx="300" cy="470" rx="320" ry="140" fill="#5ac8f5" {O}/>'
    + part("drift", "".join(f'<path d="M{x} {y} q20 -10 40 0 t40 0" fill="none" stroke="#fff" stroke-width="6"/>' for x, y in ((80, 420), (420, 540), (200, 560))))
    + old["lily"](120, 500, 1.0) + old["duck"](320, 470, 1.6)
    + "".join(f'<path d="M{x} 400 Q{x-8} 330 {x+6} 270" fill="none" stroke="#3f8f3a" stroke-width="9"/><rect x="{x-2}" y="260" width="16" height="48" rx="8" fill="#8a5a33" {O4}/>' for x in (520, 550)))

# p9 a sheep is on a hill: a round green hill with one sheep on top
P["p9"] = svg("#e3f2ff", f'<rect width="600" height="600" fill="#e3f2ff"/>' + sun(500, 90, 40, face=True) + cloud(120, 100, .9)
    + f'<path d="M-10 610 Q-10 330 300 330 Q610 330 610 610 Z" fill="#8bd46a" {O}/>' + flower(120, 500, .6, "#ff5fa2", 0) + flower(500, 520, .6, "#ffd23f", 0)
    + A.baby(300, 350, 1.0, "lamb"))

# p10 animals are on a farm: everyone together by the barn
P["p10"] = svg("#dff3ff", farmsky("#dff3ff", 380) + old["barn"](480, 380, .6) + fence(430)
    + A.baby(150, 480, .6, "cow") + goat(340, 470, .45, True) + A.baby(120, 590, .5, "pig")
    + A.baby(330, 590, .55, "lamb") + hen(500, 570, .55) + old["duck"](470, 470, .5) + A.critter(560, 520, .35, "dog"))

save("on-the-farm", P)
