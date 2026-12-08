"""All Kinds of Factories — new pictures for Picture books 6th.
A bright toy-like factory with saw-tooth roofs and puffing chimneys, city and country factories side by side,
a giant press and a little bench machine, robot / people / robot-and-person workstations, and four
"this becomes that" belts (wood to paper, cotton to cloth, sand to glass, parts to a car).
Moving parts: smoke bobs, gears spin, belt boxes drift, eyes blink, sparkles twinkle."""
from b6lib import *

T = borrow6("make_toys.py", ["robot", "teddy"])
robot, teddy = T["robot"], T["teddy"]

def factory(x, y, w=320, h=150, c="#ffb86b", roof="#ef6f6c", stacks=2, smoke=True):
    """a factory, bottom-left x,y: saw-tooth roof, windows, a big door and chimneys"""
    n = max(2, int(w // 80)); tw = w / n
    teeth = "".join(f'L{x + i * tw:.0f} {y - h} L{x + i * tw:.0f} {y - h - 50} L{x + (i + 1) * tw:.0f} {y - h} ' for i in range(n))
    g = ""
    for k in range(stacks):
        sx = x + w * (.18 + .3 * k)
        g += f'<rect x="{sx:.0f}" y="{y - h - 150}" width="36" height="150" fill="#d7dde3" {O}/><path d="M{sx:.0f} {y - h - 120} h36 M{sx:.0f} {y - h - 96} h36" stroke="#ef4b3c" stroke-width="12"/>'
        if smoke:
            g += part("bob", "".join(f'<circle cx="{sx + 18 + dx:.0f}" cy="{y - h - 170 + dy}" r="{r}" fill="#fff" {O4}/>' for dx, dy, r in ((0, 0, 22), (22, -30, 18), (8, -60, 15))))
    g += f'<path d="M{x} {y} V{y - h} {teeth} V{y} Z" fill="{roof}" {O}/>'
    g += f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{c}" {O}/>'
    g += "".join(f'<rect x="{x + 20 + i * (w - 40) / 4:.0f}" y="{y - h + 26}" width="{(w - 40) / 4 - 16:.0f}" height="40" rx="6" fill="#cfeaff" {O4}/>' for i in range(4))
    g += f'<path d="M{x + w / 2 - 40} {y} V{y - 60} H{x + w / 2 + 40} V{y} Z" fill="#7d8794" {O4}/><path d="M{x + w / 2 - 40} {y - 40} h80 M{x + w / 2 - 40} {y - 20} h80" stroke="{K}" stroke-width="3" opacity=".5"/>'
    return g

def gear(x, y, r=40, c="#ffd23f", cls="spin"):
    teeth = "".join(f'<rect x="-10" y="{-r - 14}" width="20" height="22" rx="4" fill="{c}" {O4} transform="rotate({a})"/>' for a in range(0, 360, 45))
    return f'<g transform="translate({x} {y})">' + part(cls, f'{teeth}<circle r="{r}" fill="{c}" {O}/><circle r="{r * .35:.0f}" fill="#fff" {O4}/>', "50% 50%") + '</g>'

def belt(y, x0=-10, x1=610, items=""):
    rollers = "".join(f'<circle cx="{x}" cy="{y + 18}" r="14" fill="#9aa3ad" {O4}/>' for x in range(x0 + 30, x1, 70))
    return f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="36" rx="18" fill="#3d4b5c" {O}/>{rollers}' + part("drift", items)

def box(x, y, s=1, c="#d9a066"):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-34" y="-56" width="68" height="56" rx="4" fill="{c}" {O4}/><path d="M-34 -40 H34 M0 -56 V-40" stroke="{K}" stroke-width="4"/></g>'

def panel(x, y, w, h, bg, inner, cid):
    return (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22"/></clipPath><g clip-path="url(#{cid})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>{inner}</g>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="none" {O}/>')

def roundel(cx, cy, r, bg, inner, cid):
    return in_circle(f'<rect x="{cx - r}" y="{cy - r}" width="{2 * r}" height="{2 * r}" fill="{bg}"/>' + inner, cx, cy, r, cid) + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" {O}/>'

def logs(x, y, s=1):
    one = lambda lx, ly: f'<rect x="{lx - 70}" y="{ly - 24}" width="140" height="48" rx="24" fill="#b5793f" {O4}/><ellipse cx="{lx + 66}" cy="{ly}" rx="18" ry="24" fill="#f2c98a" {O4}/><ellipse cx="{lx + 66}" cy="{ly}" rx="7" ry="10" fill="none" stroke="#b5793f" stroke-width="3"/>'
    return f'<g transform="translate({x} {y}) scale({s})">' + one(-40, -24) + one(40, -24) + one(0, -70) + '</g>'

def paperstack(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<rect x="{-70 + k * 4}" y="{-30 - k * 16}" width="140" height="100" rx="4" fill="#fff" {O4} transform="rotate({k * 3 - 4})"/>' for k in range(4))
            + f'<path d="M-40 -40 q20 -30 40 0 t40 0" fill="none" stroke="#2f9be1" stroke-width="6"/><circle cx="-30" cy="-70" r="12" fill="#ffd23f" {O4}/></g>')

def cottonplant(x, y, s=1):
    bolls = "".join(f'<g transform="translate({bx} {by})">' + "".join(f'<circle cx="{dx}" cy="{dy}" r="16" fill="#fff" {O4}/>' for dx, dy in ((-12, 0), (12, 0), (0, -14))) + '</g>' for bx, by in ((-50, -150), (40, -190), (-20, -230), (60, -110)))
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-220 M0 -120 L-50 -150 M0 -160 L40 -190 M0 -200 L-20 -230 M0 -90 L60 -110" fill="none" stroke="#6b8f3a" stroke-width="10"/>{bolls}</g>'

def clothroll(x, y, s=1, c="#ff5fa2", rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-30" y="-130" width="60" height="130" fill="{c}" {O4}/><ellipse cx="0" cy="-130" rx="30" ry="12" fill="{c}" {O4}/>'
            f'<ellipse cx="0" cy="-130" rx="8" ry="4" fill="{K}"/><path d="M30 -20 Q60 -10 70 20 L40 26 Q34 8 30 0" fill="{c}" {O4}/></g>')

def tshirt(x, y, s=1, c="#2f9be1"):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 -80 L-80 -56 L-64 -20 L-44 -30 V40 H44 V-30 L64 -20 L80 -56 L40 -80 Q0 -56 -40 -80 Z" fill="{c}" {O4}/></g>'

def sandpile(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-110 0 Q-60 -110 0 -116 Q60 -110 110 0 Z" fill="#f2d79a" {O4}/>' + "".join(f'<circle cx="{dx}" cy="{dy}" r="3" fill="#c9a25a"/>' for dx, dy in ((-50, -30), (-10, -70), (30, -40), (60, -20), (0, -20))) + '</g>'

def windowpane(x, y, w=150, h=170, frame="#ef6f6c"):
    return (f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" rx="8" fill="#cfeaff" stroke="{K}" stroke-width="6"/>'
            f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" rx="8" fill="none" stroke="{frame}" stroke-width="14"/><path d="M{x} {y - h} V{y} M{x - w / 2} {y - h / 2} H{x + w / 2}" stroke="{frame}" stroke-width="10"/>'
            f'<path d="M{x - w / 2 + 20} {y - h + 50} l30 -30 M{x + 20} {y - h / 2 + 50} l30 -30" stroke="#fff" stroke-width="8"/>')

def bench(x, y, w=200):
    return f'<rect x="{x - w / 2}" y="{y - 70}" width="{w}" height="24" rx="6" fill="#c98a4b" {O4}/><rect x="{x - w / 2 + 14}" y="{y - 48}" width="14" height="48" fill="#8a5a33" {O4}/><rect x="{x + w / 2 - 28}" y="{y - 48}" width="14" height="48" fill="#8a5a33" {O4}/>'

def press(x, y, s=1):
    """a giant press machine, bottom-centre x,y"""
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-150" y="-320" width="40" height="320" fill="#2f9be1" {O}/><rect x="110" y="-320" width="40" height="320" fill="#2f9be1" {O}/>'
            f'<rect x="-170" y="-360" width="340" height="60" rx="10" fill="#ffd23f" {O}/>'
            + part("bob", f'<rect x="-14" y="-300" width="28" height="90" fill="#9aa3ad" {O4}/><rect x="-100" y="-220" width="200" height="40" rx="6" fill="#7d8794" {O}/>')
            + f'<rect x="-120" y="-60" width="240" height="60" rx="8" fill="#7d8794" {O}/><path d="M-150 -360 l20 -20 h260 l20 20" fill="#ffd23f" {O4}/></g>')

def carbody(x, y, s=1, c="#ef3b2c", wheels=True):
    w = "".join(f'<circle cx="{wx}" cy="-14" r="34" fill="#3d4b5c" {O}/><circle cx="{wx}" cy="-14" r="12" fill="#d7dde3"/>' for wx in (-100, 100)) if wheels else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-170 -20 V-80 Q-166 -100 -140 -104 L-90 -110 L-50 -170 H70 L120 -110 L160 -100 Q176 -94 176 -70 V-20 Z" fill="{c}" {O}/>'
            f'<path d="M-36 -156 H-2 V-110 H-74 Z M14 -156 H62 L96 -110 H14 Z" fill="#cfeaff" {O4}/>{w}</g>')

P = {}
# cover: a cheerful factory puffing smoke, boxes riding out on a belt
P["cover"] = svg("#d4ecff", f'<rect width="600" height="600" fill="#d4ecff"/>' + cloud(110, 110, .8) + factory(80, 440, 440, 190, "#ffb86b", "#ef6f6c", 2)
    + gear(150, 300, 30) + gear(450, 300, 24, "#7cc7ff") + f'<rect y="440" width="600" height="160" fill="#b8c4d0"/>'
    + belt(500, -10, 610, box(80, 500) + box(250, 500, 1, "#ffd27a") + box(420, 500) + box(560, 500, 1, "#7cc7ff")))

# p3 what is a factory: goods roll out of a factory into a waiting truck
truck = (f'<g transform="translate(470 560)"><rect x="-120" y="-150" width="170" height="120" rx="8" fill="#fff" {O}/><path d="M50 -110 H100 L130 -70 V-30 H50 Z" fill="#2f9be1" {O}/>'
         f'<path d="M60 -100 H94 L114 -72 H60 Z" fill="#cfeaff" {O4}/>' + "".join(f'<circle cx="{wx}" cy="-24" r="26" fill="#3d4b5c" {O}/><circle cx="{wx}" cy="-24" r="9" fill="#d7dde3"/>' for wx in (-80, 80)) + '</g>')
P["p3"] = svg("#e8f6ff", f'<rect width="600" height="600" fill="#e8f6ff"/>' + factory(20, 470, 360, 210, "#7cc7ff", "#3d6fb5", 3)
    + f'<rect y="470" width="600" height="130" fill="#b8c4d0"/><path d="M0 470 H600" stroke="{K}" stroke-width="5"/>'
    + belt(430, 150, 390, box(230, 430, .8) + box(320, 430, .8, "#ffd27a")) + truck + box(400, 412, .6) + box(450, 412, .6, "#ffd27a"))

# p4 city and country: top panel, a factory among tall buildings; bottom panel, a factory by green hills and a river
city = skyline(270, seed=2) + factory(60, 270, 200, 100, "#ffd27a", "#ef6f6c", 1) + f'<rect x="0" y="270" width="600" height="30" fill="#7d8794"/>'
country = (f'<path d="M0 470 Q150 400 300 440 Q450 400 600 450 V580 H0 Z" fill="#9ad66a" {O}/>' + f'<path d="M20 580 Q200 520 380 560 T600 540" fill="none" stroke="#5ab8e6" stroke-width="30"/>'
           + factory(300, 530, 220, 100, "#ffb86b", "#3d6fb5", 1) + tree(120, 530, .35) + tree(220, 520, .28))
P["p4"] = svg("#ffffff", panel(20, 20, 560, 270, "#cfe6ff", city, "cityp") + panel(20, 310, 560, 270, "#e6f7d8", country, "countryp"))

# p5 huge and small machines: a giant press dwarfs its worker (top); a girl at a tiny bench drill (bottom)
big = press(300, 270, .7) + person("ben", 470, 270, .36, hat=hardhat()) + gear(80, 120, 34) + gear(130, 190, 22, "#7cc7ff")
small = bench(400, 560, 260) + f'<rect x="350" y="440" width="40" height="50" rx="6" fill="#ef4b3c" {O4}/><rect x="364" y="490" width="10" height="20" fill="#9aa3ad" {O4}/><circle cx="450" cy="474" r="22" fill="#ffd23f" {O4}/>' + cut_below(person("nina", 260, 600, .5, hat=bikehelmet("#ffd23f")), 580, "smallm")
P["p5"] = svg("#ffffff", panel(20, 20, 560, 270, "#e8eef5", big, "bigm") + panel(20, 310, 560, 270, "#fff1d6", small, "smallp"))

# p6 robots, people, both: three stations side by side
def station(x, inner, bg, cid):
    return panel(x, 40, 180, 520, bg, inner + belt(470, x, x + 180, box(x + 90, 470, .6, "#ffd27a")), cid)
P["p6"] = svg("#ffffff", station(15, robot(105, 400, .5), "#dff3ff", "st1") + station(210, person("mia", 300, 440, .55, hat=scrubcap("#ffd23f")), "#ffe9f0", "st2")
    + station(405, robot(450, 400, .38) + person("leo", 535, 440, .45), "#e6f7d8", "st3") + part("twinkle", stars([(105, 90, .8), (300, 90, .8), (495, 90, .8)], "#ffd23f")))

# p7 wood into paper: logs ride in, a stack of drawing paper comes out, a kid draws a sun
P["p7"] = svg("#fff4e0", f'<rect width="600" height="600" fill="#fff4e0"/>' + factory(170, 260, 260, 120, "#ffb86b", "#ef6f6c", 2)
    + logs(110, 380, .9) + arrow(260, 350, 90) + paperstack(420, 380, .9) + arrow(300, 430, 90, 150)
    + cut_below(person("zoe", 130, 760, .55), 600, "draw7") + f'<rect x="200" y="480" width="200" height="110" rx="6" fill="#fff" {O4}/><path d="M240 560 q30 -40 60 0 t60 0" fill="none" stroke="#3fbf7f" stroke-width="8"/>' + sun(330, 520, 22))

# p8 cotton into cloth: a cotton plant, rolls of cloth, and a new T-shirt
P["p8"] = svg("#f1f9ff", f'<rect width="600" height="600" fill="#f1f9ff"/>' + roundel(130, 170, 110, "#e6f7d8", cottonplant(130, 290, .8), "cot")
    + arrow(300, 170, 80) + roundel(470, 170, 110, "#ffe9f0", clothroll(430, 240, .8, "#ff5fa2") + clothroll(500, 250, .8, "#ffd23f", 6), "clo")
    + arrow(470, 330, 70, 90) + f'<rect x="60" y="430" width="480" height="20" rx="8" fill="#c98a4b" {O4}/>'
    + tshirt(470, 510, .9, "#ff5fa2") + tshirt(330, 520, .8, "#ffd23f") + cut_below(person("sam", 140, 600, .4, wave=True), 600, "cl8"))

# p9 sand into glass: a sand pile, a glowing glass blob, a bright new window in a house wall
P["p9"] = svg("#fff7e0", f'<rect width="600" height="600" fill="#fff7e0"/>' + sandpile(120, 270, 1)
    + arrow(270, 210, 80) + part("twinkle", f'<circle cx="390" cy="210" r="56" fill="#ffd27a" {O}/><circle cx="390" cy="210" r="30" fill="#fff3b0"/>')
    + f'<rect y="320" width="600" height="280" fill="#ffd27a" {O}/>' + "".join(f'<path d="M0 {y} H600" stroke="#e8b468" stroke-width="5"/>' for y in (370, 430, 490, 550))
    + windowpane(300, 560, 220, 200, "#3fbf7f") + arrow(300, 290, 60, 90) + cut_below(bust("mia", 290, 450, .45, expr="excited"), 545, "glassk"))

# p10 parts into a car: wheels, a door and a steering wheel ride the belt; a finished red car rolls off
parts = (f'<circle cx="70" cy="150" r="40" fill="#3d4b5c" {O}/><circle cx="70" cy="150" r="14" fill="#d7dde3"/>'
         + f'<g transform="translate(190 150)"><circle r="40" fill="none" stroke="{K}" stroke-width="16"/><circle r="40" fill="none" stroke="#7d8794" stroke-width="8"/><path d="M-36 0 H36 M0 0 V36" stroke="#7d8794" stroke-width="10"/></g>'
         + f'<path d="M270 110 H350 V190 H270 Z" fill="#ef3b2c" {O}/><rect x="282" y="120" width="56" height="34" rx="4" fill="#cfeaff" {O4}/>' + gear(430, 150, 36) + gear(500, 110, 24, "#7cc7ff"))
P["p10"] = svg("#eef3f8", f'<rect width="600" height="600" fill="#eef3f8"/>' + parts + arrow(300, 270, 80, 90)
    + f'<path d="M140 330 L180 300 M460 330 L420 300" stroke="#ffd23f" stroke-width="16"/>' + belt(470, -10, 610) + carbody(300, 470, 1, "#ef3b2c")
    + part("twinkle", stars([(110, 380, .8), (500, 390, .7)], "#ffd23f")) + f'<rect y="506" width="600" height="94" fill="#b8c4d0"/>')

# p11 what did you use today?  Mia with her backpack, ringed by a teddy, notebook, sneakers and a bike
pack = f'<rect x="60" y="-370" width="70" height="130" rx="20" fill="#ef3b2c" {O}/>'
P["p11"] = svg("#fff1f8", f'<rect width="600" height="600" fill="#fff1f8"/>' + text(300, 80, "?", 80, "#7c4dff", extra=f'stroke="{K}" stroke-width="3"')
    + person("mia", 300, 580, .72, under=pack, expr="excited") + teddy(110, 230, .45) + bigbook(490, 200, .5, "#2f9be1")
    + sneaker(100, 500, .9, "#ff8a1f") + V.bike(480, 570, .62, "#ef4b3c"))

save("all-kinds-of-factories", P)
