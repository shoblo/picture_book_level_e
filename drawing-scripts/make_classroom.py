"""The Classroom — chair, desk, book, paper, pencil, eraser, backpack, classroom."""
import math
from common import *
import make_letters as L     # kid + FONT
import make_family as F      # grown-up (teacher)
import make_thebook as TB    # my pretend book

FONT = L.FONT
WALL = "#fff1d6"
FLOOR = '<path d="M0 470 H600 V600 H0 Z" fill="#c9a77a"/>' + "".join(f'<path d="M{x} 470 L{x-40} 600" stroke="#b08c60" stroke-width="4"/>' for x in range(60, 700, 110))

def chair(x, y, s=1, c="#ff9f1c"):
    leg = lambda d: f'<path d="{d}" stroke="{K}" stroke-width="18"/><path d="{d}" stroke="#9aa3ad" stroke-width="9"/>'
    return (f'<g transform="translate({x} {y}) scale({s})">'
            + leg("M-80 -110 L-90 0") + leg("M80 -110 L90 0") + leg("M-50 -130 L-56 -40") + leg("M60 -130 L66 -40")
            + leg("M-70 -140 L-66 -300") + leg("M70 -140 L66 -300")
            + f'<path d="M-100 -150 Q0 -170 100 -150 L96 -112 Q0 -96 -96 -112 Z" fill="{c}" stroke="{K}" stroke-width="6"/>'
            + f'<path d="M-90 -320 Q0 -350 90 -320 L84 -240 Q0 -220 -84 -240 Z" fill="{c}" stroke="{K}" stroke-width="6"/>'
            + f'<path d="M-60 -306 Q0 -322 60 -306" fill="none" stroke="#fff" stroke-width="6" opacity=".6"/></g>')

def desk(x, y, s=1, top_items=""):
    leg = lambda d: f'<path d="{d}" stroke="{K}" stroke-width="20"/><path d="{d}" stroke="#2f9be1" stroke-width="10"/>'
    return (f'<g transform="translate({x} {y}) scale({s})">'
            + leg("M-150 -120 V0") + leg("M150 -120 V0") + leg("M-110 -150 V-40") + leg("M110 -150 V-40")
            + f'<path d="M-190 -170 L190 -170 L170 -210 L-170 -210 Z" fill="#e8b468" stroke="{K}" stroke-width="6"/>'
            + f'<rect x="-190" y="-172" width="380" height="30" rx="6" fill="#d99a52" stroke="{K}" stroke-width="6"/>'
            + f'<rect x="-150" y="-142" width="300" height="60" rx="6" fill="#d99a52" stroke="{K}" stroke-width="6"/>'
            + top_items + '</g>')

def pencil(x, y, s=1, rot=0, c="#ffd23f"):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<rect x="-30" y="-200" width="60" height="300" fill="{c}" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-10 -200 V100 M10 -200 V100" stroke="#e5a91a" stroke-width="5"/>'
            f'<path d="M-30 100 L0 190 L30 100 Z" fill="#f6d28a" stroke="{K}" stroke-width="6"/><path d="M-10 160 L0 190 L10 160 Z" fill="{K}"/>'
            f'<rect x="-32" y="-246" width="64" height="48" fill="#c9ced6" stroke="{K}" stroke-width="6"/><path d="M-32 -230 H32 M-32 -214 H32" stroke="#9aa3ad" stroke-width="4"/>'
            f'<path d="M-30 -246 V-280 Q-30 -300 0 -300 Q30 -300 30 -280 V-246 Z" fill="#ff8fa8" stroke="{K}" stroke-width="6"/></g>')

def paper(x, y, w=300, h=380, rot=0, drawing=""):
    lines = "".join(f'<path d="M{x-w/2+24} {y-h/2+150+i*40} H{x+w/2-24}" stroke="#9cc8f0" stroke-width="3"/>' for i in range(int((h-170)/40)))
    return (f'<g transform="rotate({rot} {x} {y})"><rect x="{x-w/2+10}" y="{y-h/2+12}" width="{w}" height="{h}" rx="6" fill="{K}" opacity=".15"/>'
            f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="6" fill="#fff" stroke="{K}" stroke-width="5"/>'
            f'<path d="M{x-w/2+50} {y-h/2} V{y+h/2}" stroke="#ff9fb0" stroke-width="3"/>{lines}{drawing}</g>')

def crayon(x, y, c, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><rect x="-60" y="-12" width="100" height="24" rx="6" fill="{c}" stroke="{K}" stroke-width="4"/>'
            f'<path d="M40 -12 L62 0 L40 12 Z" fill="{c}" stroke="{K}" stroke-width="4"/><rect x="-30" y="-12" width="40" height="24" fill="#fff" opacity=".5"/></g>')

def backpack(x, y, s=1, c="#ff7a2e"):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-60 -300 Q0 -360 60 -300" fill="none" stroke="{K}" stroke-width="22"/><path d="M-60 -300 Q0 -360 60 -300" fill="none" stroke="#c9541c" stroke-width="12"/>'
            f'<path d="M-140 -40 Q-150 -300 0 -300 Q150 -300 140 -40 Q140 0 100 0 H-100 Q-140 0 -140 -40 Z" fill="{c}" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-90 -210 Q0 -250 90 -210" fill="none" stroke="{K}" stroke-width="5" stroke-dasharray="10 8"/>'
            f'<path d="M-100 -150 H100 V-30 Q100 -10 80 -10 H-80 Q-100 -10 -100 -30 Z" fill="#ff9a55" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-100 -110 H100" stroke="{K}" stroke-width="5" stroke-dasharray="10 8"/>'
            f'<rect x="-14" y="-124" width="28" height="36" rx="6" fill="#ffd23f" stroke="{K}" stroke-width="4"/>'
            f'<path d="M-148 -200 Q-180 -150 -150 -80" fill="none" stroke="{K}" stroke-width="16"/><path d="M148 -200 Q180 -150 150 -80" fill="none" stroke="{K}" stroke-width="16"/>'
            f'<circle cx="60" cy="-250" r="20" fill="#2f9be1" stroke="{K}" stroke-width="4"/><path d="M52 -250 l6 6 l12 -12" fill="none" stroke="#fff" stroke-width="4"/></g>')

def board(x, y, w, h, text="ABC"):
    return (f'<rect x="{x-10}" y="{y-10}" width="{w+20}" height="{h+20}" rx="10" fill="#a0683a" stroke="{K}" stroke-width="5"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="#2f6b4f" stroke="{K}" stroke-width="4"/>'
            f'<text x="{x+w/2}" y="{y+h*.62}" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="{h*.45:.0f}" fill="#fff">{text}</text>'
            f'<path d="M{x+w*.15} {y+h*.82} q30 -14 60 0 t60 0" fill="none" stroke="#ffd23f" stroke-width="5"/>')

def clock(x, y, r=40):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{K}" stroke-width="6"/>'
            f'<path d="M{x} {y} V{y-r*.6:.0f} M{x} {y} L{x+r*.45:.0f} {y+r*.1:.0f}" stroke="{K}" stroke-width="6"/><circle cx="{x}" cy="{y}" r="5" fill="{K}"/>')

def scribble(x, y, s=1, c="#2b2118"):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0 0 q20 -40 40 0 t40 0 t40 0 q-50 30 -100 10 q40 -30 90 -20" fill="none" stroke="{c}" stroke-width="6"/>'

def seated(x, y, sc, **kw):
    """a child behind a desk (desk drawn on top hides the legs)"""
    return L.kid(x, y, sc, **kw)

kidrow = lambda y, sc: (seated(150, y, sc, shirt="#ef4b3c", pants="#3b4a8f", hair="#2b2118", hairstyle="buns", pose="wave")
                        + seated(450, y, sc, shirt="#3fae49", pants="#3b4a8f", hair="#a0522d", skin="#c98a5e"))

P = {}
# cover: a classroom — board, teacher, children at desks
P["cover"] = svg(WALL, FLOOR + board(140, 60, 320, 170) + clock(530, 90, 34)
  + F.bust("mom", 300, 270, .55) + kidrow(560, .7)
  + desk(150, 600, .5) + desk(450, 600, .5))
# chair
P["p3"] = svg("#d8f0ff", FLOOR + shadow(300, 560, 150) + chair(300, 560, 1.15))
# desk with crayons and paper
items = (f'<rect x="-120" y="-220" width="120" height="80" rx="4" fill="#fff" stroke="{K}" stroke-width="4" transform="rotate(-6 -60 -180)"/>'
         + crayon(70, -196, "#ef4b3c", -8) + crayon(80, -176, "#2f9be1", 4) + crayon(-120, -190, "#3fae49", 10))
P["p4"] = svg("#d8f0ff", FLOOR + shadow(300, 560, 200) + desk(300, 560, 1.2, items))
# book: a picture book standing up
P["p5"] = svg("#ffe3ea", FLOOR + TB.front(160, 110, 280, 360, "#3fae49"))
# paper: a lined sheet with a little drawing
pic = (sun(300, 110, 26) + f'<path d="M200 230 V170 L240 140 L280 170 V230 Z" fill="#ffd27a" stroke="{K}" stroke-width="4"/>'
       + f'<path d="M180 230 H420" stroke="#3fae49" stroke-width="6"/>'
       + "".join(f'<circle cx="{x}" cy="200" r="16" fill="#ff5fa2" stroke="{K}" stroke-width="3"/><path d="M{x} 216 V230" stroke="#3fae49" stroke-width="4"/>' for x in (340, 390)))
P["p6"] = svg("#d8f0ff", paper(300, 300, 340, 460, -4, pic + scribble(200, 330, .9, "#2f9be1") + scribble(200, 410, .9, "#2f9be1")))
# pencil: writing a wavy line
P["p7"] = svg("#fff3d6", paper(300, 330, 420, 360, 0, "") + f'<path d="M140 380 q30 -40 60 0 t60 0 t60 0" fill="none" stroke="{K}" stroke-width="6"/>'
  + pencil(360, 210, 1.05, -35))
# eraser: rubbing out a scribble
crumbs = "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#ff8fa8"/>' for x, y in ((360, 430), (380, 450), (340, 455), (400, 430), (320, 440)))
eraser = (f'<g transform="translate(360 340) rotate(-20)"><rect x="-90" y="-50" width="180" height="100" rx="20" fill="#ff8fa8" stroke="{K}" stroke-width="6"/>'
          f'<rect x="-90" y="-50" width="70" height="100" rx="20" fill="#5ec8ef" stroke="{K}" stroke-width="6"/></g>')
P["p8"] = svg("#e3f7e0", paper(300, 320, 440, 360, 0, "") + scribble(140, 330, 1.2) + crumbs + eraser
  + f'<g fill="none" stroke="{K}" stroke-width="6"><path d="M480 250 q20 10 20 30"/><path d="M500 230 q30 14 30 50"/></g>')
# backpack
P["p9"] = svg("#d8f0ff", FLOOR + shadow(300, 560, 160) + backpack(300, 550, 1.2))
# classroom: teacher at the board, children at their desks
P["p10"] = svg(WALL, FLOOR + board(60, 50, 300, 160, "1 2 3") + clock(470, 80, 36)
  + '<rect x="420" y="140" width="140" height="110" rx="8" fill="#fff" stroke="#2b2118" stroke-width="5"/>' + sun(490, 195, 26)
  + F.bust("mom", 500, 330, .5) + kidrow(570, .62).replace("translate(450", "translate(330")
  + desk(150, 600, .45) + desk(330, 600, .45))
if __name__ == "__main__":
    save("the-classroom", P)
