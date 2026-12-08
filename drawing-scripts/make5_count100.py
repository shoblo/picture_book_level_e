"""I Count 100 Things — new pictures for Picture books 5th.
Zoe counts out 100 paper clips, gumdrops, marshmallows and blocks on her play mat, and builds a maze, a
rainbow, an igloo and a house from them.  Every pile really has 100 pieces (10 x 10).
Moving parts: gumdrops and stars twinkle, the maze marble bobs, Zoe's counting hand wags, smoke drifts."""
import math, random
from b5lib import *

GUM = ("#ef4b3c", "#ff8a1f", "#ffd23f", "#3fbf7f", "#2f9be1", "#7c4dff", "#ff5fa2")

def clip(x, y, s=1, rot=0, c="#9aa3ad"):
    d = "M-6 18 V-14 Q-6 -22 0 -22 Q6 -22 6 -14 V12 Q6 16 2 16 Q-2 16 -2 12 V-10"
    return f'<path transform="translate({x:.0f} {y:.0f}) rotate({rot:.0f}) scale({s})" d="{d}" fill="none" stroke="{c}" stroke-width="3"/>'

def gumdrop(x, y, r=10, c="#ef4b3c"):
    return f'<path d="M{x - r:.0f} {y + r * .7:.0f} Q{x - r:.0f} {y - r:.0f} {x:.0f} {y - r:.0f} Q{x + r:.0f} {y - r:.0f} {x + r:.0f} {y + r * .7:.0f} Z" fill="{c}" stroke="{K}" stroke-width="2.5"/><circle cx="{x - r * .3:.0f}" cy="{y - r * .4:.0f}" r="{r * .2:.1f}" fill="#fff" opacity=".7"/>'

def mallow(x, y, w=22):
    return f'<rect x="{x - w / 2:.0f}" y="{y - w * .45:.0f}" width="{w}" height="{w * .9:.0f}" rx="{w * .3:.0f}" fill="#fffdf6" stroke="{K}" stroke-width="2.5"/>'

def cube(x, y, w=24, c="#e8b468"):
    return f'<rect x="{x - w / 2:.0f}" y="{y - w / 2:.0f}" width="{w}" height="{w}" rx="3" fill="{c}" stroke="{K}" stroke-width="2.5"/><path d="M{x - w / 2 + 4:.0f} {y - w / 2 + 6:.0f} h{w - 8}" stroke="#c98a4b" stroke-width="2"/>'

def heap(draw, cx, cy, w, h, seed, n=100):
    """n pieces in a loose 10 x 10 pile centred cx, cy"""
    rnd = random.Random(seed)
    return "".join(draw(cx - w / 2 + (k % 10 + .5) * w / 10 + rnd.uniform(-4, 4), cy - h / 2 + (k // 10 + .5) * h / 10 + rnd.uniform(-4, 4), k, rnd) for k in range(n))

def clips100(cx, cy, w=300, h=200, seed=1):
    return heap(lambda x, y, k, r: clip(x, y, 1, r.uniform(-60, 60)), cx, cy, w, h, seed)

def gums100(cx, cy, w=300, h=200, seed=2, r=11):
    return part("twinkle", heap(lambda x, y, k, rnd: gumdrop(x, y, r, GUM[rnd.randrange(len(GUM))]), cx, cy, w, h, seed))

def mallows100(cx, cy, w=300, h=200, seed=3):
    return heap(lambda x, y, k, r: mallow(x, y, 20), cx, cy, w, h, seed)

def cubes100(cx, cy, w=300, h=200, seed=4):
    return heap(lambda x, y, k, r: cube(x, y, 20, ("#e8b468", "#d9a05a", "#f2c98a")[k % 3]), cx, cy, w, h, seed)

def mat(x, y, w, h, c="#7cc7ff"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{c}" {O}/>'

def counter(who, x, y, s=.7, wave=True, **k):
    """a kid holding up a counting finger"""
    return person(who, x, y, s, wave=wave, expr="happy", over=f'<path d="M128 -500 v-34" stroke="{K}" stroke-width="22"/><path d="M128 -500 v-34" stroke="#f3cfa8" stroke-width="12"/>', **k)

def maze(x, y, cell=50, n=6):
    """a little maze laid out in paper clips, top-left x,y; walls run along cell edges"""
    walls = [(0, 0, 6, 0), (0, 0, 0, 6), (6, 0, 6, 5), (0, 6, 6, 6), (1, 1, 4, 1), (1, 1, 1, 5), (2, 2, 5, 2), (5, 1, 5, 4), (2, 2, 2, 4), (3, 3, 3, 6), (4, 3, 4, 5), (1, 5, 2, 5)]
    g = ""
    for x1, y1, x2, y2 in walls:
        steps = max(abs(x2 - x1), abs(y2 - y1)) * 3
        for i in range(steps):
            t = (i + .5) / steps
            px, py = x + (x1 + (x2 - x1) * t) * cell, y + (y1 + (y2 - y1) * t) * cell
            g += clip(px, py, .8, 90 if y1 == y2 else 0)
    return g + part("bob", f'<circle cx="{x + 5.5 * cell}" cy="{y + 5.5 * cell}" r="14" fill="#ef4b3c" {O4}/>')

def gumrainbow(cx, cy, r0=120, rows=6, n=17):
    g = ""
    for row in range(rows):
        r = r0 + row * 24
        for i in range(n):
            a = math.pi + math.pi * i / (n - 1)
            g += gumdrop(cx + r * math.cos(a), cy + r * math.sin(a), 10, GUM[row])
    return part("twinkle", g)

def igloo(cx, cy, r=170):
    g = ""
    for row in range(7):
        y = cy - row * 26
        half = math.sqrt(max(0, r * r - (row * 26) ** 2))
        n = max(1, int(2 * half // 28))
        for i in range(n):
            g += mallow(cx - half + (i + .5) * 2 * half / n, y, 26)
    door = f'<path d="M{cx + 80} {cy + 14} V{cy - 40} Q{cx + 120} {cy - 80} {cx + 160} {cy - 40} V{cy + 14} Z" fill="#3d4b5c" {O4}/>'
    return g + door

def blockhouse(cx, by, w=12, h=8, cell=24):
    g = ""
    for row in range(h):
        for i in range(w):
            g += cube(cx + (i - w / 2 + .5) * cell, by - (row + .5) * cell, cell, ("#e8b468", "#d9a05a", "#f2c98a")[(i + row) % 3])
    for row in range(5):
        for i in range(row, w - row):
            g += cube(cx + (i - w / 2 + .5) * cell, by - (h + row + .5) * cell, cell, "#d9a05a")
    door = f'<rect x="{cx - 24}" y="{by - 3 * cell}" width="48" height="{3 * cell}" fill="#7a4f2a" {O4}/>'
    win = "".join(f'<rect x="{cx + dx - 20}" y="{by - 6 * cell}" width="40" height="40" fill="#cfeaff" {O4}/>' for dx in (-90, 90))
    return g + door + win + part("drift", f'<path d="M{cx + 70} {by - (h + 4) * cell} q-14 -20 0 -40 t0 -40" fill="none" stroke="#c9d1d9" stroke-width="10"/>')

P = {}
# cover: Zoe holds up one finger over a mat heaped with 100 rainbow gumdrops
P["cover"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 360) + cut_below(counter("zoe", 300, 545, .62), 380, "zoemat") + mat(30, 370, 540, 210, "#7cc7ff") + gums100(300, 475, 480, 180, 7, 12) + stars([(90, 90, 1.4), (510, 80, 1.1)]))

# p3 Look at all these things!  Four heaps on the floor: blocks, gumdrops, marshmallows, paper clips
P["p3"] = svg("#e8f0ff", room("#e8f0ff", "#c9a77a", 260) + rug(300, 440, 290, 140, "#ffd23f", "#fff")
    + cubes100(170, 380, 180, 110) + gums100(430, 380, 180, 110, 9, 9) + mallows100(170, 510, 180, 90) + clips100(430, 510, 180, 90)
    + cut_below(bust("zoe", 300, 160, .5), 260, "zoepeek"))

# p4 I count 100 paper clips. What can I make?  A heap of clips on the desk, Zoe counting
P["p4"] = svg("#dff7e8", room("#dff7e8", "#c9a77a", 300) + cut_below(counter("mia", 300, 470, .6), 310, "miamat") + mat(30, 300, 540, 270, "#ffffff") + clips100(300, 435, 480, 230)
    + text(520, 80, "100", 60, "#7c4dff", extra=f'stroke="{K}" stroke-width="3"'))

# p5 I can make a maze!  The clips laid out as a maze, a red marble at the exit
P["p5"] = svg("#eaf7ff", mat(80, 80, 440, 440, "#ffffff") + maze(150, 150, 50) + stars([(60, 60, 1.2), (540, 540, 1.2)]))

# p6 I count 100 gumdrops. What can I make?  Leo with a big bowl of gumdrops poured out on the table
P["p6"] = svg("#ffe9f0", room("#ffe9f0", "#c9a77a", 470) + table(300, 590, 520, 120, "#e8b468") + gums100(300, 400, 440, 120, 11, 11)
    + cut_below(bust("leo", 300, 220, .5), 340, "leotable"))

# p7 I can make a rainbow!  A gumdrop rainbow arching over a cloud
P["p7"] = svg("#cfeaff", gumrainbow(300, 470, 130, 6, 17) + smallcloud(160, 470, 1.3) + smallcloud(440, 470, 1.3) + sun(80, 90, 30))

# p8 I count 100 marshmallows. What can I make?  A bag of marshmallows tipped out on a blue mat
P["p8"] = svg("#f2ecff", room("#f2ecff", "#c9a77a", 230) + cut_below(counter("sam", 420, 420, .6), 236, "sammat") + mat(40, 220, 520, 340, "#9fd8ff") + mallows100(300, 400, 460, 280)
    + f'<path d="M60 200 L170 150 L200 230 L110 260 Z" fill="#ffffff" {O}/>')

# p9 I can make an igloo!  A marshmallow igloo on a snowy mat with a penguin toy
P["p9"] = svg("#a9dcff", f'<rect y="430" width="600" height="170" fill="#f2f8ff"/><path d="M0 430 H600" stroke="{K}" stroke-width="6"/>'
    + igloo(280, 440, 190) + flake(80, 120, 40, "#ffffff") + flake(520, 90, 34, "#ffffff") + flake(470, 230, 24, "#ffffff") + flake(150, 270, 22, "#ffffff"))

# p10 I count 100 blocks. What can I make?  Wooden blocks spread on the rug, Jack sorting them
P["p10"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 300) + rug(300, 460, 280, 130, "#3fbf7f", "#fff") + cubes100(300, 460, 400, 200)
    + cut_below(bust("jack", 300, 190, .5), 300, "jackrug"))

# p11 I can make a house!  A block house with a chimney and windows on a green board
P["p11"] = svg("#dff3ff", f'<rect x="60" y="500" width="480" height="40" rx="10" fill="#6cc04a" {O}/>' + blockhouse(300, 500, 12, 8, 26)
    + flower(110, 500, .6, "#ff5fa2", 40) + flower(490, 500, .6, "#ffd23f", 40))

# p12 What can you make with 100 things?  A colourful mix of buttons, beads, letters and straws round a big question mark
def button(x, y, c, r=18):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {O4}/><circle cx="{x - 5}" cy="{y}" r="3" fill="{K}"/><circle cx="{x + 5}" cy="{y}" r="3" fill="{K}"/>'
rnd = random.Random(12)
spots = [(x, y) for x in range(60, 560, 70) for y in range(60, 560, 70) if not (170 < x < 430 and 160 < y < 450)]
mix = ""
for k, (x, y) in enumerate(spots):
    x, y, c = x + rnd.randint(-12, 12), y + rnd.randint(-12, 12), GUM[k % len(GUM)]
    kind = k % 4
    mix += (button(x, y, c) if kind == 0 else gumdrop(x, y, 14, c) if kind == 1 else
            f'<path d="M{x - 26} {y + 10} l52 -20" stroke="{K}" stroke-width="12"/><path d="M{x - 26} {y + 10} l52 -20" stroke="{c}" stroke-width="6"/>' if kind == 2 else
            f'<circle cx="{x}" cy="{y}" r="15" fill="none" stroke="{K}" stroke-width="12"/><circle cx="{x}" cy="{y}" r="15" fill="none" stroke="{c}" stroke-width="6"/>')
mix += "".join(text(x, y, t, 64, c, extra=f'stroke="{K}" stroke-width="3"') for x, y, t, c in ((150, 140, "A", "#ef4b3c"), (470, 470, "B", "#2f9be1"), (460, 150, "C", "#3fbf7f")))
P["p12"] = svg("#fff7d6", mix + part("twinkle", text(300, 390, "?", 240, "#7c4dff", extra=f'stroke="{K}" stroke-width="6"')))

save("i-count-100-things", P)
