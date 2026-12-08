"""The City — streets, cars, buses, stores, park, big buildings, people, noise."""
import math
from common import *
import make_letters as L     # my cartoon kid
import make_pets as PT       # dog, bird
import make_summer as SU     # tree

ROAD = "#7d8794"

def wheel(x, y, r=26):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{K}"/><circle cx="{x}" cy="{y}" r="{r*.42:.0f}" fill="#d7dde3"/>'

def car(x, y, s=1, c="#ef4b3c", flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})">'
            f'<path d="M-110 -20 Q-112 -62 -70 -64 L-40 -110 Q-30 -120 -10 -120 H40 Q56 -120 66 -106 L90 -66 Q118 -62 118 -34 V-20 Q118 0 100 0 H-96 Q-112 0 -110 -20 Z" fill="{c}" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-30 -66 L-10 -102 H14 V-66 Z M28 -66 V-102 H40 Q50 -102 56 -94 L72 -66 Z" fill="#cfeaff" stroke="{K}" stroke-width="5"/>'
            f'<rect x="104" y="-50" width="12" height="12" rx="3" fill="#ffd23f" stroke="{K}" stroke-width="3"/>'
            f'<path d="M-6 -50 H8" stroke="{K}" stroke-width="5"/>'
            + wheel(-60, 0) + wheel(70, 0) + '</g>')

def bus(x, y, s=1, c="#ffd23f", flip=False, people=True):
    f = -1 if flip else 1
    win = "".join(f'<rect x="{wx}" y="-150" width="58" height="56" rx="8" fill="#cfeaff" stroke="{K}" stroke-width="5"/>' for wx in (-170, -100, -30, 40))
    faces = "".join(f'<circle cx="{wx+29}" cy="-118" r="13" fill="#f6c9a0" stroke="{K}" stroke-width="3"/><path d="M{wx+12} -94 Q{wx+29} -112 {wx+46} -94" fill="#2f9be1"/>' for wx in (-170, -30)) if people else ""
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})">'
            f'<rect x="-190" y="-170" width="380" height="160" rx="26" fill="{c}" stroke="{K}" stroke-width="6"/>'
            f'<rect x="-190" y="-70" width="380" height="16" fill="#fff" opacity=".7"/>' + win + faces
            + f'<rect x="114" y="-150" width="52" height="128" rx="6" fill="#cfeaff" stroke="{K}" stroke-width="5"/><path d="M140 -150 V-22" stroke="{K}" stroke-width="4"/>'
            f'<rect x="176" y="-60" width="12" height="16" rx="3" fill="#fff" stroke="{K}" stroke-width="3"/>'
            f'<rect x="-60" y="-200" width="120" height="26" rx="8" fill="{K}"/><text x="0" y="-180" text-anchor="middle" font-family="{L.FONT}" font-weight="700" font-size="20" fill="#ffd23f">CITY</text>'
            + wheel(-110, -10, 32) + wheel(110, -10, 32) + '</g>')

def building(x, y, w, h, c="#f4b183", rows=None, cols=None, win="#cfeaff", top=""):
    cols = cols or max(2, int(w // 46))
    rows = rows or max(2, int(h // 60))
    gx, gy = w / cols, (h - 30) / rows
    ws = "".join(f'<rect x="{x+i*gx+gx*.22:.0f}" y="{y-h+20+j*gy+gy*.18:.0f}" width="{gx*.56:.0f}" height="{gy*.56:.0f}" rx="4" fill="{win}" stroke="{K}" stroke-width="3"/>' for i in range(cols) for j in range(rows))
    return f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" rx="6" fill="{c}" stroke="{K}" stroke-width="5"/>' + ws + top

def skyline(y=330):
    return (building(10, y, 100, 170, "#c9b8f0") + building(100, y, 120, 240, "#f4b183") + building(210, y, 90, 150, "#a9dfd0")
            + building(290, y, 110, 280, "#ffd27a") + building(390, y, 100, 190, "#f7a1b8") + building(480, y, 120, 230, "#9cc8f0"))

def light(x, y, s=1, on="g"):
    c = {"r": ("#ef4b3c", "#5a3a3a", "#3a5a3a"), "g": ("#5a3a3a", "#5a5a3a", "#3fd24f")}[on]
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-200" stroke="{K}" stroke-width="14"/><path d="M0 0 V-200" stroke="#9aa3ad" stroke-width="6"/>'
            f'<rect x="-28" y="-300" width="56" height="130" rx="12" fill="#3b4a5a" stroke="{K}" stroke-width="5"/>'
            f'<circle cx="0" cy="-272" r="15" fill="{c[0]}" stroke="{K}" stroke-width="3"/><circle cx="0" cy="-235" r="15" fill="#e5a91a" opacity=".35" stroke="{K}" stroke-width="3"/>'
            f'<circle cx="0" cy="-198" r="15" fill="{c[2]}" stroke="{K}" stroke-width="3"/></g>')

def zebra(y, x0=150, x1=450, h=60):
    return "".join(f'<rect x="{x}" y="{y}" width="26" height="{h}" fill="#fff"/>' for x in range(x0, x1, 46))

def store(x, y, w, c, awn, sign, item=""):
    stripes = "".join(f'<path d="M{x+i*w/6:.0f} {y-260} h{w/12:.0f} v40 h-{w/12:.0f} Z" fill="#fff"/>' for i in range(6))
    return (f'<rect x="{x}" y="{y-330}" width="{w}" height="330" fill="{c}" stroke="{K}" stroke-width="5"/>'
            f'<rect x="{x+20}" y="{y-320}" width="{w-40}" height="46" rx="8" fill="#fff" stroke="{K}" stroke-width="4"/>'
            f'<text x="{x+w/2}" y="{y-286}" text-anchor="middle" font-family="{L.FONT}" font-weight="700" font-size="30" fill="{K}">{sign}</text>'
            f'<path d="M{x-6} {y-262} H{x+w+6} L{x+w+16} {y-216} H{x-16} Z" fill="{awn}" stroke="{K}" stroke-width="5"/>'
            + stripes.replace('v40', 'v40') +
            f'<rect x="{x+16}" y="{y-200}" width="{w*.58:.0f}" height="150" rx="6" fill="#cfeaff" stroke="{K}" stroke-width="5"/>'
            f'<rect x="{x+w*.66:.0f}" y="{y-200}" width="{w*.27:.0f}" height="200" rx="6" fill="#a0683a" stroke="{K}" stroke-width="5"/>'
            f'<circle cx="{x+w*.71:.0f}" cy="{y-100}" r="5" fill="#ffd23f"/>' + item)

def pond(cx, cy, rx, ry):
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#5ec8ef" stroke="{K}" stroke-width="5"/>'
            f'<path d="M{cx-rx*.5:.0f} {cy-6} q20 -10 40 0 M{cx+rx*.1:.0f} {cy+12} q20 -10 40 0" fill="none" stroke="#fff" stroke-width="5"/>')

def duck(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 0 Q-46 -36 -10 -30 Q-6 -66 22 -60 Q44 -56 40 -36 L62 -30 L40 -22 Q50 0 20 6 H-24 Q-40 6 -40 0 Z" fill="#ffd23f" stroke="{K}" stroke-width="5"/>'
            f'<circle cx="24" cy="-46" r="4" fill="{K}"/><path d="M-20 -14 Q0 -2 14 -16" fill="none" stroke="{K}" stroke-width="4"/></g>')

def bench(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-80 0 V-40 M80 0 V-40" stroke="{K}" stroke-width="10"/>'
            f'<rect x="-100" y="-56" width="200" height="18" rx="6" fill="#a0683a" stroke="{K}" stroke-width="5"/>'
            f'<rect x="-100" y="-96" width="200" height="18" rx="6" fill="#a0683a" stroke="{K}" stroke-width="5"/><path d="M-80 -78 V-56 M80 -78 V-56" stroke="{K}" stroke-width="8"/></g>')

def firetruck(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<rect x="-200" y="-150" width="270" height="130" rx="12" fill="#ef4b3c" stroke="{K}" stroke-width="6"/>'
            f'<path d="M70 -20 V-120 Q70 -150 100 -150 H150 Q190 -150 196 -110 L204 -60 V-20 Z" fill="#ef4b3c" stroke="{K}" stroke-width="6"/>'
            f'<path d="M100 -128 H146 Q170 -128 176 -100 L180 -84 H100 Z" fill="#cfeaff" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-190 -170 L60 -170 M-190 -190 L60 -190" stroke="{K}" stroke-width="5"/>'
            + "".join(f'<path d="M{xx} -192 V-168" stroke="{K}" stroke-width="5"/>' for xx in range(-180, 70, 40))
            + f'<rect x="96" y="-170" width="40" height="20" rx="8" fill="#5ec8ef" stroke="{K}" stroke-width="4"/>'
            f'<rect x="-180" y="-120" width="230" height="20" fill="#fff" opacity=".8"/>'
            + wheel(-130, -14, 32) + wheel(140, -14, 32) + '</g>')

def ears_kid(x, y, sc, **kw):
    """child covering their ears with both hands (arms bent up to the head)"""
    k = L.kid(x, y, sc, pose="down", **kw)
    skin = kw.get("skin", "#f6c9a0")
    arm = lambda d: f'<path d="{d}" fill="none" stroke="{K}" stroke-width="26"/><path d="{d}" fill="none" stroke="{skin}" stroke-width="15"/>'
    over = (f'<g transform="translate({x} {y}) scale({sc})">' + arm("M-42 -170 Q-90 -190 -62 -240") + arm("M42 -170 Q90 -190 62 -240")
            + f'<circle cx="-60" cy="-245" r="16" fill="{skin}" stroke="{K}" stroke-width="5"/><circle cx="60" cy="-245" r="16" fill="{skin}" stroke="{K}" stroke-width="5"/></g>')
    return k.replace('M-42 -170 L-72 -100', 'M0 0').replace('M42 -170 L72 -100', 'M0 0') + over

def noise_lines(x, y, s=1, a0=-40, a1=40):
    return "".join(f'<path d="M{x+r*math.cos(math.radians(a0)):.0f} {y+r*math.sin(math.radians(a0)):.0f} A{r} {r} 0 0 1 {x+r*math.cos(math.radians(a1)):.0f} {y+r*math.sin(math.radians(a1)):.0f}" fill="none" stroke="{K}" stroke-width="7"/>' for r in (40*s, 70*s, 100*s))

P = {}
P["cover"] = svg(SKY, cloud(120, 70) + sun(520, 70, 32) + skyline(380) + '<rect x="0" y="380" width="600" height="220" fill="#8bd46a"/>'
  + f'<rect x="0" y="440" width="600" height="110" fill="{ROAD}"/>' + "".join(f'<rect x="{x}" y="490" width="50" height="10" rx="4" fill="#fff"/>' for x in range(10, 600, 90))
  + bus(300, 545, .8, "#ffd23f") + SU.tree(70, 440, .45) + SU.tree(540, 440, .45))
# streets: crossing with a zebra crossing and traffic light
P["p3"] = svg(SKY, cloud(120, 70) + skyline(300) + f'<rect x="0" y="300" width="600" height="300" fill="{ROAD}"/>'
  + '<path d="M0 300 H600 V330 H0 Z" fill="#c9ced6" stroke="#2b2118" stroke-width="5"/><path d="M0 560 H600" stroke="#c9ced6" stroke-width="30"/>'
  + zebra(370, 60, 560, 70) + "".join(f'<rect x="{x}" y="482" width="50" height="10" rx="4" fill="#ffd23f"/>' for x in range(0, 600, 90))
  + light(60, 360, .8, "g") + car(430, 540, .7, "#2f9be1"))
# cars: three cars on two lanes
P["p4"] = svg(SKY, cloud(140, 80) + cloud(470, 120, .8) + skyline(260) + f'<rect x="0" y="260" width="600" height="340" fill="{ROAD}"/>'
  + "".join(f'<rect x="{x}" y="420" width="50" height="10" rx="4" fill="#fff"/>' for x in range(10, 600, 90))
  + car(170, 390, .9, "#3fae49", flip=True) + car(470, 390, .8, "#9b6bff", flip=True) + car(300, 560, 1.05, "#ef4b3c"))
# buses
P["p5"] = svg(SKY, cloud(130, 80) + skyline(300) + f'<rect x="0" y="300" width="600" height="300" fill="{ROAD}"/>'
  + "".join(f'<rect x="{x}" y="420" width="50" height="10" rx="4" fill="#fff"/>' for x in range(10, 600, 90))
  + bus(420, 400, .6, "#ef4b3c") + bus(300, 580, 1.05, "#ffd23f"))
# stores: two shops with awnings, a child with a shopping bag
bag = (f'<g transform="translate(280 470)"><path d="M-30 -50 Q-30 -80 0 -80 Q30 -80 30 -50" fill="none" stroke="{K}" stroke-width="6"/>'
       f'<path d="M-44 -50 H44 L38 30 H-38 Z" fill="#ff5fa2" stroke="{K}" stroke-width="6"/><circle cx="0" cy="-6" r="14" fill="#fff"/></g>')
P["p6"] = svg(SKY, store(10, 520, 280, "#ffd27a", "#ef4b3c", "TOYS",
              f'<circle cx="80" cy="370" r="22" fill="#2f9be1" stroke="{K}" stroke-width="4"/><rect x="120" y="350" width="40" height="40" rx="6" fill="#3fae49" stroke="{K}" stroke-width="4"/>')
  + store(300, 520, 290, "#a9dfd0", "#2f9be1", "FRUIT",
              f'<circle cx="350" cy="380" r="18" fill="#ef4b3c" stroke="{K}" stroke-width="4"/><circle cx="390" cy="378" r="18" fill="#ffb627" stroke="{K}" stroke-width="4"/><circle cx="430" cy="380" r="18" fill="#ffd23f" stroke="{K}" stroke-width="4"/>')
  + '<rect x="0" y="520" width="600" height="80" fill="#c9ced6"/>'
  + L.kid(220, 580, .7, shirt="#9b6bff", pants="#2b2118", hair="#2b2118", hairstyle="long", pose="down") + bag.replace("translate(280 470)", "translate(278 520) scale(.7)"))
# park: trees, pond with a duck, bench, dog
P["p7"] = svg(SKY, cloud(130, 70) + skyline(250).replace('stroke-width="5"', 'stroke-width="4"') + '<rect x="0" y="250" width="600" height="350" fill="#8bd46a"/>'
  + SU.tree(90, 380, .55) + SU.tree(510, 370, .6) + pond(320, 420, 170, 60) + duck(300, 420, .8)
  + '<path d="M0 560 Q200 480 600 540 V600 H0 Z" fill="#e8d6a8"/>' + bench(130, 540, .8) + PT.critter(480, 580, .45, "dog"))
# big buildings: tall towers looking up at the sky
P["p8"] = svg("#bfe6ff", cloud(470, 90, 1.2) + cloud(120, 60)
  + building(20, 640, 150, 470, "#9cc8f0", rows=8, cols=3) + building(160, 640, 140, 560, "#ffd27a", rows=10, cols=3,
      top=f'<path d="M230 80 V30" stroke="{K}" stroke-width="6"/><circle cx="230" cy="26" r="8" fill="#ef4b3c" stroke="{K}" stroke-width="3"/>')
  + building(290, 640, 150, 420, "#f7a1b8", rows=7, cols=3) + building(430, 640, 160, 500, "#c9b8f0", rows=9, cols=3)
  + PT.bird(370, 150, .3))
# people: a busy sidewalk
P["p9"] = svg(SKY, skyline(330) + '<rect x="0" y="330" width="600" height="270" fill="#c9ced6"/>'
  + L.kid(80, 520, .75, shirt="#3fae49", pants="#3b4a8f", hair="#2b2118", skin="#a86b45", pose="wave")
  + L.kid(470, 520, .78, shirt="#ffb627", pants="#2b2118", hair="#a0522d", hairstyle="long")
  + L.kid(200, 590, .9, shirt="#ef4b3c", pants="#2f9be1", hair="#1f1a17", hairstyle="buns", pose="wave")
  + L.kid(360, 595, .95, shirt="#2f9be1", pants="#3b4a8f", hair="#5a3a1e", skin="#d9a27a")
  + L.kid(560, 600, .8, shirt="#ff5fa2", pants="#9b6bff", hair="#ffd27a", hairstyle="long", flip=True))
# noise: a fire truck with its siren, a child covering their ears
P["p10"] = svg("#ffe3d6", cloud(130, 80) + skyline(330) + f'<rect x="0" y="330" width="600" height="270" fill="{ROAD}"/>'
  + firetruck(330, 520, .95) + '<rect x="0" y="545" width="600" height="55" fill="#c9ced6"/>'
  + noise_lines(450, 330, 1, -70, -10) + noise_lines(200, 330, 1, 190, 250)
  + ears_kid(80, 590, .62, shirt="#ffd23f", pants="#3b4a8f", hair="#2b2118"))
if __name__ == "__main__":
    save("the-city", P)
