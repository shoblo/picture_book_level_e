"""It Is School Time — new pictures for Picture books 3rd.
Zoe's school day, with a big clock on every page: breakfast at 7, the bus at 8, class at 9,
reading at 10, recess at half past 10, maths at 11, lunch at 12, music at 1, science at 2 and home at 3.
Moving parts: the clock's minute hand twinkles, eyes blink, wheels spin, notes and stars twinkle."""
import common, math
from b3lib import *
import kids as KD, vehicles as V, make_family as MF

old = borrow("make_school.py", ["drum", "xylophone", "building"])
ZOE = KD.P(style="braids", hair="#5a2f1b", shirt="#ef4b3c", bow="#2f9be1")
ZSK = "#f3cfa8"

def zoe(expr="happy", x=200, y=320, s=.6, arms=""):
    return KD.kid(ZOE, ZSK, expr, x, y, s, arms=arms)

def up_arm(x=1):
    return part("wag", KD.arm(f"M{150*x} 230 Q{220*x} 140 {210*x} 40", ZOE["shirt"], 210 * x, 30, ZSK), "0% 100%" if x > 0 else "100% 100%")

def clk(h, m=0):
    return clockface(510, 100, 62, h, m)

def table(y=460, c="#e8b468"):
    return f'<rect x="-10" y="{y}" width="620" height="{620-y}" fill="{c}" {O}/><path d="M-10 {y+30} H610" stroke="#c99a52" stroke-width="5"/>'

P = {}
# cover: Zoe waves in front of the school
P["cover"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + cloud(110, 80, .8)
    + old["building"](60, 470, 400, 240) + f'<rect x="-10" y="470" width="620" height="140" fill="#9edc76" {O}/>'
    + zoe("happy", 400, 430, .55, up_arm()) + clk(8))

# p3 breakfast: cereal, juice and toast
cereal = f'<path d="M-80 0 H80 Q76 50 0 50 Q-76 50 -80 0 Z" fill="#2f9be1" {O}/><ellipse cx="0" cy="0" rx="80" ry="16" fill="#fff8ee" {O4}/>' + "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="#ffb627" {O4}/>' for x, y in ((-40, -2), (-10, 4), (20, -4), (46, 2)))
P["p3"] = svg("#fff1e0", roomwall("#fff1e0", "#c9a77a", 470, False, True) + clk(7) + zoe("happy", 220, 330, .6) + table(450)
    + f'<g transform="translate(220 500)">{cereal}</g>' + spoon(300, 460, .6, 20)
    + f'<rect x="400" y="400" width="60" height="80" rx="8" fill="#ffb627" {O}/><path d="M400 420 H460" stroke="#fff" stroke-width="5"/>'
    + f'<rect x="480" y="450" width="90" height="60" rx="16" fill="#e8b468" {O}/><rect x="490" y="458" width="70" height="44" rx="12" fill="#f6d68a"/>')

# p4 the bus: Zoe waves from the school bus window
P["p4"] = svg("#e8f7ff", f'<rect width="600" height="600" fill="#e8f7ff"/>' + cloud(110, 80, .8) + clk(8)
    + f'<rect x="-10" y="470" width="620" height="140" fill="#9aa3ad" {O}/>' + "".join(f'<rect x="{x}" y="535" width="50" height="10" rx="5" fill="#fff"/>' for x in range(20, 600, 110))
    + V.schoolbus(290, 520, 1.1, faces=((ZOE, ZSK), (KD.P(style="cap", cap="#3fbf7f"), "#a8673f"), (KD.P(style="long", hair="#d9a43a"), "#f3cfa8"))))

# p5 school time: Zoe puts her hand up in class
P["p5"] = svg("#fff6dc", roomwall("#fff6dc", "#c9a77a", 470, False, False)
    + f'<rect x="40" y="50" width="340" height="170" rx="10" fill="#2f6b4f" stroke="{K}" stroke-width="8"/><text x="210" y="160" text-anchor="middle" {FONT} font-size="80" fill="#fff">a b c</text>'
    + clk(9) + zoe("excited", 300, 360, .6, up_arm()) + table(500, "#e8b468"))

# p6 reading
P["p6"] = svg("#e9fbe9", roomwall("#e9fbe9", "#c9a77a", 470, False, False) + clk(10)
    + f'<rect x="30" y="80" width="200" height="280" fill="#c98a4b" {O}/>' + "".join(f'<rect x="{44+i*36}" y="{100+(i%2)*10}" width="30" height="{90-(i%2)*10}" fill="{c}" {O4}/>' for i, c in enumerate(("#ef4b3c", "#ffd23f", "#2f9be1", "#3fbf7f", "#7c4dff")))
    + zoe("lookdown", 330, 330, .62) + part("bob", bigbook(330, 500, 1.0, "#2f9be1"), "50% 100%"))

# p7 recess: down the slide in the playground
slide = (f'<path d="M120 560 V260 M200 560 V260" stroke="{K}" stroke-width="14"/><path d="M120 560 V260 M200 560 V260" stroke="#9aa3ad" stroke-width="6"/>'
         + "".join(f'<path d="M120 {y} H200" stroke="{K}" stroke-width="8"/>' for y in range(300, 560, 50))
         + f'<path d="M200 260 Q280 300 300 450 Q310 520 380 540 L380 570 Q290 560 270 470 Q250 330 200 300 Z" fill="#ffd23f" {O}/>')
P["p7"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + cloud(110, 80, .8) + clk(10, 30)
    + f'<rect x="-10" y="540" width="620" height="70" fill="#8bd46a" {O}/>' + slide
    + part("bob", zoe("excited", 470, 440, .42, up_arm() + up_arm(-1)), "50% 100%")
    + ballz(70, 540, 30, "#ef4b3c", "#fff"))

# p8 maths: counting blocks, 2 + 2 = 4
blk = lambda x, c: f'<rect x="{x}" y="420" width="56" height="56" rx="8" fill="{c}" {O}/>'
P["p8"] = svg("#f3ecff", roomwall("#f3ecff", "#c9a77a", 470, False, False) + clk(11) + zoe("smile", 300, 290, .55) + table(470)
    + blk(60, "#ef4b3c") + blk(120, "#ef4b3c") + f'<text x="210" y="468" text-anchor="middle" {FONT} font-size="56" fill="{K}">+</text>'
    + blk(250, "#2f9be1") + blk(310, "#2f9be1") + f'<text x="400" y="468" text-anchor="middle" {FONT} font-size="56" fill="{K}">=</text>'
    + part("twinkle", f'<circle cx="480" cy="448" r="40" fill="#ffd23f" {O}/><text x="480" y="470" text-anchor="middle" {FONT} font-size="56" fill="{K}">4</text>'))

# p9 lunch: a tray with a sandwich, an apple and milk
tray = (f'<rect x="120" y="470" width="360" height="120" rx="16" fill="#7cc7ff" {O}/>'
        + f'<path d="M160 560 L260 560 L210 490 Z" fill="#f6d68a" {O}/><path d="M168 550 H252" stroke="#5bbf4a" stroke-width="8"/>'
        + f'<circle cx="320" cy="530" r="30" fill="#e53935" {O}/><path d="M320 500 l4 -14" stroke="{K}" stroke-width="5"/>'
        + f'<path d="M390 490 H450 V580 H390 Z" fill="#fff" {O}/><path d="M390 490 L420 460 L450 490" fill="#2f9be1" {O4}/>')
P["p9"] = svg("#fff3ea", roomwall("#fff3ea", "#c9a77a", 470, False, True) + clk(12) + zoe("happy", 300, 290, .55) + table(450) + tray)

# p10 music: a drum and a xylophone
P["p10"] = svg("#fdf0ff", roomwall("#fdf0ff", "#c9a77a", 470, False, False) + clk(1)
    + zoe("excited", 300, 290, .55) + part("bob", old["drum"](140, 560, 1.0), "50% 100%") + old["xylophone"](430, 540, .7)
    + notes(((120, 220, .8), (220, 160, .7), (420, 260, .7)), "#7c4dff"))

# p11 science: looking at a ladybug through a magnifying glass, a plant growing in a pot
mag = f'<g transform="translate(340 420)">' + part("tilt", f'<circle r="70" fill="#cfeaff" fill-opacity=".6" stroke="{K}" stroke-width="10"/><path d="M50 50 L120 120" stroke="{K}" stroke-width="22"/><path d="M50 50 L120 120" stroke="#ef4b3c" stroke-width="12"/>', "50% 50%") + '</g>'
lb = borrow("make_shapes.py", ["ladybug"])["ladybug"]
P["p11"] = svg("#e9f7ef", roomwall("#e9f7ef", "#c9a77a", 470, False, False) + clk(2) + zoe("lookdown", 200, 280, .55) + table(450)
    + f'<path d="M260 470 Q340 400 450 450 Q360 520 260 470 Z" fill="#6cc04a" {O}/>' + lb(340, 450, .35) + mag
    + f'<path d="M520 560 L530 500 H590 L600 560 Z" fill="#d9734a" {O}/>' + f'<path d="M560 500 V420" stroke="#3f8f3a" stroke-width="8"/><ellipse cx="545" cy="440" rx="20" ry="10" fill="#5bbf4a" {O4}/><ellipse cx="575" cy="425" rx="20" ry="10" fill="#5bbf4a" {O4}/>')

# p12 home: Mum waves from the front door
P["p12"] = svg("#e6f4ff", f'<rect width="600" height="600" fill="#e6f4ff"/>' + sun(90, 90, 36, face=True) + clk(3)
    + f'<path d="M180 470 V250 L360 130 L540 250 V470 Z" fill="#ffd08a" {O}/><path d="M150 260 L360 110 L570 260" fill="none" stroke="#ef4b3c" stroke-width="24"/>'
    + f'<rect x="300" y="300" width="110" height="170" rx="8" fill="#2f9be1" {O}/><circle cx="390" cy="390" r="8" fill="#ffd23f" {O4}/>'
    + f'<rect x="-10" y="470" width="620" height="140" fill="#9edc76" {O}/>'
    + KD.kid(MF.PEOPLE["mom"], "#d9a066", "happy", 360, 430, .45, arms=part("wag", KD.arm("M150 230 Q220 140 210 40", MF.PEOPLE["mom"]["shirt"], 210, 30, "#d9a066"), "0% 100%"))
    + zoe("excited", 150, 470, .5, up_arm(-1)))

save("it-is-school-time", P)
