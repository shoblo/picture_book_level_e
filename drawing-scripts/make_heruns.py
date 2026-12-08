"""He Runs — new pictures for Picture books 2nd.
A boy (kids.runner, seen from the side) runs towards a different place on each page.
Vehicles come from vehicles.py, the school from make_school, the house from make_trip, fruit from fruits.py.
Moving parts: his legs and arms swing, wheels turn, water ripples drift."""
import common
from pb2 import K, svg, save, part, stars, cloud, sun, grass
from kids import P, runner
from vehicles import plane, train, schoolbus
from make_school import building
from make_trip import house
from make_summer import tree
from fruits import fruit

BOY = P(style="short", hair="#1f1a17", shirt="#3fbf7f")
SKIN = "#8d5a3b"

def boy(x=170, y=560, s=.78):
    lines = f'<path d="M{x-150} {y-260} h60 M{x-170} {y-210} h70 M{x-150} {y-160} h50" stroke="{K}" stroke-width="6" opacity=".35"/>'
    return lines + runner(x, y, s, BOY, SKIN, shirt="#3fbf7f", pants="#2b4a8a", bag="#ff9f1c", shoes="#ef4b3c")

def ground(c="#9edc76", path="#f2d29b", y=470):
    return (f'<path d="M-10 {y} Q300 {y-30} 610 {y} V610 H-10 Z" fill="{c}" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-10 560 Q300 520 610 540" fill="none" stroke="{path}" stroke-width="60"/>')

def sailboat(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -40 V-300" stroke="{K}" stroke-width="10"/>'
            f'<path d="M8 -290 L130 -60 H8 Z" fill="#fff" stroke="{K}" stroke-width="6"/><path d="M-8 -250 L-100 -60 H-8 Z" fill="#ff8fb1" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-140 -40 H150 L110 20 H-110 Z" fill="#2f9be1" stroke="{K}" stroke-width="6"/></g>')

def shop(x, y):
    awn = "".join(f'<path d="M{x+i*40} {y-260} h40 v50 q-20 20 -40 0 Z" fill="{c}" stroke="{K}" stroke-width="5"/>' for i, c in enumerate(["#ef4b3c", "#fff"] * 3))
    return (f'<rect x="{x}" y="{y-280}" width="240" height="280" fill="#ffd27a" stroke="{K}" stroke-width="6"/>'
            f'<rect x="{x+20}" y="{y-190}" width="120" height="110" fill="#cfeaff" stroke="{K}" stroke-width="5"/>'
            f'<rect x="{x+160}" y="{y-180}" width="60" height="180" fill="#a0683a" stroke="{K}" stroke-width="5"/><circle cx="{x+172}" cy="{y-90}" r="6" fill="#ffd23f"/>' + awn
            + f'<rect x="{x-10}" y="{y-70}" width="160" height="70" fill="#c98a4b" stroke="{K}" stroke-width="5"/>'
            + fruit("apple", x + 30, y - 84, .45) + fruit("orange", x + 75, y - 84, .45) + fruit("lemon", x + 120, y - 84, .4))

def pool(x, y):
    ripples = part("drift", "".join(f'<path d="M{x+30+i*70} {y+40+(i%2)*30} q15 -10 30 0 t30 0" fill="none" stroke="#fff" stroke-width="5"/>' for i in range(4)))
    return (f'<rect x="{x}" y="{y}" width="320" height="130" rx="20" fill="#5ac8f5" stroke="{K}" stroke-width="6"/>' + ripples
            + f'<path d="M{x+40} {y-70} V{y+50} M{x+80} {y-70} V{y+50}" stroke="{K}" stroke-width="14"/><path d="M{x+40} {y-70} V{y+50} M{x+80} {y-70} V{y+50}" stroke="#c9d1d9" stroke-width="6"/>'
            f'<path d="M{x+40} {y-30} H{x+80} M{x+40} {y+10} H{x+80}" stroke="#c9d1d9" stroke-width="6"/>'
            + part("bob", f'<circle cx="{x+230}" cy="{y+50}" r="34" fill="#fff" stroke="{K}" stroke-width="5"/><path d="M{x+196} {y+50} Q{x+230} {y+20} {x+264} {y+50}" fill="#ef4b3c" stroke="{K}" stroke-width="4"/><path d="M{x+230} {y+16} Q{x+214} {y+50} {x+230} {y+84}" fill="none" stroke="#2f9be1" stroke-width="8"/>'))

pages = {}
pages["cover"] = svg("#e3f4ff", sun(500, 90, 40) + cloud(130, 90) + ground() + part("drift", cloud(400, 180, .7)) + boy(280, 570, .82))
pages["p3"] = svg("#e6f4ff", cloud(110, 90) + ground() + schoolbus(470, 470, .9) + boy())
pages["p4"] = svg("#eef6ff", cloud(130, 90) + ground(y=500) + '<rect x="-10" y="440" width="620" height="24" fill="#a0683a" stroke="#2b2118" stroke-width="5"/>'
    + train(420, 440, .75, "#7c4dff", 1) + boy())
pages["p5"] = svg("#dff3ff", sun(520, 80, 36) + '<rect x="-10" y="330" width="620" height="280" fill="#2f9be1"/>'
    + part("bob", sailboat(470, 360, .85)) + '<rect x="-10" y="430" width="420" height="190" fill="#c98a4b" stroke="#2b2118" stroke-width="6"/>'
    + "".join(f'<path d="M{x} 430 V610" stroke="#2b2118" stroke-width="4" opacity=".4"/>' for x in range(50, 420, 60)) + boy(170, 570))
pages["p6"] = svg("#dff1ff", cloud(140, 100) + '<rect x="-10" y="430" width="620" height="180" fill="#9aa3ad" stroke="#2b2118" stroke-width="5"/>'
    + "".join(f'<rect x="{x}" y="500" width="50" height="10" rx="4" fill="#fff"/>' for x in range(20, 600, 100)) + plane(460, 380, .8) + boy(170, 570))
pages["p7"] = svg("#e8f7ff", cloud(110, 100) + ground() + building(300, 440, 290, 200) + boy())
pages["p8"] = svg("#fff4e6", '<rect x="-10" y="470" width="620" height="140" fill="#c9d1d9" stroke="#2b2118" stroke-width="5"/>' + shop(330, 470) + boy(170, 570))
pages["p9"] = svg("#e9fbff", sun(510, 80, 36) + '<rect x="-10" y="400" width="620" height="210" fill="#f2e2c0" stroke="#2b2118" stroke-width="5"/>'
    + pool(260, 440) + boy(150, 560))
pages["p10"] = svg("#fff1dc", sun(90, 80, 36) + ground() + tree(560, 470, .8) + house(440, 470, 1.05, "#a9dfd0", "#ef4b3c") + boy())

save("he-runs", pages)
