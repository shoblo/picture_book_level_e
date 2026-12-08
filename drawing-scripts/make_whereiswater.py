"""Where Is Water? — new pictures for Picture books 3rd.
A tour of all the places water can be: the sea at sunset with a little sailboat, a river winding
through the fields, a still lake in the hills, the ocean on a palm beach, rain falling from the sky,
two kids splashing in a paddling pool, a hidden pool deep under the ground, and a city fountain.
Moving parts: waves drift, the boat rocks, rain falls, drops twinkle, ducks bob, kids splash."""
import common, math
from b3lib import *
import kids as KD

def drop(x, y, s=1, face=True):
    f = (part("blink", f'<circle cx="-16" cy="10" r="7" fill="{K}"/><circle cx="16" cy="10" r="7" fill="{K}"/>') + f'<path d="M-14 30 Q0 44 14 30" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round"/>'
         + f'<ellipse cx="-20" cy="-20" rx="9" ry="16" fill="#fff" opacity=".7" transform="rotate(30 -20 -20)"/>') if face else ""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -80 Q50 -10 50 20 A50 50 0 0 1 -50 20 Q-50 -10 0 -80 Z" fill="#5ac8f5" {O}/>{f}</g>'

def sailboat(x, y, s=1):
    return part("rock", f'<g transform="translate({x} {y}) scale({s})"><path d="M-90 0 H90 L60 40 H-60 Z" fill="#ef4b3c" {O}/><path d="M0 0 V-170" stroke="{K}" stroke-width="8"/>'
                f'<path d="M6 -164 L90 -20 H6 Z" fill="#fff" {O}/><path d="M-6 -140 L-70 -20 H-6 Z" fill="#ffd23f" {O}/></g>', "50% 100%")

def canoe(x, y, s=1):
    return part("rock", f'<g transform="translate({x} {y}) scale({s})"><path d="M-90 -10 Q0 30 90 -10 Q60 20 0 22 Q-60 20 -90 -10 Z" fill="#ff9f1c" {O}/>'
                f'<path d="M-30 6 L-60 -50 M-62 -56 l-10 -20" stroke="{K}" stroke-width="7" stroke-linecap="round"/></g>', "50% 100%")

def palm(x, y, s=1, flip=False):
    f = -1 if flip else 1
    leaf = lambda r: f'<path d="M0 0 Q{70*math.cos(r):.0f} {70*math.sin(r)-30:.0f} {130*math.cos(r):.0f} {130*math.sin(r)+10:.0f} Q{60*math.cos(r):.0f} {60*math.sin(r):.0f} 0 0 Z" fill="#3fae49" {O4}/>'
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})"><path d="M0 0 Q30 -150 70 -300" fill="none" stroke="{K}" stroke-width="34" stroke-linecap="round"/><path d="M0 0 Q30 -150 70 -300" fill="none" stroke="#b5773c" stroke-width="22" stroke-linecap="round"/>'
            + part("sway", f'<g transform="translate(70 -300)">' + "".join(leaf(r) for r in (-2.8, -2.0, -1.2, -.4, .3)) + f'<circle cx="-6" cy="12" r="12" fill="#8a5a33" {O4}/><circle cx="14" cy="16" r="12" fill="#8a5a33" {O4}/></g>', "50% 100%") + '</g>')

def duck(x, y, s=1, flip=False):
    f = -1 if flip else 1
    return part("bob", f'<g transform="translate({x} {y}) scale({s*f} {s})"><ellipse cx="0" cy="0" rx="40" ry="24" fill="#fff" {O4}/><circle cx="30" cy="-28" r="18" fill="#3fae49" {O4}/>'
                f'<path d="M44 -28 l18 4 l-18 6 Z" fill="#ff9f1c" {O4}/><circle cx="34" cy="-32" r="4" fill="{K}"/></g>')

def ripples(y0, y1, c="#ffffff", n=10, seed=0):
    return part("drift", "".join(f'<path d="M{(i*137+seed) % 560 + 10} {y0 + (i*71+seed) % max(1, y1-y0)} q16 -8 32 0" fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round"/>' for i in range(n)))

P = {}
# cover: a smiling water drop with waves, a rain cloud and a rainbow
P["cover"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + rainbow(300, 600, 300, 26)
    + greycloud(470, 110, .9) + part("drift", "".join(f'<path d="M{rx} {ry} l-6 22" stroke="#2f86c8" stroke-width="6" stroke-linecap="round"/>' for rx, ry in ((390, 170), (430, 200), (470, 165), (510, 210), (550, 175), (410, 250), (490, 260), (530, 240))))
    + waves(470, "#2f9be1", "#8fdcff") + drop(260, 360, 1.7))

# p3 water is all around us: the sea at sunset with a little sailboat
P["p3"] = svg("#ffb347", f'<rect width="600" height="600" fill="#ffd08a"/><circle cx="300" cy="300" r="80" fill="#fff0b0" {O}/>'
    + f'<rect x="-10" y="300" width="620" height="310" fill="#f29a3c" {O}/>' + ripples(330, 580, "#ffe0a0", 14) + sailboat(240, 340, .9)
    + part("fly", f'<path d="M430 140 q14 -12 28 0 q14 -12 28 0 M490 190 q10 -9 20 0 q10 -9 20 0" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round"/>'))

# p4 water is in rivers: a river winding through the green fields
river = "M260 -10 C200 120 420 160 360 280 C300 400 80 380 140 610"
P["p4"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#8bd46a"/><rect width="600" height="120" fill="#dff3ff"/><path d="M-10 120 Q150 60 300 110 Q450 60 610 120 V160 H-10 Z" fill="#3f8f3a" {O}/>'
    + f'<path d="{river}" fill="none" stroke="{K}" stroke-width="100"/><path d="{river}" fill="none" stroke="#5ac8f5" stroke-width="86"/>' + bush(520, 420, .9) + bush(80, 220, .7)
    + duck(380, 250, .7) + duck(150, 470, .6, True) + ripples(200, 560, "#ffffff", 6) + cloud(470, 50, .6))

# p5 water is in lakes: a still lake in the hills with a canoe
P["p5"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + cloud(140, 80, .8)
    + f'<path d="M-10 300 Q120 120 250 260 Q380 140 610 290 V320 H-10 Z" fill="#3fae49" {O}/>'
    + f'<path d="M-10 320 Q120 500 250 360 Q380 480 610 330 V320 H-10 Z" fill="#7fd0a6" opacity=".55"/>'
    + f'<path d="M-10 300 H610 V500 Q300 470 -10 500 Z" fill="#4fb6e6" {O}/>' + ripples(340, 460, "#ffffff", 7, 11)
    + f'<path d="M-10 500 Q300 470 610 500 V610 H-10 Z" fill="#8bd46a" {O}/>' + canoe(330, 420, .9) + flower(80, 590, .5, "#ff5fa2", 0) + bush(540, 560, .7))

# p6 water is in the ocean: a palm beach and big blue waves
P["p6"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + sun(520, 80, 36)
    + f'<rect x="-10" y="220" width="620" height="390" fill="#1f86d6" {O}/>' + ripples(240, 400, "#8fdcff", 10, 5)
    + f'<path d="M-10 430 Q200 380 610 470 V610 H-10 Z" fill="#ffe2a0" {O}/><path d="M-10 430 Q200 380 610 470" fill="none" stroke="#fff" stroke-width="14"/>'
    + palm(110, 560, .95) + palm(500, 600, .7, True) + sailboat(420, 250, .35))

# p7 water is in the sky: a big grey cloud raining over the trees
P["p7"] = svg("#c9d6e3", f'<rect width="600" height="600" fill="#c9d6e3"/>' + greycloud(220, 140, 1.4) + greycloud(450, 120, 1.1, "#8a96a3")
    + rain(40, "#2f86c8", 190, 470, 7) + "".join(pine(tx, 520, ts, "#2f7a3a") for tx, ts in ((60, .8), (160, 1), (300, .7), (420, 1), (540, .85)))
    + f'<path d="M-10 510 Q300 490 610 510 V610 H-10 Z" fill="#6cc04a" {O}/>' + puddle(300, 560, 120, 24))

# p8 water is in the pool: two kids splashing in a paddling pool
kidA = KD.kid(KD.P(style="long", hair="#e8c15a"), "#f6c9a0", "excited", 220, 330, .6, body=False)
kidB = KD.kid(KD.P(style="short", hair="#8a5a33"), "#e8b48a", "happy", 390, 340, .6, body=False)
shoulders = lambda x, c: f'<ellipse cx="{x}" cy="420" rx="60" ry="40" fill="{c}" {O}/>'
P["p8"] = svg("#e9f7ef", f'<rect width="600" height="600" fill="#8bd46a"/><rect width="600" height="240" fill="#e9f7ef"/><path d="M-10 240 H610" stroke="{K}" stroke-width="6"/>'
    + bush(70, 250, .8) + bush(540, 250, .7)
    + f'<ellipse cx="300" cy="420" rx="270" ry="90" fill="#ff8a6a" {O}/><ellipse cx="300" cy="412" rx="240" ry="66" fill="#7fe0f0" {O}/>'
    + shoulders(220, "#f6c9a0") + shoulders(390, "#e8b48a") + part("bob", kidA) + part("bob", kidB)
    + f'<path d="M60 430 Q300 520 540 430" fill="#7fe0f0" stroke="none"/>'
    + f'<path d="M30 420 Q300 580 570 420 L570 460 Q300 620 30 460 Z" fill="#ff8a6a" {O}/><path d="M60 470 Q300 600 540 470" fill="none" stroke="#ffb3a0" stroke-width="10"/>'
    + part("twinkle", "".join(f'<circle cx="{sx}" cy="{sy}" r="9" fill="#bff1ff" {O4}/>' for sx, sy in ((120, 330), (150, 290), (470, 300), (500, 340), (300, 250)))))

# p9 water is under the ground: a hidden pool in a cave below the grass
P["p9"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#a0683a"/><rect width="600" height="120" fill="#dff3ff"/>'
    + f'<rect x="-10" y="120" width="620" height="40" fill="#6cc04a" {O}/>' + flower(120, 120, .45, "#ffd23f", 60) + flower(460, 120, .45, "#ff5fa2", 60) + bush(300, 130, .6)
    + f'<path d="M-10 250 Q300 220 610 260" fill="none" stroke="#8a5a33" stroke-width="8"/>'
    + f'<path d="M100 160 q-10 50 10 90 M100 200 q20 20 40 20 M460 160 q10 60 -10 100" fill="none" stroke="#e6c28a" stroke-width="7" stroke-linecap="round"/>'
    + f'<path d="M80 560 Q60 360 300 330 Q540 360 520 560 Z" fill="#5a3a22" {O}/>'
    + "".join(f'<path d="M{sx} 342 l12 50 l12 -50" fill="#7a5233" {O4}/>' for sx in (180, 260, 360, 420))
    + f'<path d="M100 520 Q300 470 500 520 Q480 560 300 562 Q120 560 100 520 Z" fill="#3fd0f0" {O}/>' + ripples(500, 540, "#dff6ff", 4, 2)
    + part("twinkle", "".join(f'<path d="M{dx} 400 q-6 12 0 16 q6 -4 0 -16 Z" fill="#8fdcff" {O4}/>' for dx in (192, 372)))
    + part("wag", f'<path d="M470 200 q20 -14 40 0 t40 0" fill="none" stroke="{K}" stroke-width="18" stroke-linecap="round"/><path d="M470 200 q20 -14 40 0 t40 0" fill="none" stroke="#ff9fb1" stroke-width="10" stroke-linecap="round"/>', "0% 50%"))

# p10 where do you see water? a city fountain splashing in the park
jets = "".join(f'<path d="M300 300 Q{300+dx} {120} {300+dx*2} 330" fill="none" stroke="#8fdcff" stroke-width="12" stroke-linecap="round"/>' for dx in (-110, -60, 0, 60, 110))
P["p10"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + skyline(360, seed=4) + cloud(120, 70, .7)
    + f'<rect x="-10" y="440" width="620" height="170" fill="#d9d2c0" {O}/>'
    + part("twinkle", jets + "".join(f'<circle cx="{px}" cy="{py}" r="8" fill="#bff1ff" {O4}/>' for px, py in ((140, 300), (460, 300), (200, 220), (400, 220), (300, 160))))
    + f'<rect x="276" y="300" width="48" height="110" fill="#c9ced6" {O}/><ellipse cx="300" cy="300" rx="80" ry="20" fill="#c9ced6" {O}/>'
    + f'<path d="M80 420 H520 V490 Q300 520 80 490 Z" fill="#9aa3ad" {O}/><ellipse cx="300" cy="420" rx="220" ry="34" fill="#5ac8f5" {O}/>' + ripples(408, 432, "#fff", 4, 7)
    + drop(520, 560, .6) + drop(80, 560, .5))

save("where-is-water", P)
