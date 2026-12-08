"""Carlos and His Teacher — new pictures for Picture books 3rd.
Carlos (the same boy as in make_carlos_school.py) and his teacher, Mr Rewi — a new character with
glasses and a beard — through a school day: saying hello, writing, reading a big book, adding with
blocks, sharing fruit, painting at the easel, cleaning up, and playing catch outside.
Moving parts: arms wave, eyes blink, speech bubbles bob, the ball flies, brushes and broom swing."""
import common, math
from b3lib import *
import kids as KD

class MC:   # Carlos exactly as in make_carlos_school.py (copied, so that script is not re-run)
    CARLOS = KD.P(style="messy", hair="#1f1a17", shirt="#2fb5a8")
    SKIN = "#c68a5c"
    @staticmethod
    def carlos(expr="happy", x=300, y=300, s=1.0, arms="", over=""):
        return KD.kid(MC.CARLOS, MC.SKIN, expr, x, y, s, arms=arms, over=over)
old = borrow("make_classroom.py", ["pencil", "clock"]) | borrow("make_school.py", ["easel"]) | borrow("make_letters.py", ["block"])

TEACH = KD.P(style="short", hair="#3b2414", shirt="#7c4dff", neck="collar")
TSK = "#a8673f"
GLASSES = (f'<g fill="#fff" fill-opacity=".25" stroke="{K}" stroke-width="5"><circle cx="-36" cy="-6" r="24"/><circle cx="36" cy="-6" r="24"/></g>'
           f'<path d="M-12 -8 Q0 -16 12 -8 M-60 -10 L-92 -18 M60 -10 L92 -18" fill="none" stroke="{K}" stroke-width="5"/>')
BEARD = f'<path d="M-90 30 Q-80 120 0 124 Q80 120 90 30 Q70 70 40 70 Q0 82 -40 70 Q-70 70 -90 30 Z" fill="#3b2414" stroke="{K}" stroke-width="5"/>'

def teacher(expr="happy", x=420, y=300, s=.7, arms=""):
    beard = BEARD if expr != "excited" else ""
    return KD.kid(TEACH, TSK, expr, x, y, s, arms=arms, over=GLASSES + beard)

def carlos(expr="happy", x=180, y=330, s=.62, arms=""):
    return MC.carlos(expr, x, y, s, arms=arms)

def arm(d, hx, hy, who="c"):
    return KD.arm(d, MC.CARLOS["shirt"] if who == "c" else TEACH["shirt"], hx, hy, MC.SKIN if who == "c" else TSK)

def room(wall="#fff1d6", floor="#c9a77a", y=470):
    return f'<rect width="600" height="600" fill="{wall}"/><rect x="-10" y="{y}" width="620" height="{620-y}" fill="{floor}" {O}/>'

def table(y=470, c="#e8b468"):
    return f'<rect x="-10" y="{y}" width="620" height="40" fill="{c}" {O}/><rect x="-10" y="{y+40}" width="620" height="90" fill="#d99a52" {O}/>'

def bigbook(x, y, s=1, c="#ef4b3c"):
    lines = "".join(f'<path d="M{-140+10} {-60+i*24} H-20 M20 {-60+i*24} H130" stroke="#bbb" stroke-width="5"/>' for i in range(5))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-160 -100 Q-80 -120 0 -90 Q80 -120 160 -100 V80 Q80 60 0 90 Q-80 60 -160 80 Z" fill="{c}" {O}/>'
            f'<path d="M-146 -88 Q-74 -106 0 -78 Q74 -106 146 -88 V64 Q74 46 0 74 Q-74 46 -146 64 Z" fill="#fff" {O4}/>{lines}'
            f'<path d="M0 -78 V74" stroke="{K}" stroke-width="4"/><circle cx="-80" cy="20" r="22" fill="#ffd23f" {O4}/></g>')

P = {}
# cover: Carlos and his teacher high-five by the board
hi5 = part("wag", arm("M150 230 Q220 140 230 40", 230, 30), "0% 100%")
thi5 = part("wag", arm("M-150 230 Q-220 140 -230 40", -230, 30, "t"), "100% 100%")
P["cover"] = svg("#fff1d6", room() + f'<rect x="120" y="50" width="360" height="160" rx="10" fill="#2f6b4f" stroke="{K}" stroke-width="8"/>'
    + f'<text x="300" y="160" text-anchor="middle" {FONT} font-size="90" fill="#fff">A B C</text>' + stars(((250, 270, .8), (350, 260, .7)))
    + carlos("excited", 180, 360, .62, hi5) + teacher("happy", 420, 340, .68, thi5))

# p3 talk: saying good morning at the classroom door
P["p3"] = svg("#e9f6ff", room("#e9f6ff") + f'<rect x="440" y="80" width="150" height="390" rx="8" fill="#ff9f1c" {O}/><circle cx="470" cy="290" r="12" fill="#ffd23f" {O4}/>'
    + old["clock"](110, 90, 44) + carlos("happy", 170, 350, .62) + teacher("happy", 400, 320, .7)
    + bubble(120, 170, "Hi!", 46, "right") + bubble(480, 140, "Hello!", 44, "left"))

# p4 write: Carlos writes his name, the teacher writes beside him
paper = lambda x, y, r: f'<g transform="rotate({r} {x} {y})"><rect x="{x-90}" y="{y-60}" width="180" height="120" rx="6" fill="#fff" {O4}/>' + "".join(f'<path d="M{x-70} {y-30+i*24} q20 -10 40 0 t40 0 t40 0" fill="none" stroke="#2f9be1" stroke-width="4"/>' for i in range(3)) + '</g>'
P["p4"] = svg("#f3ecff", room("#f3ecff") + carlos("smile", 170, 300, .6) + teacher("smile", 430, 280, .66) + table(440)
    + paper(170, 500, -4) + paper(430, 500, 4)
    + part("wag", old["pencil"](230, 480, .35, 30, "#ef4b3c"), "0% 100%") + part("wag", old["pencil"](490, 480, .35, 30, "#3fbf7f"), "0% 100%"))

# p5 read: sharing a big picture book on the reading rug
P["p5"] = svg("#e9fbe9", room("#e9fbe9", "#7cc7ff", 480) + f'<rect x="20" y="60" width="160" height="300" fill="#c98a4b" {O}/>'
    + "".join(f'<rect x="{30+i*28}" y="{80+(i%2)*10}" width="24" height="{80-(i%2)*10}" fill="{c}" {O4}/>' for i, c in enumerate(("#ef4b3c", "#ffd23f", "#2f9be1", "#3fbf7f", "#7c4dff")))
    + carlos("lookdown", 230, 330, .58) + teacher("smile", 430, 310, .64)
    + part("tilt", bigbook(330, 500, 1.0), "50% 100%"))

# p6 add: two blocks and three blocks make five
blk = lambda x, c: f'<rect x="{x}" y="420" width="56" height="56" rx="8" fill="{c}" {O}/>'
P["p6"] = svg("#fff6dc", room("#fff6dc") + carlos("lookdown", 170, 300, .58) + teacher("happy", 440, 280, .64) + table(470)
    + part("bob", blk(40, "#ef4b3c") + blk(100, "#ef4b3c"), "50% 100%")
    + f'<text x="190" y="468" text-anchor="middle" {FONT} font-size="60" fill="{K}">+</text>'
    + part("bob", blk(230, "#2f9be1") + blk(290, "#2f9be1") + blk(350, "#2f9be1"), "50% 100%")
    + f'<text x="440" y="468" text-anchor="middle" {FONT} font-size="60" fill="{K}">=</text>'
    + part("twinkle", f'<circle cx="520" cy="448" r="40" fill="#ffd23f" {O}/><text x="520" y="470" text-anchor="middle" {FONT} font-size="56" fill="{K}">5</text>'))

# p7 share: sharing orange segments from one plate
segs = "".join(f'<path transform="translate({300+math.cos(a)*30:.0f} {470+math.sin(a)*22:.0f}) rotate({math.degrees(a):.0f})" d="M-14 0 A14 10 0 0 1 14 0 Z" fill="#ff9f1c" {O4}/>' for a in [i * math.pi / 3 for i in range(6)])
give = arm("M150 230 Q220 230 250 180", 250, 175)
P["p7"] = svg("#ffeede", room("#ffeede") + carlos("happy", 170, 320, .6, give) + teacher("happy", 440, 300, .66) + table(460)
    + plate(300, 470, 62) + segs + part("bob", f'<path transform="translate(330 400) rotate(-20)" d="M-24 0 A24 16 0 0 1 24 0 Z" fill="#ff9f1c" {O4}/>', "50% 100%"))

# p8 paint: painting a big sunny picture at the easel
art = sun(0, -40, 50, face=True) + f'<path d="M-120 60 Q0 20 120 60 V100 H-120 Z" fill="#8bd46a"/>'
P["p8"] = svg("#e9f6ff", room("#e9f6ff")
    + f'<path d="M210 560 L260 140 M390 560 L340 140 M300 140 V560" stroke="{K}" stroke-width="14"/><path d="M210 560 L260 140 M390 560 L340 140 M300 140 V560" stroke="#c98a4b" stroke-width="7"/>'
    + f'<rect x="170" y="120" width="260" height="230" rx="8" fill="#fff" {O}/>' + f'<g transform="translate(300 245)">{art}</g>'
    + f'<rect x="160" y="350" width="280" height="22" rx="6" fill="#c98a4b" {O4}/>'
    + carlos("excited", 100, 420, .5, part("wag", arm("M150 230 Q220 150 230 60", 230, 50), "0% 100%"))
    + teacher("smile", 500, 410, .55)
    + part("wag", f'<g transform="translate(215 320) rotate(30)"><rect x="-6" y="-80" width="12" height="80" rx="6" fill="#ef4b3c" {O4}/><path d="M-8 -80 Q0 -110 8 -80 Z" fill="#2f9be1" {O4}/></g>', "50% 100%"))

# p9 clean: wiping the table and sweeping up crumbs
broom = f'<g transform="translate(500 330) rotate(18)"><rect x="-8" y="-200" width="16" height="230" rx="8" fill="#c98a4b" {O4}/><path d="M-50 30 H50 L60 110 H-60 Z" fill="#ffd23f" {O}/>' + "".join(f'<path d="M{x} 50 V108" stroke="#d9a800" stroke-width="4"/>' for x in range(-44, 50, 14)) + '</g>'
bubbles_ = part("bob", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#dff6ff" {O4}/>' for x, y, r in ((130, 430, 16), (170, 400, 11), (220, 425, 13), (200, 380, 8))))
P["p9"] = svg("#eafaf2", room("#eafaf2") + carlos("happy", 160, 300, .58) + table(440, "#cfe8ff")
    + f'<rect x="120" y="430" width="90" height="40" rx="12" fill="#ffd23f" {O}/>' + bubbles_
    + teacher("happy", 420, 300, .6) + part("tilt", broom, "50% 0%"))

# p10 play: playing catch on the field at playtime
P["p10"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + sun(520, 80, 38, face=True) + cloud(140, 80, .8)
    + f'<path d="M-10 380 Q300 340 610 380 V610 H-10 Z" fill="#8bd46a" {O}/>' + tree(70, 420, .5)
    + carlos("excited", 150, 440, .55, part("wag", arm("M150 230 Q220 140 230 50", 230, 40), "0% 100%"))
    + teacher("happy", 450, 430, .58, part("wag", arm("M-150 230 Q-220 140 -230 50", -230, 40, "t"), "100% 100%"))
    + f'<path d="M230 330 Q300 260 370 330" fill="none" stroke="{K}" stroke-width="4" stroke-dasharray="10 10" opacity=".4"/>'
    + part("bob", f'<circle cx="300" cy="290" r="30" fill="#ef4b3c" {O}/><path d="M276 280 Q300 300 324 280" fill="none" stroke="#fff" stroke-width="5"/>'))

save("carlos-and-his-teacher", P)
