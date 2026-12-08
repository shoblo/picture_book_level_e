"""Dollars and Cents — new pictures for Picture books 5th.
Plain cartoon coins (no portraits) marked 1c, 5c, 10c, 25c and 50c, each beside a 100-square counting
board with that many squares covered, then a green one-dollar note that fills the whole board.  Leo shows how
easy a note is to carry; Zoe wobbles under a heap of pennies.  Each coin page has its own colour and corner.
Moving parts: coins twinkle, the piggy bank's eyes blink and tail wags, falling pennies bob, notes drift."""
from b5lib import *

def piggybank(x, y, s=1, c="#ff9fc0"):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            + part("wag", f'<path d="M-130 -60 q-30 -10 -24 -34 q14 -10 22 6" fill="none" stroke="{K}" stroke-width="6"/>', "100% 50%")
            + "".join(f'<rect x="{lx}" y="-40" width="34" height="44" rx="8" fill="{c}" {O}/>' for lx in (-90, -40, 30, 70))
            + f'<ellipse cx="0" cy="-90" rx="140" ry="100" fill="{c}" {O}/><path d="M-60 -170 L-40 -210 L-10 -180 Z" fill="{c}" {O4}/>'
            f'<ellipse cx="130" cy="-90" rx="34" ry="40" fill="#ff7aa2" {O}/><circle cx="124" cy="-100" r="7" fill="{K}"/><circle cx="138" cy="-80" r="7" fill="{K}"/>'
            + part("blink", f'<circle cx="70" cy="-130" r="10" fill="{K}"/>') + f'<rect x="-40" y="-192" width="70" height="12" rx="6" fill="{K}"/></g>')

def coinlabel(name, x, y, r):
    c, c2, v = COINS[name]
    return part("twinkle", coin(x, y, r, c, c2, f"{v}¢"))

def tag(x, y, word, c="#3f9f4a"):
    w = len(word) * 22 + 40
    return f'<rect x="{x - w / 2:.0f}" y="{y - 26}" width="{w}" height="44" rx="12" fill="{c}" {O4}/>' + text(x, y + 8, word, 30, "#fff")

def coinpage(bg, name, word, n, coin_at, r, grid_at, cell=30, extra=""):
    gx, gy = grid_at
    cx, cy = coin_at
    return svg(bg, hundred_grid(gx, gy, cell, n) + coinlabel(name, cx, cy, r) + tag(cx, cy + r + 46, word) + extra)

def sweat(x, y):
    return part("bob", "".join(f'<path d="M{x + dx} {y + dy} q8 14 0 20 q-8 -6 0 -20" fill="#7cc7ff" stroke="{K}" stroke-width="2.5"/>' for dx, dy in ((0, 0), (24, 18))))

def pennypile(x, y, s=1):
    c, c2, _ = COINS["penny"]
    pts = [(-90, 0), (-50, -8), (-10, 0), (30, -6), (70, 2), (-70, -34), (-30, -40), (10, -36), (50, -32), (-50, -68), (-10, -72), (30, -66), (-20, -100), (14, -98)]
    return f'<g transform="translate({x} {y}) scale({s})">' + "".join(coin(px, py, 26, c, c2) for px, py in pts) + '</g>'

P = {}
# cover: a piggy bank with coins and a note flying in
P["cover"] = svg("#e3f6dc", piggybank(280, 520, 1.3) + part("bob", coin(110, 150, 40, *COINS["quarter"][:2], "25¢") + coin(470, 130, 30, *COINS["penny"][:2], "1¢"))
    + part("drift", bill(300, 130, 200, -10)) + coinlabel("dime", 520, 280, 26) + coinlabel("nickel", 80, 300, 34))

# p3 How many cents is a penny? A penny is one cent.  Penny top-left, board bottom-right with one square covered
P["p3"] = coinpage("#fff1d6", "penny", "penny", 1, (130, 140), 74, (250, 250))
# p4 How many cents is a nickel? A nickel is five cents.  Nickel top-right, board bottom-left, five covered; a piggy bank peeks in
P["p4"] = coinpage("#e8f0ff", "nickel", "nickel", 5, (460, 140), 80, (30, 250), 30, piggybank(470, 580, .55))
# p5 How many cents is a dime? A dime is ten cents.  A small dime held up by Sam beside the board
P["p5"] = coinpage("#ffe9f0", "dime", "dime", 10, (470, 120), 58, (40, 220), 30, kid("sam", 470, 600, .44, wave=True))
# p6 How many cents is a quarter? A quarter is twenty-five cents.  Quarter centred above, board below
P["p6"] = coinpage("#eaf7ff", "quarter", "quarter", 25, (300, 105), 76, (150, 265), 30)
# p7 How many cents is a half dollar? A half dollar is fifty cents.  A big half dollar on the left, half the board covered
P["p7"] = coinpage("#fff7d6", "half", "half dollar", 50, (150, 180), 100, (320, 240), 26)
# p8 How many cents is a dollar? A dollar is one hundred cents.  The note above a board covered with 100 pennies
P["p8"] = svg("#e3f6dc", part("drift", bill(300, 105, 260, -4)) + hundred_grid(150, 250, 30, 100) + tag(300, 215, "dollar"))

# p9 A dollar bill is easy to carry.  Leo skips along holding one light note up high
P["p9"] = svg("#dff3ff", yard("#dff3ff", 470, "#8bd46a") + person("leo", 260, 590, .82, wave=True)
    + f'<g transform="translate(260 590) scale(.82)">' + part("drift", bill(128, -540, 150, 12)) + '</g>' + tree(500, 480, .7))

# p10 One hundred pennies are hard to carry!  Zoe wobbles under a tall heap of pennies, some falling to the ground
P["p10"] = svg("#ffe9c9", room("#ffe9c9", "#c9a77a", 480) + person("zoe", 280, 590, .76, expr="scared", over=pennypile(0, -250, 1.3)) + sweat(380, 160)
    + part("bob", coin(120, 540, 24, *COINS["penny"][:2]) + coin(440, 560, 24, *COINS["penny"][:2]) + coin(500, 520, 24, *COINS["penny"][:2])))

save("dollars-and-cents", P)
