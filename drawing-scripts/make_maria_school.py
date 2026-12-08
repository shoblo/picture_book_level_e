"""Maria Goes to School — new pictures for Picture books 2nd.
Maria (same as make_maria_pumpkins.py) and her little brother get ready for school.
Different scenes from Carlos Goes to School: height chart, pencil case, drawing a rainbow,
paper lunch bag, Dad's hug and the school bus. Moving parts: eyes blink, crayons and eraser wag,
hearts twinkle, bus wheels turn."""
import common, math
from pb2 import K, svg, save, part, stars, cloud, sun, grass
from kids import P, kid, arm, fullkid
from make_classroom import pencil, crayon
from make_school import building
from vehicles import schoolbus
from fruits import fruit

MARIA = P(style="bun", hair="#2b1a10", shirt="#7c4dff")
BRO = P(style="cap", hair="#2b1a10", shirt="#3fbf7f", cap="#ef4b3c")
DAD = P(style="short", hair="#2b1a10", shirt="#2f9be1")
SKIN = "#d9a066"
O = f'stroke="{K}" stroke-width="5"'

def hold2(p, y=212):
    sh = p["shirt"]
    return arm(f"M-150 250 Q-120 {y} -70 {y+2}", sh, -64, y, SKIN) + arm(f"M150 250 Q120 {y} 70 {y+2}", sh, 64, y, SKIN)

def room(c="#fff3e0", floor="#e0b47a"):
    return f'<rect width="600" height="600" fill="{c}"/><rect x="-10" y="480" width="620" height="130" fill="{floor}" stroke="{K}" stroke-width="6"/>'

def maria(expr="happy", x=300, y=300, s=1.0, arms="", over=""):
    return kid(MARIA, SKIN, expr, x, y, s, arms=arms, over=over)

pages = {}
# cover: Maria and her brother walking to school with their backpacks
pages["cover"] = svg("#dff3ff", cloud(110, 80) + sun(520, 80, 34) + building(170, 420, 420, 220) + grass(420, "#9edc76")
    + '<path d="M80 610 Q250 500 380 420" fill="none" stroke="#e6c79a" stroke-width="70"/>'
    + fullkid(180, 570, .62, MARIA, SKIN, ("shirt", "pants", "shoes", "backpack"), wave=True, colors={"shirt": "#7c4dff", "bag": "#ffb627"})
    + fullkid(330, 560, .5, BRO, SKIN, ("shirt", "pants", "shoes", "backpack"), colors={"shirt": "#3fbf7f", "bag": "#ef4b3c"}))

# p3 backpack: putting it on, by the coat pegs
pegs = f'<rect x="60" y="120" width="480" height="24" rx="10" fill="#a0683a" {O}/>' + "".join(f'<circle cx="{x}" cy="160" r="12" fill="#ffd23f" {O}/>' for x in (120, 240, 360, 480))
coat = (f'<path d="M420 166 L380 196 L366 330 H396 L402 236 V344 H498 V236 L504 330 H534 L520 196 L480 166 Q450 186 420 166 Z" fill="#ef6f6f" {O}/>'
        f'<path d="M450 186 V344" stroke="{K}" stroke-width="4"/><circle cx="462" cy="230" r="5" fill="{K}"/><circle cx="462" cy="270" r="5" fill="{K}"/>')
pages["p3"] = svg("#e9f6ff", room("#e9f6ff") + pegs + coat
    + fullkid(260, 560, .82, MARIA, SKIN, ("shirt", "pants", "shoes", "backpack"), colors={"shirt": "#7c4dff", "bag": "#ffb627"})
    + stars([(120, 260, 1), (400, 420, .8)], "#ffb627"))

# p4 pencils: a zip pencil case full of pencils
case = (pencil(-50, 120, .3, -12, "#ef4b3c") + pencil(-10, 110, .3, -4, "#2f9be1") + pencil(30, 115, .3, 6, "#ffd23f") + pencil(66, 125, .3, 14, "#3fbf7f")
        + f'<path d="M-110 150 H110 Q120 150 120 160 V250 Q120 262 108 262 H-108 Q-120 262 -120 250 V160 Q-120 150 -110 150 Z" fill="#ff8fb1" {O}/>'
        f'<path d="M-110 162 H110" stroke="{K}" stroke-width="4" stroke-dasharray="8 6"/><circle cx="96" cy="162" r="9" fill="#ffd23f" {O}/>')
pages["p4"] = svg("#fff0f6", room("#fff0f6") + maria("happy", 300, 290, 1.0, over=case + hold2(MARIA, 230)))

# p5 ruler: measuring how tall she is on the wall chart
chart = (f'<rect x="380" y="40" width="90" height="440" rx="8" fill="#ffd23f" {O}/>'
         + "".join(f'<path d="M380 {y} h{30 if (y // 40) % 2 == 0 else 18}" stroke="{K}" stroke-width="4"/>' for y in range(60, 480, 20))
         + "".join(f'<text x="452" y="{y+8}" text-anchor="middle" font-family="Fredoka,Arial,sans-serif" font-weight="700" font-size="22" fill="{K}">{n}</text>' for n, y in zip(range(10, 0, -1), range(80, 480, 40))))
pages["p5"] = svg("#e8f7e0", room("#e8f7e0") + chart + fullkid(270, 560, .85, MARIA, SKIN, ("shirt", "pants", "shoes"), wave=True, colors={"shirt": "#7c4dff"})
    + f'<path d="M300 124 H400" stroke="#ef4b3c" stroke-width="6" stroke-dasharray="10 8"/>')

# p6 eraser: rubbing out a wobbly line on her drawing
desk = f'<rect x="-10" y="420" width="620" height="200" fill="#c98a4b" {O}/>'
paper = (f'<rect x="300" y="440" width="240" height="140" rx="6" fill="#fff" {O}/><path d="M340 540 V490 L390 460 L440 490 V540 Z" fill="none" stroke="#2f9be1" stroke-width="5"/>'
         f'<path d="M460 470 q10 20 20 0 q10 -20 20 0" fill="none" stroke="#9aa3ad" stroke-width="4" stroke-dasharray="4 6"/>')
eraser = part("wag", f'<g transform="translate(480 500) rotate(-25)"><rect x="-36" y="-20" width="72" height="40" rx="10" fill="#fff" {O}/><rect x="6" y="-20" width="30" height="40" rx="8" fill="#ff8fb1" {O}/></g>', "50% 50%")
pages["p6"] = svg("#f3ecff", '<rect width="600" height="600" fill="#f3ecff"/>' + maria("happy", 200, 270, .95) + desk + paper + eraser
    + f'<path d="M330 470 Q420 440 470 490" fill="none" stroke="{K}" stroke-width="44"/><path d="M330 470 Q420 440 470 490" fill="none" stroke="#7c4dff" stroke-width="32"/><circle cx="476" cy="496" r="20" fill="{SKIN}" {O}/>')

# p7 crayons: drawing a rainbow
rain = "".join(f'<path d="M{190+i*12} 540 A{110-i*12} {80-i*10} 0 0 1 {410-i*12} 540" fill="none" stroke="{c}" stroke-width="12"/>' for i, c in enumerate(["#ef4b3c", "#ff9f1c", "#ffd23f", "#3fbf7f", "#2f9be1"]))
cr = "".join(crayon(x, y, c, r) for x, y, c, r in ((100, 470, "#ef4b3c", 20), (520, 470, "#3fbf7f", -30), (540, 560, "#ffd23f", 10), (80, 570, "#2f9be1", -15)))
pages["p7"] = svg("#fff6dc", '<rect width="600" height="600" fill="#fff6dc"/>' + maria("excited", 300, 230, .8) + desk
    + f'<rect x="150" y="440" width="300" height="140" rx="6" fill="#fff" {O}/>' + rain + part("wag", cr, "50% 50%"))

# p8 sweater: a cosy yellow sweater with hearts
hearts = "".join(f'<path transform="translate({x} {y})" d="M0 10 C-16 -2 -14 -16 -5 -16 C-1 -16 0 -12 0 -10 C0 -12 1 -16 5 -16 C14 -16 16 -2 0 10 Z" fill="#ef4b3c"/>' for x, y in ((-90, 170), (-30, 230), (40, 180), (100, 240), (-100, 290), (60, 300)))
SW = dict(MARIA, shirt="#ffd23f")
pages["p8"] = svg("#e6f4ff", room("#e6f4ff") + kid(SW, SKIN, "happy", 300, 290, 1.0, over=hearts
    + arm("M-150 230 Q-230 200 -210 90", "#ffd23f", -210, 80, SKIN) + arm("M150 230 Q230 200 210 90", "#ffd23f", 210, 80, SKIN)))

# p9 brother: holding hands with her little brother
pages["p9"] = svg("#fff0e6", room("#fff0e6") + stars([(300, 120, 1.2)], "#ff8fb1")
    + fullkid(210, 560, .82, MARIA, SKIN, ("shirt", "pants", "shoes"), colors={"shirt": "#7c4dff"})
    + fullkid(400, 560, .62, BRO, SKIN, ("shirt", "pants", "shoes"), colors={"shirt": "#3fbf7f", "pants": "#c98a4b"})
    + f'<path d="M290 380 Q320 400 345 420" fill="none" stroke="{K}" stroke-width="30"/><path d="M290 380 Q320 400 345 420" fill="none" stroke="{SKIN}" stroke-width="18"/>')

# p10 lunch: a paper lunch bag with a sandwich and an apple
bag = (f'<path d="M-90 120 H90 L100 270 H-100 Z" fill="#c9a36b" {O}/><path d="M-90 120 L-70 100 H70 L90 120" fill="#b08850" {O}/>'
       f'<path d="M-60 120 L-50 60 H40 L60 120 Z" fill="#ffe0a0" {O}/><path d="M-56 96 H54" stroke="#3fbf7f" stroke-width="10"/>')
pages["p10"] = svg("#f0f8e6", room("#f0f8e6") + fruit("apple", 510, 440, .9) + maria("happy", 290, 280, 1.0, over=bag + hold2(MARIA, 230)))

# p11 hug: Dad hugs Maria and her brother
hearts2 = part("twinkle", "".join(f'<path transform="translate({x} {y}) scale({s})" d="M0 18 C-30 -4 -26 -28 -10 -28 C-3 -28 0 -22 0 -18 C0 -22 3 -28 10 -28 C26 -28 30 -4 0 18 Z" fill="#ff5fa2" stroke="{K}" stroke-width="3"/>' for x, y, s in ((90, 100, 1.5), (510, 90, 1.3), (520, 260, 1), (80, 280, 1))))
pages["p11"] = svg("#ffe6ef", hearts2 + kid(DAD, "#c68a5c", "happy", 300, 190, .95) + kid(MARIA, SKIN, "happy", 210, 420, .72) + kid(BRO, SKIN, "happy", 410, 450, .62))

# p12 ride: the school bus
pages["p12"] = svg("#dff3ff", cloud(110, 90) + sun(510, 80, 34) + '<rect x="-10" y="480" width="620" height="130" fill="#7d8792" stroke="#2b2118" stroke-width="5"/>'
    + "".join(f'<rect x="{x}" y="545" width="50" height="10" rx="4" fill="#fff"/>' for x in range(10, 600, 100))
    + schoolbus(290, 560, 1.15, faces=[(MARIA, SKIN), (BRO, SKIN), (P(style="braids", hair="#e0b25a", shirt="#ff8fb1", bow="#ffd23f"), "#f6d5b8"), (P(style="messy", hair="#1f1a17", shirt="#2fb5a8"), "#8d5a3b")]))

save("maria-goes-to-school", pages)
