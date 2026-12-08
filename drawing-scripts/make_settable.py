"""I Set the Table — new pictures for Picture books 2nd.
The table is seen from above; one more thing is put on each page, and a child's hand reaches in
to place the new thing (sparkles twinkle next to it). Moving parts: the hand bobs, flowers sway, sparkles twinkle."""
import common, math
from pb2 import K, svg, save, part, stars
from kids import P, kid

O = f'stroke="{K}" stroke-width="5"'
SKIN = "#c68a5c"

def cloth():
    checks = "".join(f'<rect x="{x}" y="{y}" width="40" height="40" fill="#7cc7ff" opacity=".45"/>' for x in range(60, 540, 80) for y in range(70, 540, 80))
    checks += "".join(f'<rect x="{x}" y="{y}" width="40" height="40" fill="#7cc7ff" opacity=".45"/>' for x in range(100, 540, 80) for y in range(110, 540, 80))
    return f'<rect x="60" y="70" width="480" height="470" rx="14" fill="#fff"/>' + checks + f'<rect x="60" y="70" width="480" height="470" rx="14" fill="none" stroke="{K}" stroke-width="6"/>'

def plate():   return f'<circle cx="300" cy="330" r="110" fill="#ffd23f" {O}/><circle cx="300" cy="330" r="76" fill="#ffe680" stroke="#e0b020" stroke-width="5"/>'
def napkin():  return f'<path d="M110 250 H180 L180 430 H110 Z" fill="#ff8fb1" {O}/><path d="M110 250 L180 430" stroke="#e0508f" stroke-width="4"/>'
def fork():    return f'<g transform="translate(145 340)"><rect x="-6" y="-20" width="12" height="110" rx="6" fill="#c9d1d9" {O}/><path d="M-16 -80 V-30 Q-16 -14 0 -14 Q16 -14 16 -30 V-80 M-5 -80 V-34 M5 -80 V-34" fill="#c9d1d9" {O}/></g>'
def knife():   return f'<g transform="translate(445 340)"><rect x="-6" y="10" width="12" height="80" rx="6" fill="#c9d1d9" {O}/><path d="M-6 10 V-90 Q14 -70 10 10 Z" fill="#e6ebef" {O}/></g>'
def spoon():   return f'<g transform="translate(490 350)"><rect x="-6" y="-10" width="12" height="100" rx="6" fill="#c9d1d9" {O}/><ellipse cx="0" cy="-40" rx="20" ry="30" fill="#e6ebef" {O}/></g>'
def glass():   return f'<circle cx="460" cy="170" r="44" fill="#cfeaff" fill-opacity=".8" {O}/><circle cx="460" cy="170" r="30" fill="#7cc7ff" opacity=".6"/><path d="M440 150 q8 -10 20 -10" fill="none" stroke="#fff" stroke-width="5"/>'
def flowers():
    fl = "".join(f'<g transform="translate({x} {y})">' + "".join(f'<circle cx="{12*math.cos(a):.0f}" cy="{12*math.sin(a):.0f}" r="11" fill="{c}" stroke="{K}" stroke-width="3"/>' for a in [i*2*math.pi/5 for i in range(5)]) + f'<circle r="7" fill="#ffd23f" stroke="{K}" stroke-width="3"/></g>'
                 for x, y, c in ((290, 120, "#ef4b3c"), (330, 150, "#ff8fb1"), (260, 160, "#b892ff"), (320, 105, "#ffd23f"), (300, 165, "#fff")))
    return f'<circle cx="295" cy="140" r="56" fill="#3fbf7f" {O}/>' + part("tilt", fl, "50% 50%")

# name, drawing, sparkle spot, hand spot (x, y, from top?)
ITEMS = [("cloth", cloth, None, None), ("plate", plate, (300, 330), (330, 445, False)), ("napkin", napkin, (145, 340), (150, 445, False)),
         ("fork", fork, (145, 300), (150, 445, False)), ("knife", knife, (445, 320), (445, 445, False)), ("spoon", spoon, (490, 330), (495, 455, False)),
         ("glass", glass, (460, 170), (460, 120, True)), ("flowers", flowers, (295, 140), (230, 110, True))]

def hand(x, y, top=False):
    """a child's arm reaching in from the bottom (or top) edge, hand at x, y"""
    d = f"M{x+40} -40 Q{x+30} {y-120} {x} {y-20}" if top else f"M{x+40} 640 Q{x+30} {y+120} {x} {y+20}"
    hy = y - 14 if top else y + 14
    return part("bob", f'<path d="{d}" fill="none" stroke="{K}" stroke-width="58"/><path d="{d}" fill="none" stroke="#ff9f1c" stroke-width="46"/>'
                f'<circle cx="{x}" cy="{hy}" r="30" fill="{SKIN}" {O}/>')

def floor():
    return '<rect width="600" height="600" fill="#e8c79a"/>' + "".join(f'<path d="M0 {y} H600" stroke="#d4ab76" stroke-width="5"/>' for y in range(30, 600, 60))

pages = {}
# cover: the finished table, with Maria's cousin smiling behind it (seen from the front)
table = (f'<path d="M40 380 H560 L600 470 H0 Z" fill="#7cc7ff" {O}/><rect x="0" y="470" width="600" height="40" fill="#5aa8e0" {O}/>'
         f'<ellipse cx="180" cy="420" rx="80" ry="22" fill="#ffd23f" {O}/><ellipse cx="420" cy="420" rx="80" ry="22" fill="#ef6f6f" {O}/>'
         f'<path d="M300 400 V330" stroke="#3fbf7f" stroke-width="8"/><rect x="275" y="380" width="50" height="50" rx="10" fill="#cfeaff" {O}/>'
         + "".join(f'<circle cx="{x}" cy="{y}" r="18" fill="{c}" stroke="{K}" stroke-width="3"/>' for x, y, c in ((280, 320, "#ef4b3c"), (320, 315, "#ff8fb1"), (300, 295, "#ffd23f"))))
pages["cover"] = svg("#fff4dc", kid(P(style="short", hair="#3b2414", shirt="#ff9f1c"), SKIN, "happy", 160, 270, .7)
    + kid(P(style="braids", hair="#1f1a17", shirt="#3fbf7f", bow="#ff5fa2"), "#e0ac7e", "happy", 440, 280, .66) + table
    + '<rect x="40" y="510" width="40" height="100" fill="#a0683a" stroke="#2b2118" stroke-width="5"/><rect x="520" y="510" width="40" height="100" fill="#a0683a" stroke="#2b2118" stroke-width="5"/>')
for i, (name, fn, spot, hs) in enumerate(ITEMS):
    done = "".join(f() for _, f, _, _ in ITEMS[:i + 1])
    if name == "cloth":
        extra = hand(140, 520) + hand(470, 520) + stars([(90, 120, 1.1), (520, 110, 1)], "#ffd23f")
    else:
        sx, sy = spot
        extra = stars([(sx - 70, sy - 70, 1), (sx + 70, sy - 50, .8)], "#ffd23f") + hand(*hs)
    pages[f"p{i+3}"] = svg("#e8c79a", floor() + f'<rect x="40" y="50" width="520" height="510" rx="20" fill="#a0683a" {O}/>' + done + extra)

save("i-set-the-table", pages)
