"""To the Woods — new pictures for Picture books 5th.
Mia walks in the woods and everything she sees looks back at her: big and little trees, a squirrel climbing a trunk,
birds flying, birds on a branch watching her, a fox slipping into a hollow log, bugs in the grass, and a bear peeking
from the bushes — so she runs!
Moving parts: eyes blink, birds flap, the squirrel's tail wags, leaves drift, grass tilts, the fox's tail wags."""
from b5lib import *

MIA = "mia"

def woods(sky="#e0f4ea", gy=470, ground="#7fc35a"):
    back = "".join(pine(px, gy - 30, s, "#4f9f5a") for px, s in ((40, .9), (200, 1.1), (420, 1.0), (580, .9)))
    return (f'<rect width="600" height="600" fill="{sky}"/>' + back + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="{ground}"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="5"/>'
            + part("drift", "".join(f'<path d="M{lx} {ly} q10 -12 20 0 q-10 12 -20 0 Z" fill="#ffb627" {O4}/>' for lx, ly in ((150, 90), (470, 140)))))

def trunk(x, w=90, top=-20, bottom=620, c="#8a5a33"):
    return f'<rect x="{x - w / 2}" y="{top}" width="{w}" height="{bottom - top}" fill="{c}" {O}/>' + "".join(f'<path d="M{x - w / 4 + k * 10} {yy} q6 30 0 60" fill="none" stroke="#6a4020" stroke-width="5"/>' for k, yy in ((0, 120), (2, 300), (1, 460)))

def hollowlog(x, y, s=1, inside=""):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-180" y="-110" width="320" height="110" rx="20" fill="#a8743f" {O}/>'
            f'<ellipse cx="150" cy="-55" rx="40" ry="56" fill="#d9a46a" {O}/><ellipse cx="150" cy="-55" rx="26" ry="40" fill="#3b2a20"/>{inside}'
            f'<path d="M-120 -80 h120 M-80 -40 h160" stroke="#7a5020" stroke-width="5"/></g>')

def grasstufts(y, xs, c="#4f9f3a"):
    return part("tilt", "".join(f'<path d="M{gx - 20} {y} l10 -50 l10 40 l10 -60 l10 60 l10 -40 l10 50 Z" fill="{c}" {O4}/>' for gx in xs), "50% 100%")

def bearpeek(x, y, s=1):
    """a bear's head and paws peeking over a bush (head centre x, y)"""
    return (f'<g transform="translate({x} {y}) scale({s})"><circle cx="-56" cy="-60" r="26" fill="#6a4020" {O}/><circle cx="56" cy="-60" r="26" fill="#6a4020" {O}/><circle r="80" fill="#6a4020" {O}/>'
            f'<ellipse cx="0" cy="26" rx="36" ry="26" fill="#c48a5a" {O4}/><ellipse cx="0" cy="12" rx="12" ry="9" fill="{K}"/>'
            + part("blink", f'<circle cx="-30" cy="-16" r="9" fill="{K}"/><circle cx="30" cy="-16" r="9" fill="{K}"/>')
            + f'<ellipse cx="-80" cy="80" rx="30" ry="22" fill="#6a4020" {O}/><ellipse cx="80" cy="80" rx="30" ry="22" fill="#6a4020" {O}/></g>')

P = {}
# cover: Mia walks a path into the woods with a backpack
P["cover"] = svg("#e0f4ea", woods() + f'<path d="M230 600 Q300 520 300 470 L330 470 Q340 520 420 600 Z" fill="#d9b48a"/>' + tree(90, 500, 1.0) + tree(520, 500, .9)
    + person(MIA, 320, 580, .5, wave=True, under=f'<rect x="-90" y="-420" width="180" height="180" rx="30" fill="#ef4b3c" {O}/>'))

# p3 I see trees when I go to the woods. I see big and little trees.  One giant tree, a middle one and a tiny sapling, Mia looking up
P["p3"] = svg("#e6f6ff", f'<rect width="600" height="600" fill="#e6f6ff"/>' + grass(500, "#8bd46a") + tree(170, 510, 1.7) + pine(380, 510, .9) + pine(500, 510, .45)
    + f'<path d="M560 510 V470 M560 480 q-14 -10 -22 0 M560 486 q14 -10 22 0" stroke="#3f8f3a" stroke-width="6" fill="none"/>' + person(MIA, 300, 590, .38, expr="lookup"))

# p4 I see a squirrel in the woods. It climbs up a tree. The squirrel sees me.  Close on a trunk: squirrel clinging, looking down at Mia
P["p4"] = svg("#e0f4ea", woods("#e0f4ea", 520) + trunk(330, 140) + squirrel(300, 300, .8)
    + cut_below(bust(MIA, 130, 470, .55), 600, "mia5"))

# p5 I see birds when I go to the woods. They fly around.  Birds circling above the treetops
P["p5"] = svg("#d6f0ff", f'<rect width="600" height="600" fill="#d6f0ff"/>' + smallcloud(480, 80) + "".join(pine(px, 640, s) for px, s in ((60, 1.2), (200, 1.0), (360, 1.3), (520, 1.0)))
    + part("flap", birdie(150, 180, .55, "#ef4b3c", "#ffe0d0", fly=True)) + part("flap", birdie(330, 140, .5, "#2f9be1", fly=True, flip=True)) + part("flap", birdie(450, 220, .5, "#ffd23f", "#fff4c0", fly=True)))

# p6 The birds see me.  Three birds on a branch all turn to look down at Mia
P["p6"] = svg("#e8f6ff", f'<rect width="600" height="600" fill="#e8f6ff"/>' + f'<path d="M-10 200 Q300 170 610 220" fill="none" stroke="{K}" stroke-width="36" stroke-linecap="round"/><path d="M-10 200 Q300 170 610 220" fill="none" stroke="#8a5a33" stroke-width="24" stroke-linecap="round"/>'
    + f'<ellipse cx="560" cy="160" rx="80" ry="50" fill="#5bbf4a" {O}/>' + birdie(160, 186, .5, "#ef4b3c", "#ffe0d0", flip=True) + birdie(300, 180, .5, "#2f9be1", flip=True) + birdie(440, 192, .5, "#ffd23f", "#fff4c0", flip=True)
    + grass(520, "#8bd46a") + person(MIA, 140, 590, .36, wave=True))

# p7 I see a fox in the woods. It goes into a log. The fox sees me.  The fox's tail sticks out of the log, its face peeks from the other end
P["p7"] = svg("#e0f4ea", woods("#e0f4ea", 450) + hollowlog(250, 540, 1.1, f'<circle cx="150" cy="-50" r="20" fill="#e8742a"/>' + part("blink", f'<circle cx="142" cy="-56" r="4" fill="#fff"/><circle cx="158" cy="-56" r="4" fill="#fff"/>'))
    + part("wag", f'<path d="M58 470 Q10 470 10 400 Q50 410 58 450 Z" fill="#e8742a" {O}/><path d="M10 404 q4 -6 12 -4 q-4 12 -12 10 Z" fill="#fff8ee"/>', "100% 100%")
    + grasstufts(600, (40, 560)) + person(MIA, 520, 590, .3))

# p8 I see bugs in the woods. They crawl in the grass. The bugs see me.  Ground-level view: beetle, ladybug-red beetle, caterpillar and ants in the grass
P["p8"] = svg("#eafbe0", f'<rect width="600" height="600" fill="#eafbe0"/>' + cut_below(bust(MIA, 470, 330, .45, expr="excited"), 420, "mia9") + grasstufts(600, range(20, 600, 70), "#6cc04a") + grasstufts(420, range(50, 600, 90), "#8bd46a")
    + beetle(150, 380, .9) + beetle(320, 330, .7, "#ef4b3c", -20) + caterpillar(300, 520, .7) + ant(480, 540, 1.6) + ant(90, 560, 1.4))

# p9 I see a bear in the woods. It is hiding in the bushes. The bear sees me.  A bear's face and paws peek over a bush; Mia freezes
P["p9"] = svg("#e0f4ea", woods("#e0f4ea", 480) + bearpeek(370, 330, .9) + bush(370, 520, 1.6) + bush(230, 540, 1.0) + person(MIA, 110, 590, .36, expr="scared"))

# p10 I run from the bear.  Mia dashes along the path, the bush with the bear far behind
P["p10"] = svg("#e6f6ff", woods("#e6f6ff", 470) + bearpeek(520, 400, .35) + bush(520, 470, .7) + f'<path d="M0 560 Q300 500 600 520" fill="none" stroke="#d9b48a" stroke-width="60"/>'
    + f'<g transform="translate(460 0) scale(-1 1)">{runkid(MIA, 230, 580, .55)}</g>' + part("drift", "".join(f'<path d="M{340 + i * 10} {440 + i * 28} h{60 + i * 10}" stroke="{K}" stroke-width="6" stroke-linecap="round"/>' for i in range(3))))

save("to-the-woods", P)
