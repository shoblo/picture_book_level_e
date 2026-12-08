"""We Count — new pictures for Picture books 4th.
Mia and Leo take turns counting little creatures in the garden: ten of each — ants, butterflies, flies, fleas
(on a dog), grubs, ladybugs, beetles, crickets, slugs and, at the end, ten hungry spiders.
Ten of each are scattered over the page so a child can count them.
Moving parts: wings flap, bugs bob and drift, eyes blink, the dog's tail wags."""
import random
from b4lib import *

_m = borrow("make_forestpath.py", ["ant"]) | borrow("make_spring.py", ["butterfly"]) | borrow("make_howmanylegs.py", ["spider"])
for _f in _m.values():
    _f.__globals__.setdefault("O", O); _f.__globals__.setdefault("O4", O4)
ant, butterfly, spider = _m["ant"], _m["butterfly"], _m["spider"]

def fly(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})">' + part("flap", f'<ellipse cx="-10" cy="-16" rx="12" ry="18" fill="#dff4ff" fill-opacity=".8" {O4}/>', "100% 100%") + part("flapR", f'<ellipse cx="10" cy="-16" rx="12" ry="18" fill="#dff4ff" fill-opacity=".8" {O4}/>', "0% 100%") + f'<ellipse rx="14" ry="18" fill="#3d4450" {O4}/><circle cx="-6" cy="-12" r="5" fill="#ef4b3c"/><circle cx="6" cy="-12" r="5" fill="#ef4b3c"/></g>'
def grub(x, y, s=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-30 -10 Q-30 -40 0 -40 Q30 -40 30 -10 Q30 20 6 20" fill="none" stroke="{K}" stroke-width="30"/><path d="M-30 -10 Q-30 -40 0 -40 Q30 -40 30 -10 Q30 20 6 20" fill="none" stroke="#fff3d6" stroke-width="20"/><circle cx="-30" cy="-6" r="12" fill="#d9a85a" {O4}/></g>'
def ladybug(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><circle cx="0" cy="-26" r="14" fill="{K}"/><ellipse rx="30" ry="28" fill="#ef4b3c" {O4}/><path d="M0 -28 V28" stroke="{K}" stroke-width="3"/>'
            + "".join(f'<circle cx="{dx}" cy="{dy}" r="6" fill="{K}"/>' for dx, dy in ((-14, -8), (14, -8), (-12, 12), (12, 12))) + '</g>')
def cricket(x, y, s=1, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})"><path d="M-20 0 L-50 -40 L-60 10 M10 6 L20 26 M-6 6 L-12 26" fill="none" stroke="#3f8f3a" stroke-width="6"/>'
            f'<ellipse cx="0" cy="-6" rx="34" ry="14" fill="#6cc04a" {O4}/><circle cx="34" cy="-10" r="12" fill="#6cc04a" {O4}/><circle cx="38" cy="-14" r="3" fill="{K}"/>'
            f'<path d="M40 -20 Q60 -60 80 -50 M44 -18 Q70 -40 90 -30" fill="none" stroke="{K}" stroke-width="3"/></g>')

def spots(n=10, seed=1, box=(250, 60, 580, 560), mind=70):
    """n points spread over the box, not too close together"""
    r = random.Random(seed); pts = []
    while len(pts) < n:
        p = (r.randint(box[0], box[2]), r.randint(box[1], box[3]))
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > mind ** 2 for q in pts): pts.append(p)
    return pts

def lens_kid(who, x=130, y=590, s=.46):
    """a child holding up a magnifying glass"""
    lx, ly = x + 128 * s, y - 478 * s
    return kid(who, x, y, s, "lookup", wave=True) + f'<circle cx="{lx+30:.0f}" cy="{ly-34:.0f}" r="36" fill="#dff4ff" fill-opacity=".5" stroke="{K}" stroke-width="9"/><path d="M{lx:.0f} {ly:.0f} l14 -10" stroke="#a0683a" stroke-width="12"/>'

def page(bg, who, bugs, ground=430, gc="#9fd47a"):
    return svg(bg, yard(bg, ground, gc) + bugs + lens_kid(who))

def ten(fn, seed, cls="bob", **box):
    return part(cls, "".join(fn(x, y, i) for i, (x, y) in enumerate(spots(10, seed, **box))))

P = {}
# cover: Mia and Leo with magnifying glasses, ladybugs and butterflies all around
P["cover"] = svg("#dff3ff", yard("#dff3ff", 440) + lens_kid("mia", 120, 590, .44) + lens_kid("leo", 330, 590, .44)
    + part("bob", "".join(ladybug(x, y, .6, x % 90) for x, y in ((480, 520), (540, 470), (90, 560)))) + part("drift", "".join(butterfly(x, y, .8, c) for x, y, c in ((470, 160, "#ff9f1c"), (300, 100, "#7c4dff"), (120, 120, "#ff5fa2")))))

P["p3"] = page("#fff1d6", "mia", ten(lambda x, y, i: ant(x, y, .5), 3, "drift", box=(270, 300, 560, 570), mind=78), 420, "#c9a05a")
P["p4"] = page("#e8f7ff", "leo", ten(lambda x, y, i: butterfly(x, y, .8, ("#ff9f1c", "#7c4dff", "#ff5fa2", "#2f9be1", "#ffd23f")[i % 5]), 4, "drift", box=(300, 60, 570, 400)))
P["p5"] = page("#eef7ff", "mia", ten(lambda x, y, i: fly(x, y, 1.0), 5, "drift", box=(250, 60, 580, 400)))
dog = sniffer(420, 580, .75, c="#fff8ee", patch="#a8643a")
fleas = part("twinkle", "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#3d2a1e"/><path d="M{x-6} {y+4} l-6 6 M{x+6} {y+4} l6 6" stroke="#3d2a1e" stroke-width="2"/>' for x, y in spots(10, 6, box=(350, 420, 540, 520), mind=26)))
P["p6"] = svg("#fff4e0", yard("#fff4e0", 430) + dog + fleas + lens_kid("leo"))
P["p7"] = page("#f2e6d6", "mia", ten(lambda x, y, i: grub(x, y, .6, i * 30), 7, box=(280, 330, 560, 570), mind=76), 400, "#a98a5a")
P["p8"] = page("#e6f7e0", "leo", ten(lambda x, y, i: ladybug(x, y, .9, i * 33), 8, box=(260, 100, 580, 560)))
P["p9"] = page("#eef0e0", "mia", ten(lambda x, y, i: beetle(x, y, .42, i * 37), 9, box=(280, 100, 550, 540), mind=80))
P["p10"] = page("#e6f7e0", "leo", ten(lambda x, y, i: cricket(x, y, .6, i % 2 == 0), 10, box=(280, 110, 520, 560), mind=88))
P["p11"] = page("#e3eef0", "mia", ten(lambda x, y, i: slug(x, y, .3), 11, "drift", box=(270, 400, 560, 580), mind=55), 380, "#8fc47a")
# p12 We can count ten hungry spiders.  Both kids, ten spiders hanging from a web
web = f'<g stroke="#fff" stroke-width="3" fill="none">' + "".join(f'<path d="M420 120 L{420+260*math.cos(math.radians(a)):.0f} {120+260*math.sin(math.radians(a)):.0f}"/>' for a in range(0, 360, 30)) + "".join(f'<circle cx="420" cy="120" r="{r}"/>' for r in (60, 120, 180)) + '</g>'
P["p12"] = svg("#3a4466", f'<rect width="600" height="600" fill="#3a4466"/>' + web + ten(lambda x, y, i: spider(x, y, .3), 12, box=(240, 80, 580, 420), mind=60)
    + f'<path d="M-10 480 Q300 460 610 480 V610 H-10 Z" fill="#5a7a4a" {O}/>' + lens_kid("mia", 90, 590, .4) + lens_kid("leo", 230, 590, .4))

save("we-count", P)
