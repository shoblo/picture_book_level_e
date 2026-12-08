"""Sky High! — new pictures for Picture books 5th.
A log balanced on a rock makes a jungle see-saw.  One little monkey (pink bow) climbs on the bumpy end, more
monkeys pile onto the mossy end and the bumpy end, the ends go up and down, and then a big gorilla jumps on
and sends every monkey sky high.  The see-saw angle is worked out from who is sitting on which end.
Moving parts: eyes blink, tails wag, leaves tilt, stars twinkle; flying monkeys bob."""
from b5lib import *

MONKEYS = ("#a8643a", "#c98a4b", "#8a5a33", "#b9773f", "#d99a52", "#9a6235", "#c0703a", "#7a4f2a")

PIVOT = (300, 470)
HALF = 250

def seesaw(angle, monkeys_left=(), monkeys_right=(), s=.42, extra_right=""):
    """the log on its rock tilted by angle (degrees, + = right end down); monkeys sit along each end"""
    px, py = PIVOT
    rock_ = f'<path d="M{px - 90} {py + 120} Q{px - 70} {py - 10} {px} {py - 20} Q{px + 70} {py - 10} {px + 90} {py + 120} Z" fill="#c9c0b6" {O}/>'
    bumps = "".join(f'<circle cx="{bx}" cy="-24" r="16" fill="#7a4f2a" {O4}/>' for bx in range(40, HALF, 36))
    moss = "".join(f'<circle cx="{-bx}" cy="-28" r="18" fill="#6cc04a" {O4}/>' for bx in range(40, HALF, 34))
    log = (f'<rect x="{-HALF}" y="-30" width="{2 * HALF}" height="56" rx="26" fill="#a0683a" {O}/>' + bumps + moss
           + f'<ellipse cx="{HALF - 4}" cy="-2" rx="16" ry="28" fill="#d9a86a" {O4}/>')
    gap = 130 * s                       # monkeys sit closer together when they are drawn smaller
    seat = lambda side, k: (side * (HALF - 50 - k * gap), -26)
    ms = "".join(monkey(*seat(-1, k), s, c, bow) for k, (c, bow) in enumerate(monkeys_left)) + "".join(monkey(*seat(1, k), s, c, bow, flip=True) for k, (c, bow) in enumerate(monkeys_right))
    return rock_ + f'<g transform="translate({px} {py}) rotate({angle})">{log}{ms}{extra_right}</g>'

def jungle(bg="#e6f28a"):
    vines = "".join(f'<path d="M{vx} 0 Q{vx + 30} 120 {vx - 10} 240" fill="none" stroke="#3f9f3a" stroke-width="7"/>' + "".join(f'<ellipse cx="{vx + 10}" cy="{ly}" rx="16" ry="8" fill="#6cc04a" {O4}/>' for ly in (80, 160, 220)) for vx in (60, 200, 420, 540))
    leaves = "".join(f'<ellipse cx="{lx}" cy="{ly}" rx="70" ry="30" fill="#4fb34a" {O4} transform="rotate({r} {lx} {ly})"/>' for lx, ly, r in ((20, 20, 20), (140, -10, -10), (330, 10, 15), (480, -6, -20), (590, 30, 30)))
    return f'<rect width="600" height="600" fill="{bg}"/>' + part("tilt", vines, "50% 0%") + leaves + f'<rect y="540" width="600" height="60" fill="#6cc04a"/><path d="M0 540 H600" stroke="{K}" stroke-width="6"/>'

LITTLE = ("#d99a52", "#ff5fa2")
def crew(n, start=0):
    return tuple((MONKEYS[(start + k) % len(MONKEYS)], None) for k in range(n))

P = {}
# cover: monkeys fly up off the see-saw as the gorilla lands
P["cover"] = svg("#ffd27a", jungle("#ffd27a") + seesaw(14, (), (), .42) + gorilla(470, 470, .45, arms="up")
    + part("bob", monkey(140, 220, .5, LITTLE[0], LITTLE[1], "up") + monkey(260, 140, .45, MONKEYS[0], arms="up") + monkey(380, 200, .42, MONKEYS[2], arms="up", flip=True)))

# p3 One little monkey finds a log. She climbs onto the bumpy end.  The little monkey with the pink bow on the bumpy end
P["p3"] = svg("#d8f2ff", jungle("#d8f2ff") + seesaw(12, (), (LITTLE,), .5))

# p4 The mossy end goes up.  She sits low; the mossy end points at the sky
P["p4"] = svg("#c9ecf2", jungle("#c9ecf2") + seesaw(20, (), (LITTLE,), .5) + stars([(110, 200, 1.2)]))

# p5 Two monkeys climb on the mossy end.  Two monkeys clamber up the high mossy end
P["p5"] = svg("#e6f28a", jungle() + seesaw(16, crew(2), (LITTLE,), .44))

# p6 The bumpy end goes up.  Now two on the mossy end are down, and the little monkey rides up
P["p6"] = svg("#d9f0b0", jungle("#d9f0b0") + seesaw(-16, crew(2), (LITTLE,), .44))

# p7 Three monkeys climb on the bumpy end. The mossy end goes up.
P["p7"] = svg("#f2ecb0", jungle("#f2ecb0") + seesaw(14, crew(2), (LITTLE,) + crew(3, 2), .4))

# p8 Two monkeys climb on the mossy end.
P["p8"] = svg("#e6f28a", jungle() + seesaw(8, crew(4, 5), (LITTLE,) + crew(3, 2), .36))

# p9 Both ends are up.  Four and four: the log balances level
P["p9"] = svg("#d8f2c9", jungle("#d8f2c9") + seesaw(0, crew(4, 5), (LITTLE,) + crew(3, 2), .36) + stars([(300, 120, 1.4)]))

# p10 All the monkeys climb on the mossy end. The bumpy end goes up.  Everyone piles left; a gorilla watches
P["p10"] = svg("#ffd27a", jungle("#ffd27a") + seesaw(-18, (LITTLE,) + crew(5, 1), (), .3)
    + gorilla(500, 590, .55, flip=True))

# p11 A big gorilla jumps on the bumpy end.  The gorilla leaps high, about to land on the raised end
P["p11"] = svg("#ffb84d", jungle("#ffb84d") + seesaw(-18, (LITTLE,) + crew(5, 1), (), .3) + gorilla(450, 330, .5, arms="up") + part("twinkle", f'<path d="M520 120 l20 -20 M540 160 l30 -6 M380 120 l-20 -20" stroke="{K}" stroke-width="7"/>'))

# p12 All the monkeys go sky high!  Monkeys tumble through the sky; the gorilla grins on the log
P["p12"] = svg("#ffd27a", jungle("#ffd27a") + seesaw(18, (), (), .36) + gorilla(470, 470, .4, arms="wide")
    + part("bob", "".join(monkey(mx, my, .4, MONKEYS[k], (LITTLE[1] if k == 0 else None), "up", k % 2 == 1) for k, (mx, my) in enumerate(((100, 200), (200, 120), (320, 180), (240, 300), (90, 380), (380, 90))))))

save("sky-high", P)
