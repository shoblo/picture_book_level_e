"""How Many? — new pictures for Picture books 4th.
A counting book, one to nine: an owl's two eyes, a tricycle's three wheels, a dragonfly's four wings, five candles,
six kites, a house with seven windows, an octopus's eight arms and nine smiling faces.
Each thing to count is big and clear on a bright flat background.
Moving parts: eyes blink, wings flap, wheels spin, kites and balloons bob, candle flames twinkle, arms wag."""
from b4lib import *
import kids as KD

def numballoon(x, y, n, c):
    return part("bob", balloon(x, y, c, None, .7, string=True) + text(x, y + 14, str(n), 40, "#fff", extra=f'stroke="{K}" stroke-width="2"'), "50% 100%")

def house7(x, y, s=1, wall="#ef6f6c"):
    win = lambda wx, wy: f'<rect x="{wx}" y="{wy}" width="64" height="64" rx="6" fill="#fff6b0" {O4}/><path d="M{wx+32} {wy} V{wy+64} M{wx} {wy+32} H{wx+64}" stroke="{K}" stroke-width="3"/>'
    wins = "".join(win(wx, wy) for wx, wy in ((-190, -330), (-90, -330), (30, -330), (130, -330), (-190, -200), (130, -200), (-30, -470)))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-220" y="-380" width="440" height="380" fill="{wall}" {O}/>'
            f'<path d="M-250 -370 L0 -540 L250 -370 Z" fill="#7a4a3a" {O}/>' + wins
            + f'<rect x="-50" y="-150" width="100" height="150" rx="8" fill="#3d5a80" {O}/><circle cx="30" cy="-74" r="6" fill="#ffd23f"/></g>')

# nine friends for the last page (hair styles from make_family via kids.py)
NINE = [(KD.P(style="messy", shirt="#2f9be1"), "#f3cfa8"), (KD.P(style="braids", bow="#ffd23f", shirt="#ff5fa2"), "#8a5a33"),
        (KD.P(style="long", hair="#c0601e", shirt="#3fbf7f"), "#f3cfa8"), (KD.P(style="cap", cap="#ffb627", shirt="#ef4b3c"), "#c98a5a"),
        (KD.P(style="short", hair="#e0b25a", shirt="#7c4dff"), "#f3cfa8"), (KD.P(style="bun", hair="#2b2118", shirt="#ffd23f"), "#e0a878"),
        (KD.P(style="messy", hair="#5a2f1b", shirt="#ff9f1c"), "#8a5a33"), (KD.P(style="long", hair="#2b2118", shirt="#2fbfb0"), "#c98a5a"),
        (KD.P(style="cap", cap="#2f9be1", hair="#e0b25a", shirt="#ff7a59"), "#f3cfa8")]

P = {}
# cover: the numbers 1 to 9 floating up on balloons
cols = ("#ef4b3c", "#ff9f1c", "#ffd23f", "#3fbf7f", "#2fbfb0", "#2f9be1", "#7c4dff", "#ff5fa2", "#a0683a")
P["cover"] = svg("#eef4ff", "".join(numballoon(90 + (i % 5) * 105, 140 + (i // 5) * 190 + (40 if i % 2 else 0), i + 1, cols[i]) for i in range(9))
    + text(500, 520, "?", 120, "#7c4dff", extra=f'stroke="{K}" stroke-width="3"'))

# p3 How many eyes do you see? I see two.  A big owl face
P["p3"] = svg("#2b3a67", f'<rect width="600" height="600" fill="#2b3a67"/>' + moon(470, 110, 60) + stars([(90, 90, .8), (220, 60, .6), (560, 260, .6)])
    + f'<path d="M-10 470 Q300 440 610 480" fill="none" stroke="{K}" stroke-width="40"/><path d="M-10 470 Q300 440 610 480" fill="none" stroke="#8a5a33" stroke-width="28"/>' + owl(280, 470, 1.25))

# p4 How many wheels do you see? I see three.
P["p4"] = svg("#d9f4ff", f'<rect width="600" height="600" fill="#d9f4ff"/><rect y="480" width="600" height="120" fill="#b8e08a"/><path d="M0 480 H600" stroke="{K}" stroke-width="6"/>'
    + tricycle(300, 540, 1.6, "#ef4b3c"))

# p5 How many wings do you see? I see four.
reeds = "".join(f'<path d="M{rx} 600 Q{rx+10} 400 {rx+30} {rt}" fill="none" stroke="{K}" stroke-width="16"/><path d="M{rx} 600 Q{rx+10} 400 {rx+30} {rt}" fill="none" stroke="#5bbf4a" stroke-width="8"/>' for rx, rt in ((60, 300), (130, 360), (500, 330), (560, 280)))
P["p5"] = svg("#e9f9d8", f'<rect width="600" height="600" fill="#e9f9d8"/><ellipse cx="300" cy="560" rx="340" ry="90" fill="#7ccbd8" {O}/>' + reeds
    + f'<g transform="rotate(-24 300 300)">' + dragonfly(300, 240, 1.0, "#2fbfb0") + '</g>')

# p6 How many candles do you see? I see five.
P["p6"] = svg("#d9c8ff", f'<rect width="600" height="600" fill="#d9c8ff"/><rect y="500" width="600" height="100" fill="#ff8fb1"/><path d="M0 500 H600" stroke="{K}" stroke-width="6"/>'
    + cake(300, 560, 1.5, "#7cc7ff", "#ffffff", 5) + gift(80, 560, .6, "#ffd23f", "#ef4b3c") + gift(520, 560, .6, "#3fbf7f", "#ff5fa2"))

# p7 How many kites do you see? I see six.
kc = (("#ef4b3c", "#ffd23f"), ("#2f9be1", "#fff"), ("#ff5fa2", "#7c4dff"), ("#3fbf7f", "#ffd23f"), ("#ff9f1c", "#2f9be1"), ("#7c4dff", "#ff5fa2"))
pos = ((110, 120), (300, 90), (490, 130), (160, 300), (340, 260), (500, 330))
P["p7"] = svg("#bdf0ff", f'<rect width="600" height="600" fill="#bdf0ff"/><rect y="520" width="600" height="80" fill="#8bd46a"/><path d="M0 520 H600" stroke="{K}" stroke-width="6"/>'
    + "".join(kite(x, y, .75, c1, c2, (x - 30, 540)) for (x, y), (c1, c2) in zip(pos, kc)))

# p8 How many windows do you see? I see seven.
P["p8"] = svg("#e6f7e0", f'<rect width="600" height="600" fill="#e6f7e0"/><rect y="540" width="600" height="60" fill="#5bbf4a"/>' + sun(80, 80, 34) + house7(300, 560, 1.0, "#ffd27a")
    + bush(70, 570, .8) + bush(530, 570, .8))

# p9 How many arms do you see? I see eight.
P["p9"] = svg("#5ab8f0", sea() + seabed(540) + octopus(300, 270, 1.15, "#ff8fb1") + littlefish(90, 120, .8, "#ffd23f") + bubbles([(520, 120, 10), (540, 80, 7)]))

# p10 How many smiles do you see? I see nine.  Three rows of happy faces, like a class photo
rows = ""
for r in range(3):
    for k in range(3):
        p, sk = NINE[r * 3 + k]
        rows += KD.kid(p, sk, "happy", 140 + k * 160, 140 + r * 165, .62)
P["p10"] = svg("#c9b8ff", f'<rect width="600" height="600" fill="#c9b8ff"/>' + rows)

save("how-many", P)
