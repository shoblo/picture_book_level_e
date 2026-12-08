"""Gracie's Nose — new pictures for Picture books 3rd.
Gracie is a new character: a white dog with brown patches and a red collar (not the book's dog).
She sniffs her way round the garden: a close-up of her busy nose, the garden full of smells, a rose
bush, a ladybug and a beetle on a leaf, a bird on the fence, a boy's lunchbox, his ear and his toes.
Moving parts: the tail wags, legs step, sniff lines twinkle, eyes blink, the bird flaps."""
import common, math
from b3lib import *
import animals as A, kids as KD

old = borrow("make_shapes.py", ["ladybug"])
BOY = KD.P(style="messy", hair="#5a2f1b", shirt="#ffd23f")
BSK = "#f3cfa8"

def garden(bg="#e8f7ff", gy=400):
    return f'<rect width="600" height="600" fill="{bg}"/>' + cloud(110, 80, .8) + cloud(480, 60, .7) + f'<path d="M-10 {gy} Q300 {gy-40} 610 {gy} V610 H-10 Z" fill="#8bd46a" {O}/>'

def fence(y=400):
    return (f'<rect x="-10" y="{y-90}" width="620" height="16" fill="#fff8ee" {O4}/>'
            + "".join(f'<path d="M{x} {y} V{y-120} L{x+16} {y-136} L{x+32} {y-120} V{y} Z" fill="#fff8ee" {O4}/>' for x in range(0, 600, 60)))

P = {}
# cover: Gracie sniffs a big yellow flower
P["cover"] = svg("#e8f7ff", garden() + sun(500, 90, 40, face=True) + flower(470, 360, 1.6, "#ffd23f", 110)
    + sniffer(220, 540, 1.1, head_dy=-20))

# p3 her nose is very busy: a big close-up of her face
def bigface():
    return (f'<g transform="translate(300 330)"><path d="M-170 -60 Q-220 60 -150 150 Q-110 80 -120 -40 Z" fill="#c9783a" {O}/>'
            f'<path d="M170 -60 Q220 60 150 150 Q110 80 120 -40 Z" fill="#fff8ee" {O}/>'
            f'<ellipse cx="0" cy="0" rx="160" ry="150" fill="#fff8ee" {O}/><path d="M-160 -20 Q-120 -150 -20 -150 Q-60 -60 -40 20 Q-100 40 -160 -20 Z" fill="#c9783a"/>'
            f'<ellipse cx="0" cy="70" rx="90" ry="64" fill="#fff" {O}/>'
            + part("blink", f'<circle cx="-60" cy="-30" r="18" fill="{K}"/><circle cx="60" cy="-30" r="18" fill="{K}"/><circle cx="-54" cy="-36" r="6" fill="#fff"/><circle cx="66" cy="-36" r="6" fill="#fff"/>')
            + part("bob", f'<ellipse cx="0" cy="40" rx="34" ry="26" fill="{K}"/><ellipse cx="-10" cy="32" rx="10" ry="6" fill="#fff" opacity=".6"/>', "50% 50%")
            + f'<path d="M0 66 V90 M-34 96 Q0 120 34 96" fill="none" stroke="{K}" stroke-width="6"/>'
            + part("talk", f'<path d="M-14 104 Q0 150 14 104 Z" fill="#ff6f91" {O4}/>', "50% 0%")
            + f'<path d="M-130 130 Q0 170 130 130" fill="none" stroke="#ef4b3c" stroke-width="22"/></g>')
P["p3"] = svg("#fff1d6", f'<rect width="600" height="600" fill="#fff1d6"/>' + bigface()
    + part("drift", flower(80, 110, .6, "#ff5fa2", 0) + f'<g transform="translate(520 110)"><rect x="-40" y="-12" width="80" height="24" rx="12" fill="#fff" {O4}/><circle cx="-40" cy="-12" r="14" fill="#fff" {O4}/><circle cx="-40" cy="12" r="14" fill="#fff" {O4}/><circle cx="40" cy="-12" r="14" fill="#fff" {O4}/><circle cx="40" cy="12" r="14" fill="#fff" {O4}/></g>')
    + f'<g transform="translate(500 560)">' + part("drift", f'<ellipse rx="26" ry="20" fill="#ff9f1c" {O4}/>') + '</g>')

# p4 she sniffs everything: a boot, a ball, a flower pot and a watering can
boot = f'<path d="M80 520 V440 H130 V490 Q170 490 172 520 Z" fill="#3fbf7f" {O}/>'
can = f'<path d="M430 520 V460 H500 V520 Z" fill="#2f9be1" {O}/><path d="M500 470 L550 440" stroke="{K}" stroke-width="10"/><path d="M430 470 Q400 470 410 500" fill="none" stroke="{K}" stroke-width="8"/>'
pot_ = f'<path d="M520 560 L530 500 H590 L600 560 Z" fill="#d9734a" {O}/>' + flower(560, 480, .5, "#7c4dff", 0)
P["p4"] = svg("#e8f7ff", garden("#e8f7ff", 390) + fence(400) + boot + can + pot_
    + f'<circle cx="80" cy="565" r="26" fill="#ef4b3c" {O}/><path d="M56 560 Q80 575 104 560" fill="none" stroke="#fff" stroke-width="5"/>'
    + sniffer(280, 560, .95, head_dy=60))

# p5 roses
P["p5"] = svg("#fdf0ff", garden("#fdf0ff", 420) + rosebush(450, 500, 1.3) + part("bob", bee(470, 190, .6, 10))
    + sniffer(200, 560, .95, head_dy=-10))

# p6 bugs: a ladybug and a beetle on a big leaf, Gracie nose-down
P["p6"] = svg("#f0fbe6", garden("#f0fbe6", 380)
    + f'<path d="M330 560 Q360 400 580 420 Q560 580 330 560 Z" fill="#6cc04a" {O}/><path d="M340 555 Q450 480 575 425" fill="none" stroke="#3f8f3a" stroke-width="6"/>'
    + old["ladybug"](430, 500, .5) + beetle(520, 470, .45, "#7c4dff", 60)
    + sniffer(160, 560, .9, head_dy=70))

# p7 birds: a bird sings on the fence, Gracie looks up and sniffs
P["p7"] = svg("#e3f4ff", garden("#e3f4ff", 420) + fence(420)
    + A.bird(470, 250, .6, "#ef4b3c", "#ffd0c4", "#b8321f", flip=True, flapping=True) + notes(((390, 180, .6),), "#2f9be1")
    + sniffer(220, 570, .95, head_dy=-50))

# p8 my lunch: the boy's lunchbox on the picnic rug
rug = f'<path d="M260 480 L600 460 L620 610 L240 610 Z" fill="#ff8fb1" {O}/>' + "".join(f'<path d="M{260+i*60} {478-i*3} L{250+i*62} 610" stroke="#fff" stroke-width="8" opacity=".6"/>' for i in range(6))
lunch = (f'<rect x="380" y="480" width="180" height="80" rx="14" fill="#2f9be1" {O}/>'
         f'<path d="M400 480 L480 480 L440 420 Z" fill="#f6d68a" {O}/><path d="M404 470 L476 470" stroke="#5bbf4a" stroke-width="8"/>'
         f'<circle cx="520" cy="460" r="26" fill="#e53935" {O}/><path d="M520 434 l4 -12" stroke="{K}" stroke-width="5"/>')
P["p8"] = svg("#fff6dc", garden("#fff6dc", 400) + tree(80, 430, .55) + rug + lunch
    + sniffer(250, 570, .85, head_dy=10)
    + part("drift", f'<path d="M440 400 q-10 -20 0 -40 q10 -20 0 -40" fill="none" stroke="#fff" stroke-width="7"/>'))

# p9 my ear: Gracie sniffs the boy's ear and he giggles
P["p9"] = svg("#e9e4ff", f'<rect width="600" height="600" fill="#e9e4ff"/>' + cloud(470, 80, .8)
    + f'<rect x="-10" y="480" width="620" height="130" fill="#8bd46a" {O}/>'
    + KD.kid(BOY, BSK, "happy", 200, 410, .85)
    + sniffer(500, 600, .85, flip=True, head_dy=-40)
    + part("twinkle", stars(((120, 140, .7), (90, 230, .5)), "#fff36b")))

# p10 my toes: the boy lies on the rug with bare feet, Gracie sniffs his toes
foot = lambda x, y: (f'<g transform="translate({x} {y})"><path d="M-40 0 Q-60 -80 -20 -110 Q30 -130 44 -80 Q50 -20 30 0 Z" fill="{BSK}" {O}/>'
                     + "".join(f'<circle cx="{tx}" cy="{ty}" r="{tr}" fill="{BSK}" {O4}/>' for tx, ty, tr in ((-24, -114, 13), (0, -124, 11), (20, -120, 10), (36, -110, 9), (46, -96, 8))) + '</g>')
P["p10"] = svg("#fff3e0", f'<rect width="600" height="600" fill="#fff3e0"/>' + cloud(110, 80, .8) + cloud(470, 70, .7)
    + f'<rect x="-10" y="270" width="620" height="340" fill="#8bd46a" {O}/>'
    + f'<g transform="translate(0 -170) scale(1.1)">'
    + f'<path d="M-10 420 L420 400 L440 700 H-10 Z" fill="#ff8fb1" {O}/>'
    + f'<rect x="60" y="440" width="140" height="90" rx="36" fill="{BOY["shirt"]}" {O}/>'
    + f'<path d="M190 460 H260 Q280 460 280 480 V530 H190 Z" fill="#3f6fb5" {O}/>'
    + KD.kid(BOY, BSK, "excited", 70, 420, .5, body=False)
    + part("wag", foot(250, 520) + foot(305, 540), "0% 100%")
    + sniffer(470, 590, .66, flip=True, head_dy=60) + '</g>')

save("gracies-nose", P)
