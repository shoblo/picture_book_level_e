import os, math, random
OUT = "/home/claude/site/books/fido-gets-dressed"
os.makedirs(OUT, exist_ok=True)
K = "#2b2118"
S = f'stroke="{K}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
FUR, FUR2, CREAM, EAR = "#f2b25c", "#e39a3e", "#fff1d6", "#8b5a2b"

def fido(items=()):
    it = set(items); o = []
    if "cape" in it:
        o.append(f'<path d="M232 345 C150 400 90 480 70 550 C200 575 400 575 530 550 C510 480 450 400 368 345 Z" fill="#e8402f" {S}/>'
                 f'<path d="M110 520 q40 -20 70 10 M490 520 q-40 -20 -70 10" fill="none" stroke="#b5291d" stroke-width="5"/>')
    o.append(f'<path d="M380 470 C430 470 450 430 440 390" fill="none" stroke="{K}" stroke-width="32" stroke-linecap="round"/>'
             f'<path d="M380 470 C430 470 450 430 440 390" fill="none" stroke="{FUR}" stroke-width="20" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="210" cy="495" rx="48" ry="38" fill="{FUR2}" {S}/><ellipse cx="390" cy="495" rx="48" ry="38" fill="{FUR2}" {S}/>')
    o.append(f'<ellipse cx="300" cy="430" rx="105" ry="100" fill="{FUR}" {S}/>')
    o.append(f'<ellipse cx="300" cy="430" rx="55" ry="68" fill="{CREAM}"/>')
    if "sweater" in it:
        o.append(f'<path d="M205 400 C205 350 240 335 300 335 C360 335 395 350 395 400 L392 470 C340 490 260 490 208 470 Z" fill="#3fae49" {S}/>'
                 '<path d="M206 420 H394 M207 448 H393" stroke="#fff" stroke-width="9"/>'
                 f'<path d="M255 340 q45 25 90 0" fill="none" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="M255 340 q45 25 90 0" fill="none" stroke="#2f8a3b" stroke-width="12" stroke-linecap="round"/>')
    for x in (247, 315):
        o.append(f'<rect x="{x}" y="425" width="38" height="100" rx="17" fill="{FUR}" {S}/>')
        if "sweater" in it:
            o.append(f'<rect x="{x-4}" y="418" width="46" height="58" rx="16" fill="#3fae49" {S}/><rect x="{x-4}" y="462" width="46" height="14" rx="6" fill="#2f8a3b" {S}/>')
        if "boots" in it:
            o.append(f'<path d="M{x-6} 478 h50 v40 q0 12 -12 12 h-34 q-10 0 -10 -10 z" fill="#ef3b2d" {S}/><path d="M{x-6} 516 h50" stroke="{K}" stroke-width="5"/>'
                     f'<rect x="{x-6}" y="474" width="50" height="12" rx="5" fill="#ffd23f" {S}/>')
        else:
            o.append(f'<ellipse cx="{x+19}" cy="522" rx="24" ry="12" fill="{CREAM}" {S}/>')
    if "boots" in it:
        o.append(f'<ellipse cx="190" cy="525" rx="32" ry="14" fill="#ef3b2d" {S}/><ellipse cx="410" cy="525" rx="32" ry="14" fill="#ef3b2d" {S}/>')
    if "scarf" in it:
        o.append(f'<path d="M225 335 q75 40 150 0 l6 28 q-81 46 -162 0 z" fill="#ff9f1c" {S}/>'
                 f'<path d="M335 355 l26 110 l-36 6 l-14 -104 z" fill="#ff9f1c" {S}/>'
                 '<path d="M245 345 v28 M275 352 v28 M305 355 v28 M335 352 v26 M365 345 v26 M338 395 l34 -5 M344 425 l34 -5" stroke="#ffd23f" stroke-width="9"/>'
                 f'<path d="M325 471 l-4 14 M337 470 l0 15 M349 468 l4 14 M359 466 l6 13" stroke="{K}" stroke-width="4" stroke-linecap="round"/>')
    if "cape" in it:
        o.append(f'<circle cx="300" cy="350" r="16" fill="#ffd23f" {S}/>')
    # head
    o.append(f'<path d="M222 205 C175 215 165 300 195 345 C215 345 232 300 236 255 Z" fill="{EAR}" {S}/>'
             f'<path d="M378 205 C425 215 435 300 405 345 C385 345 368 300 364 255 Z" fill="{EAR}" {S}/>')
    o.append(f'<circle cx="300" cy="260" r="96" fill="{FUR}" {S}/>')
    o.append(f'<ellipse cx="336" cy="242" rx="30" ry="27" fill="#a8692e"/>')
    o.append(f'<ellipse cx="300" cy="302" rx="52" ry="38" fill="{CREAM}"/>')
    if "sunglasses" in it:
        heart = lambda cx: f'<path transform="translate({cx} 236)" d="M0 26 C-40 2 -34 -24 -14 -24 C-6 -24 0 -16 0 -12 C0 -16 6 -24 14 -24 C34 -24 40 2 0 26 Z" fill="#2b2b4a" stroke="#ef3b2d" stroke-width="8" stroke-linejoin="round"/>'
        o.append(heart(264) + heart(336) + '<path d="M286 228 q14 -8 28 0" fill="none" stroke="#ef3b2d" stroke-width="7"/><path d="M228 228 l-20 -6 M372 228 l20 -6" stroke="#ef3b2d" stroke-width="7" stroke-linecap="round"/>'
                 '<path d="M250 224 l8 -6 M322 224 l8 -6" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".7"/>')
    elif "mask" in it:
        o.append(f'<path d="M206 236 C220 205 270 212 300 228 C330 212 380 205 394 236 C390 266 350 276 300 256 C250 276 210 266 206 236 Z" fill="#7c4dff" {S}/>'
                 '<path d="M206 236 l-26 -14 M394 236 l26 -14" stroke="#7c4dff" stroke-width="9" stroke-linecap="round"/>'
                 f'<ellipse cx="262" cy="242" rx="17" ry="14" fill="#fff" {S}/><ellipse cx="338" cy="242" rx="17" ry="14" fill="#fff" {S}/>'
                 f'<circle cx="264" cy="244" r="7" fill="{K}"/><circle cx="340" cy="244" r="7" fill="{K}"/>')
    else:
        o.append(f'<circle cx="265" cy="245" r="13" fill="{K}"/><circle cx="269" cy="240" r="4.5" fill="#fff"/>'
                 f'<circle cx="336" cy="245" r="13" fill="{K}"/><circle cx="340" cy="240" r="4.5" fill="#fff"/>')
    o.append(f'<ellipse cx="300" cy="284" rx="20" ry="14" fill="{K}"/><ellipse cx="294" cy="279" rx="6" ry="3.5" fill="#fff" opacity=".6"/>'
             f'<path d="M300 298 v12 M280 312 q20 14 40 0" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round"/>'
             f'<path d="M292 318 q8 26 18 0" fill="#ff7d8f" stroke="{K}" stroke-width="4"/>'
             '<circle cx="245" cy="290" r="11" fill="#ff8fa3" opacity=".5"/><circle cx="355" cy="290" r="11" fill="#ff8fa3" opacity=".5"/>')
    # hats
    if "beanie" in it:
        o.append(f'<path d="M212 222 C212 140 388 140 388 222 Z" fill="#2f7de1" {S}/>'
                 '<path d="M250 160 v58 M300 150 v68 M350 160 v58" stroke="#1f5fb5" stroke-width="6"/>'
                 f'<rect x="205" y="208" width="190" height="30" rx="14" fill="#5ea8f0" {S}/>'
                 f'<circle cx="300" cy="140" r="24" fill="#fff" {S}/>')
    if "rainhat" in it:
        o.append(f'<path d="M232 200 C232 130 368 130 368 200 Z" fill="#ffd23f" {S}/>'
                 f'<path d="M180 205 C200 185 400 185 420 205 C430 225 410 232 400 222 C360 205 240 205 200 222 C188 232 170 225 180 205 Z" fill="#ffd23f" {S}/>'
                 '<path d="M240 196 q60 -14 120 0" fill="none" stroke="#e0a800" stroke-width="6"/>')
    if "sunhat" in it:
        o.append(f'<ellipse cx="300" cy="200" rx="160" ry="34" fill="#f3d38a" {S}/>'
                 f'<path d="M230 200 C230 120 370 120 370 200 Z" fill="#f3d38a" {S}/>'
                 f'<path d="M232 182 q68 14 136 0 l1 16 q-69 14 -138 0 z" fill="#ff5fa2" {S}/>'
                 + "".join(f'<circle cx="{360+12*math.cos(a*1.2566):.1f}" cy="{172+12*math.sin(a*1.2566):.1f}" r="9" fill="#fff" stroke="{K}" stroke-width="3"/>' for a in range(5))
                 + f'<circle cx="360" cy="172" r="7" fill="#ffd23f" stroke="{K}" stroke-width="3"/>'
                 '<path d="M180 205 q30 8 60 10 M360 215 q30 -2 60 -10" fill="none" stroke="#d4ad5a" stroke-width="4"/>')
    if "wizard" in it:
        o.append(f'<path d="M222 200 L310 30 L378 200 Z" fill="#6a3fd6" {S}/>'
                 f'<ellipse cx="300" cy="204" rx="120" ry="24" fill="#6a3fd6" {S}/>'
                 + "".join(f'<path transform="translate({x} {y}) scale({s})" d="M0 -14 L4 -4 L14 -4 L6 3 L9 13 L0 7 L-9 13 L-6 3 L-14 -4 L-4 -4 Z" fill="#ffd23f"/>' for x, y, s in [(300, 150, 1.2), (330, 100, .8), (270, 180, .8), (345, 175, .9), (310, 60, .6)])
                 + f'<circle cx="310" cy="30" r="12" fill="#ffd23f" {S}/>')
    return "".join(o)

def svg(bg, scene, items, top=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600">\n<rect width="600" height="600" rx="40" fill="{bg}"/>\n{scene}\n{fido(items)}\n{top}\n</svg>\n'

random.seed(3)
def dots(n, color, r=(4, 8), y=(20, 560)):
    return "".join(f'<circle cx="{random.randint(20,580)}" cy="{random.randint(*y)}" r="{random.randint(*r)}" fill="{color}"/>' for _ in range(n))
def stars(n, y=(30, 300)):
    return "".join(f'<path transform="translate({random.randint(30,570)} {random.randint(*y)}) scale({random.uniform(.4,.8):.2f})" d="M0 -14 L4 -4 L14 -4 L6 3 L9 13 L0 7 L-9 13 L-6 3 L-14 -4 L-4 -4 Z" fill="#fff6b0"/>' for _ in range(n))
FLOOR = lambda c: f'<rect x="0" y="470" width="600" height="130" fill="{c}"/>'
GRASS = '<path d="M0 470 q300 -30 600 0 v130 h-600 z" fill="#8bd46a"/>'

pages = {}
# cover: clothesline of outfits
line = (f'<path d="M20 70 Q300 120 580 70" fill="none" stroke="{K}" stroke-width="4"/>'
  f'<g transform="translate(95 85) rotate(-6)"><path d="M-40 0 h80 l20 30 l-16 10 l-10 -12 v62 h-68 v-62 l-10 12 l-16 -10 z" fill="#3fae49" {S}/><path d="M-30 40 h60" stroke="#fff" stroke-width="7"/></g>'
  f'<g transform="translate(225 105)"><path d="M-28 0 h56 v34 h-56 z M-28 30 h56 l14 26 h-70 z" fill="#ef3b2d" {S}/></g>'
  f'<g transform="translate(370 100) rotate(4)"><path d="M-40 40 C-40 -10 40 -10 40 40 Z" fill="#2f7de1" {S}/><circle cy="-6" r="13" fill="#fff" {S}/></g>'
  f'<g transform="translate(500 82) rotate(8)"><path d="M-12 0 h24 l4 90 h-32 z" fill="#ff9f1c" {S}/><path d="M-12 30 h26 M-12 60 h28" stroke="#ffd23f" stroke-width="8"/></g>'
  + "".join(f'<rect x="{x}" y="{y}" width="10" height="22" rx="3" fill="#c8964f" stroke="{K}" stroke-width="3"/>' for x, y in [(90, 72), (220, 90), (365, 88), (495, 74)]))
pages["cover"] = svg("#fff3e0", FLOOR("#f6d7a7") + line, ("sunglasses",))
pages["p3"] = svg("#ffe9d6", FLOOR("#e9c79a") + f'<rect x="400" y="60" width="150" height="130" rx="10" fill="#cfe8ff" {S}/><path d="M475 60 v130 M400 125 h150" stroke="{K}" stroke-width="6"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#fff"/>' for x, y in [(420,80),(455,110),(500,78),(530,105),(430,150),(490,165),(520,140),(460,175)]), ("sweater",))
pages["p4"] = svg("#dbe9f5", FLOOR("#b9c7d3") + f'<ellipse cx="300" cy="540" rx="230" ry="38" fill="#7fc3ee" {S}/><ellipse cx="90" cy="490" rx="60" ry="14" fill="#7fc3ee"/>', ("sweater", "boots"))
pages["p5"] = svg("#dff0ff", '<path d="M0 460 q300 -40 600 0 v140 h-600 z" fill="#ffffff" stroke="#c8dff2" stroke-width="4"/>' + dots(40, "#ffffff", (5, 9), (20, 450)), ("sweater", "boots", "beanie"))
leaves = "".join(f'<path transform="translate({random.randint(30,570)} {random.randint(40,560)}) rotate({random.randint(0,360)})" d="M0 -16 C12 -8 12 8 0 16 C-12 8 -12 -8 0 -16 Z" fill="{random.choice(["#ff9f1c", "#ef3b2d", "#e0a800", "#c0632d"])}" stroke="{K}" stroke-width="3"/>' for _ in range(14))
pages["p6"] = svg("#fff1dc", FLOOR("#e8c27a") + leaves, ("scarf",))
rain = "".join(f'<path d="M{x} {y} l-6 18" stroke="#5ea8f0" stroke-width="5" stroke-linecap="round"/>' for x, y in [(random.randint(20, 580), random.randint(20, 440)) for _ in range(40)])
pages["p7"] = svg("#cfe2f3", FLOOR("#a9b8c6") + rain + f'<ellipse cx="300" cy="545" rx="220" ry="34" fill="#7fc3ee" {S}/>', ("scarf", "boots", "rainhat"))
pages["p8"] = svg("#bfe8ff", '<rect x="0" y="330" width="600" height="80" fill="#2f9be1"/><path d="M0 340 q30 -10 60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0" fill="none" stroke="#fff" stroke-width="5"/>'
  '<rect x="0" y="400" width="600" height="200" fill="#f6d79a"/><circle cx="90" cy="90" r="48" fill="#ffd23f"/>', ("sunglasses",))
flowers = "".join(f'<g transform="translate({x} {y})">' + "".join(f'<circle cx="{11*math.cos(a*1.2566):.1f}" cy="{11*math.sin(a*1.2566):.1f}" r="9" fill="{c}" stroke="{K}" stroke-width="3"/>' for a in range(5)) + f'<circle r="6" fill="#ffd23f" stroke="{K}" stroke-width="3"/></g>' for x, y, c in [(60, 500, "#ff5fa2"), (120, 560, "#7c4dff"), (480, 510, "#ef3b2d"), (545, 555, "#2f9be1"), (90, 440, "#ff9f1c")])
pages["p9"] = svg("#dff3ff", GRASS + '<circle cx="510" cy="90" r="46" fill="#ffd23f"/>' + flowers, ("sunglasses", "sunhat"))
clouds = "".join(f'<g fill="#fff"><circle cx="{x}" cy="{y}" r="26"/><circle cx="{x+30}" cy="{y-10}" r="32"/><circle cx="{x+62}" cy="{y}" r="24"/></g>' for x, y in [(40, 90), (440, 140), (60, 420), (470, 470)])
pages["p10"] = svg("#9fd5ff", clouds, ("cape",))
pages["p11"] = svg("#4b3f8f", '<circle cx="500" cy="100" r="40" fill="#ffe58a"/>' + stars(14) + FLOOR("#2f2860"), ("cape", "mask"))
pages["p12"] = svg("#2a2f66", f'<path d="M520 70 a46 46 0 1 0 30 80 a36 36 0 1 1 -30 -80 z" fill="#ffe58a"/>' + stars(20, (20, 460)) + FLOOR("#1f2350"), ("cape", "mask", "wizard"))

for n, s in pages.items():
    open(f"{OUT}/{n}.svg", "w").write(s)
print("ok")
