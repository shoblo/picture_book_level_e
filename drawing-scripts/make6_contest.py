"""The Contest — new pictures for Picture books 6th.
Andy (Sam from our roster) and Jay (Kai) eat watermelon at a park picnic table and hold a seed-spitting
contest: dashed arcs show each seed's flight past the bench and the tree, footprint steps count the
distance, a tally card keeps score, and the last two seeds land in the duck pond — a tie.
Moving parts: eyes blink, seeds bob, ducks drift on the pond, the tally twinkles, leaves sway."""
from b6lib import *

ANDY, JAY = "sam", "kai"

def melon(x, y, s=1, rot=0):
    seeds = "".join(f'<ellipse cx="{sx}" cy="{sy}" rx="4" ry="7" fill="{K}"/>' for sx, sy in ((-30, -20), (-10, -30), (10, -30), (30, -20), (0, -14)))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-60 0 A60 60 0 0 1 60 0 Z" fill="#ff5f6d" {O}/><path d="M-60 0 A60 60 0 0 1 60 0" fill="none" stroke="#3fbf7f" stroke-width="12"/>{seeds}</g>'

def picnic(x, y, w=380):
    return (f'<rect x="{x - w / 2}" y="{y - 150}" width="{w}" height="26" rx="6" fill="#c98a4b" {O}/><path d="M{x - w / 2 + 40} {y - 124} L{x - w / 2 + 10} {y} M{x + w / 2 - 40} {y - 124} L{x + w / 2 - 10} {y}" stroke="{K}" stroke-width="14"/>'
            f'<path d="M{x - w / 2 + 40} {y - 124} L{x - w / 2 + 10} {y} M{x + w / 2 - 40} {y - 124} L{x + w / 2 - 10} {y}" stroke="#c98a4b" stroke-width="7"/>')

def bench(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-110" y="-120" width="220" height="20" rx="6" fill="#c98a4b" {O4}/><rect x="-110" y="-90" width="220" height="20" rx="6" fill="#c98a4b" {O4}/>'
            f'<rect x="-120" y="-56" width="240" height="22" rx="6" fill="#c98a4b" {O4}/><path d="M-96 -34 V0 M96 -34 V0" stroke="{K}" stroke-width="10"/></g>')

def arc(x0, y0, x1, y1, h=120, c="#fff"):
    return f'<path d="M{x0} {y0} Q{(x0 + x1) / 2} {min(y0, y1) - h} {x1} {y1}" fill="none" stroke="{c}" stroke-width="6" stroke-dasharray="12 12"/>' + part("bob", f'<ellipse cx="{x1}" cy="{y1}" rx="6" ry="10" fill="{K}"/>')

def steps(x0, y, n, dx=48, c="#ffffff"):
    return "".join(f'<ellipse cx="{x0 + k * dx}" cy="{y + (k % 2) * 12}" rx="14" ry="8" fill="{c}" opacity=".85"/>' + text(x0 + k * dx, y - 14 + (k % 2) * 12, str(k + 1), 18, K) for k in range(n))

def tally(x, y, a, j, s=1):
    marks = lambda n: "".join(f'<path d="M{k * 12} 0 v30" stroke="{K}" stroke-width="5"/>' for k in range(n))
    return (f'<g transform="translate({x} {y}) scale({s}) rotate(-6)"><rect x="-90" y="-80" width="180" height="140" rx="8" fill="#fff" {O}/><path d="M0 -70 V50 M-80 -36 H80" stroke="{K}" stroke-width="4"/>'
            + text(-45, -46, "Jay", 26) + text(45, -46, "Andy", 26) + f'<g transform="translate(-60 -20)">{marks(j)}</g><g transform="translate(25 -20)">{marks(a)}</g></g>')

def park(gy=450):
    return yard("#dff3ff", gy)

def boys(xa, xj, y=590, s=.58, ea="happy", ej="happy", wa=False, wj=False):
    return person(ANDY, xa, y, s, expr=ea, wave=wa) + person(JAY, xj, y, s, expr=ej, wave=wj)

P = {}
# cover: Andy and Jay grin over big slices of watermelon
P["cover"] = svg("#ffe9ec", f'<rect width="600" height="600" fill="#ffe9ec"/>' + boys(170, 430, 600, .7, "smile", "smile")
    + melon(240, 400, 1.0, -10) + melon(360, 400, 1.0, 10) + part("bob", '<ellipse cx="300" cy="180" rx="7" ry="11" fill="#2b2118"/><ellipse cx="330" cy="140" rx="7" ry="11" fill="#2b2118"/>'))

# p3 let's have a contest: at the picnic table, watermelon slices and a bird watching
P["p3"] = svg("#dff3ff", park() + tree(520, 470, .8) + cut_below(boys(200, 400, 640, .6, "happy", "excited", True, False), 460, "picnic") + picnic(300, 600, 420)
    + melon(240, 452, .7) + melon(360, 452, .7) + A.bird(470, 560, .3, "#8a5a33", "#f2e2cc", "#6a4a2a", flip=True))

# p4 I can spit farthest!  The boys face off, Jay waving his arms
P["p4"] = svg("#dff3ff", park() + bench(440, 560, .9) + boys(140, 290, 590, .58, "excited", "mad", False, True) + bubble(220, 90, "Mine will go farther!", 28))

# p5 Andy's seed lands by the bench; Jay's flies past it
P["p5"] = svg("#e6f7d8", park() + bench(380, 560, .9) + boys(90, 180, 590, .52) + arc(110, 352, 290, 560, 100) + arc(200, 352, 520, 560, 200, "#ffd23f"))

# p6 four steps and five: footprints count off the distances
P["p6"] = svg("#e6f7d8", park() + steps(120, 470, 4) + steps(120, 540, 5, c="#ffe08a") + person(ANDY, 340, 470, .42) + person(JAY, 410, 540, .45, wave=True)
    + text(500, 470, "4", 50, "#2f9be1") + text(500, 550, "5", 50, "#ff8a1f"))

# p7 Jay is one step farther: he marks the tally card
P["p7"] = svg("#dff3ff", park() + tally(300, 220, 0, 1, 1.3) + boys(130, 470, 590, .58, "sad", "excited", False, True))

# p8 past the tree: Andy's seed flies past it; Jay's hits the trunk — tock!
P["p8"] = svg("#dff3ff", park() + tree(360, 480, .9) + boys(80, 170, 590, .5) + arc(130, 320, 540, 520, 220) + arc(210, 320, 345, 380, 80, "#ffd23f") + soundword(410, 300, "TOCK!", 30, "#fff", 6, "#ff8a1f"))

# p9 seven steps and six
P["p9"] = svg("#e6f7d8", park() + steps(60, 470, 7) + steps(60, 540, 6, c="#ffe08a") + text(540, 470, "7", 50, "#2f9be1") + text(540, 550, "6", 50, "#ff8a1f")
    + cut_below(boys(200, 400, 400, .4, "excited", "sad"), 440, "count"))

# p10 Andy is one step farther: the tally is one each
P["p10"] = svg("#dff3ff", park() + tally(300, 220, 1, 1, 1.3) + boys(130, 470, 590, .58, "excited", "sad", True, False))

# p11 we both won! Now break the tie: two seeds arc high toward the duck pond
P["p11"] = svg("#dff3ff", park() + f'<ellipse cx="470" cy="520" rx="170" ry="60" fill="#5ab8e6" {O}/>' + duck(470, 520, .6, True) + duck(540, 540, .35, True, baby=True)
    + boys(90, 190, 590, .52, "excited", "excited") + arc(140, 330, 430, 500, 220) + arc(230, 330, 500, 490, 240, "#ffd23f") + bubble(250, 80, "We both won!", 28))

# p12 oh no, now what?  Both seeds sank in the pond; ripples spread; the boys scratch their heads
P["p12"] = svg("#dff3ff", park() + f'<ellipse cx="300" cy="380" rx="230" ry="70" fill="#5ab8e6" {O}/>'
    + part("drift", "".join(f'<ellipse cx="{x}" cy="380" rx="{r}" ry="{r / 3:.0f}" fill="none" stroke="#fff" stroke-width="5"/>' for x, r in ((240, 30), (240, 55), (360, 30), (360, 55))))
    + duck(300, 370, .4, True) + boys(130, 470, 600, .58, "sorry", "sorry") + text(300, 110, "?", 80, "#7c4dff"))

save("the-contest", P)
