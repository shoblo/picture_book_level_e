"""Grow, Vegetables, Grow! — new pictures for Picture books 5th.
Leo waters a different vegetable on every page — carrots in a raised bed, peppers on the balcony, tomatoes
up a cane, beans climbing a pole, onions by the fence, cucumbers in the greenhouse, peas on a trellis — then
dreams of a big salad.  Moving parts: water drops bob, leaves sway (tilt), the bird flaps, the sun twinkles."""
import math
from b5lib import *

LEAF, LEAF2 = "#5bbf4a", "#3f9f3a"

def spray(x1, y1, x2, y2, h=80):
    """a dashed arc of water from the hose nozzle (x1, y1) down to (x2, y2), with drops"""
    mx, my = (x1 + x2) / 2, min(y1, y2) - h
    d = f"M{x1} {y1} Q{mx:.0f} {my:.0f} {x2} {y2}"
    drops = "".join(f'<path d="M{x2 + dx} {y2 + dy} q6 12 0 16 q-6 -4 0 -16" fill="#7cc7ff" stroke="{K}" stroke-width="2"/>' for dx, dy in ((-20, 6), (0, 20), (18, 4)))
    return part("bob", f'<path d="{d}" fill="none" stroke="#7cc7ff" stroke-width="12" stroke-dasharray="16 10"/><path d="{d}" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="6 20" opacity=".8"/>' + drops)

def hose(points, nozzle):
    """a green garden hose: points = (start, bend, end) on the ground, then up to the nozzle (x, y, angle) in a hand"""
    (x0, y0), (cx, cy), (x1, y1) = points
    nx, ny, a = nozzle
    d = f"M{x0} {y0} Q{cx} {cy} {x1} {y1} Q{(x1 + nx) / 2:.0f} {max(y1, ny) + 40:.0f} {nx:.0f} {ny:.0f}"
    return f'<path d="{d}" fill="none" stroke="{K}" stroke-width="20"/><path d="{d}" fill="none" stroke="#3f9f3a" stroke-width="11"/>'

def nozzle(x, y, a):
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.0f})"><rect x="-8" y="-12" width="54" height="24" rx="6" fill="#c9d1d9" {O4}/><rect x="40" y="-16" width="14" height="32" rx="4" fill="#9aa3ad" {O4}/></g>'

def pot(x, y, w=110, h=90, c="#ff8a5b"):
    return f'<path d="M{x - w / 2} {y - h} H{x + w / 2} L{x + w * .4:.0f} {y} H{x - w * .4:.0f} Z" fill="{c}" {O}/><rect x="{x - w / 2 - 8}" y="{y - h - 16}" width="{w + 16}" height="22" rx="6" fill="{c}" {O}/>'

def label(x, y, inner, rot=8):
    return f'<g transform="translate({x} {y}) rotate({rot})"><path d="M0 0 V60" stroke="#a0683a" stroke-width="6"/><rect x="-26" y="-50" width="52" height="56" rx="6" fill="#fff" {O4}/>{inner}</g>'

def leafy(x, y, s=1, n=5):
    lv = "".join(f'<ellipse cx="{(i - (n - 1) / 2) * 22}" cy="{-50 - abs(i - (n - 1) / 2) * -8}" rx="14" ry="30" fill="{LEAF}" {O4} transform="rotate({(i - (n - 1) / 2) * 22} {(i - (n - 1) / 2) * 22} -20)"/>' for i in range(n))
    return part("tilt", f'<g transform="translate({x} {y}) scale({s})">{lv}</g>', "50% 100%")

def carrots(x, y, s=1):
    tops = part("tilt", "".join(f'<path d="M0 0 l{dx} -60" stroke="{LEAF2}" stroke-width="8"/>' for dx in (-20, -6, 8, 22)), "50% 100%")
    return f'<g transform="translate({x} {y}) scale({s})">{tops}<path d="M-18 0 H18 L0 50 Z" fill="#ff8a1f" {O4}/></g>'

def pepperplant(x, y, s=1, c="#ef4b3c"):
    peps = "".join(f'<path d="M{px} {py} q-14 4 -12 26 q4 14 12 14 q8 0 12 -14 q2 -22 -12 -26 Z" fill="{cc}" {O4}/><path d="M{px} {py} v-8" stroke="{LEAF2}" stroke-width="5"/>' for px, py, cc in ((-30, -70, c), (26, -96, "#ffd23f"), (6, -40, c)))
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-120 M0 -60 L-40 -90 M0 -80 L40 -110" stroke="{LEAF2}" stroke-width="8"/>' + part("tilt", "".join(f'<ellipse cx="{lx}" cy="{ly}" rx="26" ry="14" fill="{LEAF}" {O4} transform="rotate({r} {lx} {ly})"/>' for lx, ly, r in ((-46, -96, -30), (46, -118, 30), (-20, -126, -60), (24, -60, 20))), "50% 100%") + peps + '</g>'

def tomatoplant(x, y, s=1):
    toms = "".join(f'<circle cx="{tx}" cy="{ty}" r="18" fill="#ef3b2c" {O4}/><path d="M{tx - 8} {ty - 16} l8 6 l8 -6" stroke="{LEAF2}" stroke-width="4" fill="none"/>' for tx, ty in ((-24, -80), (20, -130), (-14, -170), (26, -60)))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-230" stroke="#c98a4b" stroke-width="10"/><path d="M0 0 Q-20 -100 6 -220" fill="none" stroke="{LEAF2}" stroke-width="8"/>'
            + part("tilt", "".join(f'<ellipse cx="{lx}" cy="{ly}" rx="24" ry="13" fill="{LEAF}" {O4} transform="rotate({r} {lx} {ly})"/>' for lx, ly, r in ((-40, -110, -30), (34, -150, 30), (-36, -200, -20), (36, -90, 20))), "50% 100%") + toms + '</g>')

def beanpole(x, y, s=1, h=300):
    beans = "".join(f'<path d="M{bx} {by} q-6 30 4 54" fill="none" stroke="{K}" stroke-width="14"/><path d="M{bx} {by} q-6 30 4 54" fill="none" stroke="#7fd06a" stroke-width="7"/>' for bx, by in ((-20, -120), (24, -190), (-16, -240)))
    vine = f'<path d="M0 0 C-40 -50 40 -100 0 -150 C-40 -200 40 -250 0 -{h}" fill="none" stroke="{LEAF2}" stroke-width="7"/>'
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-{h + 20}" stroke="#a0683a" stroke-width="12"/>' + vine
            + part("tilt", "".join(f'<path d="M{lx} {ly} q20 -26 40 0 q-20 26 -40 0 Z" fill="{LEAF}" {O4}/>' for lx, ly in ((-50, -80), (10, -140), (-50, -200), (10, -260))), "50% 100%") + beans + '</g>')

def onion(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("tilt", "".join(f'<path d="M0 -20 q{dx * .3:.0f} -60 {dx} -130" fill="none" stroke="{K}" stroke-width="14"/><path d="M0 -20 q{dx * .3:.0f} -60 {dx} -130" fill="none" stroke="#6cc04a" stroke-width="7"/>' for dx in (-26, 0, 24)), "50% 100%")
            + f'<path d="M-26 0 Q-30 -40 0 -44 Q30 -40 26 0 Q14 14 0 14 Q-14 14 -26 0 Z" fill="#c9a2e8" {O4}/></g>')

def cucumbervine(x, y, w=260):
    cks = "".join(f'<rect x="{x + cx}" y="{y - 80}" width="30" height="78" rx="15" fill="#3f9f3a" {O4} transform="rotate({r} {x + cx + 15} {y - 40})"/>' for cx, r in ((30, -20), (120, 10), (200, -10)))
    lv = part("tilt", "".join(f'<path d="M{x + lx} {y - 70} q-40 -50 0 -90 q40 40 0 90 Z" fill="{LEAF}" {O4}/>' for lx in range(0, w, 60)), "50% 100%")
    return f'<path d="M{x} {y - 60} Q{x + w / 2} {y - 120} {x + w} {y - 60}" fill="none" stroke="{LEAF2}" stroke-width="7"/>' + lv + cks

def peatrellis(x, y, w=240, h=260):
    grid = "".join(f'<path d="M{x + i * w / 4:.0f} {y} V{y - h}" stroke="#c98a4b" stroke-width="7"/>' for i in range(5)) + "".join(f'<path d="M{x} {y - j * h / 4:.0f} H{x + w}" stroke="#c98a4b" stroke-width="7"/>' for j in range(1, 5))
    pods = "".join(f'<path d="M{px} {py} q20 -10 44 0 q-20 18 -44 0 Z" fill="#7fd06a" {O4}/>' + "".join(f'<circle cx="{px + 10 + k * 12}" cy="{py - 1}" r="4" fill="#3f9f3a"/>' for k in range(3)) for px, py in ((x + 20, y - 80), (x + 140, y - 140), (x + 60, y - 200), (x + 170, y - 60)))
    vine = f'<path d="M{x + 20} {y} C{x + 120} {y - 60} {x} {y - 120} {x + 120} {y - 170} S{x + 200} {y - 240} {x + 220} {y - h}" fill="none" stroke="{LEAF2}" stroke-width="7"/>'
    return grid + vine + part("tilt", "".join(f'<circle cx="{px}" cy="{py}" r="16" fill="{LEAF}" {O4}/>' for px, py in ((x + 90, y - 40), (x + 40, y - 150), (x + 190, y - 190), (x + 120, y - 230))), "50% 100%") + pods

def saladbowl(x, y, s=1):
    bits = "".join(f'<circle cx="{bx}" cy="{by}" r="{r}" fill="{c}" {O4}/>' for bx, by, r, c in ((-60, -30, 16, "#ef3b2c"), (-20, -46, 14, "#7fd06a"), (20, -36, 16, "#ffd23f"), (56, -26, 14, "#ff8a1f"), (-36, -60, 12, "#3f9f3a"), (30, -64, 12, "#ef3b2c")))
    return f'<g transform="translate({x} {y}) scale({s})">{bits}<path d="M-100 -20 H100 Q96 60 0 64 Q-96 60 -100 -20 Z" fill="#7cc7ff" {O}/></g>'

def birdy(x, y, s=.8, flip=False):
    return birdie(x, y, s, "#ef6f6c", "#ffd2d2", flip=flip)

LEO = "leo"
def gardener(x, y, s=.78, flip=False, **k):
    """Leo with his right hand up; flip=True mirrors him so the raised hand is on his left (he faces left)"""
    g = person(LEO, x, y, s, wave=True, **k)
    return f'<g transform="translate({2 * x} 0) scale(-1 1)">{g}</g>' if flip else g

def watering(x, y, s, target, flip=False, ground=None, arc=60):
    """Leo at x,y holding a hose up in his raised hand and spraying water onto target (tx, ty);
    ground = where the hose comes from along the bottom edge"""
    hx, hy = (x - 128 * s if flip else x + 128 * s), y - 478 * s
    tx, ty = target
    ang = math.degrees(math.atan2(ty - hy, tx - hx)) - (25 if tx > hx else -25)
    tipx, tipy = hx + 56 * math.cos(math.radians(ang)), hy + 56 * math.sin(math.radians(ang))
    gx = ground if ground is not None else (600 if flip else 0)
    hosepts = ((gx, 600), ((gx + x) / 2, 560), (x + (-30 if flip else 30), 580))
    return hose(hosepts, (hx, hy, ang)) + gardener(x, y, s, flip) + nozzle(hx, hy, ang) + spray(round(tipx), round(tipy), tx, ty, arc)

P = {}
# cover: Leo holds up a green watering hose over a row of bright pots, a bird on the fence
P["cover"] = svg("#bfe6ff", sun(90, 80, 40) + f'<rect y="440" width="600" height="160" fill="#b98a4a"/><path d="M0 440 H600" stroke="{K}" stroke-width="6"/>'
    + "".join(pot(px, 560, 100, 80, c) + leafy(px, 466, .9) for px, c in ((330, "#ef6f6c"), (440, "#ffd23f"), (540, "#7fd06a")))
    + watering(160, 590, .74, (440, 430)) + birdy(520, 110, .5, True))

# p3 I water the carrot plants.  A long raised bed of carrots, Leo on the right
P["p3"] = svg("#dff3ff", yard("#dff3ff", 420, "#8bd46a") + f'<rect x="20" y="460" width="330" height="70" rx="8" fill="#a0683a" {O}/><rect x="30" y="450" width="310" height="22" fill="#7a4f2a"/>'
    + "".join(carrots(cx, 462, .9) for cx in range(60, 340, 55)) + label(310, 400, f'<path d="M-8 -36 H8 L0 -6 Z" fill="#ff8a1f" {O4}/>')
    + watering(450, 590, .74, (200, 440), True))

# p4 I water the pepper plants.  On a balcony with railings above the city
P["p4"] = svg("#ffe2c6", building(10, 360, 120, 240, "#c9a2e8") + building(470, 360, 120, 280, "#9bb7d4") + f'<rect y="360" width="600" height="240" fill="#e8b468"/>'
    + "".join(f'<rect x="{bx}" y="360" width="12" height="110" fill="#fff" {O4}/>' for bx in range(10, 600, 50)) + f'<rect x="0" y="352" width="600" height="20" fill="#fff" {O4}/>'
    + pot(350, 590, 130, 100, "#3fbf7f") + pepperplant(350, 470, 1.1) + pot(500, 590, 110, 90, "#3fbf7f") + pepperplant(500, 480, .9, "#ff8a1f")
    + watering(150, 590, .74, (350, 340)))

# p5 I water the tomato plants.  Tall tomato vines up canes, a red bird flying over
P["p5"] = svg("#d9f5ff", yard("#d9f5ff", 430, "#8bd46a") + "".join(pot(px, 560, 120, 100, "#e0507d") + tomatoplant(px, 460, .95) for px in (80, 230))
    + watering(450, 590, .74, (240, 300), True) + part("flap", birdy(150, 110, .5)))

# p6 I water the green bean plants.  Beans climb three poles in a sunny allotment
P["p6"] = svg("#fff4cc", sun(500, 80, 44) + f'<rect y="430" width="600" height="170" fill="#9a6b45"/><path d="M0 430 H600" stroke="{K}" stroke-width="6"/>'
    + "".join(beanpole(bx, 470, .9) for bx in (300, 400, 500)) + watering(140, 590, .74, (390, 260), arc=50))

# p7 I water the onion plants.  A row of onions by a white fence and the house
P["p7"] = svg("#e8f0ff", yard("#e8f0ff", 400, "#8bd46a") + house(380, 400, 200, 160, "#ffd27a", "#3d4b5c")
    + "".join(f'<rect x="{fx}" y="320" width="16" height="90" fill="#fff" {O4}/>' for fx in range(0, 380, 40)) + f'<path d="M0 350 H370 M0 385 H370" stroke="#fff" stroke-width="10"/>'
    + f'<rect x="40" y="480" width="320" height="40" rx="18" fill="#9a6b45" {O4}/>' + "".join(onion(ox, 500, .8) for ox in range(70, 360, 60))
    + watering(480, 590, .74, (230, 440), True))

# p8 I water the cucumber plants.  Inside a glass greenhouse; a bird by the birdhouse outside
P["p8"] = svg("#e9fbe0", f'<rect x="20" y="80" width="560" height="430" fill="#d8f5ff" {O}/>' + "".join(f'<path d="M{gx} 80 V510" stroke="#9aa3ad" stroke-width="6"/>' for gx in range(120, 580, 100))
    + f'<path d="M20 80 L300 20 L580 80" fill="#e8fbff" {O}/><rect y="500" width="600" height="100" fill="#a0683a"/>' + cucumbervine(40, 500, 300)
    + watering(470, 590, .74, (200, 400), True))

# p9 I water the pea plants.  Peas climb a trellis by blue pots
P["p9"] = svg("#e0f2ff", yard("#e0f2ff", 440, "#8bd46a") + peatrellis(40, 560, 260, 300) + pot(380, 590, 100, 80, "#2f9be1") + leafy(380, 506, .8)
    + watering(490, 590, .7, (190, 340), True))

# p10 Grow, vegetables, grow! I want to make a salad!  Leo with a trowel dreams of a big salad bowl
P["p10"] = svg("#efe6ff", f'<rect y="460" width="600" height="140" fill="#8bd46a"/><path d="M0 460 H600" stroke="{K}" stroke-width="6"/>'
    + person(LEO, 150, 590, .8, wave=True, over=f'<g transform="translate(128 -478) rotate(-20)"><rect x="-8" y="-90" width="16" height="80" fill="#a0683a" {O4}/><path d="M-22 -90 L0 -160 L22 -90 Z" fill="#c9d1d9" {O4}/></g>')
    + thought(420, 200, 260, 200, saladbowl(420, 220, 1.0), (260, 280)) + birdy(520, 470, .55, True))

save("grow-vegetables-grow", P)
