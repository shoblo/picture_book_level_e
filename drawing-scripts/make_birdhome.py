"""Bird Goes Home — new pictures for Picture books 2nd.
A new flying bird (teal with an orange chest) flies over scenes built from the older
helpers: barn (make_farm), buildings and cars (make_city), houses (make_trip),
mountains and pines (make_water), trees (make_summer).
Moving parts: wings flap, eyes blink, car wheels turn, chicks bob."""
import re, math
import common
from pb2 import K, S, svg, save, part, eyes, stars, cloud, grass, sun, shadow, hills
from make_farm import barn
from make_city import building, car
from make_trip import house
from make_water import mountains, pine
from make_summer import tree

def flyer(x, y, s=1, flip=False, wings_up=True):
    o = f'stroke="{K}" stroke-width="6"'
    back = part("flap", f'<path d="M-30 -30 Q-70 -140 20 -190 Q70 -120 50 -36 Z" fill="#1f8a8a" {o}/>'
                f'<path d="M0 -60 Q10 -130 36 -160 M14 -50 Q26 -110 40 -130" fill="none" stroke="{K}" stroke-width="4" opacity=".4"/>', "30% 100%")
    front = part("flapR", f'<path d="M-10 -20 Q-100 -110 -40 -200 Q40 -150 60 -30 Z" fill="#2bb3b1" {o}/>'
                 f'<path d="M0 -60 Q-20 -120 -10 -170 M20 -50 Q4 -110 8 -150" fill="none" stroke="{K}" stroke-width="4" opacity=".4"/>', "60% 100%")
    body = (f'<path d="M-70 0 L-160 -30 L-150 0 L-170 20 L-150 34 L-70 24 Z" fill="#1f8a8a" {o}/>'
            f'<ellipse cx="0" cy="0" rx="92" ry="50" fill="#2bb3b1" {o}/><path d="M-20 30 Q40 50 80 10 Q60 -10 20 0 Q-10 10 -20 30 Z" fill="#ff9f43"/>'
            f'<circle cx="84" cy="-26" r="44" fill="#2bb3b1" {o}/><path d="M60 -6 Q90 12 116 -10 Q100 -2 70 -20 Z" fill="#ff9f43"/>'
            + eyes([(98, -38)], 9) + f'<path d="M124 -40 L160 -26 L124 -14 Z" fill="#ffd23f" {o}/>'
            '<ellipse cx="104" cy="-12" rx="10" ry="6" fill="#ff8fa3" opacity=".75"/>'
            f'<path d="M-20 44 l-16 20 M10 46 l-12 22" stroke="#e08a2a" stroke-width="7"/>')
    f = -1 if flip else 1
    return part("bob", f'<g transform="translate({x} {y}) scale({s*f} {s})">' + back + body + front + '</g>')

def spin_wheels(svgtxt):
    """make the wheels of make_city cars turn (adds a spoke so the turn shows)"""
    def rep(m):
        cx, cy, r = m.group(1), m.group(2), float(m.group(3))
        return part("spin", m.group(0) + f'<path d="M{cx} {float(cy)-r*.9:.0f} V{float(cy)+r*.9:.0f}" stroke="#d7dde3" stroke-width="5"/>')
    return re.sub(r'<circle cx="(-?[\d.]+)" cy="(-?[\d.]+)" r="([\d.]+)" fill="#2b2118"/><circle cx="[^"]+" cy="[^"]+" r="[^"]+" fill="#d7dde3"/>', rep, svgtxt)

def bush(x, y, s=1, c="#5bbf4a"):
    return f'<g transform="translate({x} {y}) scale({s})" fill="{c}" stroke="{K}" stroke-width="5"><circle cx="-30" cy="-20" r="30"/><circle cx="10" cy="-36" r="36"/><circle cx="44" cy="-18" r="28"/><rect x="-60" y="-20" width="130" height="20" rx="10" stroke="none"/></g>'

def picnic_table(x, y, s=1, c="#ff9f43"):
    o = f'stroke="{K}" stroke-width="6"'
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-70 -60 L-100 40 M70 -60 L100 40" stroke="{K}" stroke-width="18"/><path d="M-70 -60 L-100 40 M70 -60 L100 40" stroke="{c}" stroke-width="8"/>'
            f'<rect x="-150" y="-10" width="300" height="20" rx="6" fill="{c}" {o}/>'
            f'<rect x="-120" y="-80" width="240" height="24" rx="6" fill="{c}" {o}/></g>')

def chick(x, y, s=1, c="#ffe14d"):
    return part("bob", f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="40" ry="44" fill="{c}" stroke="{K}" stroke-width="5"/>'
                + eyes([(-14, -10), (14, -10)], 6) + f'<path d="M-12 4 L0 24 L12 4 Z" fill="#ff8a1f" stroke="{K}" stroke-width="4"/>'
                f'<path d="M-4 -44 q4 -16 12 -10" fill="none" stroke="{K}" stroke-width="4"/></g>', "50% 100%")

pages = {}
# cover: bird flying over hills along a dotted path towards a tree with a nest
nest_tree = (tree(470, 470, .9) + f'<path d="M400 300 Q470 340 540 300 Q520 330 470 334 Q420 330 400 300 Z" fill="#c98a3a" stroke="{K}" stroke-width="5"/>')
pages["cover"] = svg("#dff3ff", sun(90, 90, 36) + cloud(300, 80) + hills(460) + nest_tree
    + f'<path d="M60 380 Q160 300 220 330 T400 290" fill="none" stroke="{K}" stroke-width="5" stroke-dasharray="4 16" opacity=".5"/>'
    + flyer(210, 270, .85))

# p3 over a big tree
pages["p3"] = svg("#d9f0ff", cloud(470, 100) + hills(470, "#a8dd7c", "#7cc95a") + tree(330, 600, 1.15) + flyer(230, 230, .85))

# p4 over the farm
silo = f'<rect x="420" y="300" width="80" height="200" fill="#c9d1d9" stroke="{K}" stroke-width="6"/><path d="M420 300 Q460 240 500 300 Z" fill="#9aa3ad" stroke="{K}" stroke-width="6"/><path d="M420 350 H500 M420 400 H500 M420 450 H500" stroke="{K}" stroke-width="4" opacity=".4"/>'
fields = '<path d="M-10 480 L610 450 V610 H-10 Z" fill="#e3b04b"/>' + "".join(f'<path d="M-10 {500+i*28} L610 {470+i*30}" stroke="#c99436" stroke-width="6"/>' for i in range(5))
pages["p4"] = svg("#e3f4ff", cloud(110, 90) + '<path d="M-10 420 Q300 380 610 420 V610 H-10 Z" fill="#8bd46a" stroke="#2b2118" stroke-width="5"/>'
    + silo + barn(270, 500, .8) + fields + flyer(200, 220, .8))

# p5 over the city
city = (building(20, 600, 110, 260, "#f7a1b8") + building(120, 600, 100, 330, "#9cc8f0") + building(210, 600, 120, 220, "#ffd27a")
        + building(320, 600, 100, 300, "#a9dfd0") + building(410, 600, 90, 360, "#c9b8f0") + building(490, 600, 110, 250, "#f4b183"))
pages["p5"] = svg("#fff0dd", sun(500, 80, 34) + city + flyer(250, 210, .8))

# p6 over the street (houses on both sides)
road = (f'<rect x="-10" y="440" width="620" height="90" fill="#7d8792" stroke="{K}" stroke-width="5"/>'
        + "".join(f'<rect x="{dx}" y="480" width="50" height="10" rx="4" fill="#fff"/>' for dx in range(10, 600, 100))
        + '<rect x="-10" y="530" width="620" height="80" fill="#8bd46a"/>')
lamp = f'<rect x="520" y="300" width="12" height="140" fill="#5a6470" stroke="{K}" stroke-width="4"/><circle cx="526" cy="296" r="18" fill="#ffe680" stroke="{K}" stroke-width="5"/>'
pages["p6"] = svg("#e8f4ff", cloud(470, 90) + '<rect x="-10" y="360" width="620" height="90" fill="#8bd46a"/>'
    + house(110, 440, .9, "#ffd27a", "#ef4b3c") + house(280, 440, .9, "#a9dfd0", "#2f7de1") + house(440, 440, .9, "#f7a1b8", "#7c4dff")
    + lamp + road + flyer(250, 220, .8))

# p7 over the picnic tables in the park
pages["p7"] = svg("#e0f5ff", cloud(130, 100) + '<path d="M-10 380 Q300 350 610 380 V610 H-10 Z" fill="#8bd46a" stroke="#2b2118" stroke-width="5"/>'
    + bush(90, 400, 1) + bush(520, 400, .9) + picnic_table(170, 530, .8, "#ff9f43") + picnic_table(440, 500, .7, "#2f9be1")
    + flyer(290, 230, .85))

# p8 over the cars
cars = (car(130, 470, .7, "#ef4b3c") + car(380, 470, .7, "#ffd23f") + car(250, 570, .7, "#2f9be1", flip=True) + car(520, 570, .7, "#3fbf7f", flip=True))
pages["p8"] = svg("#e9f6ff", cloud(480, 90) + '<rect x="-10" y="380" width="620" height="230" fill="#7d8792" stroke="#2b2118" stroke-width="5"/>'
    + "".join(f'<rect x="{dx}" y="490" width="50" height="10" rx="4" fill="#fff"/>' for dx in range(10, 600, 100))
    + spin_wheels(cars) + flyer(240, 220, .85))

# p9 over the mountains
pages["p9"] = svg("#d6ecff", cloud(110, 90) + mountains(520) + '<path d="M-10 500 Q300 470 610 500 V610 H-10 Z" fill="#8bd46a" stroke="#2b2118" stroke-width="5"/>'
    + pine(80, 560, 140) + pine(520, 570, 160) + pine(450, 560, 110) + flyer(280, 220, .8))

# p10 home: the bird lands at its nest; two chicks wait
nest = (f'<path d="M180 460 Q170 560 330 560 Q490 560 480 460 Z" fill="#c98a3a" stroke="{K}" stroke-width="6"/>'
        + "".join(f'<path d="M{190+i*30} 470 q20 30 40 10" fill="none" stroke="#a0683a" stroke-width="5"/>' for i in range(10)))
branch = f'<path d="M-10 560 L610 540" stroke="{K}" stroke-width="40"/><path d="M-10 560 L610 540" stroke="#a0683a" stroke-width="28"/>'
leaves = "".join(f'<path d="M{lx} {ly} q30 -50 80 -40 q-20 50 -80 40 Z" fill="#5bbf4a" stroke="{K}" stroke-width="5"/>' for lx, ly in ((20, 500), (520, 480), (40, 120), (470, 80)))
pages["p10"] = svg("#d9f0ff", leaves + branch + chick(270, 440, 1) + chick(370, 450, .9, "#fff07a") + nest + flyer(170, 270, .75))

save("bird-goes-home", pages)
