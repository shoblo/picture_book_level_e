"""The Garden — peas, beans, melons, onions, potatoes, tomatoes, corn, garden."""
import math
from common import *
import make_letters as L     # kid
import make_spring as SP     # butterfly
import make_backyard as BY   # bee

SOIL, SOIL2 = "#8a5a36", "#6e4426"
LEAF, LEAF2 = "#4fbf4a", "#3a9a38"

def ground(y=430):
    clumps = "".join(f'<ellipse cx="{x}" cy="{y+40+(x*7) % 90}" rx="14" ry="6" fill="{SOIL2}"/>' for x in range(30, 600, 70))
    return f'<path d="M0 {y} Q300 {y-20} 600 {y} V600 H0 Z" fill="{SOIL}" stroke="{K}" stroke-width="5"/>' + clumps

def leaf(x, y, s=1, rot=0, c=LEAF):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 0 Q30 -34 70 -10 Q34 26 0 0 Z" fill="{c}" stroke="{K}" stroke-width="4"/>'
            f'<path d="M4 -2 Q36 -8 62 -10" fill="none" stroke="{K}" stroke-width="3"/></g>')

def stem(d, w=12):
    return f'<path d="{d}" fill="none" stroke="{K}" stroke-width="{w+8}"/><path d="{d}" fill="none" stroke="{LEAF2}" stroke-width="{w}"/>'

def pod(x, y, s=1, rot=0, n=4, open_=False):
    peas = "".join(f'<circle cx="{-45+i*30}" cy="0" r="13" fill="#8fe06a" stroke="{K}" stroke-width="4"/>' for i in range(n)) if open_ else ""
    body = (f'<path d="M-80 0 Q-60 -40 0 -30 Q60 -24 84 -6 Q60 30 0 30 Q-60 30 -80 0 Z" fill="#5cc24a" stroke="{K}" stroke-width="5"/>'
            if not open_ else
            f'<path d="M-80 0 Q-60 -34 0 -26 Q60 -22 84 -6 Q60 26 0 26 Q-60 28 -80 0 Z" fill="#c8f0a8" stroke="{K}" stroke-width="5"/>')
    bumps = "" if open_ else "".join(f'<path d="M{-50+i*30} -8 q10 -14 20 0" fill="none" stroke="{LEAF2}" stroke-width="4"/>' for i in range(n))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{body}{bumps}{peas}<path d="M84 -6 q14 -10 12 -26" fill="none" stroke="{K}" stroke-width="4"/></g>'

def bean(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-8 0 Q-16 80 0 160 Q10 170 16 160 Q8 80 10 0 Z" fill="#6cc04a" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-6 0 Q-4 -12 4 -14" fill="none" stroke="{K}" stroke-width="4"/></g>')

def melon(x, y, rx, ry, rot=0):
    stripes = "".join(f'<path d="M{-rx*.9+i*rx*.3:.0f} {-ry*.7:.0f} Q{-rx*.8+i*rx*.3:.0f} 0 {-rx*.9+i*rx*.3:.0f} {ry*.7:.0f}" fill="none" stroke="#2f7d2e" stroke-width="{rx*.1:.0f}"/>' for i in range(7))
    return (f'<g transform="translate({x} {y}) rotate({rot})"><defs><clipPath id="m{x}{y}"><ellipse rx="{rx}" ry="{ry}"/></clipPath></defs>'
            f'<ellipse rx="{rx}" ry="{ry}" fill="#7ed957"/><g clip-path="url(#m{x}{y})">{stripes}</g><ellipse rx="{rx}" ry="{ry}" fill="none" stroke="{K}" stroke-width="6"/>'
            f'<path d="M{-rx*.5:.0f} {-ry*.55:.0f} q{rx*.2:.0f} {-ry*.2:.0f} {rx*.4:.0f} {-ry*.2:.0f}" fill="none" stroke="#fff" stroke-width="6" opacity=".6"/></g>')

def curly(x, y, s=1):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0 0 q20 -20 10 -36 q-10 -12 -20 0 q-6 10 6 12" fill="none" stroke="{LEAF2}" stroke-width="4"/>'

def onion(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            + "".join(stem(f"M{dx} -60 Q{dx*2} -180 {dx*3} -300", 10) for dx in (-14, 0, 14))
            + f'<path d="M0 -70 Q90 -40 80 30 Q60 90 0 90 Q-60 90 -80 30 Q-90 -40 0 -70 Z" fill="#e8b45a" stroke="{K}" stroke-width="6"/>'
            f'<path d="M0 -60 Q40 0 0 86 M0 -60 Q-40 0 0 86" fill="none" stroke="#b5843a" stroke-width="4"/>'
            f'<path d="M-30 90 q10 20 0 30 M0 90 v30 M30 90 q-10 20 0 30" fill="none" stroke="#d9c09a" stroke-width="5"/></g>')

def potato(x, y, rx=60, ry=42, rot=0):
    eyes = "".join(f'<path d="M{dx} {dy} q6 -4 12 0" fill="none" stroke="#7a4f2a" stroke-width="4"/>' for dx, dy in ((-rx*.4, -ry*.2), (rx*.2, ry*.2), (rx*.3, -ry*.4)))
    return f'<g transform="translate({x} {y}) rotate({rot})"><ellipse rx="{rx}" ry="{ry}" fill="#d6a868" stroke="{K}" stroke-width="5"/>{eyes}</g>'

def tomato(x, y, r=40):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ef4b3c" stroke="{K}" stroke-width="5"/>'
            f'<path d="M{x-r*.5:.0f} {y-r*.3:.0f} q{r*.2:.0f} {-r*.3:.0f} {r*.5:.0f} {-r*.35:.0f}" fill="none" stroke="#fff" stroke-width="{r/7:.0f}" opacity=".6"/>'
            f'<path d="M{x} {y-r} l-14 -8 l10 12 l-18 4 l18 2 l-6 14 l10 -12 l10 12 l-6 -14 l18 -2 l-18 -4 l10 -12 z" fill="{LEAF}" stroke="{K}" stroke-width="3"/>')

def cob(x, y, s=1, rot=0):
    k = "".join(f'<circle cx="{dx}" cy="{dy}" r="8" fill="#ffd23f" stroke="#e5a91a" stroke-width="2"/>' for dx in (-12, 0, 12) for dy in range(-60, 61, 16))
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-24" y="-80" width="48" height="160" rx="24" fill="#ffd23f" stroke="{K}" stroke-width="5"/>{k}'
            f'<path d="M-10 80 Q-60 30 -40 -60 Q-20 20 0 70 Z" fill="{LEAF}" stroke="{K}" stroke-width="5"/><path d="M10 80 Q60 30 40 -60 Q20 20 0 70 Z" fill="{LEAF}" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-6 -80 q-10 -20 -4 -36 M6 -80 q10 -20 4 -36 M0 -80 v-34" fill="none" stroke="#c9541c" stroke-width="4"/></g>')

def cornstalk(x, base, h=380, s=1):
    return (stem(f"M{x} {base} V{base-h}", 14)
            + "".join(f'<path d="M{x} {base-h*f:.0f} q{d*90} {-30} {d*150} {40}" fill="none" stroke="{K}" stroke-width="20"/><path d="M{x} {base-h*f:.0f} q{d*90} {-30} {d*150} {40}" fill="none" stroke="{LEAF}" stroke-width="11"/>' for f, d in ((.2, -1), (.35, 1), (.55, -1), (.7, 1)))
            + f'<path d="M{x} {base-h} l-16 -40 M{x} {base-h} l0 -46 M{x} {base-h} l16 -40" stroke="#e5a91a" stroke-width="6"/>'
            + cob(x + 18, base - h * .45, .55, 20))

def tomato_plant(x, base, s=1):
    g = (stem("M0 0 Q-10 -120 0 -300", 14) + stem("M0 -120 Q60 -150 110 -130", 8) + stem("M0 -200 Q-60 -230 -110 -210", 8)
         + "".join(leaf(lx, ly, 1.1, r) for lx, ly, r in ((0, -300, -60), (0, -300, -120), (100, -130, -20), (-100, -210, 200), (0, -250, 20), (0, -160, 160), (30, -80, -10)))
         + tomato(70, -100, 30) + tomato(110, -90, 28) + tomato(-80, -175, 30) + tomato(-40, -160, 26))
    return f'<g transform="translate({x} {base}) scale({s})">{g}</g>'

def can(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 -80 H40 V0 H-50 Z" fill="#2f9be1" stroke="{K}" stroke-width="6"/>'
            f'<path d="M40 -60 L100 -110" stroke="{K}" stroke-width="16"/><path d="M40 -60 L100 -110" stroke="#2f9be1" stroke-width="8"/>'
            f'<path d="M-40 -80 Q-5 -130 30 -80" fill="none" stroke="{K}" stroke-width="7"/></g>')

P = {}
P["cover"] = svg(SKY, sun(500, 80, 38) + cloud(150, 80) + ground(420) + tomato_plant(150, 450, .95) + cornstalk(470, 450, 330)
  + melon(300, 520, 90, 60) + potato(530, 540, 50, 34, 10) + tomato(160, 540, 34) + BY.bee(320, 160, .8))
# peas: climbing vine with pods, one pod open
vine = stem("M300 430 Q260 330 310 240 Q360 150 300 80", 12)
P["p3"] = svg(SKY, cloud(480, 80, .8) + ground(430) + f'<path d="M180 430 V60 M420 430 V60" stroke="#a0683a" stroke-width="10"/>'
  + vine + "".join(leaf(x, y, 1.1, r) for x, y, r in ((300, 330, -150), (300, 330, -20), (320, 240, 10), (310, 240, 180), (310, 150, -40), (300, 150, 200)))
  + curly(340, 110) + curly(250, 200) + pod(380, 290, .8, 70) + pod(220, 260, .8, 110)
  + pod(300, 520, 1.6, -4, 5, True))
# beans: bean plant with long hanging beans
P["p4"] = svg(SKY, sun(80, 80, 32) + ground(450) + stem("M300 450 Q280 300 310 120", 14)
  + "".join(leaf(x, y, 1.5, r) for x, y, r in ((300, 350, 190), (300, 330, -20), (305, 220, 200), (305, 200, -30), (310, 130, -80)))
  + bean(340, 230, 1, -8) + bean(370, 236, .95, -4) + bean(400, 240, .9, 2) + bean(250, 260, .9, 10) + bean(220, 262, .85, 14) + pod(470, 520, 1.1, -10, 4) + pod(140, 530, 1, 8, 4))
# melons: striped watermelons on a vine
vinem = stem("M0 470 Q150 440 260 470 Q380 500 600 450", 8)
P["p5"] = svg(SKY, cloud(160, 80) + sun(500, 80, 36) + ground(360) + vinem
  + "".join(leaf(x, y, 1, r) for x, y, r in ((80, 460, -40), (200, 450, -150), (340, 490, -60), (470, 470, -140), (560, 455, -60)))
  + melon(190, 420, 120, 80, -6) + melon(430, 530, 140, 90, 4) + curly(300, 480) + curly(540, 440))
# onions: green shoots, big onion pulled up
P["p6"] = svg(SKY, cloud(450, 70, .8) + ground(420)
  + "".join(stem(f"M{x} 430 Q{x+10} 300 {x+30} 180", 9) + stem(f"M{x+8} 430 Q{x-10} 320 {x-30} 220", 9) for x in (80, 200, 460))
  + "".join(f'<path d="M{x-30} 432 Q{x} 400 {x+30} 432" fill="#e8b45a" stroke="{K}" stroke-width="5"/>' for x in (84, 204, 464))
  + onion(320, 470, 1.1))
# potatoes: plant above, potatoes hiding in the soil
P["p7"] = svg(SKY, sun(500, 70, 34) + ground(300) + stem("M300 300 Q290 200 300 90", 14)
  + "".join(leaf(x, y, 1.3, r) for x, y, r in ((300, 240, 190), (300, 230, -10), (300, 160, 200), (300, 150, -20), (300, 100, -80)))
  + f'<path d="M300 300 Q260 360 200 400 M300 300 Q330 370 400 410 M300 300 V430" fill="none" stroke="#d9c09a" stroke-width="5"/>'
  + potato(190, 420, 70, 48, -10) + potato(410, 430, 76, 50, 14) + potato(300, 480, 64, 42))
# tomatoes: tomato plant with red tomatoes
P["p8"] = svg(SKY, cloud(470, 80, .8) + ground(470) + f'<path d="M300 470 V110" stroke="#a0683a" stroke-width="10"/>'
  + tomato_plant(300, 480, 1.3) + tomato(120, 540, 40) + tomato(480, 540, 36))
# corn: tall corn stalks
P["p9"] = svg(SKY, sun(90, 80, 34) + cloud(330, 60, .8) + ground(480) + cornstalk(170, 490, 400) + cornstalk(420, 490, 430)
  + cob(300, 530, .7, 80))
# garden: rows of vegetables, a child with a watering can
P["p10"] = svg(SKY, sun(520, 70, 30) + cloud(150, 70, .8) + ground(250)
  + cornstalk(60, 300, 200, .6) + cornstalk(140, 300, 220, .6)
  + tomato_plant(260, 320, .55) + melon(400, 330, 50, 34) + melon(500, 340, 44, 30, 10)
  + "".join(stem(f"M{x} 440 Q{x+6} 400 {x+16} 370", 6) for x in (60, 100, 140, 180)) + "".join(leaf(x, 440, .8, r) for x, r in ((260, -60), (300, -120), (340, -60)))
  + L.kid(470, 590, .7, shirt="#ffd23f", pants="#3fae49", hair="#2b2118", pose="hold") + can(510, 470, .55)
  + SP.butterfly(330, 180, .6))
if __name__ == "__main__":
    save("the-garden", P)
