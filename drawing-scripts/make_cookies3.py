"""We Make Cookies — new pictures for Picture books 3rd.
Dad (a new character: bald, beard, blue apron) and his son Noah bake cookies: flour, sugar, a little
salt, two eggs, milk and butter go into the big bowl, they mix it up, and Dad puts the tray in the oven.
Moving parts: ingredients bob and pour, the spoon stirs, steam drifts, eyes blink."""
import common, math
from b3lib import *
import kids as KD

DAD = KD.P(style="bald", hair="#5a3418", shirt="#2f9be1")
DSK = "#d9a066"
NOAH = KD.P(style="messy", hair="#5a3418", shirt="#ff9f1c")
NSK = "#d9a066"
BEARD = f'<path d="M-90 30 Q-80 120 0 124 Q80 120 90 30 Q70 70 40 70 Q0 82 -40 70 Q-70 70 -90 30 Z" fill="#5a3418" stroke="{K}" stroke-width="5"/>'
APRON = f'<path d="M-70 120 H70 L90 400 H-90 Z" fill="#fff" stroke="{K}" stroke-width="6"/>'

def dad(expr="happy", x=440, y=270, s=.62, arms=""):
    return KD.kid(DAD, DSK, expr, x, y, s, arms=APRON + arms, over=BEARD)

def noah(expr="happy", x=160, y=320, s=.55, arms=""):
    return KD.kid(NOAH, NSK, expr, x, y, s, arms=arms)

def kitchen():
    return (f'<rect width="600" height="600" fill="#fff1e0"/>' + "".join(f'<rect x="{x}" y="{y}" width="56" height="40" rx="6" fill="#ffe1c2"/>' for x in range(20, 600, 66) for y in range(20, 420, 52))
            + f'<rect x="-10" y="440" width="620" height="40" fill="#c98a4b" {O}/><rect x="-10" y="480" width="620" height="130" fill="#e8b468" {O}/>')

def mixbowl(x=300, y=470, s=1.4, fill="#fff6dc"):
    return bowl(x, y, s, "#ef4b3c", fill, lumps=False)

def pour(item, x=300, y=280):
    return part("bob", f'<g transform="translate({x} {y})">{item}</g>', "50% 100%")

bag = lambda label, c: (f'<g transform="rotate(30)"><path d="M-50 -70 H50 V70 H-50 Z" fill="{c}" {O}/><path d="M-50 -70 L-40 -90 H40 L50 -70" fill="{c}" {O4}/>'
                       f'<text x="0" y="10" text-anchor="middle" {FONT} font-size="26" fill="{K}">{label}</text></g>')
stream = lambda c="#fff": part("drift", f'<path d="M30 60 Q20 110 0 160" fill="none" stroke="{c}" stroke-width="16" opacity=".9"/>')

P = {}
# cover: a tray of smiling cookies fresh from the oven
cookie = lambda x, y: f'<circle cx="{x}" cy="{y}" r="44" fill="#d99a5b" {O}/>' + "".join(f'<circle cx="{x+dx}" cy="{y+dy}" r="6" fill="#5a3418"/>' for dx, dy in ((-16, -14), (14, -8), (-4, 14), (20, 16))) + f'<path d="M{x-14} {y+2} Q{x} {y+14} {x+14} {y+2}" fill="none" stroke="#5a3418" stroke-width="4"/>'
P["cover"] = svg("#fff1e0", kitchen() + dad("happy", 450, 260, .6) + noah("excited", 150, 300, .55)
    + f'<rect x="120" y="440" width="360" height="130" rx="14" fill="#9aa3ad" {O}/>' + "".join(cookie(x, y) for x, y in ((180, 480), (300, 480), (420, 480), (240, 540), (360, 540)))
    + part("drift", "".join(f'<path d="M{x} 420 q-14 -20 0 -40 q14 -20 0 -40" fill="none" stroke="#fff" stroke-width="8"/>' for x in (220, 300, 380))))

# p3 flour
P["p3"] = svg("#fff1e0", kitchen() + noah("happy") + dad("smile") + pour(bag("FLOUR", "#fff8ee") + stream(), 300, 250) + mixbowl()
    + part("drift", "".join(f'<circle cx="{x}" cy="{y}" r="10" fill="#fff" opacity=".9"/>' for x, y in ((250, 380), (350, 370), (300, 360)))))
# p4 sugar
P["p4"] = svg("#fff1e0", kitchen() + noah("smile") + dad("happy") + pour(bag("SUGAR", "#ff8fb1") + stream(), 300, 250) + mixbowl())
# p5 a little salt
P["p5"] = svg("#fff1e0", kitchen() + noah("lookup") + dad("smile") + part("tilt", shaker(300, 240, .8, 160, "#2f9be1"), "50% 0%")
    + part("twinkle", "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#fff" {O4}/>' for x, y in ((290, 330), (310, 350), (300, 370)))) + mixbowl())
# p6 two eggs
egg = lambda dx: f'<ellipse cx="{dx}" cy="0" rx="34" ry="44" fill="#fff8ee" {O}/>'
P["p6"] = svg("#fff1e0", kitchen() + noah("excited") + dad("happy") + pour(egg(-50) + egg(50), 300, 280)
    + f'<g transform="translate(300 470) scale(1.4)"><ellipse cx="0" cy="-56" rx="96" ry="14" fill="#fff6dc" {O4}/><circle cx="-24" cy="-58" r="12" fill="#ffd23f"/><circle cx="24" cy="-56" r="12" fill="#ffd23f"/></g>' + mixbowl())
# p7 milk
carton = f'<g transform="rotate(40)"><path d="M-40 -90 H40 V80 H-40 Z" fill="#fff" {O}/><path d="M-40 -90 L0 -130 L40 -90" fill="#2f9be1" {O4}/><text x="0" y="10" text-anchor="middle" {FONT} font-size="26" fill="#2f9be1">MILK</text></g>'
P["p7"] = svg("#fff1e0", kitchen() + noah("happy") + dad("smile") + pour(carton + stream(), 290, 250) + mixbowl())
# p8 butter
butter = f'<path d="M-70 0 L-50 -40 H70 L50 0 Z" fill="#ffe680" {O}/><path d="M-70 0 H50 V30 H-70 Z" fill="#ffd23f" {O}/>'
P["p8"] = svg("#fff1e0", kitchen() + noah("smile") + dad("happy") + pour(butter, 300, 330) + mixbowl())
# p9 we mix it up: Noah stirs with a big wooden spoon
stir = part("spin", f'<g transform="translate(300 400)"><g transform="rotate(20)"><rect x="-10" y="-200" width="20" height="200" rx="10" fill="#c98a4b" {O4}/><ellipse cx="0" cy="10" rx="24" ry="30" fill="#c98a4b" {O4}/></g></g>', "50% 100%")
P["p9"] = svg("#fff1e0", kitchen() + noah("excited", 160, 320, .55, KD.arm("M150 230 Q220 230 250 140", NOAH["shirt"], 255, 130, NSK)) + dad("happy")
    + stir + mixbowl(fill="#f2d08a") + part("drift", f'<path d="M230 400 q20 -10 40 0 t40 0" fill="none" stroke="#c98a4b" stroke-width="6"/>'))
# p10 Dad puts it in the oven. Yum, yum.
oven = (f'<rect x="60" y="260" width="320" height="300" rx="16" fill="#3d4b5c" {O}/><rect x="90" y="320" width="260" height="170" rx="10" fill="#ff9f1c" {O}/>'
        + part("twinkle", f'<rect x="100" y="330" width="240" height="150" rx="8" fill="#ffd23f" opacity=".5"/>')
        + "".join(f'<circle cx="{x}" cy="290" r="10" fill="#c9d1d9" {O4}/>' for x in (110, 150, 190, 230)))
tray = f'<rect x="300" y="380" width="200" height="20" rx="6" fill="#9aa3ad" {O}/>' + "".join(f'<circle cx="{x}" cy="372" r="18" fill="#f2d08a" {O4}/>' for x in (330, 380, 430, 480))
P["p10"] = svg("#fff1e0", f'<rect width="600" height="600" fill="#fff1e0"/><rect x="-10" y="560" width="620" height="60" fill="#c98a4b" {O}/>' + oven
    + dad("happy", 470, 250, .55) + tray + f'<rect x="490" y="370" width="50" height="40" rx="14" fill="#ef4b3c" {O}/>'
    + noah("excited", 90, 480, .42) + part("twinkle", stars(((200, 120, .8), (40, 330, .6)), "#fff36b")))

save("we-make-cookies", P)
