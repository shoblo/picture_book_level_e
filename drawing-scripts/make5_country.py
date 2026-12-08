"""Country Places — new pictures for Picture books 5th.
A tour of a farm in the country: the winding road out of the city, a red barn with a calf and a hen,
the farmhouse and its family, a corn field, the tool shed, the pig pen, the horse corral, the vegetable
garden, the apple orchard and the whole farm from the hill.
Moving parts: tractor wheels spin, eyes blink, tails wag, corn and trees sway, the sun twinkles, smoke drifts."""
from b5lib import *

def barn(x, y, w=260, h=200, c="#d9443a", door="#ffffff"):
    """a red barn, bottom-left x,y"""
    l, r, m = x, x + w, x + w / 2
    return (f'<path d="M{l} {y} V{y - h} L{l + w * .18:.0f} {y - h - 60} L{m} {y - h - 110} L{r - w * .18:.0f} {y - h - 60} L{r} {y - h} V{y} Z" fill="{c}" {O}/>'
            f'<path d="M{l - 10} {y - h + 4} L{l + w * .18:.0f} {y - h - 64} L{m} {y - h - 116} L{r - w * .18:.0f} {y - h - 64} L{r + 10} {y - h + 4}" fill="none" stroke="{K}" stroke-width="14"/>'
            f'<path d="M{l - 10} {y - h + 4} L{l + w * .18:.0f} {y - h - 64} L{m} {y - h - 116} L{r - w * .18:.0f} {y - h - 64} L{r + 10} {y - h + 4}" fill="none" stroke="{door}" stroke-width="6"/>'
            f'<rect x="{m - w * .22:.0f}" y="{y - h * .62:.0f}" width="{w * .44:.0f}" height="{h * .62:.0f}" fill="{c}" stroke="{door}" stroke-width="8"/>'
            f'<path d="M{m - w * .22:.0f} {y - h * .62:.0f} L{m + w * .22:.0f} {y} M{m + w * .22:.0f} {y - h * .62:.0f} L{m - w * .22:.0f} {y} M{m} {y - h * .62:.0f} V{y}" stroke="{door}" stroke-width="8"/>'
            f'<rect x="{m - 26}" y="{y - h - 60}" width="52" height="44" fill="#ffd23f" {O4}/><path d="M{m - 26} {y - h - 38} H{m + 26}" stroke="{K}" stroke-width="3"/>')

def farmhouse(x, y, w=330, h=180, c="#fff1c9", roof="#3d4b5c"):
    """a two-storey farmhouse with a porch, bottom-left x,y"""
    wins = "".join(f'<rect x="{x + 30 + i * 80}" y="{y - h + 24}" width="46" height="50" fill="#cfeaff" {O4}/><path d="M{x + 53 + i * 80} {y - h + 24} V{y - h + 74}" stroke="{K}" stroke-width="3"/>' for i in range(4))
    return (f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{c}" {O}/><path d="M{x - 20} {y - h} L{x + w * .5} {y - h - 110} L{x + w + 20} {y - h} Z" fill="{roof}" {O}/>'
            f'<rect x="{x + w * .62:.0f}" y="{y - h - 90}" width="30" height="60" fill="#c96b5b" {O4}/>' + part("drift", f'<path d="M{x + w * .62 + 15:.0f} {y - h - 100} q-20 -20 0 -40 t0 -40" fill="none" stroke="#fff" stroke-width="10" opacity=".8"/>')
            + wins + f'<rect x="{x - 10}" y="{y - 70}" width="{w + 20}" height="14" fill="{roof}" {O4}/>'
            + "".join(f'<rect x="{x + px}" y="{y - 56}" width="10" height="56" fill="#fff" {O4}/>' for px in range(0, w + 1, 55))
            + f'<rect x="{x + w / 2 - 26:.0f}" y="{y - 56}" width="52" height="56" fill="#a0683a" {O4}/>')

def fence(y, x0=-10, x1=610, gap=70, c="#ffffff", h=70):
    posts = "".join(f'<rect x="{px}" y="{y - h}" width="16" height="{h + 10}" fill="{c}" {O4}/>' for px in range(x0 + 20, x1, gap))
    return posts + "".join(f'<path d="M{x0} {y - h + d} H{x1}" stroke="{K}" stroke-width="16"/><path d="M{x0} {y - h + d} H{x1}" stroke="{c}" stroke-width="8"/>' for d in (14, 44))

def shed(x, y, w=220, h=200, c="#c96b5b"):
    """a tool shed with its door open showing a rake, a shovel and a hoe, bottom-left x,y"""
    tools = (f'<path d="M{x + 60} {y - 20} V{y - 160} M{x + 100} {y - 20} V{y - 150} M{x + 140} {y - 20} V{y - 160}" stroke="#a0683a" stroke-width="8"/>'
             f'<path d="M{x + 44} {y - 160} H{x + 76} M{x + 48} {y - 160} v-14 M{x + 60} {y - 160} v-14 M{x + 72} {y - 160} v-14" stroke="#9aa3ad" stroke-width="6"/>'
             f'<path d="M{x + 88} {y - 150} h24 l-4 -40 h-16 Z" fill="#9aa3ad" {O4}/><path d="M{x + 130} {y - 160} h22 v-14 h-22 Z" fill="#9aa3ad" {O4}/>')
    return (f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="#3d3530" {O}/>' + tools
            + f'<path d="M{x - 16} {y - h} L{x + w / 2} {y - h - 70} L{x + w + 16} {y - h} Z" fill="#7a3a30" {O}/>'
            + f'<path d="M{x + w} {y} L{x + w + 90} {y + 10} V{y - h - 6} L{x + w} {y - h} Z" fill="{c}" {O}/><path d="M{x + w} {y - h} L{x + w + 90} {y + 10} M{x + w + 90} {y - h - 6} L{x + w} {y}" stroke="#fff" stroke-width="7"/>'
            + f'<rect x="{x - 40}" y="{y - 40}" width="60" height="40" fill="#c98a4b" {O4}/>')

def tractor(x, y, s=1, c="#3fae49"):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-90" y="-130" width="170" height="80" rx="10" fill="{c}" {O}/>'
            f'<rect x="-70" y="-220" width="90" height="100" rx="8" fill="#cfeaff" {O}/><path d="M-80 -224 H30" stroke="{K}" stroke-width="12"/>'
            f'<rect x="50" y="-180" width="16" height="56" fill="#3d4b5c" {O4}/>'
            + part("spin", f'<circle cx="-50" cy="-50" r="60" fill="#3d4b5c" {O}/><circle cx="-50" cy="-50" r="26" fill="#ffd23f" {O4}/><path d="M-50 -100 V0 M-100 -50 H0" stroke="{K}" stroke-width="5"/>')
            + part("spin", f'<circle cx="80" cy="-30" r="34" fill="#3d4b5c" {O}/><circle cx="80" cy="-30" r="14" fill="#ffd23f" {O4}/>') + '</g>')

def mud(x, y, rx=160, ry=40):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#9a6b45" {O}/><ellipse cx="{x - 40}" cy="{y - 6}" rx="{rx * .3:.0f}" ry="{ry * .25:.0f}" fill="#b98a5e"/>'

def cabbage(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><circle r="36" fill="#7fd06a" {O4}/><path d="M-20 -10 Q0 -40 20 -10 M-24 10 Q0 -14 24 10" fill="none" stroke="#3f8f3a" stroke-width="4"/></g>'

def carrot(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})">' + part("tilt", f'<path d="M0 0 l-14 -40 M0 0 l0 -44 M0 0 l14 -40" stroke="#3f8f3a" stroke-width="9"/>', "50% 100%") + f'<path d="M-12 0 H12 L0 18 Z" fill="#ff8a1f" {O4}/></g>'

def vegrow(y, kind, x0=40, x1=580, step=70, s=.8):
    soil = f'<rect x="{x0 - 30}" y="{y - 10}" width="{x1 - x0 + 60}" height="34" rx="16" fill="#9a6b45" {O4}/>'
    plants = "".join((cabbage if kind == "cabbage" else carrot)(px, y, s) for px in range(x0, x1 + 1, step))
    return soil + plants

def appletree(x, y, s=1):
    return part("tilt", tree(x, y, s, "#4fb34a", "#e53935"), "50% 100%")

def path_road(c="#8d97a3"):
    return f'<path d="M260 600 Q300 520 220 470 Q150 420 300 380 Q420 350 340 300" fill="none" stroke="{K}" stroke-width="66"/><path d="M260 600 Q300 520 220 470 Q150 420 300 380 Q420 350 340 300" fill="none" stroke="{c}" stroke-width="54"/>'

def wateringcan_side(x, y, s=1, c="#3fbf7f"):
    """a watering can standing on the ground (no water), bottom at x,y"""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 -80 H50 L44 0 H-44 Z" fill="{c}" {O}/>'
            f'<path d="M44 -50 L100 -100 L110 -90 L52 -30 Z" fill="{c}" {O}/><path d="M-40 -80 Q0 -140 40 -80" fill="none" stroke="{K}" stroke-width="14"/><path d="M-40 -80 Q0 -140 40 -80" fill="none" stroke="{c}" stroke-width="6"/></g>')

def calf(x, y, s=1, flip=False):
    return A.baby(x, y, s, "calf", flip)

P = {}
# cover: a green tractor rolls along the country road past the red barn
P["cover"] = svg("#cfeaff", sun(90, 90, 40) + smallcloud(450, 80, .9) + hills(360) + barn(330, 400, 220, 160)
    + f'<rect y="470" width="600" height="130" fill="#d9b47a"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>' + tractor(220, 560, 1.0) + fence(470, 380, 610, 60))

# p3 The country is outside the city.  City towers far off; a road winds out into green hills and farms
P["p3"] = svg("#dff3ff", building(20, 260, 50, 120, "#a9c1dd") + building(70, 260, 40, 160, "#9bb7d4") + building(110, 260, 60, 100, "#c9a2e8")
    + f'<path d="M-10 260 Q300 220 610 270 V610 H-10 Z" fill="#8bd46a" {O}/>' + hills(330, "#7cc95a", "#5fb34a") + path_road()
    + barn(420, 330, 120, 80) + house(70, 420, 110, 80, "#fff1c9", "#3d4b5c") + appletree(520, 560, .5) + appletree(80, 600, .5) + V.familycar(330, 330, .35, "#ef4b3c"))

# p4 What is this place? It is a barn. Animals live in a barn.  A calf and a hen stand at the barn doors
P["p4"] = svg("#bfe6ff", smallcloud(100, 80) + f'<path d="M-10 440 Q300 420 610 440 V610 H-10 Z" fill="#8bd46a" {O}/>' + barn(150, 460, 300, 260)
    + calf(130, 560, .8) + hen(470, 560, .9) + tuft(560, 470, .8) + fence(470, -10, 120, 60))

# p5 What is this place? It is a farmhouse. A family lives in the farmhouse.  The family waves from the front path
P["p5"] = svg("#e8f0ff", smallcloud(480, 70, .8) + yard("#e8f0ff", 440, "#8bd46a", clouds=False) + farmhouse(130, 440, 340, 190)
    + f'<path d="M270 440 L230 600 H370 L330 440 Z" fill="#d7dde3" {O4}/>' + person("dad", 100, 590, .48) + person("mom", 470, 590, .48, wave=True)
    + kid("zoe", 170, 590, .36) + kid("leo", 540, 590, .36))

# p6 What is this place? It is a field. Corn grows in a field.  The farmer checks a cob among tall rows of corn
P["p6"] = svg("#ffe9b0", sun(500, 80, 40) + "".join(part("tilt", cornstalk(cx, 520, 360, .9), "50% 100%") for cx in (40, 130, 470, 560))
    + f'<rect y="500" width="600" height="100" fill="#b98a4a"/><path d="M0 500 H600" stroke="{K}" stroke-width="6"/>'
    + person("uncle", 300, 590, .82, hat=strawhat(), colors=dict(shirt="#ffffff", pants="#3f6fb5")))

# p7 What is this place? It is a shed. Tools are kept in a shed.  An open shed shows a rake, a shovel and a hoe
P["p7"] = svg("#dff7e8", yard("#dff7e8", 440, "#8bd46a") + shed(150, 480, 220, 220) + f'<path d="M220 480 Q260 540 200 600 H330 Q300 540 330 480 Z" fill="#d9b47a"/>'
    + wateringcan_side(500, 560) + flower(60, 560, .8, "#ff5fa2", 80) + flower(110, 570, .7, "#ffd23f", 60))

# p8 What is this place? It is a pen. Pigs live in a pen.  Three pigs in a muddy pen behind a wooden fence
P["p8"] = svg("#ffe2ea", f'<rect y="300" width="600" height="300" fill="#c9a27a"/><path d="M0 300 H600" stroke="{K}" stroke-width="6"/>' + barn(380, 300, 180, 140)
    + mud(300, 500, 220, 50) + A.baby(460, 400, .55, "pig") + A.baby(130, 450, .7, "pig") + A.baby(380, 540, .8, "pig", True)
    + fence(600, -10, 610, 80, "#c98a4b", 80))

# p9 What is this place? It is a corral. Horses run in the corral.  Two horses gallop round the corral
P["p9"] = svg("#dff3ff", pine(60, 330, .8) + pine(540, 330, .9) + hills(320, "#9ccf5a", "#7cc95a") + fence(380, -10, 610, 80, "#a0683a")
    + f'<ellipse cx="300" cy="490" rx="320" ry="100" fill="#e8c48a" {O}/>' + horse(150, 430, .62) + horse(450, 570, .78, True, "#3b2a20", "#1a120c")
    + fence(610, -10, 610, 90, "#a0683a", 60))

# p10 What is this place? It is a garden. Vegetables grow in the garden.  Rows of cabbages and carrots; Mia carries a pumpkin
P["p10"] = svg("#e9f7ef", f'<rect y="200" width="600" height="400" fill="#c9e7a0"/><path d="M0 200 H600" stroke="{K}" stroke-width="6"/>' + bush(80, 210, .8) + bush(520, 210, .9)
    + vegrow(290, "cabbage", 60, 540, 80, .9) + vegrow(390, "carrot", 40, 560, 52, 1.0) + vegrow(490, "cabbage", 60, 260, 80, 1.0)
    + person("mia", 430, 600, .6, over=pumpkin(0, -170, .7)))

# p11 What is this place? It is an orchard. Apples grow in the orchard.  Mom picks apples into a basket
P["p11"] = svg("#e9fbe0", f'<rect y="420" width="600" height="180" fill="#8bd46a"/><path d="M0 420 H600" stroke="{K}" stroke-width="6"/>'
    + appletree(90, 440, .7) + appletree(500, 440, .8) + appletree(300, 400, .55)
    + person("mom", 260, 590, .72, wave=True, over=apple(128, -500, 22)) + basket(400, 590, 1) + apple(370, 520, 18) + apple(410, 514, 18) + apple(440, 524, 18))

# p12 What is this place? It is a farm. It is in the country.  The whole farm from the hill: barn, house, corn and the road home
P["p12"] = svg("#cfeaff", sun(510, 80, 36) + hills(260, "#9ccf5a", "#7cc95a") + barn(250, 300, 130, 90) + house(80, 300, 120, 80, "#fff1c9", "#3d4b5c")
    + "".join(part("tilt", cornstalk(cx, 420, 160, .9, cob=False), "50% 100%") for cx in range(440, 620, 40))
    + path_road() + appletree(90, 560, .55) + tractor(440, 560, .55))

save("country-places", P)
