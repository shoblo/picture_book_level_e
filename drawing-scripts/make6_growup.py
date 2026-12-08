"""When I Grow Up — new pictures for Picture books 6th.
Zoe keeps asking "When can I ...?" — stay up late (Dad tucks her in under the moon), eat anything she wants
(a cake on the counter, vegetables on her plate), go shopping by herself (a toy shop window, holding Dad's
hand), go to the movies alone (popcorn between Mom and Zoe), drive the car (Dad drives, Zoe in the back
seat with a toy wheel), get a job like Mom's (Mom the builder in a hard hat), go out at night (Mom and Dad
dressed up at the door). "When you grow up." But cookies and milk? "Right now!"
Moving parts: eyes blink, the moon and stars twinkle, the car's wheels spin, hearts and popcorn bob."""
from b6lib import *

GIRL, MOM, DAD = "zoe", "mom", "dad"

def zoe(x, y=590, s=.46, expr="happy", wave=False, **k):
    return person(GIRL, x, y, s, expr=expr, wave=wave, **k)

def home(wall="#ffe6f0", fy=470, floor="#c9a77a"):
    return f'<rect width="600" height="600" fill="{wall}"/><rect y="{fy}" width="600" height="{600 - fy}" fill="{floor}"/><path d="M0 {fy} H600" stroke="{K}" stroke-width="6"/>'

def nightwindow(x, y, w=160, h=140):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#2b2f6b"/>' + part("twinkle", moon(x + w * .7, y + h * .4, 24))
            + stars([(x + 30, y + 40, .5), (x + 50, y + 100, .4)]) + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{K}" stroke-width="8"/>'
            f'<path d="M{x + w / 2} {y} V{y + h}" stroke="{K}" stroke-width="6"/>')

def growchart(x, y, h=380):
    marks = "".join(f'<path d="M{x} {y - k * 40} h{24 if k % 2 else 40}" stroke="{K}" stroke-width="4"/>' for k in range(1, h // 40))
    return f'<rect x="{x - 10}" y="{y - h}" width="70" height="{h}" rx="8" fill="#fff3b0" {O4}/>' + marks

def cake(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="90" ry="16" fill="#fff" {O4}/><rect x="-70" y="-90" width="140" height="90" rx="10" fill="#ff8fb1" {O}/>'
            f'<path d="M-70 -60 q18 18 35 0 q18 18 35 0 q18 18 35 0 q18 18 35 0" fill="none" stroke="#fff" stroke-width="8"/>'
            + part("twinkle", f'<rect x="-6" y="-130" width="12" height="40" fill="#7cc7ff" {O4}/><path d="M0 -150 q10 10 0 18 q-10 -8 0 -18 Z" fill="#ffd23f" {O4}/>') + '</g>')

def veggie_plate(x, y):
    return plate(x, y, 70, f'<circle cx="{x - 20}" cy="{y - 8}" r="16" fill="#3fbf5f" {O4}/><circle cx="{x + 4}" cy="{y - 14}" r="14" fill="#3fbf5f" {O4}/><rect x="{x + 16}" y="{y - 14}" width="34" height="12" rx="6" fill="#ff9f1c" {O4}/>')

def toyshop(x=100, y=470, w=400):
    """a toy shop; x,y is its bottom-left corner. Its window (x+20, y-210, 220 x 150) shows a teddy, a block and a ball"""
    win = (teddy(x + 80, y - 66, .38) + f'<rect x="{x + 130}" y="{y - 130}" width="56" height="56" rx="6" fill="#ef4b3c" {O4}/>'
           + f'<circle cx="{x + 210}" cy="{y - 100}" r="24" fill="#ffd23f" {O4}/>')
    return shop(x, y, w, 380, "#ffd27a", "#7c4dff", "TOYS", win)

def cinema():
    seats = "".join(f'<rect x="{x}" y="430" width="110" height="120" rx="20" fill="#c0392b" {O}/>' for x in (-20, 90, 200, 310, 420, 530))
    return (f'<rect width="600" height="600" fill="#2b2140"/><rect x="40" y="40" width="520" height="230" rx="10" fill="#bfe6ff" {O}/>'
            + part("drift", cloud(200, 140, .9) + V.plane(400, 170, .4)) + seats)

def popcorn(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 -80 H40 L30 0 H-30 Z" fill="#fff" {O}/><path d="M-26 -80 L-20 0 M0 -80 V0 M26 -80 L20 0" stroke="#ef3b2c" stroke-width="10"/>'
            + part("bob", "".join(f'<circle cx="{px}" cy="{py}" r="16" fill="#fff3b0" {O4}/>' for px, py in ((-26, -90), (0, -100), (26, -90), (-10, -112), (14, -116)))) + '</g>')

def office_site():
    return (yard("#dff3ff", 470) + building(470, 470, 180, 320, "#9bb7d4") + f'<path d="M80 470 V120 H330 M100 120 V470 M300 120 v70" fill="none" stroke="#ffb627" stroke-width="12"/>'
            f'<rect x="276" y="190" width="48" height="40" fill="#d9a066" {O4}/>')

def cookies_plate(x, y):
    return plate(x, y, 70, "".join(f'<circle cx="{x + dx}" cy="{y - 10}" r="22" fill="#d9a066" {O4}/><circle cx="{x + dx - 6}" cy="{y - 14}" r="4" fill="#5a3a24"/><circle cx="{x + dx + 7}" cy="{y - 6}" r="4" fill="#5a3a24"/>' for dx in (-28, 0, 28)))

def milk(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-26 -90 H26 L22 0 H-22 Z" fill="#fff" {O}/><path d="M-26 -90 H26 L25 -76 H-25 Z" fill="#e8f4ff"/></g>'

def hardhat():
    return f'<path d="M-96 -46 Q-96 -130 0 -132 Q96 -130 96 -46 Z" fill="#ffd23f" stroke="{K}" stroke-width="7"/><path d="M-116 -44 H116" stroke="{K}" stroke-width="16" stroke-linecap="round"/><path d="M-116 -44 H116" stroke="#ffd23f" stroke-width="8" stroke-linecap="round"/>'

P = {}
# cover: Zoe on tiptoe at the growth chart, Mom measuring her with a hand on her head
P["cover"] = svg("#ffe6f0", home() + growchart(260, 470) + zoe(300, 590, .5, "excited") + person(MOM, 450, 596, .62, "smile", wave=True)
    + text(160, 150, "?", 80, "#7c4dff"))

# p3 "When can I stay up late?" "When you grow up," said Dad — tucked in, the moon outside
P["p3"] = svg("#e8e0ff", home("#e8e0ff") + nightwindow(400, 60) + bed(240, 560, .9) + cut_below(bust(GIRL, 120, 400, .5, "sorry"), 466, "pil")
    + person(DAD, 470, 596, .62, "smile", wave=True) + clockface(150, 130, 40, 8, 0))

# p4 "When can I eat anything I want?" A cake on the counter, vegetables on her plate
P["p4"] = svg("#fff1d6", kitchen_bg() + f'<rect x="20" y="250" width="200" height="16" rx="4" fill="#c98a4b" {O4}/>' + cake(110, 250, .7) + table(260, 600, 380, 150, "#e8b468")
    + cut_below(bust(GIRL, 260, 360, .55, "sad"), 450, "t4") + veggie_plate(260, 460) + person(MOM, 470, 600, .55, "smile"))

# p5 "When can I go shopping by myself?" A toy-shop window, Dad holding her hand
P["p5"] = svg("#dff3ff", street("#dff3ff", 470) + toyshop(100, 470) + zoe(390, 590, .46, "excited") + person(DAD, 510, 596, .6, "smile"))

# p6 "When can I go to the movies alone?" Popcorn between Mom and Zoe in the dark cinema
P["p6"] = svg("#2b2140", cinema() + cut_below(bust(GIRL, 220, 420, .55, "excited"), 600, "c1") + cut_below(bust(MOM, 400, 380, .6, "smile"), 600, "c2")
    + popcorn(310, 612, .9) + "".join(f'<rect x="{x}" y="520" width="110" height="80" rx="20" fill="#a52f24" {O}/>' for x in (110, 330)))

# p7 "When can I drive the car?" Dad drives; Zoe turns a toy steering wheel in the back seat
CAR = V.familycar(300, 520, 1.05, "#3fbf7f")
HEADS = (f'<g transform="translate(300 520) scale(1.05)">' + V.head(*ROSTER[DAD][:2], 80, -150, .36) + V.head(*ROSTER[GIRL][:2], -60, -146, .32)
         + f'<circle cx="-16" cy="-120" r="22" fill="none" stroke="#ef3b2c" stroke-width="8"/></g>')
P["p7"] = svg("#dff3ff", street("#dff3ff", 470) + CAR + HEADS)

# p8 "When can I get a job like yours?" Mom the builder in her hard hat at the building site
P["p8"] = svg("#dff3ff", office_site() + person(MOM, 210, 600, .62, "smile", hat=hardhat()) + zoe(340, 600, .44, "excited", hat=hardhat()))

# p9 "When can I go out at night?" Mom and Dad dressed up at the door; Zoe in pyjamas on the sofa
P["p9"] = svg("#e8e0ff", home("#e8e0ff") + nightwindow(60, 60) + sofa(170, 560, 300, "#7cc7ff", "#5aa8e6") + zoe(150, 560, .4, "sorry", colors=dict(shirt="#ff8fb1", pants="#ff8fb1", shoes="#ff8fb1"))
    + person(MOM, 410, 596, .6, "happy", colors=dict(shirt="#7c4dff", pants="#7c4dff", shoes="#2b2118")) + person(DAD, 510, 596, .62, "happy", True, colors=dict(shirt="#3d4b5c", pants="#3d4b5c", shoes="#2b2118")))

# p10 "When can I have cookies and milk?" "Right now," said Mom — a plate of cookies and a glass of milk
P["p10"] = svg("#fff1d6", kitchen_bg() + table(300, 600, 440, 150, "#e8b468") + cut_below(bust(GIRL, 200, 360, .55, "excited"), 450, "t10")
    + cut_below(bust(MOM, 430, 340, .58, "smile"), 450, "t10b") + cookies_plate(260, 460) + milk(360, 470, .8) + heart(300, 150, .8) + bubble(470, 90, "Right now!", 32))

save("when-i-grow-up", P)
