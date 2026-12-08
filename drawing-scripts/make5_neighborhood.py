"""My Neighborhood — new pictures for Picture books 5th.
Jack shows us round his neighbourhood: his hand-drawn map, the houses on his road, the streets, the school,
the park, the library, the fire station, the grocery store and the bakery, then home again.
Moving parts: eyes blink, the flag waves, the swing and leaves sway, wheels spin, steam drifts, stars twinkle."""
from b5lib import *

JACK = "jack"

def mapsheet(x, y, w=360, h=280, rot=-4):
    """Jack's crayon map: roads, little houses and coloured spots for the places"""
    spots = [(-110, -80, "#ef4b3c", "school"), (110, -84, "#3fbf7f", "park"), (-110, 60, "#ffd23f", "shop"), (110, 64, "#7c4dff", "books"), (0, 20, "#2f9be1", "home")]
    g = (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="#fffdf0" {O}/>'
         f'<path d="M{-w / 2 + 10} 0 H{w / 2 - 10} M0 {-h / 2 + 10} V{h / 2 - 10}" stroke="#9aa3ad" stroke-width="18"/>')
    for sx, sy, c, word in spots:
        g += f'<rect x="{sx - 18}" y="{sy - 18}" width="36" height="30" fill="{c}" {O4}/><path d="M{sx - 22} {sy - 18} L{sx} {sy - 38} L{sx + 22} {sy - 18} Z" fill="{c}" {O4}/>'
        g += text(sx, sy + 40, word, 22, K)
    return f'<g transform="translate({x} {y}) rotate({rot})">{g}</g>'

def crayon(x, y, rot=30, c="#ef4b3c"):
    return f'<g transform="translate({x} {y}) rotate({rot})"><rect x="-10" y="-70" width="20" height="80" rx="4" fill="{c}" {O4}/><path d="M-10 10 L0 34 L10 10 Z" fill="{c}" {O4}/></g>'

def flagpole(x, y, h=260, c="#2f9be1"):
    return f'<path d="M{x} {y} V{y - h}" stroke="{K}" stroke-width="8"/>' + part("wag", f'<path d="M{x} {y - h} H{x + 90} V{y - h + 56} H{x} Z" fill="{c}" {O4}/><path d="M{x + 10} {y - h + 28} H{x + 80}" stroke="#ffd23f" stroke-width="8"/>', "0% 50%")

def school(x, y, w=380, h=220):
    return (building(x, y, w, h, "#d9443a", rows=2) + f'<rect x="{x + w / 2 - 50}" y="{y - 110}" width="100" height="110" fill="#ffd27a" {O}/><path d="M{x + w / 2} {y - 110} V{y}" stroke="{K}" stroke-width="4"/>'
            + f'<rect x="{x + w / 2 - 90}" y="{y - h - 40}" width="180" height="46" rx="10" fill="#fff" {O}/>' + text(x + w / 2, y - h - 8, "SCHOOL", 30))

def slide(x, y, s=1, c="#ef4b3c"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-200 M60 0 V-200" stroke="{K}" stroke-width="10"/>'
            + "".join(f'<path d="M0 {-k * 40} H60" stroke="{K}" stroke-width="6"/>' for k in range(1, 5))
            + f'<path d="M60 -200 Q160 -180 200 0" fill="none" stroke="{K}" stroke-width="30"/><path d="M60 -200 Q160 -180 200 0" fill="none" stroke="{c}" stroke-width="20"/>'
            + f'<rect x="-10" y="-214" width="80" height="20" rx="6" fill="#ffd23f" {O4}/></g>')

def swingset(x, y, w=200, h=220):
    return (f'<path d="M{x} {y} L{x + 20} {y - h} H{x + w - 20} L{x + w} {y}" fill="none" stroke="{K}" stroke-width="14"/><path d="M{x} {y} L{x + 20} {y - h} H{x + w - 20} L{x + w} {y}" fill="none" stroke="#2f9be1" stroke-width="7"/>'
            + part("wag", f'<path d="M{x + 70} {y - h} V{y - 60} M{x + 130} {y - h} V{y - 60}" stroke="{K}" stroke-width="4"/><rect x="{x + 56}" y="{y - 64}" width="88" height="16" rx="6" fill="#ffd23f" {O4}/>', "50% 0%"))

def library(x, y, w=420, h=280):
    shelves = "".join(f'<rect x="{x + 40 + i * 16}" y="{y - 150 + j * 50}" width="12" height="40" fill="{c}"/>' for j in range(2) for i, c in enumerate(["#ef4b3c", "#2f9be1", "#ffd23f", "#3fbf7f", "#7c4dff", "#ff8a1f", "#ef4b3c", "#2f9be1"]))
    return (f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="#c9a2e8" {O}/><path d="M{x - 20} {y - h} L{x + w / 2} {y - h - 70} L{x + w + 20} {y - h} Z" fill="#7c4dff" {O}/>'
            f'<rect x="{x + 30}" y="{y - 170}" width="170" height="130" fill="#e8f6ff" {O4}/>' + shelves
            + f'<rect x="{x + 260}" y="{y - 160}" width="110" height="160" fill="#a0683a" {O}/>'
            + f'<rect x="{x + w / 2 - 110}" y="{y - h + 20}" width="220" height="50" rx="8" fill="#fff" {O4}/>' + text(x + w / 2, y - h + 56, "LIBRARY", 34))

def firestation(x, y, w=460, h=300):
    doors = "".join(f'<rect x="{x + 30 + k * 145}" y="{y - 170}" width="120" height="170" rx="6" fill="#d7dde3" {O}/>' + "".join(f'<path d="M{x + 30 + k * 145} {y - 170 + r * 34} h120" stroke="#9aa3ad" stroke-width="4"/>' for r in range(1, 5)) for k in range(3))
    return (f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="#c96b5b" {O}/><rect x="{x + w - 90}" y="{y - h - 90}" width="80" height="100" fill="#c96b5b" {O}/>'
            + doors + f'<rect x="{x + 60}" y="{y - h + 24}" width="340" height="50" rx="8" fill="#fff" {O4}/>' + text(x + 230, y - h + 60, "FIRE STATION", 32)
            + part("twinkle", f'<circle cx="{x + w - 50}" cy="{y - h - 50}" r="18" fill="#ffd23f" {O4}/>'))

def grocery(x, y):
    fruitbox = "".join(f'<rect x="{x + 20 + k * 100}" y="{y - 60}" width="90" height="60" fill="#c98a4b" {O4}/>' + "".join(f'<circle cx="{x + 38 + k * 100 + i * 26}" cy="{y - 64}" r="13" fill="{c}" {O4}/>' for i in range(3)) for k, c in enumerate(("#ef3b2c", "#ffd23f", "#7fd06a")))
    return shop(x, y, 340, 300, "#fff1d6", "#3fae49", "GROCERY", window=fruitbox, door="#3fae49")

def bakery(x, y):
    cakes = cake(x + 90, y - 80, .4, candles=0, flames=False) + "".join(f'<ellipse cx="{x + 60 + k * 50}" cy="{y - 150}" rx="22" ry="14" fill="#d99a52" {O4}/>' for k in range(4))
    return shop(x, y, 340, 320, "#ffe9f0", "#ff5fa2", "BAKERY", window=cakes, door="#ef4b3c") + part("drift", f'<path d="M{x + 300} {y - 340} q-14 -20 0 -40 t0 -40" fill="none" stroke="#fff" stroke-width="8"/>')

def street_scene(sky="#dff3ff"):
    return f'<rect width="600" height="600" fill="{sky}"/>' + smallcloud(110, 80, .9) + smallcloud(470, 60, .7)

P = {}
# cover: Jack waves on the green with the slide and his friends' houses behind
P["cover"] = svg("#cfeaff", street_scene("#cfeaff") + house(30, 380, 140, 110, "#ffd27a", "#ef6f6c") + house(410, 380, 150, 120, "#c8f0b8", "#3d4b5c")
    + f'<path d="M-10 380 Q300 360 610 380 V610 H-10 Z" fill="#8bd46a" {O}/>' + slide(200, 520, .9) + person(JACK, 470, 590, .7, wave=True) + kid("mia", 130, 590, .48))

# p3 This is my neighborhood.  Jack holds up the map he drew, crayons on the table
P["p3"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 470) + cut_below(bust(JACK, 300, 200, .55), 330, "jackmap") + mapsheet(300, 400, 400, 300, -3)
    + crayon(80, 560, 40, "#ef4b3c") + crayon(130, 570, 60, "#2f9be1") + crayon(520, 560, -40, "#3fbf7f"))

# p4 There are houses in my neighborhood.  A row of bright houses along the path, Jack waving at his gate
P["p4"] = svg("#dff3ff", street_scene() + house(10, 420, 160, 140, "#ffd27a", "#ef6f6c") + house(220, 400, 150, 130, "#cfeaff", "#7c4dff") + house(430, 420, 160, 150, "#ffb3c1", "#3d4b5c")
    + f'<rect y="420" width="600" height="180" fill="#8bd46a"/>' + sidewalk(500, 40) + person(JACK, 300, 590, .5, wave=True))

# p5 There are streets in my neighborhood.  A crossroads seen from above with cars and a stop sign
P["p5"] = svg("#8bd46a", f'<path d="M0 300 H600 M300 0 V600" stroke="#6d7682" stroke-width="140"/>' + f'<path d="M0 300 H600 M300 0 V600" stroke="#fff" stroke-width="6" stroke-dasharray="30 24"/>'
    + "".join(house(hx, hy, 90, 70, c, "#3d4b5c") for hx, hy, c in ((40, 190, "#ffd27a"), (430, 190, "#cfeaff"), (40, 560, "#ffb3c1"), (430, 560, "#c8f0b8")))
    + V.familycar(160, 290, .3, "#ef4b3c") + f'<g transform="rotate(90 300 160)">{V.familycar(300, 160, .3, "#2f9be1")}</g>'
    + f'<rect x="384" y="380" width="8" height="70" fill="#9aa3ad" {O4}/><path d="M368 360 l16 -16 h22 l16 16 v22 l-16 16 h-22 l-16 -16 Z" fill="#ef4b3c" {O4}/>' + runkid("jack", 220, 520, .3))

# p6 There is a school in my neighborhood.  The red-brick school with its flag; Jack waves with his backpack
P["p6"] = svg("#dff3ff", street_scene() + school(60, 440, 380, 220) + flagpole(500, 440, 280) + f'<rect y="440" width="600" height="160" fill="#b9c3cf"/>'
    + person(JACK, 460, 590, .6, wave=True, wear=("shirt", "pants", "shoes", "backpack")))

# p7 There is a park in my neighborhood.  Jack and friends run past the slide and the swings
P["p7"] = svg("#cfeaff", street_scene("#cfeaff") + tree(520, 380, .8) + f'<path d="M-10 380 Q300 360 610 380 V610 H-10 Z" fill="#8bd46a" {O}/>'
    + swingset(330, 420) + slide(60, 440, .8, "#ff8a1f") + runkid("jack", 250, 590, .5) + runkid("zoe", 400, 590, .45) + runkid("leo", 130, 590, .42))

# p8 There is a library in my neighborhood.  Jack carries a book out of the purple library
P["p8"] = svg("#f2ecff", street_scene("#f2ecff") + library(70, 470, 460, 290) + sidewalk(470, 130, "#d7dde3")
    + person(JACK, 470, 590, .56, over=f'<g transform="translate(-92 -230)">{bigbook(0, 0, .4)}</g>'))

# p9 There is a fire station in my neighborhood.  Jack in a toy fire helmet in front of the station doors
P["p9"] = svg("#dff3ff", street_scene() + firestation(70, 470) + f'<rect y="470" width="600" height="130" fill="#b9c3cf"/>' + person(JACK, 300, 590, .5, hat=firehelmet(), wave=True))

# p10 There is a grocery store in my neighborhood.  Fruit boxes in the window; Jack holds an apple
P["p10"] = svg("#fff7d6", street_scene("#fff7d6") + grocery(130, 470) + sidewalk(470, 130, "#d7dde3")
    + person(JACK, 110, 590, .54, wave=True, over=apple(128, -500, 26, "#ef3b2c")) + V.familycar(480, 590, .32, "#7c4dff"))

# p11 There is a bakery in my neighborhood.  Cakes and buns in the pink bakery window, warm steam rising
P["p11"] = svg("#ffe9f0", street_scene("#ffe9f0") + bakery(110, 480) + sidewalk(480, 120, "#d7dde3") + person(JACK, 500, 590, .54, wave=True))

# p12 I love where I live.  Jack stands on his path with arms wide, his house and a big heart behind
P["p12"] = svg("#ffd9b8", sun(500, 90, 40, True) + house(130, 400, 340, 230, "#c8f0b8", "#3d4b5c", "#ef4b3c") + f'<rect y="400" width="600" height="200" fill="#8bd46a"/>'
    + f'<path d="M260 400 L220 600 H380 L340 400 Z" fill="#d7dde3" {O4}/>' + kid(JACK, 300, 590, .6, wave="both") + heart(110, 150, .9, "#ff5c8a", "twinkle"))

save("my-neighborhood", P)
