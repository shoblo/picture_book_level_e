"""You and I — new pictures for Picture books 3rd.
Two best friends, Rosa (pink top) and Kai (blue stripes), spend a day at the park: swinging side by
side, whooshing down the slide, spinning on the roundabout, hiking up the hill with a stick, riding
bikes, racing across the grass, dancing to music, and sharing a picnic (the ants want some too).
Moving parts: swings swing, the roundabout turns, wheels spin, legs run, notes float, kids bob."""
import common, math, re
from b3lib import *
import kids as KD
import vehicles as V

ROSA = (KD.P(style="long", hair="#2b2118", shirt="#ff5fa2"), "#e8b48a", "#ff5fa2")
KAI = (KD.P(style="messy", hair="#2b2118", shirt="#2f9be1"), "#d9a070", "#2f9be1")

def player(x, y, s, who, pants="#3f6fb5", shoes="#ffd23f", flip=False):
    p, skin, shirt = who
    g = KD.runner(0, 0, 1, p, skin, shirt, pants, "NOBAG", shoes)
    g = re.sub(r'<rect [^>]*fill="NOBAG"[^>]*/><path [^>]*/>', "", g)
    g = re.sub(r'<path d="M-30 -418[^>]*/><path d="M-30 -418[^>]*NOBAG[^>]*/>', "", g)
    f = -1 if flip else 1
    return f'<g transform="translate({x} {y}) scale({s*f} {s})">{g}</g>'

def stander(x, y, s, who, wave=False, expr="happy", pants="#3f6fb5"):
    p, skin, shirt = who
    return KD.fullkid(x, y, s, p, skin, wear=("shirt", "pants", "shoes"), expr=expr, wave=wave, colors=dict(shirt=shirt, pants=pants, shoes="#ffd23f"))

def seated(x, y, s, who, expr="happy", arms="down", legs="#3f6fb5", legs_out=True):
    """a sitting kid: (x, y) is the seat. arms: down (hands at the seat), up (cheering) or hold (hands up at the swing ropes)"""
    p, skin, shirt = who
    def limb(d, c, w):
        return f'<path d="{d}" fill="none" stroke="{K}" stroke-width="{w+12}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    leg = "M-30 -20 L90 -10 L110 80" if legs_out else "M-30 -20 L60 -20 L60 80"
    g = limb(leg, legs, 46) + f'<ellipse cx="{124 if legs_out else 74}" cy="92" rx="30" ry="16" fill="#ffd23f" {O4}/>'
    g += f'<path d="M-80 -190 Q0 -214 80 -190 L84 0 H-84 Z" fill="{shirt}" {O}/>'
    if arms == "up":
        ad = [(f"M{sx*70} -170 Q{sx*130} -230 {sx*140} -330", (sx*140, -340)) for sx in (-1, 1)]
    elif arms == "hold":
        ad = [(f"M{sx*70} -170 Q{sx*110} -150 {sx*96} -250", (sx*96, -260)) for sx in (-1, 1)]
    else:
        ad = [(f"M{sx*70} -170 Q{sx*110} -100 {sx*100} -20", (sx*100, -14)) for sx in (-1, 1)]
    for d, (hx, hy) in ad:
        g += limb(d, shirt, 34) + f'<circle cx="{hx}" cy="{hy}" r="22" fill="{skin}" {O4}/>'
    head = KD.kid(p, skin, expr, 0, -290, .9, body=False)
    return f'<g transform="translate({x} {y}) scale({s})">{g}{head}</g>'

def mirror(g, x):
    return f'<g transform="translate({x} 0) scale(-1 1) translate({-x} 0)">{g}</g>'

def park(bg="#dff3ff", gy=430):
    return (f'<rect width="600" height="600" fill="{bg}"/>' + cloud(110, 80, .8) + cloud(480, 60, .7)
            + f'<path d="M-10 {gy} Q300 {gy-30} 610 {gy} V610 H-10 Z" fill="#8bd46a" {O}/>')

P = {}
# cover: Rosa and Kai wave, holding hands, in the park
P["cover"] = svg("#dff3ff", park() + tree(80, 440, .6) + tree(530, 450, .5)
    + stander(220, 570, .55, ROSA, wave=True) + stander(380, 570, .55, KAI, wave=True, expr="excited")
    + flower(70, 590, .5, "#ffd23f", 0) + flower(540, 590, .5, "#ff5fa2", 0))

# p3 you and I swing: side by side on the swings
def swing(x, who, cls):
    ropes = f'<path d="M{x-46} 90 L{x-46} 390 M{x+46} 90 L{x+46} 390" stroke="{K}" stroke-width="6"/>'
    seat = f'<rect x="{x-60}" y="384" width="120" height="20" rx="8" fill="#ef4b3c" {O4}/>'
    return part(cls, ropes + seated(x - 10, 380, .48, who, "excited", "hold") + seat, "50% 0%")
P["p3"] = svg("#dff3ff", park(gy=500)
    + f'<path d="M60 600 L110 90 M540 600 L490 90 M90 90 H510" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="M60 600 L110 90 M540 600 L490 90 M90 90 H510" stroke="#ffb627" stroke-width="12" stroke-linecap="round"/>'
    + swing(220, ROSA, "swing") + swing(390, KAI, "swing"))

# p4 you and I slide: whooshing down the big red slide together
P["p4"] = svg("#dff3ff", park(gy=480)
    + f'<path d="M430 120 V600 M520 120 V600 M430 200 H520 M430 290 H520 M430 380 H520 M430 470 H520" stroke="{K}" stroke-width="16"/><path d="M430 120 V600 M520 120 V600 M430 200 H520 M430 290 H520 M430 380 H520 M430 470 H520" stroke="#2f9be1" stroke-width="8"/>'
    + f'<rect x="410" y="110" width="130" height="24" rx="8" fill="#ffd23f" {O4}/>'
    + f'<path d="M430 130 Q300 200 230 420 Q200 520 60 540 L60 590 Q230 580 280 450 Q340 250 440 170 Z" fill="#ef4b3c" {O}/>'
    + part("glide", mirror(seated(290, 330, .42, KAI, "excited", "up"), 290) + mirror(seated(380, 215, .42, ROSA, "excited", "up"), 380)) + lines(170, 470, 3, 30, 40, "#fff"))

# p5 you and I ride: going round and round on the roundabout
P["p5"] = svg("#dff3ff", park(gy=400)
    + f'<ellipse cx="300" cy="470" rx="230" ry="70" fill="#9aa3ad" {O}/><ellipse cx="300" cy="450" rx="230" ry="70" fill="#e6ebf0" {O}/>'
    + f'<path d="M300 450 V330" stroke="{K}" stroke-width="16"/><path d="M300 450 V330" stroke="#ffd23f" stroke-width="8"/>'
    + part("rock", "".join(f'<path d="M{300+math.cos(a)*170:.0f} {450+math.sin(a)*50:.0f} V{360+math.sin(a)*50:.0f} L300 330" fill="none" stroke="{K}" stroke-width="12"/><path d="M{300+math.cos(a)*170:.0f} {450+math.sin(a)*50:.0f} V{360+math.sin(a)*50:.0f} L300 330" fill="none" stroke="#ef4b3c" stroke-width="5"/>' for a in (0.4, 2.2, 3.6, 5.4))
           + seated(180, 450, .42, ROSA, "excited", legs_out=False) + seated(420, 460, .42, KAI, "happy", legs_out=False), "50% 80%")
    + lines(60, 470, 3, 90, 30, "#fff") + lines(540, 470, 3, 90, 30, "#fff"))

# p6 you and I hike: walking up the hill path, Kai with a walking stick
P["p6"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + cloud(140, 70, .8) + sun(520, 80, 34)
    + f'<path d="M-10 600 L-10 360 Q300 200 610 300 V610 Z" fill="#8bd46a" {O}/><path d="M120 610 Q260 420 520 300" fill="none" stroke="#f2d29b" stroke-width="80"/>'
    + tree(540, 290, .45) + part("march", player(210, 560, .5, ROSA)) + part("march", player(350, 470, .48, KAI))
    + f'<path d="M412 300 L440 480" stroke="{K}" stroke-width="12" stroke-linecap="round"/><path d="M412 300 L440 480" stroke="#a0683a" stroke-width="6" stroke-linecap="round"/>'
    + flower(60, 590, .5, "#ff5fa2", 0) + flower(560, 590, .5, "#fff", 0))

# p7 you and I bike: riding side by side down the path
P["p7"] = svg("#dff3ff", park(gy=400) + tree(80, 400, .5)
    + f'<path d="M-10 520 Q300 480 610 520 V610 H-10 Z" fill="#f2d29b" {O}/>'
    + part("drive", V.bike(190, 540, .6, "#ff5fa2", ROSA)) + part("drive", V.bike(420, 520, .6, "#2f9be1", KAI)))

# p8 you and I run: racing each other across the grass
P["p8"] = svg("#dff3ff", park(gy=380) + tree(520, 380, .5)
    + part("march", player(200, 560, .55, ROSA)) + part("march", player(420, 520, .55, KAI))
    + lines(110, 440, 3, 180, 50, "#fff") + lines(330, 400, 3, 180, 50, "#fff"))

# p9 you and I dance: holding hands and spinning to the music
P["p9"] = svg("#ffe9f0", f'<rect width="600" height="600" fill="#ffe9f0"/><path d="M-10 480 Q300 450 610 480 V610 H-10 Z" fill="#8bd46a" {O}/>'
    + part("rock", stander(220, 560, .55, ROSA, wave="both", expr="excited"), "50% 100%") + part("rock", stander(380, 560, .55, KAI, wave="both", expr="excited"), "50% 100%")
    + notes(((90, 200, 1), (510, 160, .9), (300, 100, .8)), "#7c4dff"))

# p10 you and I have lots of fun: a picnic on the grass (with ants)
sandwich = lambda x, y: f'<path d="M{x-40} {y} L{x} {y-50} L{x+40} {y} Z" fill="#ffe2a0" {O4}/><path d="M{x-32} {y-10} L{x+32} {y-10}" stroke="#7bd36a" stroke-width="8"/>'
ant = lambda x, y: part("march", f'<circle cx="{x}" cy="{y}" r="6" fill="{K}"/><circle cx="{x+12}" cy="{y}" r="7" fill="{K}"/><circle cx="{x+24}" cy="{y-2}" r="6" fill="{K}"/><path d="M{x+4} {y} l-4 10 M{x+12} {y} l0 10 M{x+20} {y} l4 10" stroke="{K}" stroke-width="3"/>')
P["p10"] = svg("#dff3ff", park(gy=330) + tree(520, 330, .5)
    + f'<path d="M40 440 L560 440 L600 600 L0 600 Z" fill="#ef4b3c" {O}/>' + "".join(f'<path d="M{40+i*65} 440 L{i*75} 600" stroke="#fff" stroke-width="10"/>' for i in range(9))
    + seated(160, 480, .55, ROSA, "excited", "up", legs_out=False) + seated(440, 480, .55, KAI, "happy", legs_out=False)
    + f'<rect x="250" y="420" width="100" height="60" rx="10" fill="#c98a5a" {O}/><path d="M260 420 Q300 380 340 420" fill="none" stroke="{K}" stroke-width="6"/>'
    + sandwich(300, 580) + sandwich(560, 570) + ant(60, 585) + ant(380, 595) + ant(470, 585))

save("you-and-i", P)
