"""Fruit Colors — new pictures for Picture books 2nd.
Each colour page sets its fruits (fruits.py) in a different place: basket, tree, plate, crate,
bowl, picnic blanket. The last two pages use a kid from kids.py wondering about blue fruit.
Moving parts: fruit eyes blink, leaves wag, question mark and blueberries bob."""
import common
from pb2 import K, svg, save, part, stars, cloud, sun, shadow, grass
from fruits import fruit, bowl, leaf
from kids import P, kid, arm

def basket(x, y, w=230):
    weave = "".join(f'<path d="M{x-w+20+i*36} {y+10} Q{x-w+34+i*36} {y+70} {x-w+26+i*36} {y+120}" fill="none" stroke="#a8742f" stroke-width="5"/>' for i in range(int(w*2/36)))
    return (f'<path d="M{x-w} {y} Q{x-w+10} {y+130} {x} {y+130} Q{x+w-10} {y+130} {x+w} {y} Z" fill="#d9a352" stroke="{K}" stroke-width="6"/>' + weave
            + f'<rect x="{x-w-14}" y="{y-16}" width="{2*w+28}" height="32" rx="16" fill="#c98a3a" stroke="{K}" stroke-width="6"/>')

def crate(x, y, w=420, h=150):
    return (f'<rect x="{x-w/2}" y="{y}" width="{w}" height="{h}" rx="8" fill="#e0a85e" stroke="{K}" stroke-width="6"/>'
            + "".join(f'<path d="M{x-w/2} {y+k*h/3:.0f} H{x+w/2}" stroke="{K}" stroke-width="5"/>' for k in (1, 2))
            + f'<rect x="{x-w/2+8}" y="{y+8}" width="{w-16}" height="{h-16}" rx="4" fill="none" stroke="#b8803a" stroke-width="4"/>')

def blanket(y):
    d = f'<pattern id="gingham" width="60" height="60" patternUnits="userSpaceOnUse"><rect width="60" height="60" fill="#fff"/><rect width="30" height="60" fill="#ff8fb1" opacity=".5"/><rect width="60" height="30" fill="#ff8fb1" opacity=".5"/></pattern>'
    return d, f'<path d="M-10 {y} L610 {y-30} V610 H-10 Z" fill="url(#gingham)" stroke="{K}" stroke-width="6"/>'

pages = {}
# cover: a rainbow over a row of fruit in rainbow order
def rainbow(cx, cy, r, w=22):
    cs = ["#ef4b3c", "#ff9f1c", "#ffd23f", "#3fbf7f", "#2f9be1", "#7c4dff"]
    return "".join(f'<path d="M{cx-r+i*w} {cy} A{r-i*w} {r-i*w} 0 0 1 {cx+r-i*w} {cy}" fill="none" stroke="{c}" stroke-width="{w}"/>' for i, c in enumerate(cs))
row = "".join(fruit(k, 70 + i * 92, 470 + (i % 2) * 14, .85) for i, k in enumerate(("strawberry", "orange", "lemon", "pear", "blueberry", "plum")))
pages["cover"] = svg("#f4ecff", rainbow(300, 420, 260, 24) + cloud(70, 410, 1.2) + cloud(530, 410, 1.2) + grass(450, "#9edc76") + row)

# p3 red: a basket of red fruit
pages["p3"] = svg("#ffe8e6", '<rect x="0" y="470" width="600" height="130" fill="#f6c3b8"/>'
    + fruit("pomegranate", 170, 330, 1.1) + fruit("apple", 300, 290, 1.3) + fruit("cherry", 430, 320, 1.1)
    + fruit("strawberry", 230, 360, 1.0) + fruit("raspberry", 380, 365, .9) + basket(300, 400))

# p4 green: fruit hanging from a branch, and lying in the grass
br = f'<path d="M-10 110 Q300 150 610 100" stroke="{K}" stroke-width="34" fill="none"/><path d="M-10 110 Q300 150 610 100" stroke="#a0683a" stroke-width="22" fill="none"/>'
hang = lambda x, y0, y1: f'<path d="M{x} {y0} V{y1}" stroke="#6b3e1e" stroke-width="6"/>'
pages["p4"] = svg("#eaf7ff", br + leaf(80, 116, -30, 1.4) + leaf(500, 104, -40, 1.4)
    + part("tilt", hang(160, 125, 190) + fruit("pear", 160, 260, 1.1), "50% 0%") + part("tilt", hang(430, 120, 190) + fruit("green grapes", 430, 250, 1.1), "50% 0%")
    + grass(470, "#8bd46a") + fruit("whole watermelon", 300, 470, 1.4) + fruit("lime", 130, 500, 1.0) + fruit("kiwi", 480, 510, 1.0)
    + fruit("green apple", 300, 330, 1.0))

# p5 yellow: on a big plate
pages["p5"] = svg("#e6f2ff", '<rect x="-10" y="440" width="620" height="200" fill="#9ad7ff" stroke="#2b2118" stroke-width="6"/>'
    + f'<ellipse cx="300" cy="470" rx="250" ry="60" fill="#fff" stroke="{K}" stroke-width="6"/><ellipse cx="300" cy="466" rx="180" ry="38" fill="#eef4f8"/>'
    + fruit("pineapple", 300, 330, 1.5) + fruit("banana", 150, 430, 1.2, rot=-10) + fruit("lemon", 450, 430, 1.0)
    + fruit("starfruit", 200, 250, .9) + fruit("yellow apple", 430, 300, 1.0))

# p6 orange: a crate at the market
pages["p6"] = svg("#fff4e0", '<path d="M-10 0 H610 V90 Q550 130 490 90 Q430 130 370 90 Q310 130 250 90 Q190 130 130 90 Q70 130 10 90 Q-10 110 -10 90 Z" fill="#ff9f43" stroke="#2b2118" stroke-width="6"/>'
    + fruit("papaya", 170, 340, 1.2) + fruit("melon slice", 430, 350, 1.3) + fruit("orange", 300, 330, 1.2)
    + fruit("peach", 190, 400, 1.0) + fruit("apricot", 410, 410, 1.0) + fruit("orange slice", 300, 420, .9) + crate(300, 420))

# p7 purple: a bowl
pages["p7"] = svg("#f1fbe9", '<rect x="0" y="470" width="600" height="130" fill="#d9c7a3"/>'
    + fruit("purple grapes", 300, 290, 1.4) + fruit("plum", 180, 370, 1.1) + fruit("fig", 420, 360, 1.1) + fruit("plum", 330, 390, .9) + bowl(300, 410, 1.45, "#ffd23f"))

# p8 pink: a picnic blanket
d, bl = blanket(430)
pages["p8"] = svg("#e9f8ff", cloud(110, 90) + sun(500, 90, 36) + bl
    + fruit("dragonfruit", 180, 400, 1.3) + fruit("grapefruit", 330, 440, 1.2) + fruit("watermelon", 470, 420, 1.3) + fruit("guava", 260, 520, 1.0)
    + fruit("raspberry", 430, 520, .9), d)

# p9 Can fruits be blue? a boy wonders, with a big question mark
boy = P(style="short", hair="#3b2414", shirt="#2f9be1")
q = part("bob", f'<text x="460" y="200" font-family="Fredoka,Arial,sans-serif" font-weight="700" font-size="150" fill="#7cc7ff" stroke="{K}" stroke-width="6">?</text>')
pages["p9"] = svg("#fff7dc", q + kid(boy, "#e0ac7e", "sorry", 270, 300, 1.1,
    arms=arm("M150 230 Q190 150 120 90", boy["shirt"], 112, 84, "#e0ac7e")))

# p10 Yes, they can! a delighted boy with a bowl of blueberries
berries = "".join(fruit("blueberry", x, y, .7, face_on=(i % 2 == 0)) for i, (x, y) in enumerate(((380, 430), (450, 420), (520, 430), (410, 390), (490, 385), (450, 350))))
pages["p10"] = svg("#e3ecff", stars([(80, 90, 1.1), (520, 80, 1.2), (90, 300, .8)], "#7cc7ff")
    + kid(boy, "#e0ac7e", "excited", 230, 300, 1.05, arms=arm("M-150 220 Q-200 120 -180 20", boy["shirt"], -180, 10, "#e0ac7e"))
    + part("bob", berries) + bowl(450, 440, .7, "#fff"))

save("fruit-colors", pages)
