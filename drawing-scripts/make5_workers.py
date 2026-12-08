"""Workers — new pictures for Picture books 5th.
Follows wheat from the field to the dinner table: the farmer (Grandpa in a straw hat) on his tractor, the trucker
(the teacher in a cap) driving the grain, the miller (Aunt in a hard hat) at the mill, the baker (Ben in a chef's hat)
with his loaves, the grocer (Uncle in an apron) selling bread to Dad, and Dad cooking dinner for the family.
The tractor, truck, mill and loaves are drawn in this script.
Moving parts: wheels spin, wheat sways (tilt), steam and flour dust drift, eyes blink, the sun's rays spin."""
from b5lib import *

def wheat(x, y, s=1):
    ears = "".join(f'<ellipse cx="{dx * 10}" cy="{-90 - k * 14}" rx="7" ry="11" fill="#f2c46a" {O4} transform="rotate({dx * 25} {dx * 10} {-90 - k * 14})"/>' for k in range(4) for dx in (-1, 1))
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-140" stroke="#c99a3a" stroke-width="6"/>{ears}<ellipse cx="0" cy="-150" rx="6" ry="12" fill="#f2c46a" {O4}/></g>'

def field(y=400, n=12, s=.8):
    return part("tilt", "".join(wheat(30 + k * 50, y + (k % 2) * 30, s) for k in range(n)), "50% 100%")

def tractor(x, y, s=1, c="#ef4b3c", driver=""):
    wheel = lambda cx, cy, r: part("spin", f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#3d3d3d" {O}/><circle cx="{cx}" cy="{cy}" r="{r * .45:.0f}" fill="#c9ced6" {O4}/>' + "".join(f'<path d="M{cx} {cy - r} v{r * .3:.0f}" stroke="#666" stroke-width="6" transform="rotate({a} {cx} {cy})"/>' for a in range(0, 360, 45)))
    return (f'<g transform="translate({x} {y}) scale({s})">{driver}<rect x="-60" y="-230" width="110" height="20" rx="8" fill="{c}" {O4}/><path d="M-50 -210 V-120 M40 -210 V-120" stroke="{K}" stroke-width="8"/>'
            f'<rect x="-90" y="-130" width="260" height="80" rx="16" fill="{c}" {O}/><rect x="80" y="-170" width="16" height="50" fill="#555" {O4}/>' + wheel(-50, -50, 70) + wheel(130, -30, 40) + '</g>')

def graintruck(x, y, s=1, driver=""):
    wheel = lambda cx: part("spin", f'<circle cx="{cx}" cy="-30" r="38" fill="#3d3d3d" {O}/><circle cx="{cx}" cy="-30" r="16" fill="#c9ced6" {O4}/>')
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-260" y="-260" width="300" height="210" rx="10" fill="#a8743f" {O}/>' + "".join(f'<path d="M{px} -260 V-50" stroke="#7a5020" stroke-width="6"/>' for px in (-190, -110, -30))
            + f'<path d="M50 -50 V-170 Q50 -190 70 -190 H150 L200 -120 V-50 Z" fill="#ffd23f" {O}/><path d="M80 -170 H140 L176 -124 H80 Z" fill="#cfeaff" {O4}/>{driver}'
            + wheel(-200) + wheel(-110) + wheel(140) + '</g>')

def loaf(x, y, s=1, c="#d99a52"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 0 Q-80 -70 0 -70 Q80 -70 70 0 Z" fill="{c}" {O}/>'
            + "".join(f'<path d="M{sx} -54 q12 10 20 -4" fill="none" stroke="#a8682a" stroke-width="5"/>' for sx in (-40, -10, 20)) + '</g>')

def sack(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 0 Q-60 -90 -30 -110 L-20 -130 H20 L30 -110 Q60 -90 50 0 Z" fill="#f3ead8" {O}/>'
            f'<path d="M-24 -116 H24" stroke="{K}" stroke-width="6"/>' + wheat(0, -10, .45) + '</g>')

def mill(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-90 -340 H90 L30 -240 H-30 Z" fill="#7fb0d8" {O}/><rect x="-60" y="-240" width="120" height="140" rx="10" fill="#5a8fc0" {O}/>'
            + part("spin", f'<circle cx="0" cy="-170" r="34" fill="#c9ced6" {O}/><path d="M-34 -170 H34 M0 -204 V-136" stroke="{K}" stroke-width="6"/>')
            + f'<rect x="-30" y="-100" width="60" height="40" fill="#5a8fc0" {O4}/><rect x="-70" y="-60" width="140" height="60" rx="8" fill="#9aa8b8" {O}/>'
            + part("drift", "".join(f'<circle cx="{dx}" cy="{dy}" r="6" fill="#fff"/>' for dx, dy in ((-10, -80), (10, -70), (0, -60)))) + '</g>')

P = {}
# cover: Grandpa drives a red tractor through the golden wheat
P["cover"] = svg("#cfeaff", sun(500, 80, 40) + hills(330, "#c8e07a", "#a9d46a") + field(400, 12, .7) + tractor(300, 560, 1.0, driver=bust("grandpa", -5, -168, .3, hat=strawhat())) + field(600, 12, .6))

# p3 There are many kinds of workers. Workers do many kinds of work.  Four little panels: farmer, trucker, baker, grocer
def panel(px, py, bg, inner, cid):
    return (f'<clipPath id="{cid}"><rect x="{px}" y="{py}" width="270" height="270" rx="24"/></clipPath><g clip-path="url(#{cid})"><rect x="{px}" y="{py}" width="270" height="270" fill="{bg}"/>{inner}</g>'
            f'<rect x="{px}" y="{py}" width="270" height="270" rx="24" fill="none" {O}/>')
P["p3"] = svg("#fff4d6", f'<rect width="600" height="600" fill="#fff4d6"/>'
    + panel(20, 20, "#e6f6c8", field(270, 6, .5) + person("grandpa", 150, 300, .38, hat=strawhat()), "w1")
    + panel(310, 20, "#cfeaff", f'<rect x="310" y="230" width="270" height="60" fill="#7d8794"/>' + graintruck(470, 270, .45), "w2")
    + panel(20, 310, "#ffe9cc", person("ben", 150, 600, .38, hat=chefhat()) + loaf(90, 540, .5) + loaf(225, 545, .5), "w3")
    + panel(310, 310, "#e8fbf0", person("uncle", 440, 600, .38, over=apron("#3fbf7f")) + loaf(530, 520, .4), "w4"))

# p4 This farmer is a worker. He farms wheat for bread.  Grandpa stands in the wheat holding a sheaf, the tractor behind
P["p4"] = svg("#d6efff", sun(90, 80, 36) + hills(300, "#c8e07a", "#a9d46a") + tractor(430, 430, .6) + field(470, 12, .9)
    + person("grandpa", 220, 600, .5, hat=strawhat(), over=f'<g transform="translate(92 -226)">' + wheat(0, 40, .9) + wheat(14, 40, .9) + '</g>') + field(640, 12, .7))

# p5 This trucker is a worker. She trucks wheat to the mill.  A big grain truck rolls along the road, the trucker waving from the cab
P["p5"] = svg("#cfeaff", smallcloud(120, 80) + hills(330, "#9fdc6a", "#7fc35a") + road(470, "#7d8794", "#ffd23f", 130)
    + graintruck(360, 520, .95, f'<clipPath id="cab"><path d="M80 -170 H140 L176 -124 H80 Z"/></clipPath><g clip-path="url(#cab)">' + bust("teacher", 116, -140, .24, hat=f'<path d="M-104 -24 Q-104 -126 0 -126 Q104 -126 104 -24 Z" fill="#ef4b3c" {O}/><path d="M100 -34 Q150 -40 170 -22 Q130 -10 96 -18 Z" fill="#ef4b3c" {O4}/>') + '</g>'))

# p6 This miller is a worker. She grinds wheat into flour.  Aunt in a hard hat works the mill; sacks of flour pile up
P["p6"] = svg("#e9eef6", f'<rect width="600" height="600" fill="#e9eef6"/><rect y="480" width="600" height="120" fill="#8a9bb0"/><path d="M0 480 H600" stroke="{K}" stroke-width="5"/>'
    + mill(330, 520, 1.0) + sack(500, 560, .8) + sack(560, 540, .6) + person("aunt", 130, 590, .5, hat=hardhat()))

# p7 This baker is a worker. He uses flour to bake bread.  Ben kneads dough at the counter; fresh loaves and the oven behind
P["p7"] = svg("#fff0e0", f'<rect width="600" height="600" fill="#fff0e0"/><rect x="380" y="90" width="190" height="200" rx="14" fill="#7d8794" {O}/><rect x="405" y="140" width="140" height="110" rx="10" fill="#ffb347" {O4}/>'
    + loaf(475, 240, .6) + person("ben", 250, 600, .62, hat=chefhat()) + f'<rect x="-10" y="440" width="620" height="170" fill="#c98a4b" {O}/><rect x="-10" y="426" width="620" height="22" rx="6" fill="#e8b468" {O}/>'
    + blob([(250, 424, 32), (285, 418, 28), (220, 428, 24)], "#fff3c8", K, 5) + loaf(80, 426, .7) + loaf(500, 426, .7, "#c98a4b")
    + part("drift", "".join(f'<circle cx="{dx}" cy="{dy}" r="5" fill="#fff"/>' for dx, dy in ((180, 380), (330, 370), (260, 350)))))

# p8 This grocer is a worker. He sells bread to the dad.  Uncle hands a loaf over the shop counter to Dad with his basket
P["p8"] = svg("#fffbe0", f'<rect width="600" height="600" fill="#fffbe0"/>' + "".join(f'<rect x="20" y="{sy}" width="560" height="14" fill="#c98a4b" {O4}/>' for sy in (150, 270))
    + "".join(loaf(lx, 150, .4, c) for lx, c in ((80, "#d99a52"), (180, "#c98a4b"), (280, "#d99a52"), (380, "#c98a4b"))) + "".join(apple(ax, 252, 18, "#e53935") for ax in range(80, 260, 40))
    + person("uncle", 160, 600, .5, over=apron("#3fbf7f")) + f'<rect x="-10" y="490" width="380" height="120" fill="#7cc7ff" {O}/>' + loaf(300, 490, .6)
    + person("dad", 470, 600, .5, over=f'<rect x="-150" y="-260" width="110" height="70" rx="10" fill="#c98a4b" {O}/>'))

# p9 This dad is a worker. He makes dinner for his family.  Dad carries a pot of soup to the table where Mom, Mia and Leo wait
P["p9"] = svg("#e8f4e0", f'<rect width="600" height="600" fill="#e8f4e0"/><circle cx="520" cy="90" r="40" fill="#fff" {O}/><path d="M520 90 V64 M520 90 H540" stroke="{K}" stroke-width="5"/>'
    + cut_below(bust("mom", 380, 300, .55), 440, "mom9") + cut_below(bust("mia", 510, 340, .45), 440, "mia9") + cut_below(bust("leo", 250, 340, .45), 440, "leo9")
    + table(370, 600, 460, 160, "#e8b468", "#ffffff") + plate(250, 432, 46) + plate(380, 432, 46) + plate(510, 432, 46)
    + person("dad", 70, 600, .5, over=f'<g transform="translate(92 -226)">{pot(30, 30, 1.2)}</g>'))

# p10 What kinds of workers do you know? What kinds of work do they do?  All six workers in a row, waving
P["p10"] = svg("#ffe9cc", f'<rect width="600" height="600" fill="#ffe9cc"/>' + part("twinkle", stars([(80, 80, .9), (520, 90, .8), (300, 60, 1)]))
    + person("ben", 60, 590, .48, hat=chefhat(), wave=True) + person("aunt", 156, 590, .46, hat=hardhat()) + person("grandpa", 252, 590, .5, hat=strawhat(), wave=True)
    + person("teacher", 348, 590, .46, wave=True) + person("uncle", 444, 590, .48, over=apron("#3fbf7f")) + person("dad", 540, 590, .48))

save("workers", P)
