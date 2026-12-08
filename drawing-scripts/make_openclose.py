"""Open and Close — new pictures for Picture books 4th.
Mia opens things and Zoe closes them: a door, a window, a drawer (b4lib.dresser), a box with a teddy inside,
a book — until the birdcage (b4lib.birdcage) is opened and the birds fly out. Quick, close it!
Moving parts: eyes blink, birds flap and bob, the door and window parts tilt, stars twinkle."""
from b4lib import *

def mia(x, y=590, s=.5, expr="happy", **k): return kid("mia", x, y, s, expr, **k)
def zoe(x, y=590, s=.5, expr="smile", **k): return kid("zoe", x, y, s, expr, **k)

def door(x, y, ajar=True):
    frame = f'<rect x="{x}" y="{y-330}" width="170" height="330" fill="#3d2a1e" {O}/>'
    leaf = (f'<path d="M{x} {y-330} L{x+80} {y-300} V{y+20} L{x} {y} Z" fill="#ef4b3c" {O}/><circle cx="{x+64}" cy="{y-150}" r="8" fill="#ffd23f" {O4}/>' if ajar
            else f'<rect x="{x}" y="{y-330}" width="170" height="330" fill="#ef4b3c" {O}/><circle cx="{x+150}" cy="{y-160}" r="9" fill="#ffd23f" {O4}/>')
    return frame + (f'<rect x="{x+10}" y="{y-320}" width="150" height="320" fill="#bde3a0"/>' + sun(x + 110, y - 260, 20) if ajar else "") + leaf

def window_open(x, y):
    return (f'<rect x="{x}" y="{y}" width="220" height="200" rx="8" fill="#a0683a" {O}/><rect x="{x+12}" y="{y+12}" width="196" height="176" fill="#bfe6ff"/>'
            + cloud(x + 80, y + 70, .6) + part("tilt", f'<path d="M{x+12} {y+12} L{x+108} {y-40} V{y+90} L{x+12} {y+100} Z" fill="#dff4ff" fill-opacity=".8" {O4}/>', "0% 100%")
            + f'<rect x="{x-10}" y="{y+196}" width="240" height="18" rx="6" fill="#fff" {O4}/>')

def toy_box(x, y, s=1, open_=True):
    lid = (f'<path d="M-90 -110 L-60 -200 H90 L90 -110 Z" fill="#2f9be1" {O}/>' if open_ else f'<rect x="-96" y="-130" width="192" height="30" rx="6" fill="#2f9be1" {O}/>')
    return (f'<g transform="translate({x} {y}) scale({s})">' + lid + '</g>' + (teddy(x, y - 130 * s, .35 * s) if open_ else "")
            + f'<g transform="translate({x} {y}) scale({s})"><rect x="-90" y="-110" width="180" height="110" rx="8" fill="#2f9be1" {O}/><path d="M-90 -60 H90" stroke="#ffd23f" stroke-width="10"/></g>')

def flybird(x, y, s, c, flip=False):
    return part("bob", birdie(x, y, s, c, "#fff", flip, fly=True))

P = {}
# cover: a big present between the two girls: open it, or keep it closed?
P["cover"] = svg("#f2e8ff", room("#f2e8ff", "#c9a77a", 470) + gift(300, 580, 1.6, "#ff5fa2", "#ffd23f") + mia(110, 590, .5, "excited", wave=True) + zoe(490, 590, .5, "happy", wave=True)
    + stars([(210, 220, .8), (400, 200, .7), (300, 130, .9)]))

# p3 I open the door. You close the door.
P["p3"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 470) + door(330, 470) + mia(220, 590, .5, "happy", wave=True) + zoe(470, 590, .5, "smile"))

# p4 I open the window. You close the window.
P["p4"] = svg("#e8f0ff", room("#e8f0ff", "#c9a77a", 470) + window_open(190, 110) + mia(140, 590, .5, "excited", wave=True) + zoe(470, 590, .5, "smile", wave=True))

# p5 I open the drawer. You close the drawer.
P["p5"] = svg("#ffe9f0", room("#ffe9f0", "#c9a77a", 470) + dresser(305, 560, .78, 1) + mia(95, 590, .48, "happy") + zoe(510, 590, .48, "smile"))

# p6 I open the box. You close the box.
P["p6"] = svg("#e9f7ef", room("#e9f7ef", "#c9a77a", 470) + mia(150, 590, .5, "excited") + toy_box(310, 570, .9) + zoe(470, 590, .5, "smile", wave=True))

# p7 I open the book. You close the book.
book = (f'<path d="M190 330 Q250 310 300 330 Q350 310 410 330 V430 Q350 410 300 430 Q250 410 190 430 Z" fill="#fff" {O}/><path d="M300 330 V430" stroke="{K}" stroke-width="5"/>'
        + "".join(f'<path d="M205 {350+i*16} H285 M315 {350+i*16} H395" stroke="#c8d4df" stroke-width="5"/>' for i in range(4)) + stars([(250, 300, .7), (350, 300, .6)]))
P["p7"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 470) + mia(120, 590, .52, "smile") + zoe(480, 590, .52, "happy") + table(300, 600, 360, 130, "#e8b468") + book)

# p8 Quick, quick! Close the cage!  The cage door is open and the birds fly out; the girls reach to shut it
birds = (flybird(150, 150, .5, "#ffd23f") + flybird(470, 120, .45, "#2f9be1", True) + flybird(380, 230, .4, "#ef4b3c") + flybird(230, 260, .4, "#3fbf7f", True))
P["p8"] = svg("#e8f0ff", room("#e8f0ff", "#c9a77a", 470) + birdcage(300, 430, 1.0, True) + birds
    + mia(130, 590, .5, "scared", wave="both") + zoe(480, 590, .5, "scared", wave="both"))

save("open-and-close", P)
