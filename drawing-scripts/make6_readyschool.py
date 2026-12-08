"""Getting Ready for School — new pictures for Picture books 6th.
The first day of school: a wall calendar with Monday circled, a row of children from around the world, new
backpacks and pencils, early bedtime on Sunday night, getting dressed, breakfast and tooth-brushing, the
bus and Mom's car, bikes and walkers, and a happy school gate.
Moving parts: eyes blink, the bus and car bob, stars twinkle, the school flag waves (tilt)."""
from b6lib import *

KIDS = ("sam", "mia", "zoe", "leo", "jack", "nina")

def backpack(x, y, s=1, c="#ef3b2c", c2="#ffd23f"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 -100 Q-40 -150 0 -150 Q40 -150 40 -100" fill="none" stroke="{K}" stroke-width="12"/>'
            f'<rect x="-70" y="-120" width="140" height="160" rx="34" fill="{c}" {O}/><rect x="-46" y="-20" width="92" height="50" rx="14" fill="{c2}" {O4}/><path d="M-70 -60 H70" stroke="{K}" stroke-width="4" opacity=".4"/></g>')

def pencil(x, y, s=1, rot=0, c="#ffd23f"):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-70" y="-10" width="110" height="20" fill="{c}" {O4}/><path d="M40 -10 L62 0 L40 10 Z" fill="#f2c98a" {O4}/><rect x="-86" y="-10" width="18" height="20" fill="#ff8fb1" {O4}/></g>'

def calendar(x, y, w=360, h=320):
    days = "M T W T F S S".split()
    g = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#fff" {O}/><rect x="{x}" y="{y}" width="{w}" height="60" rx="14" fill="#ef4b3c" {O}/>'
    g += "".join(f'<circle cx="{x + 60 + k * 60}" cy="{y}" r="10" fill="#3d4b5c" {O4}/>' for k in range(5))
    cw = w / 7
    g += "".join(text(x + cw * (k + .5), y + 92, d, 22) for k, d in enumerate(days))
    n = 1
    for r in range(4):
        for c in range(7):
            cx, cy = x + cw * (c + .5), y + 136 + r * 46
            g += text(cx, cy, str(n), 20, "#3d4b5c")
            if n == 8:
                g += part("twinkle", f'<circle cx="{cx}" cy="{cy - 7}" r="22" fill="none" stroke="#3fbf7f" stroke-width="6"/>')
            n += 1
    return g

def school(x, y, w=420, h=220):
    win = "".join(f'<rect x="{x + 30 + k * 80}" y="{y - h + 40}" width="50" height="50" rx="6" fill="#cfeaff" {O4}/>' for k in range(int((w - 40) // 80)))
    return (f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="#ffd27a" {O}/><path d="M{x - 20} {y - h} L{x + w / 2} {y - h - 90} L{x + w + 20} {y - h} Z" fill="#ef6f6c" {O}/>'
            f'{win}<rect x="{x + w / 2 - 50}" y="{y - 110}" width="100" height="110" fill="#2f9be1" {O4}/><circle cx="{x + w / 2}" cy="{y - h - 40}" r="22" fill="#fff" {O4}/>'
            f'<path d="M{x + w / 2} {y - h - 90} V{y - h - 180}" stroke="{K}" stroke-width="6"/>' + part("tilt", f'<path d="M{x + w / 2} {y - h - 180} h60 l-14 20 l14 20 h-60 Z" fill="#3fbf7f" {O4}/>', "0% 0%"))

def toothbrush(hand=(92, -226)):
    hx, hy = hand
    return f'<path d="M{hx} {hy} L{hx - 50} {hy - 130}" stroke="{K}" stroke-width="14"/><path d="M{hx} {hy} L{hx - 50} {hy - 130}" stroke="#2f9be1" stroke-width="7"/>'

P = {}
# cover: kids with new backpacks line up beside the yellow school bus
P["cover"] = svg("#dff3ff", yard("#dff3ff", 450) + part("bob", V.schoolbus(330, 470, .9)) + person("sam", 90, 590, .52, under=backpack(0, -250, 1.1))
    + person("mia", 220, 590, .5, wave=True, under=backpack(0, -250, 1.1, "#7c4dff")))

# p3 Getting Ready: the August calendar on the wall with Monday the 8th circled
P["p3"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 500, None) + calendar(120, 80, 360, 320) + backpack(500, 560, .6, "#2f9be1") + pencil(150, 560, .9, -10))

# p4 children around the world: six friendly faces in two rows
faces = "".join(cut_below(bust(k, 110 + (i % 3) * 190, 170 + (i // 3) * 250, .62, expr="smile" if i % 2 else "happy"), 270 + (i // 3) * 250, f"f{i}") for i, k in enumerate(KIDS))
P["p4"] = svg("#e8f6ff", f'<rect width="600" height="600" fill="#e8f6ff"/>' + faces + globe(300, 555, 34))

# p5 backpacks, paper and pencils spread on the floor, ready to pack
P["p5"] = svg("#fff1f8", f'<rect width="600" height="600" fill="#ffd9e8"/>' + backpack(150, 300, 1.3, "#ef3b2c") + backpack(440, 290, 1.1, "#7c4dff", "#3fbf7f")
    + f'<rect x="110" y="400" width="170" height="130" rx="6" fill="#fff" {O4} transform="rotate(-6 195 465)"/><rect x="130" y="410" width="170" height="130" rx="6" fill="#fff" {O4}/>'
    + "".join(f'<path d="M150 {y} H280" stroke="#7cc7ff" stroke-width="4"/>' for y in range(440, 530, 20))
    + pencil(420, 450, 1.0, -20) + pencil(430, 510, 1.0, 10, "#3fbf7f") + pencil(440, 560, 1.0, -4, "#2f9be1"))

# p6 Sunday night: under a starry window two kids sleep early in bunk-free side-by-side beds
win = f'<rect x="210" y="60" width="180" height="150" rx="14" fill="#2c3a6b" {O}/>' + moon(300, 120, 28) + part("twinkle", stars([(240, 90, .5), (360, 180, .5)], "#fff36b"))
P["p6"] = svg("#e0dcff", room("#e0dcff", "#a98a6a", 480, None) + win
    + B3.bed(150, 590, .8, "#2f9be1", "#ffd23f") + cut_below(bust("jack", 90, 440, .34, expr="sleepy"), 462, "s1") + f'<path d="M30 466 Q150 450 280 462 V530 H30 Z" fill="#ffd23f" {O}/>'
    + B3.bed(450, 590, .8, "#ff5fa2", "#7cc7ff") + cut_below(bust("zoe", 390, 440, .34, expr="sleepy"), 462, "s2") + f'<path d="M330 466 Q450 450 580 462 V530 H330 Z" fill="#7cc7ff" {O}/>'
    + zzz(160, 360, .7) + zzz(460, 360, .7))

# p7 Time to Get Up: Nina pulls on her sneakers; Sam wriggles into his shirt by the open wardrobe
P["p7"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 480, None) + dresser(500, 480, .9, 2) + sun(90, 90, 36, True)
    + person("nina", 210, 590, .62, wave=True) + person("sam", 400, 590, .6, expr="excited", wear=("pants", "shoes"))
    + f'<g transform="translate(510 330) rotate(-10)"><path d="M-50 -40 L-90 -20 L-74 10 L-50 0 V60 H50 V0 L74 10 L90 -20 L50 -40 Z" fill="#2f9be1" {O4}/></g>')

# p8 breakfast and teeth: top, a breakfast table with toast and milk; bottom, Mia brushes at the sink
top = table(300, 300, 520, 90, "#e8b468") + cut_below(bust("leo", 180, 150, .5), 190, "bk1") + cut_below(bust("mia", 420, 150, .5, expr="smile"), 190, "bk2") + f'<rect x="270" y="150" width="60" height="40" rx="6" fill="#f2c46a" {O4}/>'
bottom = f'<rect y="300" width="600" height="300" fill="#e8f6ff"/>' + cut_below(person("mia", 300, 640, .6, over=toothbrush()), 470, "brushm") + f'<rect x="120" y="470" width="360" height="40" rx="14" fill="#fff" {O}/><rect x="160" y="510" width="280" height="90" fill="#7cc7ff" {O}/>'
P["p8"] = svg("#fff4e0", f'<rect width="600" height="300" fill="#fff4e0"/>' + top + bottom + f'<path d="M0 300 H600" stroke="{K}" stroke-width="6"/>')

# p9 Time to Go: the school bus pulls up; Mom's car waits behind it with Leo waving
P["p9"] = svg("#dff3ff", street("#dff3ff", 430) + part("bob", V.schoolbus(200, 560, .75)) + V.familycar(500, 600, .5, "#ef4b3c", ((ROSTER["leo"][0], ROSTER["leo"][1], .6),)))

# p10 bikes and walkers: Jack rides past in a helmet; Zoe and Sam walk with their backpacks
P["p10"] = svg("#e6f7d8", yard("#e6f7d8", 420) + f'<rect y="470" width="600" height="80" fill="#d7dde3"/>'
    + V.bike(220, 560, .75, "#3fbf7f", (ROSTER["jack"][0], ROSTER["jack"][1], "#ffd23f"))
    + person("zoe", 410, 570, .45, under=backpack(0, -250, 1.1, "#ff5fa2")) + person("sam", 510, 570, .48, wave=True, under=backpack(0, -250, 1.1)))

# p11 At School: the school with its flag; old friends hug and new friends wave at the gate
P["p11"] = svg("#dff3ff", yard("#dff3ff", 430) + school(90, 430, 420, 200) + person("mia", 150, 590, .5, wave=True) + person("nina", 250, 590, .5)
    + person("leo", 370, 590, .5, wave=True) + person("sam", 470, 590, .5, expr="excited"))

save("getting-ready-for-school", P)
