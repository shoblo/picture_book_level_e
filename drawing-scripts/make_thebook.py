"""The Book — front cover, back cover, title, pages, words, letters, page number, book."""
import math
from common import *
import make_letters as L     # my cartoon kid + FONT
import make_pets as PT       # my cat

FONT = L.FONT
BG = "#fff3d6"

def cover_art(x, y, w, h):
    """the picture on our pretend book's cover: a cat under a sun on a hill"""
    cx = x + w / 2
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#bfe6ff" stroke="{K}" stroke-width="5"/>'
            f'<path d="M{x} {y+h*.72} Q{cx} {y+h*.55} {x+w} {y+h*.72} V{y+h-10} Q{x+w} {y+h} {x+w-10} {y+h} H{x+10} Q{x} {y+h} {x} {y+h-10} Z" fill="#8bd46a" stroke="{K}" stroke-width="5"/>'
            f'<circle cx="{x+w*.8}" cy="{y+h*.2}" r="{w*.1}" fill="#ffd23f" stroke="{K}" stroke-width="4"/>'
            + PT.critter(cx, y + h * .92, w / 560, "cat"))

def front(x, y, w=260, h=340, color="#2f9be1", glow=False):
    tb = (f'<rect x="{x+22}" y="{y+20}" width="{w-44}" height="58" rx="12" fill="#fff" stroke="{K}" stroke-width="5"/>'
          f'<path d="M{x+44} {y+42} H{x+w-44} M{x+64} {y+60} H{x+w-64}" stroke="{color}" stroke-width="9"/>')
    if glow:
        tb = (f'<rect x="{x+10}" y="{y+8}" width="{w-20}" height="82" rx="18" fill="#ffe066" stroke="#ff9f1c" stroke-width="6"/>' + tb)
    return (f'<rect x="{x+10}" y="{y+12}" width="{w}" height="{h}" rx="14" fill="{K}" opacity=".2"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{color}" stroke="{K}" stroke-width="6"/>'
            f'<rect x="{x}" y="{y}" width="26" height="{h}" rx="10" fill="#ef4b3c" stroke="{K}" stroke-width="6"/>'
            + tb + cover_art(x + 40, y + 96, w - 62, h - 120))

def back(x, y, w=260, h=340, color="#2f9be1"):
    return (f'<rect x="{x+10}" y="{y+12}" width="{w}" height="{h}" rx="14" fill="{K}" opacity=".2"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{color}" stroke="{K}" stroke-width="6"/>'
            f'<rect x="{x+w-26}" y="{y}" width="26" height="{h}" rx="10" fill="#ef4b3c" stroke="{K}" stroke-width="6"/>'
            f'<rect x="{x+30}" y="{y+40}" width="{w-86}" height="120" rx="12" fill="#fff" stroke="{K}" stroke-width="5"/>'
            + "".join(f'<path d="M{x+50} {y+70+i*26} H{x+w-80-(i%2)*40}" stroke="#9aa3ad" stroke-width="8"/>' for i in range(3))
            + f'<circle cx="{x+(w-26)/2}" cy="{y+240}" r="40" fill="#ffd23f" stroke="{K}" stroke-width="5"/>'
            + f'<path d="M{x+(w-26)/2-24} {y+240} l16 16 l30 -32" fill="none" stroke="{K}" stroke-width="7"/>'
            + "".join(f'<rect x="{x+40+i*9}" y="{y+h-56}" width="{(3 if i % 3 else 6)}" height="36" fill="{K}"/>' for i in range(14)))

def open_book(cx, cy, w=500, h=330, left="", right="", num=None):
    hw = w / 2
    pg = lambda x: f'<rect x="{x}" y="{cy-h/2}" width="{hw}" height="{h}" rx="10" fill="#fffdf6" stroke="{K}" stroke-width="6"/>'
    n = ""
    if num is not None:
        n = f'<text x="{cx+hw-28}" y="{cy+h/2-20}" text-anchor="end" font-family="{FONT}" font-weight="700" font-size="30" fill="{K}">{num}</text>'
    return (f'<path d="M{cx-hw-14} {cy-h/2+14} H{cx+hw+14} V{cy+h/2+18} H{cx-hw-14} Z" fill="#ef4b3c" stroke="{K}" stroke-width="6"/>'
            + pg(cx - hw) + pg(cx) + f'<path d="M{cx} {cy-h/2} V{cy+h/2}" stroke="{K}" stroke-width="5"/>' + left + right + n)

def words(x, y, ws, size=40, hi=None):
    out, cx = "", x
    for i, wd in enumerate(ws):
        wl = len(wd) * size * .62 + 10
        if hi == i or hi == "all":
            out += f'<rect x="{cx-6}" y="{y-size*.95:.0f}" width="{wl:.0f}" height="{size*1.25:.0f}" rx="10" fill="#ffe066" stroke="#ff9f1c" stroke-width="4"/>'
        out += f'<text x="{cx}" y="{y}" font-family="{FONT}" font-weight="700" font-size="{size}" fill="{K}">{wd}</text>'
        cx += wl + size * .3
    return out

def arrow(x1, y1, x2, y2, c="#ef4b3c"):
    a = math.atan2(y2 - y1, x2 - x1)
    hx = lambda d, s: f"{x2 - 30*math.cos(a+d*s):.0f} {y2 - 30*math.sin(a+d*s):.0f}"
    return (f'<path d="M{x1} {y1} L{x2-10*math.cos(a):.0f} {y2-10*math.sin(a):.0f}" stroke="{K}" stroke-width="16"/><path d="M{x1} {y1} L{x2-10*math.cos(a):.0f} {y2-10*math.sin(a):.0f}" stroke="{c}" stroke-width="8"/>'
            f'<path d="M{x2} {y2} L{hx(.5,1)} L{hx(.5,-1)} Z" fill="{c}" stroke="{K}" stroke-width="5"/>')

def lens(x, y, r=70):
    return (f'<path d="M{x+r*.7:.0f} {y+r*.7:.0f} L{x+r*1.5:.0f} {y+r*1.5:.0f}" stroke="{K}" stroke-width="26"/><path d="M{x+r*.7:.0f} {y+r*.7:.0f} L{x+r*1.5:.0f} {y+r*1.5:.0f}" stroke="#a0683a" stroke-width="14"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="#dff4ff" fill-opacity=".2" stroke="{K}" stroke-width="10"/><circle cx="{x}" cy="{y}" r="{r-6}" fill="none" stroke="#9aa3ad" stroke-width="5"/>')

FLOOR = '<path d="M0 500 H600 V600 H0 Z" fill="#f4c97a"/>'
KID1 = dict(shirt="#ef4b3c", pants="#2f9be1", hair="#7a4a1e", hairstyle="long")
KID2 = dict(shirt="#9aa3ad", pants="#2b2118", hair="#2b2118")
little_left = words(78, 300, ["The", "cat"], 30) + words(78, 350, ["can", "run."], 30)
pic_right = cover_art(330, 200, 210, 180)

P = {}
# cover: a big open book, a kid reading
P["cover"] = svg("#e3f7e0", FLOOR + open_book(300, 300, 480, 300, words(85, 280, ["I", "can"], 34) + words(85, 340, ["read!"], 34), cover_art(330, 180, 200, 170))
  + '<g transform="translate(0 0)">' + "".join(f'<path transform="translate({x} {y}) scale(.9)" d="M0 -22 L6 -7 L22 -7 L9 3 L14 19 L0 9 L-14 19 L-9 3 L-22 -7 L-6 -7 Z" fill="#ffd23f" stroke="{K}" stroke-width="3"/>' for x, y in ((80, 80), (520, 90), (300, 60))) + '</g>'
  + PT.critter(300, 590, .5, "cat"))
# front cover: two kids show the front of the book
P["p3"] = svg(BG, FLOOR + front(170, 110, 260, 340) + L.kid(95, 560, .78, pose="up", **KID1) + L.kid(510, 560, .8, pose="wave", **KID2))
# back cover: the book turned round, a kid peeking
P["p4"] = svg(BG, FLOOR + L.kid(300, 560, 1.5, pose="up", **KID2) + back(170, 220, 260, 340) + L.kid(120, 560, .78, pose="wave", flip=True, **KID1))
# title: the title on the cover, with a big arrow
P["p5"] = svg(BG, FLOOR + front(170, 150, 260, 340, glow=True) + arrow(520, 120, 440, 190) + L.kid(530, 560, .74, pose="reach", flip=True, **KID1))
# pages: an open book with pages turning
fan = "".join(f'<path d="M300 {150} Q{300 + d*0.6:.0f} {120 - abs(d)*.08:.0f} {300 + d} {150} V{450} Q{300 + d*0.6:.0f} {420 - abs(d)*.08:.0f} 300 450 Z" fill="#fffdf6" stroke="{K}" stroke-width="5"/>' for d in (-230, 230, 160, 90))
P["p6"] = svg("#d8f0ff", FLOOR + f'<path d="M50 160 H550 V470 H50 Z" fill="#ef4b3c" stroke="{K}" stroke-width="6"/>' + fan
  + words(90, 260, ["The", "cat"], 26) + words(90, 310, ["can", "run."], 26) + f'<path d="M300 150 V450" stroke="{K}" stroke-width="5"/>'
  + f'<g fill="none" stroke="{K}" stroke-width="6"><path d="M470 100 q30 -10 50 10"/><path d="M480 80 q40 -16 66 14"/></g>')
# words: each word on the page lights up
P["p7"] = svg(BG, FLOOR + open_book(300, 290, 520, 340, words(70, 250, ["The", "cat"], 36, hi="all") + words(70, 320, ["can", "run."], 36, hi="all"), pic_right, 7)
  + L.kid(120, 600, .55, pose="reach", **KID2))
# letters: a magnifying glass on one word shows its letters
big = words(70, 260, ["c", "a", "t"], 64)
P["p8"] = svg(BG, FLOOR + open_book(300, 290, 520, 340, big + words(70, 360, ["can", "run."], 30), pic_right)
  + lens(150, 236, 96) + L.kid(540, 600, .55, pose="up", **KID1))
# page number: the number in the corner of the page
P["p9"] = svg(BG, FLOOR + open_book(300, 290, 520, 340, little_left, pic_right)
  + f'<circle cx="514" cy="430" r="40" fill="#ffe066" stroke="#ff9f1c" stroke-width="6"/>'
  + f'<text x="514" y="446" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="46" fill="{K}">7</text>'
  + arrow(430, 540, 482, 460) + L.kid(140, 600, .55, pose="reach", **KID2))
# book: two kids sit together and read
def sitkid(x, y, sc, flip, shirt, hair, hairstyle="short"):
    return L.kid(x, y, sc, shirt=shirt, pants="#3b4a8f", hair=hair, hairstyle=hairstyle, pose="hold", flip=flip)
P["p10"] = svg("#e3f7e0", '<rect x="40" y="470" width="520" height="90" rx="40" fill="#ff9fb0" stroke="#2b2118" stroke-width="5"/>'
  + sitkid(200, 520, .95, False, "#9aa3ad", "#2b2118") + sitkid(400, 520, .95, True, "#ef4b3c", "#7a4a1e", "long")
  + f'<g transform="translate(300 420) rotate(-4)"><path d="M-150 -70 L0 -50 L150 -70 V60 L0 80 L-150 60 Z" fill="#2f9be1" stroke="{K}" stroke-width="6"/>'
  + f'<path d="M-140 -62 L0 -42 V72 L-140 52 Z M140 -62 L0 -42 V72 L140 52 Z" fill="#fffdf6" stroke="{K}" stroke-width="5"/>'
  + "".join(f'<path d="M-120 {-30+i*22} L-20 {-16+i*22}" stroke="#9aa3ad" stroke-width="7"/>' for i in range(4))
  + f'<circle cx="70" cy="0" r="34" fill="#ffd23f" stroke="{K}" stroke-width="4"/></g>'
  + "".join(f'<path transform="translate({x} {y}) scale(.8)" d="M0 18 C-30 -4 -26 -28 -10 -28 C-3 -28 0 -22 0 -18 C0 -22 3 -28 10 -28 C26 -28 30 -4 0 18 Z" fill="#ff5fa2" stroke="{K}" stroke-width="3"/>' for x, y in ((90, 120), (510, 110), (300, 70))))
if __name__ == "__main__":
    save("the-book", P)
