"""Too Many Sweets — my cake, cookie, cupcake, ice cream, pie, brownie, candy, belly."""
import math
from common import *
import make_letters as L     # kid
import make_summer as SU     # ice cream cone

KID = dict(shirt="#3fae49", pants="#2f9be1", hair="#5a3a1e", skin="#d9a27a")
TABLE = '<path d="M0 470 H600 V600 H0 Z" fill="#e8b468" stroke="#2b2118" stroke-width="6"/>'

def plate(x, y, rx=170):
    return (f'<ellipse cx="{x}" cy="{y+8}" rx="{rx}" ry="{rx*.26:.0f}" fill="{K}" opacity=".15"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx*.26:.0f}" fill="#fff" stroke="{K}" stroke-width="6"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="{rx*.7:.0f}" ry="{rx*.17:.0f}" fill="none" stroke="#c9ced6" stroke-width="4"/>')

def sprinkles(pts):
    cols = ["#ef4b3c", "#2f9be1", "#ffd23f", "#3fae49", "#9b6bff", "#fff"]
    return "".join(f'<rect x="{x}" y="{y}" width="14" height="5" rx="2.5" fill="{cols[i % 6]}" transform="rotate({(i*47) % 180} {x+7} {y+2})"/>' for i, (x, y) in enumerate(pts))

def cake(x, y, s=1):
    drips = "M-150 -150 H150 V-110 Q140 -90 130 -110 Q115 -70 100 -110 Q80 -90 60 -110 Q40 -60 20 -110 Q0 -90 -20 -110 Q-40 -70 -60 -110 Q-80 -90 -100 -110 Q-120 -70 -140 -110 Q-150 -100 -150 -110 Z"
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<rect x="-150" y="-150" width="300" height="150" rx="16" fill="#8a5a36" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-150 -70 H150" stroke="#ffb3c7" stroke-width="16"/><path d="M-150 -70 H150" stroke="{K}" stroke-width="3" opacity=".3"/>'
            f'<path d="{drips}" fill="#ffb3c7" stroke="{K}" stroke-width="5"/>'
            + sprinkles([(-120, -140), (-80, -132), (-30, -142), (20, -134), (70, -140), (110, -130)])
            + f'<path d="M0 -150 Q-6 -176 10 -186" fill="none" stroke="#3a9a38" stroke-width="5"/><circle cx="0" cy="-168" r="20" fill="#ef4b3c" stroke="{K}" stroke-width="5"/>'
            f'<circle cx="-6" cy="-174" r="5" fill="#fff" opacity=".7"/></g>')

def cookie(x, y, r=150, bite=True):
    chips = "".join(f'<ellipse cx="{x+dx*r}" cy="{y+dy*r}" rx="{r*.1:.0f}" ry="{r*.08:.0f}" fill="#5a3418"/>' for dx, dy in ((-.4, -.3), (.2, -.5), (.45, .05), (-.1, .1), (-.5, .35), (.15, .5), (-.2, -.6)))
    bitepath = f'<circle cx="{x+r*.85:.0f}" cy="{y-r*.55:.0f}" r="{r*.28:.0f}" fill="#fff3d6"/><circle cx="{x+r*.55:.0f}" cy="{y-r*.82:.0f}" r="{r*.22:.0f}" fill="#fff3d6"/>' if bite else ""
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e0a85a" stroke="{K}" stroke-width="7"/><circle cx="{x}" cy="{y}" r="{r*.85:.0f}" fill="none" stroke="#c98a4a" stroke-width="5" stroke-dasharray="10 14"/>'
            + chips + bitepath)

def cupcake(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-100 -110 L-76 0 H76 L100 -110 Z" fill="#5ec8ef" stroke="{K}" stroke-width="6"/>'
            + "".join(f'<path d="M{-80+i*32} -110 L{-64+i*26} 0" stroke="{K}" stroke-width="3" opacity=".4"/>' for i in range(6))
            + f'<path d="M-116 -110 Q-130 -170 -80 -180 Q-90 -240 -20 -240 Q0 -300 50 -260 Q110 -260 100 -200 Q140 -180 116 -110 Z" fill="#ff9fd0" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-90 -150 Q0 -120 90 -150 M-50 -210 Q10 -190 70 -210" fill="none" stroke="#ff6fb5" stroke-width="5"/>'
            + sprinkles([(-80, -170), (-40, -200), (10, -160), (50, -220), (70, -170), (-20, -240), (20, -250)])
            + f'<circle cx="20" cy="-282" r="20" fill="#ef4b3c" stroke="{K}" stroke-width="5"/><path d="M20 -300 q0 -14 12 -20" fill="none" stroke="#3a9a38" stroke-width="5"/></g>')

def pie(x, y, s=1):
    lattice = "".join(f'<path d="M{-180+i*60} -90 L{-120+i*60} 40" stroke="#c98a4a" stroke-width="16"/>' for i in range(6)) + \
              "".join(f'<path d="M{-180+i*60} 40 L{-120+i*60} -90" stroke="#e0a85a" stroke-width="16"/>' for i in range(6))
    return (f'<g transform="translate({x} {y}) scale({s})"><defs><clipPath id="pie"><ellipse cx="0" cy="-25" rx="170" ry="60"/></clipPath></defs>'
            f'<path d="M-190 -20 L-160 40 Q0 80 160 40 L190 -20 Z" fill="#9cc8f0" stroke="{K}" stroke-width="6"/>'
            f'<ellipse cx="0" cy="-25" rx="190" ry="70" fill="#e0a85a" stroke="{K}" stroke-width="6"/>'
            f'<ellipse cx="0" cy="-25" rx="170" ry="60" fill="#c9283a"/><g clip-path="url(#pie)">{lattice}</g>'
            f'<ellipse cx="0" cy="-25" rx="170" ry="60" fill="none" stroke="{K}" stroke-width="4"/>'
            + "".join(f'<circle cx="{dx}" cy="{dy}" r="9" fill="#ef4b3c" stroke="{K}" stroke-width="3"/>' for dx, dy in ((-130, -20), (-60, 10), (40, -60), (110, -10), (0, -20)))
            + '</g>')

def pie_slice(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-90 0 L90 -30 L80 20 L-90 40 Z" fill="#e0a85a" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-90 0 L90 -30 L84 -60 Z" fill="#c9283a" stroke="{K}" stroke-width="5"/><path d="M84 -60 L90 -30 L80 20" fill="#f0c27a" stroke="{K}" stroke-width="5"/></g>')

def brownie(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-110 -60 L0 -110 L110 -60 L0 -10 Z" fill="#7a4520" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-110 -60 V20 L0 70 V-10 Z" fill="#5a3418" stroke="{K}" stroke-width="6"/><path d="M110 -60 V20 L0 70 V-10 Z" fill="#6a3c1c" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-60 -70 l20 6 M10 -90 l18 4 M40 -60 l20 6" stroke="#9a6030" stroke-width="5"/>'
            + "".join(f'<circle cx="{dx}" cy="{dy}" r="5" fill="#3b2010"/>' for dx, dy in ((-80, 10), (-40, 30), (60, 20), (90, -10), (30, 40)))
            + '</g>')

def wrapped(x, y, c, rot=0, s=1):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-40 0 L-70 -24 V24 Z M40 0 L70 -24 V24 Z" fill="{c}" stroke="{K}" stroke-width="5"/>'
            f'<ellipse cx="0" cy="0" rx="44" ry="30" fill="{c}" stroke="{K}" stroke-width="5"/><path d="M-20 -14 q10 -8 24 -6" stroke="#fff" stroke-width="5" fill="none" opacity=".7"/></g>')

def lolly(x, y, s=1, rot=0):
    sw = "".join(f'<path d="M0 0 m{-10+i*4} 0 a{10+i*10} {10+i*10} 0 0 1 {20+i*20} 0" fill="none" stroke="{"#ff5fa2" if i % 2 else "#fff"}" stroke-width="10"/>' for i in range(4))
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 40 V220" stroke="{K}" stroke-width="16"/><path d="M0 40 V220" stroke="#fff" stroke-width="8"/>'
            f'<circle r="60" fill="#ffd23f" stroke="{K}" stroke-width="6"/>'
            + "".join(f'<path d="M0 0 L{60*math.cos(math.radians(a)):.0f} {60*math.sin(math.radians(a)):.0f} A60 60 0 0 1 {60*math.cos(math.radians(a+30)):.0f} {60*math.sin(math.radians(a+30)):.0f} Z" fill="#ff5fa2"/>' for a in range(0, 360, 60))
            + f'<circle r="60" fill="none" stroke="{K}" stroke-width="6"/></g>')

def fork(x, y, rot=0, s=1):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 0 V120" stroke="{K}" stroke-width="16"/><path d="M0 0 V120" stroke="#c9ced6" stroke-width="8"/>'
            f'<path d="M-18 -50 V0 Q0 20 18 0 V-50 M0 -50 V4" fill="none" stroke="{K}" stroke-width="8"/></g>')

def crumbs(pts, c="#c98a4a"):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r in pts)

def kid_with(x, y, sc, pose="hold", **kw):
    d = dict(KID); d.update(kw)
    return L.kid(x, y, sc, pose=pose, **d)

def full_kid(x, y, sc):
    """child with a big round full belly, hands on it"""
    k = L.kid(x, y, sc, pose="hold", **KID)
    belly = (f'<g transform="translate({x} {y}) scale({sc})"><ellipse cx="0" cy="-100" rx="78" ry="70" fill="{KID["shirt"]}" stroke="{K}" stroke-width="6"/>'
             f'<path d="M-30 -120 Q0 -140 30 -120" fill="none" stroke="#fff" stroke-width="8" opacity=".5"/>'
             f'<circle cx="-56" cy="-110" r="16" fill="{KID["skin"]}" stroke="{K}" stroke-width="5"/><circle cx="56" cy="-110" r="16" fill="{KID["skin"]}" stroke="{K}" stroke-width="5"/></g>')
    return k + belly

P = {}
P["cover"] = svg("#ffe3ea", TABLE + kid_with(300, 560, .78, "up") + cake(150, 520, .55) + cupcake(470, 540, .5)
  + wrapped(470, 300, "#9b6bff", -20, .7) + wrapped(130, 300, "#ffd23f", 15, .7))
# cake
P["p3"] = svg("#fff3d6", TABLE + plate(300, 470, 210) + cake(300, 470, 1.15) + fork(520, 330, 20))
# cookie: a big cookie with a bite out of it
P["p4"] = svg("#d8f0ff", TABLE + plate(300, 500, 200) + cookie(300, 330, 170) + crumbs(((470, 230, 8), (500, 260, 6), (450, 200, 5), (520, 220, 4))))
# cupcake
P["p5"] = svg("#ffe3ea", TABLE + plate(300, 500, 150) + cupcake(300, 500, 1.2))
# ice cream: a tall cone with three scoops
cone = (f'<g transform="translate(300 330)"><defs><clipPath id="cone"><path d="M-90 0 L0 250 L90 0 Z"/></clipPath></defs><path d="M-90 0 L0 250 L90 0 Z" fill="#e8b960"/>'
        + '<g clip-path="url(#cone)">' + "".join(f'<path d="M{-200+i*45} 0 l200 250 M{200-i*45} 0 l-200 250" stroke="#b5843a" stroke-width="5"/>' for i in range(9)) + '</g>'
        + f'<path d="M-90 0 L0 250 L90 0 Z" fill="none" stroke="{K}" stroke-width="7"/>'
        + f'<circle cx="0" cy="-30" r="90" fill="#fff3d6" stroke="{K}" stroke-width="7"/><circle cx="-10" cy="-140" r="80" fill="#ffb3c7" stroke="{K}" stroke-width="7"/>'
        + f'<circle cx="10" cy="-230" r="66" fill="#8a5a36" stroke="{K}" stroke-width="7"/><circle cx="20" cy="-300" r="22" fill="#ef4b3c" stroke="{K}" stroke-width="5"/>'
        + sprinkles([(-30, -250), (20, -220), (40, -260), (-10, -210)]) + '</g>')
P["p6"] = svg("#d8f0ff", cone)
# pie: a cherry pie with a slice cut out
P["p7"] = svg("#fff3d6", TABLE + pie(280, 420, 1.2) + plate(470, 540, 110) + pie_slice(470, 530, .8) + fork(120, 520, -70, .8))
# brownie
P["p8"] = svg("#ffe9d6", TABLE + plate(300, 500, 190) + brownie(240, 460, 1.1) + brownie(380, 400, .9) + crumbs(((150, 520, 6), (430, 520, 5), (470, 500, 4)), "#5a3418"))
# candy: wrapped sweets and a lollipop
P["p9"] = svg("#e3f7e0", TABLE + lolly(300, 210, 1.2) + wrapped(140, 520, "#ef4b3c", -15) + wrapped(280, 540, "#2f9be1", 10) + wrapped(440, 520, "#9b6bff", -5)
  + wrapped(180, 420, "#ffd23f", 25, .8) + wrapped(450, 410, "#3fae49", -25, .8))
# belly: too many sweets — a very full tummy
P["p10"] = svg("#ffe3ea", TABLE + full_kid(300, 590, 1.05)
  + f'<g fill="none" stroke="{K}" stroke-width="6"><path d="M150 330 q-20 -20 -10 -40"/><path d="M450 330 q20 -20 10 -40"/></g>'
  + wrapped(110, 540, "#ffd23f", 20, .7) + wrapped(500, 545, "#9b6bff", -20, .7) + crumbs(((180, 560, 7), (420, 565, 6), (380, 580, 5))))
if __name__ == "__main__":
    save("too-many-sweets", P)
