"""Opposites — new pictures for Picture books 2nd.
Pairs of pages: up/down on a seesaw, on/off with a lamp, open/closed with a front door,
fast (a race car) and slow (a snail), then an elephant and a mouse for the reader to name
(big/small). Big arrows point the way. Moving parts: eyes blink, wheels spin, the snail's eyes wag, light rays twinkle."""
import common, math
from pb2 import K, svg, save, part, stars, cloud, sun, grass
from kids import P, kid
from vehicles import familycar
from animals import sitter

O = f'stroke="{K}" stroke-width="6"'
A = (P(style="cap", hair="#3b2414", shirt="#ffd23f", cap="#ef4b3c"), "#c68a5c")
B = (P(style="braids", hair="#e0b25a", shirt="#ff8fb1", bow="#7c4dff"), "#f6d5b8")

def arrow(x, y, up=True, c="#ef4b3c"):
    d = "M0 -70 L50 -10 H20 V70 H-20 V-10 H-50 Z" if up else "M0 70 L50 10 H20 V-70 H-20 V10 H-50 Z"
    return part("bob", f'<path transform="translate({x} {y})" d="{d}" fill="{c}" {O}/>')

def seesaw(tilt):
    """tilt > 0: left end up. Kid A sits on the left, kid B on the right."""
    L, R = (-200, 200)
    ly, ry = -tilt, tilt
    plank = f'<path d="M{300+L} {400+ly} L{300+R} {400+ry}" stroke="{K}" stroke-width="30"/><path d="M{300+L} {400+ly} L{300+R} {400+ry}" stroke="#ff9f1c" stroke-width="18"/>'
    def rider(p, skin, expr, x, y):   # a kid sitting on the plank at x, y
        sh = p["shirt"]
        return (f'<path d="M{x-40} {y-8} Q{x-44} {y-80} {x} {y-84} Q{x+44} {y-80} {x+40} {y-8} Z" fill="{sh}" {O}/>'
                f'<path d="M{x-30} {y-60} L{x-60} {y-6} M{x+30} {y-60} L{x+60} {y-6}" stroke="{K}" stroke-width="22"/><path d="M{x-30} {y-60} L{x-60} {y-6} M{x+30} {y-60} L{x+60} {y-6}" stroke="{sh}" stroke-width="12"/>'
                + kid(p, skin, expr, x, y - 130, .5, body=False))
    kids = (rider(*A, "excited" if tilt > 0 else "happy", 300 + L + 40, 400 + ly - 10 + (20 if tilt > 0 else -20))
            + rider(*B, "excited" if tilt < 0 else "happy", 300 + R - 40, 400 + ry - 10 - (20 if tilt > 0 else -20)))
    return (f'<path d="M300 400 L250 500 H350 Z" fill="#2f9be1" {O}/>' + kids + plank)

def park(c="#dff3ff"):
    return f'<rect width="600" height="600" fill="{c}"/>' + cloud(470, 80) + grass(490, "#9edc76")

def lamp(on):
    glow = (part("twinkle", f'<circle cx="300" cy="230" r="170" fill="#fff36b" opacity=".45"/>' + "".join(f'<path d="M{300+120*math.cos(a):.0f} {230+120*math.sin(a):.0f} L{300+165*math.cos(a):.0f} {230+165*math.sin(a):.0f}" stroke="#ffb627" stroke-width="10" stroke-linecap="round"/>' for a in [i*math.pi/6 for i in range(12)]))
            if on else "")
    shade = "#ffd23f" if on else "#9a8f6a"
    switch = (f'<rect x="470" y="160" width="70" height="110" rx="10" fill="#fff" {O}/><rect x="492" y="{180 if on else 214}" width="26" height="36" rx="6" fill="{"#3fbf7f" if on else "#9aa3ad"}" {O}/>')
    return (glow + f'<path d="M230 300 L260 160 H340 L370 300 Z" fill="{shade}" {O}/><path d="M300 300 V460" stroke="{K}" stroke-width="16"/><path d="M300 300 V460" stroke="#c9d1d9" stroke-width="8"/>'
            f'<ellipse cx="300" cy="470" rx="90" ry="22" fill="#7c4dff" {O}/>' + switch)

def door(open_):
    house = (f'<rect x="80" y="160" width="440" height="330" fill="#ffd27a" {O}/><path d="M60 170 L300 40 L540 170 Z" fill="#ef4b3c" {O}/>'
             f'<rect x="400" y="230" width="90" height="80" rx="6" fill="#cfeaff" {O}/><path d="M445 230 V310 M400 270 H490" stroke="{K}" stroke-width="4"/>')
    if open_:
        inside = (f'<rect x="200" y="260" width="130" height="230" fill="#fff4b0" {O}/>'
                  + f'<g transform="translate(265 485) scale(.38)">' + sitter(0, 0, 1, "bear", True) + '</g>'
                  + f'<path d="M200 260 L140 290 V500 L200 490 Z" fill="#2f9be1" {O}/><circle cx="160" cy="390" r="7" fill="#ffd23f" {O}/>')
    else:
        inside = f'<rect x="200" y="260" width="130" height="230" fill="#2f9be1" {O}/><circle cx="310" cy="380" r="9" fill="#ffd23f" {O}/><path d="M220 300 H310 M220 400 H310" stroke="#1d6fb8" stroke-width="6"/>'
    return house + inside + f'<rect x="-10" y="490" width="620" height="120" fill="#9edc76" {O}/><path d="M220 490 L180 610 H350 L310 490 Z" fill="#e6c79a" {O}/>'

def snail(x, y, s=1):
    shell = "".join(f'<circle r="{r}" fill="{c}" {O}/>' for r, c in ((90, "#ff9f43"), (62, "#ffb86b"), (34, "#ff9f43")))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-160 0 Q-150 -40 -100 -40 H140 Q190 -40 190 0 Z" fill="#b8e08a" {O}/>'
            + part("wag", f'<path d="M150 -40 L170 -110 M175 -40 L205 -100" stroke="{K}" stroke-width="7"/><circle cx="170" cy="-114" r="12" fill="#fff" {O}/><circle cx="205" cy="-104" r="12" fill="#fff" {O}/><circle cx="172" cy="-114" r="5" fill="{K}"/><circle cx="207" cy="-104" r="5" fill="{K}"/>', "0% 100%")
            + f'<path d="M150 -14 Q164 -4 178 -14" fill="none" stroke="{K}" stroke-width="4"/>'
            + f'<g transform="translate(0 -100)">{shell}</g></g>')

def mouse(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M50 -20 Q120 -10 110 -70" fill="none" stroke="{K}" stroke-width="6"/>'
            f'<ellipse cx="0" cy="-40" rx="56" ry="42" fill="#b9c3cf" {O}/><circle cx="-50" cy="-80" r="34" fill="#b9c3cf" {O}/>'
            f'<circle cx="-70" cy="-116" r="20" fill="#f4c6d0" {O}/><circle cx="-30" cy="-118" r="20" fill="#f4c6d0" {O}/>'
            + part("blink", f'<circle cx="-62" cy="-84" r="6" fill="{K}"/><circle cx="-38" cy="-84" r="6" fill="{K}"/>') + f'<circle cx="-50" cy="-66" r="7" fill="#ff8fa3" {O}/></g>')

pages = {}
pages["cover"] = svg("#fff3c9", '<rect x="300" width="300" height="600" fill="#e3f3ff"/>' + grass(500, "#9edc76")
    + sitter(170, 560, .9, "elephant") + mouse(470, 560, .9) + arrow(90, 120, True, "#ef4b3c") + arrow(510, 120, False, "#2f9be1"))
pages["p3"] = svg("#dff3ff", park() + seesaw(110) + arrow(300, 140, True))
pages["p4"] = svg("#e8f7e0", park("#e8f7e0") + seesaw(-110) + arrow(300, 150, False, "#2f9be1"))
pages["p5"] = svg("#fff6dc", '<rect width="600" height="600" fill="#fff6dc"/>' + lamp(True))
pages["p6"] = svg("#3b4470", '<rect width="600" height="600" fill="#3b4470"/>' + stars([(80, 80, .8), (160, 140, .6), (520, 360, .7)], "#fff6a8") + lamp(False))
pages["p7"] = svg("#dff3ff", '<rect width="600" height="600" fill="#dff3ff"/>' + sun(520, 60, 30) + door(True))
pages["p8"] = svg("#e9f6ff", '<rect width="600" height="600" fill="#e9f6ff"/>' + cloud(520, 70, .8) + door(False))
road = '<rect x="-10" y="420" width="620" height="190" fill="#7d8792" stroke="#2b2118" stroke-width="5"/>' + "".join(f'<rect x="{x}" y="505" width="50" height="10" rx="4" fill="#fff"/>' for x in range(10, 600, 100))
speed = f'<path d="M30 300 h90 M10 350 h110 M40 400 h80" stroke="{K}" stroke-width="8" opacity=".4"/>'
pages["p9"] = svg("#e6f4ff", '<rect width="600" height="600" fill="#e6f4ff"/>' + cloud(450, 90) + road + speed + familycar(350, 470, .85, "#ef4b3c"))
pages["p10"] = svg("#f0fbe6", '<rect width="600" height="600" fill="#f0fbe6"/>' + sun(510, 80, 34) + grass(470, "#9edc76")
    + '<path d="M40 540 H200" stroke="#cfe8ff" stroke-width="14" stroke-linecap="round" opacity=".9"/>' + snail(330, 560, 1.15))
# This is ___. This is ___. — big and small, for the reader to say
pages["p11"] = svg("#fff0e6", '<rect width="600" height="600" fill="#fff0e6"/>' + cloud(110, 80) + grass(480, "#9edc76")
    + sitter(200, 570, 1.25, "elephant") + mouse(470, 570, .7)
    + part("bob", f'<text x="470" y="390" text-anchor="middle" font-family="Fredoka,Arial,sans-serif" font-weight="700" font-size="90" fill="#7cc7ff" stroke="{K}" stroke-width="4">?</text>'))

save("opposites", pages)
