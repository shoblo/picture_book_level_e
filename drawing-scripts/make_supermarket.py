"""The Supermarket — carts, fruits, vegetables, bread, cereal, meat, eggs, checkout."""
import math
from common import *
import make_letters as L     # kid + FONT
import make_family as F      # grown-up (cashier)
import make_garden as G      # tomato, cob

FONT = L.FONT
STORE = "#e7f6d9"
FLOOR = '<path d="M0 480 H600 V600 H0 Z" fill="#c9ced6"/>' + "".join(f'<path d="M{x} 480 V600" stroke="#b5bac2" stroke-width="3"/>' for x in range(60, 600, 80))

def cart(x, y, s=1, items=""):
    grid = "".join(f'<path d="M{-130+i*26} -150 L{-110+i*22} -40" stroke="#9aa3ad" stroke-width="4"/>' for i in range(10)) + \
           "".join(f'<path d="M{-132+j*4} {-150+j*28} H{124-j*6}" stroke="#9aa3ad" stroke-width="4"/>' for j in range(5))
    return (f'<g transform="translate({x} {y}) scale({s})">{items}'
            f'<path d="M-140 -160 H130 L104 -36 H-112 Z" fill="none" stroke="{K}" stroke-width="8"/>{grid}'
            f'<path d="M130 -160 L150 -200 H190" fill="none" stroke="{K}" stroke-width="10"/><rect x="180" y="-212" width="40" height="22" rx="8" fill="#ef4b3c" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-112 -36 L-100 0 H100 L104 -36" fill="none" stroke="{K}" stroke-width="8"/>'
            f'<circle cx="-90" cy="16" r="16" fill="{K}"/><circle cx="80" cy="16" r="16" fill="{K}"/><circle cx="-90" cy="16" r="6" fill="#c9ced6"/><circle cx="80" cy="16" r="6" fill="#c9ced6"/></g>')

def sign(x, y, w, text, c="#ef4b3c"):
    return (f'<rect x="{x-w/2}" y="{y-34}" width="{w}" height="56" rx="12" fill="{c}" stroke="{K}" stroke-width="5"/>'
            f'<text x="{x}" y="{y+8}" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="34" fill="#fff">{text}</text>')

def crate(x, y, w=200, h=90):
    return (f'<rect x="{x-w/2}" y="{y-h}" width="{w}" height="{h}" rx="8" fill="#c98a4a" stroke="{K}" stroke-width="6"/>'
            f'<path d="M{x-w/2} {y-h/2} H{x+w/2}" stroke="#a0683a" stroke-width="5"/>')

def pile(x, y, w, fn, rows=3):
    out = ""
    for r in range(rows):
        n = int(w // 44) - r
        for i in range(n):
            out += fn(x - (n - 1) * 22 + i * 44, y - 20 - r * 34)
    return out

apple = lambda x, y: f'<circle cx="{x}" cy="{y}" r="22" fill="#ef4b3c" stroke="{K}" stroke-width="4"/><path d="M{x} {y-22} q2 -10 8 -12" stroke="{K}" stroke-width="4" fill="none"/><path d="M{x-10} {y-10} q4 -6 10 -6" stroke="#fff" stroke-width="4" fill="none" opacity=".6"/>'
orange = lambda x, y: f'<circle cx="{x}" cy="{y}" r="22" fill="#ff9f1c" stroke="{K}" stroke-width="4"/><circle cx="{x+4}" cy="{y-14}" r="3" fill="#3a9a38"/>'
lemon = lambda x, y: f'<ellipse cx="{x}" cy="{y}" rx="24" ry="18" fill="#ffd23f" stroke="{K}" stroke-width="4"/>'
tomato = lambda x, y: G.tomato(x, y, 20)
potato = lambda x, y: f'<ellipse cx="{x}" cy="{y}" rx="24" ry="17" fill="#d6a868" stroke="{K}" stroke-width="4"/>'

def bananas(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<path d="M0 -60 Q{-60+i*26} -30 {-40+i*22} 30 Q{-20+i*20} 10 {6+i*4} -50 Z" fill="#ffd23f" stroke="{K}" stroke-width="4"/>' for i in range(4))
            + f'<rect x="-6" y="-74" width="14" height="18" rx="4" fill="#7a4f2a" stroke="{K}" stroke-width="3"/></g>')

def grapes(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<circle cx="{dx}" cy="{dy}" r="14" fill="#9b6bff" stroke="{K}" stroke-width="3"/>' for dx, dy in ((-24, -30), (0, -32), (24, -30), (-12, -8), (12, -8), (0, 14)))
            + f'<path d="M0 -46 V-60 q10 -6 20 0" fill="none" stroke="#3a9a38" stroke-width="5"/></g>')

def carrot(x, y, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><path d="M-14 0 L0 90 L14 0 Z" fill="#ff8a1c" stroke="{K}" stroke-width="4"/>'
            f'<path d="M-6 20 h8 M-2 44 h8" stroke="#c9541c" stroke-width="3"/><path d="M0 0 q-14 -20 -10 -34 M0 0 q0 -24 4 -36 M0 0 q14 -18 16 -30" fill="none" stroke="#3fae49" stroke-width="6"/></g>')

def broccoli(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-12 0 V40 H12 V0" fill="#8fd16a" stroke="{K}" stroke-width="4"/>'
            + "".join(f'<circle cx="{dx}" cy="{dy}" r="20" fill="#3fae49" stroke="{K}" stroke-width="4"/>' for dx, dy in ((-24, -6), (24, -6), (-10, -26), (14, -28), (0, -6))) + '</g>')

def loaf(x, y, s=1, c="#d99a52"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 0 V-40 Q-60 -80 0 -80 Q60 -80 60 -40 V0 Z" fill="{c}" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-30 -66 q10 10 0 22 M0 -70 q10 10 0 22 M30 -66 q10 10 0 22" fill="none" stroke="#a0683a" stroke-width="4"/></g>')

def baguette(x, y, rot=-10):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><rect x="-110" y="-20" width="220" height="40" rx="20" fill="#e8b060" stroke="{K}" stroke-width="5"/>'
            + "".join(f'<path d="M{dx} -12 l16 20" stroke="#a0683a" stroke-width="4"/>' for dx in (-70, -30, 10, 50)) + '</g>')

def bun(x, y):
    return f'<path d="M{x-28} {y} Q{x-28} {y-34} {x} {y-34} Q{x+28} {y-34} {x+28} {y} Z" fill="#e8a25a" stroke="{K}" stroke-width="4"/><circle cx="{x-8}" cy="{y-22}" r="2.5" fill="#fff"/><circle cx="{x+8}" cy="{y-18}" r="2.5" fill="#fff"/>'

def shelf_board(y):
    return f'<rect x="20" y="{y}" width="560" height="22" rx="6" fill="#ffd23f" stroke="{K}" stroke-width="5"/>'

def cereal(x, y, c, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-60" y="-170" width="120" height="170" rx="6" fill="{c}" stroke="{K}" stroke-width="5"/>'
            f'<rect x="-48" y="-158" width="96" height="40" rx="8" fill="#fff" stroke="{K}" stroke-width="3"/>'
            f'<text x="0" y="-128" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="26" fill="{c}">YUM</text>'
            f'<path d="M-40 -60 Q0 -20 40 -60 Z" fill="#fff" stroke="{K}" stroke-width="4"/>'
            + "".join(f'<circle cx="{dx}" cy="{dy}" r="7" fill="#ffd23f" stroke="{K}" stroke-width="2"/>' for dx, dy in ((-20, -66), (0, -72), (18, -66), (-8, -82), (10, -86)))
            + '</g>')

def sausage_tray(x, y):
    return (f'<rect x="{x-90}" y="{y-40}" width="180" height="60" rx="10" fill="#fff" stroke="{K}" stroke-width="5"/>'
            + "".join(f'<rect x="{x-80}" y="{y-34+i*16}" width="160" height="18" rx="9" fill="#c9503a" stroke="{K}" stroke-width="3"/>' for i in range(3)))

def drumstick(x, y, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><path d="M-40 -30 Q-60 0 -40 30 Q-10 40 20 10 Q30 0 20 -10 Q-10 -40 -40 -30 Z" fill="#d98a4a" stroke="{K}" stroke-width="5"/>'
            f'<path d="M20 0 H54" stroke="{K}" stroke-width="14"/><path d="M20 0 H54" stroke="#fff" stroke-width="7"/><circle cx="58" cy="-6" r="9" fill="#fff" stroke="{K}" stroke-width="4"/><circle cx="58" cy="8" r="9" fill="#fff" stroke="{K}" stroke-width="4"/></g>')

def steak(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 -30 Q-20 -70 50 -40 Q80 -10 50 30 Q0 50 -60 30 Q-90 0 -70 -30 Z" fill="#e0505a" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-50 -20 Q0 -40 40 -20" fill="none" stroke="#fff" stroke-width="7" opacity=".8"/><ellipse cx="10" cy="4" rx="14" ry="10" fill="#fff" stroke="{K}" stroke-width="3"/></g>')

def eggbox(x, y, s=1, n_out=0):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-130 -40 L-120 -150 H120 L130 -40 Z" fill="#d9c49a" stroke="{K}" stroke-width="5"/>'
            f'<rect x="-60" y="-120" width="120" height="44" rx="8" fill="#fff" stroke="{K}" stroke-width="3"/>'
            f'<ellipse cx="-30" cy="-98" rx="10" ry="13" fill="#fff8ea" stroke="{K}" stroke-width="3"/><ellipse cx="0" cy="-98" rx="10" ry="13" fill="#fff8ea" stroke="{K}" stroke-width="3"/><ellipse cx="30" cy="-98" rx="10" ry="13" fill="#f3d6b0" stroke="{K}" stroke-width="3"/>'
            f'<path d="M-130 -40 H130 L120 20 H-120 Z" fill="#e8d6a8" stroke="{K}" stroke-width="5"/>'
            + "".join(f'<ellipse cx="{-100+i*40}" cy="-44" rx="18" ry="22" fill="#fff8ea" stroke="{K}" stroke-width="4"/>' for i in range(6))
            + "".join(f'<path d="M{-110+i*40} 20 q20 14 40 0" fill="none" stroke="#c9b48a" stroke-width="4"/>' for i in range(6))
            + '</g>')

def egg(x, y, s=1, c="#fff8ea"):
    return f'<ellipse cx="{x}" cy="{y}" rx="{24*s}" ry="{32*s}" fill="{c}" stroke="{K}" stroke-width="5"/><path d="M{x-10*s} {y-16*s} q6 -8 12 -8" stroke="#fff" stroke-width="4" fill="none"/>'

def register(x, y):
    return (f'<rect x="{x-60}" y="{y-60}" width="120" height="60" rx="8" fill="#5a6a7a" stroke="{K}" stroke-width="5"/>'
            f'<rect x="{x-44}" y="{y-130}" width="88" height="60" rx="8" fill="#2b3a4a" stroke="{K}" stroke-width="5"/><rect x="{x-34}" y="{y-120}" width="68" height="40" rx="4" fill="#7ed9a7"/>'
            + "".join(f'<rect x="{x-44+i*24}" y="{y-44+j*18}" width="16" height="12" rx="3" fill="#c9ced6"/>' for i in range(4) for j in range(2)))

P = {}
# cover: the shop front with carts
P["cover"] = svg(SKY, cloud(110, 70) + sun(520, 70, 30) + '<rect x="40" y="140" width="520" height="340" rx="10" fill="#fff3d6" stroke="#2b2118" stroke-width="6"/>'
  + sign(300, 180, 320, "MARKET", "#3fae49") + '<rect x="70" y="240" width="460" height="240" rx="6" fill="#cfeaff" stroke="#2b2118" stroke-width="5"/>'
  + '<path d="M300 240 V480" stroke="#2b2118" stroke-width="5"/>' + pile(160, 470, 180, apple, 2) + pile(440, 470, 180, orange, 2)
  + FLOOR + cart(200, 570, .6) + L.kid(420, 590, .65, shirt="#ffd23f", pants="#3b4a8f", hair="#2b2118", pose="wave"))
# carts: a row of shopping carts
P["p3"] = svg(STORE, FLOOR + cart(150, 400, .6) + cart(420, 400, .6) + cart(270, 580, 1.0))
# fruits: crates of apples, oranges, lemons, bananas and grapes
P["p4"] = svg(STORE, sign(300, 70, 240, "FRUIT", "#ef4b3c") + crate(160, 330) + pile(160, 250, 200, apple) + crate(430, 330) + pile(430, 250, 200, orange)
  + crate(160, 560) + pile(160, 480, 200, lemon) + crate(430, 560) + bananas(390, 470, .9) + grapes(480, 470, .9))
# vegetables
P["p5"] = svg(STORE, sign(300, 70, 300, "VEGGIES", "#3fae49") + crate(160, 330) + "".join(carrot(90 + i * 30, 180, -10 + i * 5) for i in range(5))
  + crate(430, 330) + broccoli(380, 230, .9) + broccoli(470, 230, .9)
  + crate(160, 560) + pile(160, 480, 200, tomato) + crate(430, 560) + pile(430, 480, 200, potato))
# bread: loaves, baguettes and buns on shelves
P["p6"] = svg("#fff3d6", sign(300, 70, 240, "BREAD", "#ff9f1c") + shelf_board(240) + shelf_board(400)
  + loaf(110, 240) + loaf(240, 240, 1, "#c98a4a") + loaf(370, 240) + loaf(500, 240, 1, "#e8b060")
  + baguette(180, 370, -8) + baguette(420, 375, 6) + "".join(bun(x, 560) for x in (80, 150, 220, 380, 450, 520)) + shelf_board(560))
# cereal: boxes on the shelf
P["p7"] = svg(STORE, shelf_board(300) + shelf_board(560)
  + cereal(100, 300, "#ef4b3c") + cereal(235, 300, "#2f9be1") + cereal(370, 300, "#ef4b3c") + cereal(505, 300, "#9b6bff")
  + cereal(150, 560, "#ff9f1c") + cereal(300, 560, "#3fae49", 1.05, -4) + cereal(450, 560, "#ff9f1c"))
# meat: sausages, chicken and steak in the fridge
P["p8"] = svg("#dff1ff", '<rect x="20" y="120" width="560" height="460" rx="16" fill="#eef8ff" stroke="#2b2118" stroke-width="6"/>'
  + sign(300, 100, 220, "MEAT", "#c9503a") + shelf_board(330) + shelf_board(540)
  + sausage_tray(160, 300) + steak(430, 290, 1.1) + drumstick(140, 490, -20) + drumstick(260, 500, 10) + steak(450, 500, .9))
# eggs: egg boxes, a few eggs
P["p9"] = svg("#fff3d6", sign(300, 70, 220, "EGGS", "#ffb627") + shelf_board(300) + shelf_board(560)
  + eggbox(160, 280, .9) + eggbox(440, 280, .9) + eggbox(160, 540, .9) + egg(400, 500, 1.2) + egg(460, 510, 1.1, "#f3d6b0") + egg(520, 500, 1.2))
# checkout: cashier, register, child with a full cart
items = (f'<g transform="translate(0 -150)">' + apple(-80, 0) + orange(-40, -6) + bananas(10, 10, .6) + '</g>' + cereal(60, -150, "#2f9be1", .5) + loaf(-20, -150, .6))
P["p10"] = svg(STORE, sign(300, 60, 300, "CHECKOUT", "#2f9be1") + F.bust("dad", 420, 230, .42)
  + '<rect x="250" y="330" width="350" height="160" rx="10" fill="#9cc8f0" stroke="#2b2118" stroke-width="6"/><rect x="250" y="320" width="350" height="26" rx="8" fill="#3b4a5a" stroke="#2b2118" stroke-width="5"/>'
  + register(520, 320) + FLOOR + cart(160, 570, .75, items) + L.kid(330, 590, .6, shirt="#ff5fa2", pants="#2f9be1", hair="#7a4a1e", hairstyle="long", pose="wave"))
if __name__ == "__main__":
    save("the-supermarket", P)
