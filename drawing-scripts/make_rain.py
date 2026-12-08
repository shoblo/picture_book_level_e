"""Rain in the City — new pictures for Picture books 3rd.
(The PDF file is named "Bus in the City", but the book inside is "Rain in the City".)
A city day from grey clouds to sunshine: clouds over the towers, rain on a street with a bus,
lightning at night, umbrellas seen from above, a kid jumping in a puddle, water running into a drain
with a leaf boat, a rainbow over the rooftops and the sun coming back.
Moving parts: rain drifts, lightning and windows twinkle, umbrellas bob, wheels spin, eyes blink."""
import common, math
from b3lib import *
import kids as KD, vehicles as V

def street(y=470, c="#6f7a86"):
    return (f'<rect x="-10" y="{y}" width="620" height="{620-y}" fill="{c}" {O}/>'
            + "".join(f'<rect x="{x}" y="{y+60}" width="60" height="12" rx="6" fill="#fff" opacity=".8"/>' for x in range(20, 600, 120)))

def raincoat_kid(x, y, s=1, coat="#ffd23f", boots="#ef4b3c", skin="#f3cfa8", p=None, umb=None, expr="happy"):
    p = p or KD.P(style="long", hair="#5a2f1b", shirt=coat)
    k = KD.fullkid(x, y, s, p, skin, wear=("jacket", "pants", "shoes"), expr=expr, colors=dict(jacket=coat, shoes=boots, pants="#3f6fb5"))
    u = part("bob", umbrella(x + 34 * s, y - 570 * s, 1.15 * s, *umb), "50% 100%") if umb else ""
    return k + u

P = {}
# cover: a kid with a spotty umbrella on a rainy city pavement
P["cover"] = svg("#cfdbe8", f'<rect width="600" height="600" fill="#cfdbe8"/>' + skyline(420, seed=1)
    + street(420, "#8a96a3") + rain(40, "#4f8fd0", 0, 520, 2) + puddle(140, 540, 90, 20)
    + raincoat_kid(330, 570, .62, "#ff5fa2", "#ffd23f", "#c98a5a", umb=("#7c4dff", "#ffd23f")))

# p3 I see the clouds: big grey clouds over the towers by the river
P["p3"] = svg("#dfe7ef", f'<rect width="600" height="600" fill="#dfe7ef"/>'
    + part("drift", greycloud(150, 110, 1.2) + greycloud(440, 80, 1.0, "#b4bcc6")) + greycloud(330, 200, .9, "#8d98a5")
    + skyline(460, seed=2) + f'<rect x="-10" y="460" width="620" height="150" fill="#5f8fb8" {O}/>'
    + part("drift", "".join(f'<path d="M{x} {y} h60" stroke="#a9c7e2" stroke-width="6"/>' for x, y in ((60, 500), (300, 530), (460, 500), (180, 570)))))

# p4 I see the rain: rain on the street, a bus splashing past
P["p4"] = svg("#c7d3df", f'<rect width="600" height="600" fill="#c7d3df"/>' + greycloud(300, 60, 1.6, "#8d98a5")
    + skyline(400, seed=3) + street(400) + V.schoolbus(300, 520, .9)
    + part("twinkle", f'<path d="M110 540 q-30 -40 -60 -20 M100 560 q-40 -10 -70 10 M490 540 q30 -40 60 -20" fill="none" stroke="#bfe6ff" stroke-width="8"/>')
    + rain(60, "#3f7fc0", 0, 560, 5))

# p5 I see the lightning: a flash over the city at night
P["p5"] = svg("#2b2f55", f'<rect width="600" height="600" fill="#2b2f55"/>' + greycloud(180, 70, 1.4, "#5a5f80") + greycloud(470, 90, 1.1, "#6a6f90")
    + bolt(330, 240, 1.3) + bolt(140, 260, .6) + skyline(480, ("#3f4a78", "#4a5688", "#35406c"), seed=4, night=True)
    + f'<rect x="-10" y="480" width="620" height="130" fill="#1f2340" {O}/>' + rain(30, "#7fa7e0", 60, 560, 7))

# p6 I see the umbrellas: looking down on a crowd of umbrellas
umbs = [(110, 160, "#ef4b3c", "#fff"), (300, 120, "#2f9be1", "#ffd23f"), (480, 170, "#3fbf7f", "#fff"),
        (190, 340, "#ffd23f", "#ff9f1c"), (400, 330, "#7c4dff", "#ff5fa2"), (110, 520, "#ff9f1c", "#fff"), (310, 520, "#ff5fa2", "#fff"), (500, 500, "#2fb5a8", "#ffd23f")]
def top_umb(x, y, c, c2, r=86):
    segs = "".join(f'<path d="M{x} {y} L{x+r*math.cos(a):.0f} {y+r*math.sin(a):.0f} A{r} {r} 0 0 1 {x+r*math.cos(a+math.pi/4):.0f} {y+r*math.sin(a+math.pi/4):.0f} Z" fill="{c if i % 2 else c2}" stroke="{K}" stroke-width="4"/>' for i, a in enumerate([k * math.pi / 4 for k in range(8)]))
    return part("bob", segs + f'<circle cx="{x}" cy="{y}" r="9" fill="{K}"/>', "50% 50%")
P["p6"] = svg("#9aa8b6", f'<rect width="600" height="600" fill="#9aa8b6"/>'
    + "".join(f'<path d="M0 {y} H600" stroke="#8a98a6" stroke-width="4"/>' for y in range(40, 600, 80)) + "".join(f'<path d="M{x} 0 V600" stroke="#8a98a6" stroke-width="4"/>' for x in range(60, 600, 120))
    + "".join(top_umb(*u) for u in umbs) + rain(30, "#dfeeff", 0, 600, 9))

# p7 I see the puddle: a kid in yellow boots jumps into a big puddle
splash = part("twinkle", "".join(f'<path d="M{300+dx} 500 q{dx*.3:.0f} -60 {dx*.8:.0f} -90" fill="none" stroke="#8fd0f5" stroke-width="12"/><circle cx="{300+dx*1.8:.0f}" cy="{410+abs(dx)*.2:.0f}" r="10" fill="#8fd0f5" {O4}/>' for dx in (-80, -40, 40, 80)))
P["p7"] = svg("#dbe6f0", f'<rect width="600" height="600" fill="#dbe6f0"/>' + skyline(360, seed=5)
    + f'<rect x="-10" y="360" width="620" height="250" fill="#b4bcc6" {O}/>' + "".join(f'<path d="M{x} 360 L{x-60} 610" stroke="#9aa3ad" stroke-width="4"/>' for x in range(80, 700, 140))
    + puddle(300, 520, 220, 50) + splash
    + part("bob", raincoat_kid(300, 480, .55, "#ffd23f", "#ffd23f", "#8a5a3a", KD.P(style="messy", hair="#2b2118", shirt="#ffd23f"), expr="excited"), "50% 100%")
    + rain(20, "#4f8fd0", 0, 300, 11))

# p8 I see the drain: rain water runs along the gutter into the drain, a leaf floats along
grate = f'<rect x="330" y="470" width="180" height="70" rx="8" fill="#3a3f45" {O}/>' + "".join(f'<path d="M{x} 478 V532" stroke="#7a828c" stroke-width="8"/>' for x in range(350, 500, 24))
P["p8"] = svg("#d8e2ec", f'<rect width="600" height="600" fill="#d8e2ec"/>'
    + f'<rect x="-10" y="-10" width="620" height="300" fill="#c9c2b6" {O}/>' + "".join(f'<path d="M{x} -10 V290" stroke="#b3ab9e" stroke-width="4"/>' for x in range(60, 600, 120))
    + f'<rect x="-10" y="290" width="620" height="70" fill="#e6e1d8" {O}/><rect x="-10" y="360" width="620" height="260" fill="#6f7a86" {O}/>'
    + f'<path d="M-10 420 H340 Q420 420 420 470" fill="none" stroke="#8fd0f5" stroke-width="40" opacity=".8"/>' + grate
    + part("drift", f'<g transform="translate(180 410) rotate(-10)"><path d="M-40 0 Q0 -36 40 0 Q0 36 -40 0 Z" fill="#ff9f1c" {O4}/><path d="M-40 0 H50" stroke="{K}" stroke-width="4"/></g>')
    + part("drift", "".join(f'<path d="M{x} 420 q14 -8 28 0" fill="none" stroke="#fff" stroke-width="5"/>' for x in (40, 260, 300)))
    + rain(30, "#4f8fd0", 0, 600, 13))

# p9 I see the rainbow: a rainbow arching over the rooftops
P["p9"] = svg("#e6f4ff", f'<rect width="600" height="600" fill="#e6f4ff"/>' + part("twinkle", rainbow(300, 470, 280, 24))
    + part("drift", cloud(80, 420, 1.0) + cloud(520, 430, .9)) + greycloud(470, 70, .7, "#c3ccd6")
    + skyline(520, ("#f2a96b", "#7fbfdf", "#f6d68a", "#a6d5a0", "#f2b8c8"), seed=6) + f'<rect x="-10" y="520" width="620" height="90" fill="#8a96a3" {O}/>')

# p10 I see the Sun: the sun comes out over the city, puddles shine
P["p10"] = svg("#fff3c8", f'<rect width="600" height="600" fill="#fff3c8"/>'
    + part("tilt", sun(300, 170, 90, face=True), "50% 50%") + cloud(100, 120, .8) + cloud(500, 110, .7)
    + skyline(480, ("#ffb86b", "#ffd08a", "#f2a96b", "#ffc98a"), seed=7) + f'<rect x="-10" y="480" width="620" height="130" fill="#5ac8f5" {O}/>'
    + part("twinkle", "".join(f'<path d="M{x} {y} h50" stroke="#fff6c8" stroke-width="8"/>' for x, y in ((80, 520), (260, 560), (420, 520), (500, 580)))))

save("rain-in-the-city", P)
