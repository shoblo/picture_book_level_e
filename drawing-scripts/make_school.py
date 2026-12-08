"""The School — classroom, music room, art room, lunchroom, library, gym, playground, school."""
import math
from common import *
import make_letters as L     # kid + FONT
import make_classroom as CL  # board, desk, clock
import make_backyard as BY   # swingset
import make_summer as SU     # tree
import make_ball as B        # soccer ball

FONT = L.FONT
WALL = "#fff1d6"
FLOOR = CL.FLOOR

def kid(x, y, sc, n, **kw):
    looks = [dict(shirt="#ef4b3c", pants="#3b4a8f", hair="#2b2118", hairstyle="buns"),
             dict(shirt="#3fae49", pants="#3b4a8f", hair="#a0522d", skin="#c98a5e"),
             dict(shirt="#2f9be1", pants="#2b2118", hair="#1f1a17", skin="#8d5a3b"),
             dict(shirt="#ff9f1c", pants="#9b6bff", hair="#7a4a1e", hairstyle="long"),
             dict(shirt="#ff5fa2", pants="#2f9be1", hair="#ffd27a", hairstyle="long")]
    d = dict(looks[n % len(looks)]); d.update(kw)
    return L.kid(x, y, sc, **d)

def notes(pts):
    return "".join(f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-60 L36 -70 V-12" fill="none" stroke="{K}" stroke-width="7"/>'
                   f'<ellipse cx="-10" cy="2" rx="14" ry="10" fill="{K}"/><ellipse cx="26" cy="-10" rx="14" ry="10" fill="{K}"/></g>' for x, y, s in pts)

def drum(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 -90 V0 Q0 30 70 0 V-90" fill="#ef4b3c" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-70 -80 L-35 0 L0 -80 L35 0 L70 -80" fill="none" stroke="#ffd23f" stroke-width="6"/>'
            f'<ellipse cx="0" cy="-90" rx="70" ry="22" fill="#fff3d6" stroke="{K}" stroke-width="6"/></g>')

def xylophone(x, y, s=1):
    cols = ["#ef4b3c", "#ff9f1c", "#ffd23f", "#3fae49", "#2f9be1", "#9b6bff"]
    bars = "".join(f'<rect x="{-150+i*50}" y="{-60+i*6}" width="40" height="{120-i*12}" rx="8" fill="{c}" stroke="{K}" stroke-width="5"/>' for i, c in enumerate(cols))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-160 -30 L150 -10 M-160 40 L150 30" stroke="#a0683a" stroke-width="14"/>{bars}</g>')

def easel(x, y, s=1, art=""):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-90 0 L-40 -360 M90 0 L40 -360 M0 -360 L0 0" stroke="{K}" stroke-width="18"/>'
            f'<path d="M-90 0 L-40 -360 M90 0 L40 -360 M0 -360 L0 0" stroke="#c98a4a" stroke-width="9"/>'
            f'<rect x="-110" y="-340" width="220" height="190" rx="6" fill="#fff" stroke="{K}" stroke-width="6"/>{art}'
            f'<rect x="-120" y="-150" width="240" height="18" rx="6" fill="#c98a4a" stroke="{K}" stroke-width="5"/></g>')

def pots(x, y):
    cols = ["#ef4b3c", "#ffd23f", "#2f9be1", "#3fae49"]
    return "".join(f'<rect x="{x+i*56}" y="{y-40}" width="44" height="44" rx="8" fill="#fff" stroke="{K}" stroke-width="4"/><rect x="{x+i*56+4}" y="{y-36}" width="36" height="16" rx="4" fill="{c}"/>' for i, c in enumerate(cols))

def tray(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-90" y="-26" width="180" height="52" rx="10" fill="#9cc8f0" stroke="{K}" stroke-width="5"/>'
            f'<circle cx="-46" cy="0" r="18" fill="#ef4b3c" stroke="{K}" stroke-width="4"/>'
            f'<path d="M-10 -14 H40 L34 14 H-4 Z" fill="#f6d28a" stroke="{K}" stroke-width="4"/>'
            f'<rect x="54" y="-30" width="22" height="40" rx="4" fill="#fff" stroke="{K}" stroke-width="4"/><path d="M54 -18 H76" stroke="#2f9be1" stroke-width="6"/></g>')

def shelf(x, y, w, h, rows=3):
    cols = ["#ef4b3c", "#2f9be1", "#ffd23f", "#3fae49", "#9b6bff", "#ff9f1c", "#ff5fa2"]
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#c98a4a" stroke="{K}" stroke-width="6"/>'
    rh = h / rows
    for r in range(rows):
        bx = x + 14
        i = r * 3
        while bx < x + w - 40:
            bw = 22 + (i * 7) % 14
            bh = rh - 26 - (i * 5) % 18
            out += f'<rect x="{bx}" y="{y+r*rh+rh-10-bh:.0f}" width="{bw}" height="{bh:.0f}" rx="3" fill="{cols[i % len(cols)]}" stroke="{K}" stroke-width="3"/>'
            bx += bw + 3
            i += 1
        out += f'<rect x="{x}" y="{y+r*rh+rh-12:.0f}" width="{w}" height="12" fill="#a0683a" stroke="{K}" stroke-width="4"/>'
    return out

def open_book_small(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 -30 L0 -20 L60 -30 V30 L0 40 L-60 30 Z" fill="#2f9be1" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-54 -24 L0 -14 V34 L-54 24 Z M54 -24 L0 -14 V34 L54 24 Z" fill="#fffdf6" stroke="{K}" stroke-width="4"/></g>')

def wallbars(x, y, w, h):
    return (f'<path d="M{x} {y} V{y+h} M{x+w} {y} V{y+h}" stroke="{K}" stroke-width="16"/><path d="M{x} {y} V{y+h} M{x+w} {y} V{y+h}" stroke="#c98a4a" stroke-width="8"/>'
            + "".join(f'<path d="M{x} {yy} H{x+w}" stroke="{K}" stroke-width="12"/><path d="M{x} {yy} H{x+w}" stroke="#e8b468" stroke-width="5"/>' for yy in range(y + 30, y + h, 40)))

def slide(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-60 0 V-260 M0 0 V-260" stroke="{K}" stroke-width="14"/><path d="M-60 0 V-260 M0 0 V-260" stroke="#2f9be1" stroke-width="6"/>'
            + "".join(f'<path d="M-60 {-40-i*50} H0" stroke="{K}" stroke-width="10"/><path d="M-60 {-40-i*50} H0" stroke="#ffd23f" stroke-width="4"/>' for i in range(5))
            + f'<rect x="-76" y="-280" width="92" height="24" rx="6" fill="#ef4b3c" stroke="{K}" stroke-width="5"/>'
            f'<path d="M10 -268 Q120 -200 180 -30 Q190 0 230 0 V-30 Q210 -30 205 -50 Q150 -230 10 -296 Z" fill="#ffd23f" stroke="{K}" stroke-width="6"/></g>')

def building(x, base, w=440, h=230):
    win = "".join(f'<rect x="{x+20+i*(w-40)/5+8:.0f}" y="{base-h+50}" width="{(w-40)/5-16:.0f}" height="60" rx="6" fill="#cfeaff" stroke="{K}" stroke-width="4"/>' for i in range(5) if i != 2)
    win2 = "".join(f'<rect x="{x+20+i*(w-40)/5+8:.0f}" y="{base-h+130}" width="{(w-40)/5-16:.0f}" height="60" rx="6" fill="#cfeaff" stroke="{K}" stroke-width="4"/>' for i in range(5) if i != 2)
    cx = x + w / 2
    return (f'<rect x="{x}" y="{base-h}" width="{w}" height="{h}" rx="6" fill="#e0785a" stroke="{K}" stroke-width="6"/>'
            + "".join(f'<path d="M{x} {yy} H{x+w}" stroke="#c9604a" stroke-width="3"/>' for yy in range(base - h + 25, base, 25))
            + win + win2
            + f'<path d="M{cx-80} {base-h} L{cx} {base-h-90} L{cx+80} {base-h} Z" fill="#ef4b3c" stroke="{K}" stroke-width="6"/>'
            + f'<circle cx="{cx}" cy="{base-h-30}" r="22" fill="#fff" stroke="{K}" stroke-width="5"/><path d="M{cx} {base-h-30} V{base-h-44} M{cx} {base-h-30} H{cx+10}" stroke="{K}" stroke-width="4"/>'
            + f'<rect x="{cx-44}" y="{base-110}" width="88" height="110" rx="8" fill="#2f9be1" stroke="{K}" stroke-width="6"/><path d="M{cx} {base-110} V{base}" stroke="{K}" stroke-width="5"/>'
            + f'<rect x="{cx-90}" y="{base-h+10}" width="180" height="32" rx="8" fill="#fff" stroke="{K}" stroke-width="4"/>'
            + f'<text x="{cx}" y="{base-h+35}" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="24" fill="{K}">SCHOOL</text>')

P = {}
P["cover"] = svg(SKY, cloud(110, 70) + sun(520, 70, 32) + grass(430) + building(80, 450, 440, 230) + SU.tree(40, 470, .45) + SU.tree(560, 470, .45)
  + '<path d="M250 450 L350 450 L420 600 H180 Z" fill="#c9ced6"/>' + kid(170, 590, .55, 0, pose="wave") + kid(430, 590, .55, 2, pose="wave", flip=True))
# classroom
P["p3"] = svg(WALL, FLOOR + CL.board(140, 50, 320, 160, "A B C") + CL.clock(530, 80, 34)
  + kid(150, 560, .7, 0, pose="wave") + kid(300, 560, .7, 2) + kid(450, 560, .7, 1, pose="wave")
  + CL.desk(150, 600, .45) + CL.desk(300, 600, .45) + CL.desk(450, 600, .45))
# music room: drum, xylophone, singing
P["p4"] = svg("#ffe9f2", FLOOR + notes(((90, 140, 1), (300, 100, .8), (500, 150, 1)))
  + kid(140, 560, .75, 3, pose="hold") + drum(150, 560, .9) + kid(450, 520, .7, 2, pose="hold") + f'<rect x="350" y="430" width="200" height="22" rx="6" fill="#c98a4a" stroke="{K}" stroke-width="5"/><path d="M370 452 V560 M530 452 V560" stroke="{K}" stroke-width="12"/>' + xylophone(455, 420, .55))
# art room: painting at an easel
art = sun(-50, -280, 22) + f'<path d="M-100 -170 Q-40 -240 20 -190 Q60 -160 100 -200 V-160 H-100 Z" fill="#7ed957"/>' + f'<path d="M30 -260 l20 30 h-40 z" fill="#ef4b3c" stroke="{K}" stroke-width="3"/>'
P["p5"] = svg("#e3f7e0", FLOOR + easel(250, 560, 1, art) + kid(450, 570, .8, 4, pose="reach", flip=True)
  + f'<path d="M352 448 L330 420" stroke="{K}" stroke-width="10"/><path d="M332 422 l-10 -12" stroke="#2f9be1" stroke-width="10"/>'
  + pots(60, 590))
# lunchroom: a long table with trays
P["p6"] = svg("#fff3d6", FLOOR + kid(120, 540, .7, 1, pose="hold") + kid(300, 540, .7, 3, pose="wave") + kid(480, 540, .7, 0, pose="hold")
  + f'<rect x="20" y="430" width="560" height="40" rx="10" fill="#e8b468" stroke="{K}" stroke-width="6"/><path d="M80 470 V590 M520 470 V590" stroke="{K}" stroke-width="16"/>'
  + tray(120, 420, .8) + tray(300, 420, .8) + tray(480, 420, .8))
# library: bookshelves and a child reading
P["p7"] = svg("#e8f0ff", FLOOR + shelf(30, 90, 260, 380) + shelf(310, 90, 260, 380)
  + kid(300, 600, .7, 3, pose="hold") + open_book_small(300, 480, 1.1))
# gym: climbing bars, a ball, a child jumping
P["p8"] = svg("#e0f1ff", '<path d="M0 470 H600 V600 H0 Z" fill="#e8b468"/><path d="M0 520 H600" stroke="#fff" stroke-width="6"/>'
  + wallbars(40, 80, 160, 400) + '<rect x="230" y="500" width="300" height="40" rx="10" fill="#2f9be1" stroke="#2b2118" stroke-width="5"/>'
  + kid(380, 470, .75, 1, pose="up") + f'<g fill="none" stroke="{K}" stroke-width="5"><path d="M330 490 q-10 10 -24 8"/><path d="M430 490 q10 10 24 8"/></g>'
  + B.shadow(130, 560, 50) + B.soccer(130, 520, 40, "sb"), B.clip("sb", 130, 520, 40))
# playground: slide and swings
P["p9"] = svg(SKY, cloud(130, 70) + sun(520, 70, 32) + grass(420) + '<path d="M0 470 Q300 440 600 470 V600 H0 Z" fill="#e8d6a8"/>'
  + slide(150, 540, 1) + BY.swingset(500, 500, .4) + kid(400, 580, .55, 4, pose="up")
  + kid(110, 590, .5, 2, pose="wave"))
# school: the school building, children waving
P["p10"] = svg(SKY, cloud(480, 70, .8) + grass(410) + building(60, 440, 480, 250)
  + SU.tree(40, 460, .4) + kid(150, 590, .6, 1, pose="wave") + kid(300, 595, .62, 3, pose="up") + kid(450, 590, .6, 0, pose="wave", flip=True))
if __name__ == "__main__":
    save("the-school", P)
