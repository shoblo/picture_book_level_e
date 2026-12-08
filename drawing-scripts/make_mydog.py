"""My Dog — new pictures for Picture books 2nd.
A tan puppy with brown floppy ears and a blue collar (animals.baby "pup", side view; the sitting
pose is the pets critter in the same colours). Its owner is a boy from kids.py.
Moving parts: tail wags, eyes blink, the ball and dirt bob, water drifts."""
import common
from pb2 import K, svg, save, part, stars, cloud, sun, grass, shadow, hills
from animals import baby, critter
from kids import P, kid, arm

PUP = [("#c98a4b", "#f0c890"), ("#f3dcb8", "#fbe8cc"), ("#7a4f2a", "#8a5a33")]
BOY = P(style="messy", hair="#1f1a17", shirt="#ef4b3c")
SKIN = "#e0ac7e"

def dog(x, y, s=1, rot=0, flip=False):
    f = -1 if flip else 1
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({f} 1)">' + baby(0, 0, s, "pup") + '</g>'

def lines(x, y):
    return f'<path d="M{x} {y} h-70 M{x-10} {y+30} h-80 M{x} {y+60} h-60" stroke="{K}" stroke-width="6" opacity=".35"/>'

def ball(x, y, r=30):
    return part("bob", f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ef4b3c" stroke="{K}" stroke-width="5"/><path d="M{x-r} {y} Q{x} {y+r*.6:.0f} {x+r} {y}" fill="none" stroke="#fff" stroke-width="6"/>')

def meadow(sky="#dff3ff", gy=470):
    return f'<rect width="600" height="600" fill="{sky}"/>' + cloud(470, 90) + grass(gy, "#9edc76")

pages = {}
# cover: the boy and his puppy, best friends
pages["cover"] = svg("#ffe6cf", sun(500, 90, 40) + grass(470, "#9edc76") + kid(BOY, SKIN, "happy", 200, 330, .9)
    + shadow(420, 560, 110) + critter(420, 560, .85, "dog", PUP) + stars([(80, 90, .9), (320, 60, .8)], "#ff8fb1"))

# jump: leaping for a ball
pages["p3"] = svg("#e6f2ff", meadow("#e6f2ff", 480) + shadow(260, 560, 100) + ball(470, 120, 34)
    + f'<path d="M190 520 q-10 -30 0 -60 M230 520 q-10 -30 0 -60" fill="none" stroke="{K}" stroke-width="6" opacity=".4"/>' + dog(260, 440, .95, -25))

# run: racing across the grass
pages["p4"] = svg("#fff3d6", meadow("#fff3d6", 460) + lines(130, 330) + shadow(320, 560, 140) + dog(320, 560, 1.05))

# swim: paddling in a pond, head above the water
water = f'<rect x="-10" y="380" width="620" height="230" fill="#5ac8f5" stroke="{K}" stroke-width="5"/>'
ripples = part("drift", "".join(f'<path d="M{x} {y} q25 -14 50 0 t50 0" fill="none" stroke="#fff" stroke-width="6"/>' for x, y in ((60, 430), (380, 440), (200, 520), (440, 560))))
reeds = "".join(f'<path d="M{x} 400 Q{x-6} 300 {x+10} 230" fill="none" stroke="#3f8f3a" stroke-width="10"/><ellipse cx="{x+10}" cy="240" rx="9" ry="26" fill="#8a5a33" stroke="{K}" stroke-width="4"/>' for x in (60, 100, 540))
pages["p5"] = svg("#e9f8ff", '<rect width="600" height="600" fill="#e9f8ff"/>' + cloud(300, 90) + reeds + dog(300, 560, 1.05) + water.replace('fill="#5ac8f5"', 'fill="#5ac8f5" fill-opacity=".85"') + ripples)

# dig: nose down, dirt flying
dirt = part("bob", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#8a6440" stroke="{K}" stroke-width="3"/>' for x, y, r in ((480, 330, 12), (510, 280, 9), (450, 260, 10), (530, 340, 7), (470, 210, 8))))
mound = f'<path d="M40 560 Q130 430 230 560 Z" fill="#8a6440" stroke="{K}" stroke-width="6"/><ellipse cx="380" cy="560" rx="110" ry="26" fill="#5e3f24" stroke="{K}" stroke-width="5"/>'
pages["p6"] = svg("#f0fbe6", meadow("#f0fbe6", 470) + mound + dirt + dog(330, 545, 1.0, 22, flip=True))

# climb: scrambling up a big rock
rock = f'<path d="M-10 610 L-10 520 Q120 380 300 330 Q480 290 610 360 V610 Z" fill="#a9b4bf" stroke="{K}" stroke-width="6"/><path d="M120 470 q40 -20 70 0 M380 380 q30 -16 60 0" fill="none" stroke="#7d8792" stroke-width="6"/>'
pages["p7"] = svg("#e6f4ff", '<rect width="600" height="600" fill="#e6f4ff"/>' + cloud(110, 90) + sun(510, 90, 34) + rock + dog(280, 410, .95, -20))

# sit: sitting nicely while the boy points
pages["p8"] = svg("#f3ecff", meadow("#f3ecff", 470) + kid(BOY, SKIN, "happy", 420, 300, .85, arms=arm("M-150 230 Q-210 140 -205 50", BOY["shirt"], -205, 40, SKIN))
    + shadow(140, 560, 100) + critter(140, 560, .85, "dog", PUP) + stars([(240, 280, .9)], "#ffd23f"))

# roll over: on its back, paws in the air
pages["p9"] = svg("#fff8d6", meadow("#fff8d6", 470) + shadow(300, 520, 150)
    + f'<g transform="translate(300 290) rotate(180)">' + baby(0, 0, 1.0, "pup") + '</g>' + stars([(100, 300, 1), (500, 280, .9)], "#ff8fb1"))

# hug: the boy hugs his puppy
hug = arm("M-150 240 Q-60 330 60 300", BOY["shirt"], 64, 300, SKIN)
pages["p10"] = svg("#ffe6ef", grass(480, "#9edc76") + part("twinkle", "".join(f'<path transform="translate({x} {y}) scale({s})" d="M0 18 C-30 -4 -26 -28 -10 -28 C-3 -28 0 -22 0 -18 C0 -22 3 -28 10 -28 C26 -28 30 -4 0 18 Z" fill="#ff5fa2" stroke="{K}" stroke-width="3"/>' for x, y, s in ((90, 100, 1.4), (510, 90, 1.3), (520, 260, 1))))
    + kid(BOY, SKIN, "happy", 230, 300, .9) + critter(380, 580, .9, "dog", PUP) + f'<g transform="translate(230 300) scale(.9)">{hug}</g>')

save("my-dog", pages)
