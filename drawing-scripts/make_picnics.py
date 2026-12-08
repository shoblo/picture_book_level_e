"""Summer Picnics — hats, shoes, cups, plates, foods, sun, picnics, fun."""
import math
from common import *
import make_letters as L     # my cartoon kid
import make_family as F      # my family (mom, dad, brother, sister)
import make_spring as SP

RED = "#ef4b3c"

def hat(kind, x, y, sc=1, c="#ffd23f"):
    """hat that sits on L.kid's head; (x, y) = kid's feet point, same scale"""
    if kind == "sun":
        h = (f'<ellipse cx="0" cy="-282" rx="100" ry="24" fill="{c}" stroke="{K}" stroke-width="5"/>'
             f'<path d="M-52 -284 Q-50 -350 0 -350 Q50 -350 52 -284 Z" fill="{c}" stroke="{K}" stroke-width="5"/>'
             f'<path d="M-52 -296 Q0 -284 52 -296" fill="none" stroke="#ff5fa2" stroke-width="12"/>'
             f'<circle cx="40" cy="-300" r="12" fill="#fff" stroke="{K}" stroke-width="3"/>')
    elif kind == "cap":
        h = (f'<path d="M-56 -270 Q-56 -340 0 -340 Q56 -340 56 -270 Z" fill="{c}" stroke="{K}" stroke-width="5"/>'
             f'<path d="M20 -276 Q90 -286 104 -266 Q70 -256 20 -262 Z" fill="{c}" stroke="{K}" stroke-width="5"/>'
             f'<circle cx="0" cy="-340" r="7" fill="{K}"/>')
    elif kind == "bucket":
        h = (f'<path d="M-46 -280 L-40 -336 Q0 -350 40 -336 L46 -280 Z" fill="{c}" stroke="{K}" stroke-width="5"/>'
             f'<path d="M-72 -268 Q0 -296 72 -268 L58 -282 Q0 -298 -58 -282 Z" fill="{c}" stroke="{K}" stroke-width="5"/>'
             + "".join(f'<circle cx="{dx}" cy="{dy}" r="6" fill="#fff"/>' for dx, dy in ((-20, -316), (16, -326), (-4, -298), (28, -300))))
    return f'<g transform="translate({x} {y}) scale({sc})">{h}</g>'

def flipflop(x, y, s=1, c="#3fae49", strap="#ff9f1c", rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M0 -90 Q36 -90 34 -30 Q30 20 36 60 Q30 96 0 96 Q-30 96 -34 60 Q-30 20 -34 -30 Q-36 -90 0 -90 Z" fill="{c}" stroke="{K}" stroke-width="6"/>'
            f'<path d="M0 -56 Q-30 -20 -32 10 M0 -56 Q30 -20 32 10" fill="none" stroke="{K}" stroke-width="14"/>'
            f'<path d="M0 -56 Q-30 -20 -32 10 M0 -56 Q30 -20 32 10" fill="none" stroke="{strap}" stroke-width="7"/>'
            f'<circle cx="0" cy="-56" r="7" fill="{strap}" stroke="{K}" stroke-width="3"/></g>')

def sandal(x, y, s=1, c="#a0683a", strap="#2f9be1", rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M0 -92 Q38 -92 36 -30 Q32 20 38 60 Q32 98 0 98 Q-32 98 -36 60 Q-32 20 -36 -30 Q-38 -92 0 -92 Z" fill="{c}" stroke="{K}" stroke-width="6"/>'
            + "".join(f'<rect x="-42" y="{yy}" width="84" height="20" rx="8" fill="{strap}" stroke="{K}" stroke-width="5"/>' for yy in (-60, -14, 46))
            + '</g>')

def cup(x, y, s=1, c=RED, drink=""):
    top = f'<ellipse cx="0" cy="-100" rx="44" ry="12" fill="{drink or "#7a1d16"}" stroke="{K}" stroke-width="5"/>'
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-44 -100 L-32 0 H32 L44 -100 Z" fill="{c}" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-40 -72 H40" stroke="#fff" stroke-width="5" opacity=".5"/><path d="M-26 -88 L-18 -14" stroke="#fff" stroke-width="7" opacity=".45"/>{top}</g>')

def plate(x, y, rx=110, c=RED, food=""):
    ry = rx * .32
    return (f'<g transform="translate({x} {y})"><ellipse cx="0" cy="6" rx="{rx}" ry="{ry}" fill="{K}" opacity=".15"/>'
            f'<ellipse cx="0" cy="0" rx="{rx}" ry="{ry}" fill="{c}" stroke="{K}" stroke-width="6"/>'
            f'<ellipse cx="0" cy="0" rx="{rx*.66:.0f}" ry="{ry*.62:.0f}" fill="none" stroke="#fff" stroke-width="4" opacity=".5"/>{food}</g>')

def hotdog(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<rect x="-100" y="-20" width="200" height="44" rx="22" fill="#e8a25a" stroke="{K}" stroke-width="6"/>'
            f'<rect x="-116" y="-30" width="232" height="30" rx="15" fill="#c9503a" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-80 -16 q10 -10 20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0" fill="none" stroke="#ffd23f" stroke-width="7"/>'
            f'<path d="M-96 0 Q0 20 96 0 L96 4 Q0 50 -96 4 Z" fill="#f0b46a" stroke="{K}" stroke-width="6"/></g>')

def melon(x, y, s=1, rot=0):
    seeds = "".join(f'<ellipse cx="{dx}" cy="{dy}" rx="5" ry="8" fill="{K}"/>' for dx, dy in ((-50, -30), (-15, -48), (20, -45), (52, -26), (-28, -12), (30, -10), (0, -24)))
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M-100 0 A100 100 0 0 0 100 0 Z" transform="scale(1 -.8) translate(0 0)" fill="#3fae49" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-86 0 A86 86 0 0 0 86 0 Z" transform="scale(1 -.8)" fill="#ff5a6e"/>'
            f'<path d="M-86 0 H86" stroke="#bde98f" stroke-width="8"/>{seeds}'
            f'<path d="M-100 0 A100 100 0 0 0 100 0 Z" transform="scale(1 -.8)" fill="none" stroke="{K}" stroke-width="6"/></g>')

def corn(x, y, s=1, rot=0):
    k = "".join(f'<circle cx="{dx}" cy="{dy}" r="9" fill="#ffd23f" stroke="#e5a91a" stroke-width="2"/>' for dx in (-14, 0, 14) for dy in range(-70, 71, 18))
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<rect x="-28" y="-90" width="56" height="180" rx="28" fill="#ffd23f" stroke="{K}" stroke-width="6"/>{k}'
            f'<rect x="-28" y="-90" width="56" height="180" rx="28" fill="none" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-10 90 Q-60 60 -54 -30 Q-30 40 0 80 Z" fill="#6cc04a" stroke="{K}" stroke-width="5"/></g>')

def basket(x, y, s=1):
    weave = "".join(f'<path d="M{-120+i*30} -70 V0" stroke="#a0683a" stroke-width="4"/>' for i in range(1, 8)) + \
            "".join(f'<path d="M-118 {-50+j*20} H118" stroke="#a0683a" stroke-width="4"/>' for j in range(3))
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-80 -70 Q-80 -170 0 -170 Q80 -170 80 -70" fill="none" stroke="{K}" stroke-width="20"/><path d="M-80 -70 Q-80 -170 0 -170 Q80 -170 80 -70" fill="none" stroke="#d99a52" stroke-width="10"/>'
            f'<path d="M-126 -76 H126 L110 0 H-110 Z" fill="#e8b468" stroke="{K}" stroke-width="6"/>{weave}'
            f'<path d="M-126 -76 H126 L110 0 H-110 Z" fill="none" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-90 -76 L-70 -100 L-30 -84 L10 -102 L50 -84 L90 -100 L100 -76 Z" fill="#fff" stroke="{K}" stroke-width="4"/>'
            f'<path d="M-60 -92 L-40 -84 M20 -94 L40 -84" stroke="{RED}" stroke-width="6"/></g>')

def jug(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M50 -110 Q110 -100 100 -50 Q96 -20 54 -20" fill="none" stroke="{K}" stroke-width="18"/><path d="M50 -110 Q110 -100 100 -50 Q96 -20 54 -20" fill="none" stroke="#e8f6ff" stroke-width="8"/>'
            f'<path d="M-50 -150 H40 L56 -130 V0 Q0 14 -56 0 V-120 L-76 -150 Z" fill="#e8f6ff" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-54 -100 H54 V0 Q0 14 -54 0 Z" fill="#ffe066"/><path d="M-56 -150 H40 L56 -130 V0 Q0 14 -56 0 V-120 L-76 -150 Z" fill="none" stroke="{K}" stroke-width="6"/>'
            f'<circle cx="-10" cy="-60" r="16" fill="#fff36b" stroke="#e5a91a" stroke-width="4"/><path d="M-36 -130 V-20" stroke="#fff" stroke-width="8" opacity=".7"/></g>')

def cloth(y=330):
    return f'<rect x="0" y="{y}" width="600" height="{600-y}" fill="url(#ck)"/>', check(0, y, 600, 0, RED, 10)

def kite(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -70 L56 0 L0 90 L-56 0 Z" fill="#ff5fa2" stroke="{K}" stroke-width="6"/>'
            f'<path d="M0 -70 L0 90 M-56 0 H56" stroke="{K}" stroke-width="4"/><path d="M0 -70 L56 0 L0 0 Z" fill="#ffd23f"/><path d="M0 0 L-56 0 L0 90 Z" fill="#2f9be1"/>'
            f'<path d="M0 -70 L56 0 L0 90 L-56 0 Z" fill="none" stroke="{K}" stroke-width="6"/>'
            f'<path d="M0 90 q-20 30 0 50 q20 20 0 50" fill="none" stroke="{K}" stroke-width="4"/>'
            + "".join(f'<path d="M{-12} {y0} l12 8 l12 -8 z" fill="{c}" stroke="{K}" stroke-width="3"/>' for y0, c in ((120, "#ef4b3c"), (160, "#3fae49")))
            + '</g>')

def bubble(x, y, r):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#dff4ff" fill-opacity=".45" stroke="#5ec8ef" stroke-width="4"/>'
            f'<path d="M{x-r*.55:.0f} {y-r*.2:.0f} q{r*.1:.0f} {-r*.4:.0f} {r*.45:.0f} {-r*.45:.0f}" fill="none" stroke="#fff" stroke-width="{max(3, r/8):.0f}"/>')

P = {}
ckdef = check(0, 380, 600, 0, RED, 10)
# cover: picnic basket on a check blanket
P["cover"] = svg(SKY, sun(500, 90, 40) + cloud(140, 90) + grass(330, "#8bd46a")
  + '<path d="M40 380 L560 380 L600 600 H0 Z" fill="url(#ck)" stroke="#2b2118" stroke-width="5"/>'
  + basket(300, 470, 1.15) + melon(110, 560, .7, -8) + cup(500, 560, .85), check(0, 380, 600, 0, RED, 8))
# hats: three children, three summer hats
P["p3"] = svg(SKY, sun(520, 80, 34) + cloud(120, 80, .9) + grass(470)
  + L.kid(130, 560, .82, shirt="#ff5fa2", pants="#2f9be1", hair="#3b2414", hairstyle="long") + hat("sun", 130, 560, .82, "#ffe9a8")
  + L.kid(300, 560, .9, shirt="#3fae49", pants="#3b4a8f", hair="#1f1a17", pose="wave") + hat("cap", 300, 560, .9, "#ef4b3c")
  + L.kid(470, 560, .82, shirt="#ffd23f", pants="#9b6bff", hair="#a0522d", skin="#c98a5e", pose="down") + hat("bucket", 470, 560, .82, "#2f9be1"))
# shoes: flip-flops and sandals on a beach towel
towel = '<rect x="60" y="80" width="480" height="460" rx="24" fill="#5ec8ef" stroke="#2b2118" stroke-width="6" transform="rotate(-4 300 300)"/>' + \
        "".join(f'<rect x="60" y="{y}" width="480" height="28" fill="#fff" opacity=".8" transform="rotate(-4 300 300)"/>' for y in (130, 470))
P["p4"] = svg("#f3d38b", towel + flipflop(170, 220, 1, "#7ed957", "#ff9f1c", -12) + flipflop(260, 230, 1, "#7ed957", "#ff9f1c", 8)
  + sandal(370, 220, 1, "#a0683a", "#ef4b3c", -8) + sandal(460, 230, 1, "#a0683a", "#ef4b3c", 10)
  + flipflop(200, 430, .95, "#ff5fa2", "#fff", 14) + flipflop(290, 420, .95, "#ff5fa2", "#fff", -6)
  + sandal(400, 430, .9, "#2f9be1", "#ffd23f", 6) + sandal(480, 420, .9, "#2f9be1", "#ffd23f", -10))
# cups: red cups on a check tablecloth, a jug of lemonade
P["p5"] = svg("#d8f0ff", grass(300, "#a9dd7a") + '<rect x="0" y="330" width="600" height="270" fill="url(#ck)"/>'
  + jug(150, 450, 1, 0) + cup(330, 520, 1.05, RED, "#ffe066") + cup(450, 510, 1, RED, "#ffe066") + cup(400, 590, 1.05, RED, "#ffe066")
  + cup(540, 470, .8, "#2f9be1") + cup(540, 430, .8, "#2f9be1"), check(0, 330, 600, 0, RED, 10))
# plates: a stack of plates and one plate ready to eat
stack = "".join(plate(190, 470 - i * 18, 120, c) for i, c in enumerate([RED, "#ff9f1c", RED, "#ff9f1c", RED, "#ff9f1c"]))
sandwich = (f'<path d="M-50 -10 L50 -30 L40 20 L-60 30 Z" fill="#f6d28a" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-56 18 Q0 4 44 6" stroke="#6cc04a" stroke-width="9"/>')
P["p6"] = svg("#d8f0ff", '<rect x="0" y="220" width="600" height="380" fill="url(#ck)"/>' + stack
  + plate(420, 500, 130, "#2f9be1", sandwich) + f'<path d="M560 380 V560" stroke="{K}" stroke-width="12"/><path d="M546 380 V420 Q560 440 574 420 V380" fill="none" stroke="{K}" stroke-width="8"/>',
  check(0, 220, 600, 0, RED, 10))
# foods: hot dog, watermelon, corn
P["p7"] = svg("#fff3d6", '<rect x="0" y="170" width="600" height="430" fill="url(#ck)"/>'
  + plate(300, 470, 230, "#fff", "") + hotdog(310, 450, .95, -6) + melon(150, 230, 1, -12) + corn(470, 230, .95, 30)
  + melon(470, 560, .6, 10), check(0, 170, 600, 0, RED, 10))
# sun: an orange evening sun over a lake, a little sailboat
sky = ('<linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff9fb0"/><stop offset="1" stop-color="#ffd27a"/></linearGradient>')
boat = (f'<g transform="translate(430 420)"><path d="M-70 0 H70 L50 34 H-50 Z" fill="#ef4b3c" stroke="{K}" stroke-width="6"/>'
        f'<path d="M0 0 V-120" stroke="{K}" stroke-width="6"/><path d="M6 -116 L60 -10 H6 Z" fill="#fff" stroke="{K}" stroke-width="5"/><path d="M-6 -100 L-50 -10 H-6 Z" fill="#ffd23f" stroke="{K}" stroke-width="5"/></g>')
P["p8"] = svg("url(#sk)", f'<circle cx="250" cy="330" r="110" fill="#ffb627" stroke="{K}" stroke-width="6"/>'
  + '<rect x="0" y="360" width="600" height="240" fill="#5b8fd9"/>'
  + "".join(f'<path d="M{250-w} {y} H{250+w}" stroke="#ffd27a" stroke-width="8"/>' for y, w in ((390, 90), (420, 70), (450, 50), (480, 30)))
  + '<path d="M0 360 Q80 300 170 340 Q260 290 360 340 Q470 300 600 330 V360 H0 Z" fill="#3f6f3a"/>' + boat
  + '<path d="M0 540 Q300 500 600 540 V600 H0 Z" fill="#6cc04a"/>' + cloud(470, 110, 1, "#ffe3ea"), sky)
# picnics: the family sitting on a blanket with the basket
fam = F.bust("dad", 150, 310, .42) + F.bust("mom", 450, 310, .42) + F.bust("sis", 230, 380, .34) + F.bust("bro", 370, 380, .34)
P["p9"] = svg(SKY, sun(520, 70, 32) + cloud(130, 70, .9) + grass(300, "#8bd46a") + fam
  + '<path d="M0 470 L600 470 L600 600 H0 Z" fill="url(#ck)" stroke="#2b2118" stroke-width="5"/>'
  + basket(300, 560, .8) + melon(110, 560, .6) + cup(500, 570, .7), check(0, 470, 600, 0, RED, 10))
# fun: flying a kite and blowing bubbles
P["p10"] = svg(SKY, cloud(120, 80) + cloud(330, 130, .8) + grass(460)
  + f'<path d="M234 309 Q340 280 450 202" fill="none" stroke="{K}" stroke-width="3"/>' + kite(450, 130, .8)
  + L.kid(150, 560, .88, shirt="#2f9be1", pants="#ef4b3c", pose="wave")
  + L.kid(430, 560, .85, shirt="#ff9f1c", pants="#3fae49", hair="#3b2414", hairstyle="buns", pose="reach")
  + f'<circle cx="540" cy="420" r="18" fill="none" stroke="#ff5fa2" stroke-width="6"/><path d="M528 432 L520 444" stroke="#ff5fa2" stroke-width="6"/>'
  + bubble(530, 330, 40) + bubble(470, 260, 28) + bubble(560, 230, 22) + bubble(520, 160, 16))
if __name__ == "__main__":
    save("summer-picnics", P)
