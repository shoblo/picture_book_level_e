"""Bird Colors — new pictures for Picture books 2nd.
One new perching bird drawing in many colours (plus an owl and a rainbow bird).
Moving parts: wings flap, eyes blink, water drops and petals twinkle."""
import math
import common
from pb2 import K, S, svg, save, part, eyes, stars, cloud, grass, sun, shadow
from common import sunflower
from animals import bird

def branch(x1, y1, x2, y2, leaves="#5bbf4a", n=3, w=22):
    lv = ""
    for i in range(n):
        t = (i + .6) / (n + .4); lx, ly = x1 + (x2-x1)*t, y1 + (y2-y1)*t
        lv += f'<path d="M{lx:.0f} {ly:.0f} q20 -46 60 -40 q-14 44 -60 40 Z" fill="{leaves}" stroke="{K}" stroke-width="5"/>' if leaves else ""
    return (f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{K}" stroke-width="{w+12}"/><path d="M{x1} {y1} L{x2} {y2}" stroke="#a0683a" stroke-width="{w}"/>' + lv)

def owl(x, y, s=1):
    o = f'stroke="{K}" stroke-width="6"'
    eyes_ = part("blink", "".join(f'<circle cx="{ex}" cy="-70" r="30" fill="#fff" {o}/><circle cx="{ex}" cy="-66" r="15" fill="{K}"/><circle cx="{ex+5}" cy="-72" r="5" fill="#fff"/>' for ex in (-36, 36)))
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-80 -110 L-70 -170 L-30 -126 Z M80 -110 L70 -170 L30 -126 Z" fill="#8a5a33" {o}/>'
            f'<ellipse cx="0" cy="-30" rx="96" ry="120" fill="#a8703f" {o}/><ellipse cx="0" cy="10" rx="62" ry="74" fill="#e8c79a"/>'
            + "".join(f'<path d="M{vx} {vy} q10 10 20 0" fill="none" stroke="#a8703f" stroke-width="5"/>' for vx, vy in ((-30, -10), (10, -10), (-10, 20), (-30, 50), (10, 50)))
            + part("flap", f'<path d="M-90 -40 Q-130 30 -70 80 Q-60 20 -90 -40 Z" fill="#8a5a33" {o}/>', "100% 0%")
            + part("flapR", f'<path d="M90 -40 Q130 30 70 80 Q60 20 90 -40 Z" fill="#8a5a33" {o}/>', "0% 0%")
            + f'<path d="M-76 -100 Q-36 -130 0 -96 Q36 -130 76 -100 Q70 -40 0 -36 Q-70 -40 -76 -100 Z" fill="#c48a52" {o}/>'
            + eyes_ + f'<path d="M-12 -46 L12 -46 L0 -22 Z" fill="#ff9f1c" stroke="{K}" stroke-width="4"/>'
            f'<path d="M-30 88 v14 M-14 88 v14 M14 88 v14 M30 88 v14" stroke="#e08a2a" stroke-width="7"/></g>')

def rainbow(cx, cy, r, w=22):
    cs = ["#ef4b3c", "#ff9f1c", "#ffd23f", "#3fbf7f", "#2f9be1", "#7c4dff"]
    return "".join(f'<path d="M{cx-r+i*w} {cy} A{r-i*w} {r-i*w} 0 0 1 {cx+r-i*w} {cy}" fill="none" stroke="{c}" stroke-width="{w}"/>' for i, c in enumerate(cs))

def blossom(x, y, s=1, c="#ffb3d1"):
    return (f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<circle cx="{14*math.cos(a):.0f}" cy="{14*math.sin(a):.0f}" r="11" fill="{c}" stroke="{K}" stroke-width="3"/>' for a in [i*2*math.pi/5 for i in range(5)])
            + f'<circle r="7" fill="#ffd23f" stroke="{K}" stroke-width="3"/></g>')

pages = {}
# cover: birds of many colours sitting on a wire
wire = f'<path d="M-10 330 Q300 400 610 330" fill="none" stroke="{K}" stroke-width="6"/><rect x="40" y="320" width="14" height="300" fill="#8a5a33" stroke="{K}" stroke-width="5"/>'
cov = [(130, 282, "#ef4b3c", "#ffb0a8", "#c02e22", True), (240, 300, "#ffd23f", "#fff3b0", "#f0a800", False),
       (350, 300, "#2f9be1", "#bfe3ff", "#1d6fb8", False), (460, 280, "#9b6bff", "#e2d4ff", "#6a3fd0", True)]
pages["cover"] = svg("#fff6e0", sun(510, 80, 38) + cloud(140, 100) + wire
    + "".join(bird(bx, by, .62, b, bl, w, crest=(w if c else None), flip=(i % 2 == 1)) for i, (bx, by, b, bl, w, c) in enumerate(cov)))

# p3 green parrot on a leafy branch
pages["p3"] = svg("#e6f7ff", cloud(470, 90) + branch(40, 470, 600, 420, "#3fae49", 4)
    + bird(300, 340, 1.4, "#55c94a", "#b6f08f", "#2e9a3a", beak="#ffd23f", hook=True, tail="long"))

# p4 yellow bird on top of a sunflower
pages["p4"] = svg("#e8f0ff", cloud(120, 100) + grass(500)
    + sunflower(330, 400, 1.6, stem=260) + bird(330, 280, 1.15, "#ffd23f", "#fff3a6", "#f0b400"))

# p5 red bird with a crest on a snowy pine branch
snow = "".join(f'<circle cx="{fx}" cy="{fy}" r="{r}" fill="#fff"/>' for fx, fy, r in ((60, 60, 6), (180, 120, 5), (420, 70, 7), (540, 160, 5), (90, 250, 5), (500, 280, 6), (300, 40, 4)))
needles = "".join(f'<path d="M{nx} 440 l-30 40 M{nx} 440 l30 40" stroke="#2f7a4a" stroke-width="8"/>' for nx in range(20, 600, 40))
pages["p5"] = svg("#dbe9f5", part("twinkle", snow) + branch(-10, 440, 610, 440, None, 0, 24) + needles
    + f'<path d="M-10 424 Q300 400 610 424 L610 436 L-10 436 Z" fill="#fff" stroke="{K}" stroke-width="4"/>'
    + bird(300, 330, 1.35, "#e53935", "#ff8a80", "#b71c1c", crest="#e53935", mask=True, tail="fan"))

# p6 blue bird on a birdhouse roof
house = (f'<rect x="330" y="300" width="170" height="190" rx="8" fill="#ffd27a" stroke="{K}" stroke-width="6"/><circle cx="415" cy="380" r="30" fill="{K}"/>'
         f'<path d="M310 310 L415 220 L520 310 Z" fill="#ef4b3c" stroke="{K}" stroke-width="6"/><rect x="400" y="490" width="30" height="120" fill="#a0683a" stroke="{K}" stroke-width="6"/>')
pages["p6"] = svg("#fff1e0", cloud(120, 110) + grass(520) + house
    + bird(250, 330, 1.25, "#2f7de1", "#bfe3ff", "#1a4fa8", tail="up"))

# p7 purple bird splashing in a bird bath
bath = (f'<path d="M260 470 h80 l20 120 h-120 Z" fill="#d6d1e8" stroke="{K}" stroke-width="6"/>'
        f'<path d="M110 430 Q300 520 490 430 Z" fill="#d6d1e8" stroke="{K}" stroke-width="6"/><path d="M130 432 Q300 470 470 432 Z" fill="#7fd3ff"/>')
drops = part("twinkle", "".join(f'<path d="M{dx} {dy} q-10 16 0 22 q10 -6 0 -22 Z" fill="#7fd3ff" stroke="#2f7de1" stroke-width="3"/>' for dx, dy in ((150, 330), (450, 320), (130, 400), (480, 390), (300, 220))))
pages["p7"] = svg("#e9fbe9", grass(520, "#9edc76") + bath + drops + bird(300, 370, 1.15, "#8e44d8", "#d7b8ff", "#5e2aa8", flapping=True))

# p8 pink bird with a crest in a blossom tree
pages["p8"] = svg("#eaf6ff", branch(-10, 420, 610, 380, None, 0, 24) + branch(420, 392, 560, 280, None, 0, 14)
    + part("twinkle", "".join(blossom(bx, by, s) for bx, by, s in ((60, 400, 1.1), (160, 380, .9), (470, 360, 1.1), (540, 300, 1), (560, 410, .9), (100, 150, .8), (520, 120, .7))))
    + bird(300, 300, 1.3, "#ff7fb3", "#ffd0e4", "#e0508f", crest="#ff5fa2"))

# p9 brown owl on a fence post at sunset
pages["p9"] = svg("#ffe0b8", f'<circle cx="470" cy="140" r="70" fill="#ffb36b"/>' + cloud(150, 110)
    + f'<path d="M0 470 Q300 440 600 470 V600 H0 Z" fill="#a8cf6a"/><rect x="200" y="400" width="200" height="210" rx="14" fill="#a0683a" stroke="{K}" stroke-width="6"/>'
    + owl(300, 300, 1.1))

# p10 orange bird in an orange tree
oranges = part("bob", "".join(f'<circle cx="{ox}" cy="{oy}" r="24" fill="#ff8a1f" stroke="{K}" stroke-width="5"/><path d="M{ox} {oy-24} q6 -12 16 -10" fill="none" stroke="#3f8f3a" stroke-width="5"/>' for ox, oy in ((110, 200), (490, 170), (520, 520), (80, 520))))
pages["p10"] = svg("#f0f8e6", f'<circle cx="300" cy="300" r="300" fill="#bfe58f"/>' + branch(-10, 450, 610, 450, "#3fae49", 4) + oranges
    + bird(300, 340, 1.3, "#ff7a1a", "#ffc48a", "#d4550a"))

# p11 gray pigeon on a rooftop
roofs = (f'<rect x="-10" y="420" width="620" height="200" fill="#c97a5a" stroke="{K}" stroke-width="6"/>'
         + "".join(f'<path d="M-10 {ry} H610" stroke="#a65d42" stroke-width="5"/>' for ry in (470, 520, 570))
         + f'<rect x="440" y="300" width="80" height="120" fill="#b5553a" stroke="{K}" stroke-width="6"/><rect x="430" y="290" width="100" height="24" fill="#8a3e2a" stroke="{K}" stroke-width="6"/>')
pages["p11"] = svg("#dff1ff", cloud(130, 100) + cloud(420, 160, .8) + roofs
    + bird(260, 340, 1.3, "#9aa3ad", "#d9dee3", "#6f7a85", beak="#5a5f66"))

# p12 rainbow bird flying under a rainbow
rb = bird(300, 340, 1.35, "#3fbf7f", "#ffd23f", "#2f7de1", beak="#ffd23f", crest="#ff9f1c", tail="fan", flapping=True, head="#ef4b3c")
rb = rb.replace('<path d="M-50 10 L-140 50', '<path d="M-50 10 L-140 50 L-130 80 L-110 70 L-112 96 L-40 40 Z" fill="#9b6bff" stroke="#2b2118" stroke-width="6" transform="rotate(-25 -50 10)"/><path d="M-50 10 L-140 50', 1)
pages["p12"] = svg("#e9f4ff", rainbow(300, 560, 290, 22) + cloud(70, 550, 1.7) + cloud(530, 550, 1.7) + part("bob", rb))

save("bird-colors", pages)
