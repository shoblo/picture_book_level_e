"""Paint It Purple — new pictures for Picture books 3rd.
Theo (a new boy with a cap) loves purple paint and paints everything in the back garden: the tyre swing,
the fence, the hose, his own shoes, the grass, the shed door ... and finally Mum, who is not pleased.
Moving parts: the brush sways, drips drift, eyes blink, the swing swings, splats twinkle."""
import common, math
from b3lib import *
import kids as KD, make_family as MF

THEO = KD.P(style="cap", cap="#ffd23f", hair="#5a2f1b", shirt="#3fbf7f")
TSK = "#f3cfa8"
PUR, PUR2 = "#8e44d8", "#b98aea"

def brush(x, y, rot=0, s=1):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-8" y="0" width="16" height="90" rx="6" fill="#c98a4b" {O4}/>'
            f'<rect x="-14" y="-14" width="28" height="20" fill="#c9d1d9" {O4}/><path d="M-16 -14 Q-18 -50 0 -60 Q18 -50 16 -14 Z" fill="{PUR}" {O4}/></g>')

def can(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 0 V-80 H50 V0 Q0 14 -50 0 Z" fill="#c9d1d9" {O}/><ellipse cx="0" cy="-80" rx="50" ry="14" fill="{PUR}" {O}/>'
            f'<path d="M-30 -60 q6 20 0 36" stroke="{PUR}" stroke-width="10"/><rect x="-36" y="-50" width="72" height="30" rx="6" fill="{PUR2}"/></g>')

def splats(pts):
    return part("twinkle", "".join(f'<path transform="translate({x} {y}) scale({s})" d="M0 -20 q14 -6 18 8 q14 6 4 18 q-2 16 -18 10 q-14 6 -18 -8 q-12 -10 2 -18 q2 -12 12 -10 Z" fill="{PUR}"/>' for x, y, s in pts))

def theo(expr="happy", x=180, y=330, s=.6, brush_at=True):
    arm = KD.arm("M150 230 Q230 160 230 60", THEO["shirt"], 230, 50, TSK)
    b = part("wag", arm + brush(230, 40, 30), "0% 100%") if brush_at else ""
    return KD.kid(THEO, TSK, expr, x, y, s, arms=b)

def garden(bg="#e8f7ff", gy=430):
    return f'<rect width="600" height="600" fill="{bg}"/>' + cloud(110, 80, .8) + cloud(480, 60, .7) + f'<path d="M-10 {gy} Q300 {gy-30} 610 {gy} V610 H-10 Z" fill="#8bd46a" {O}/>'

def fence(y=430, painted=0):
    out = f'<rect x="-10" y="{y-90}" width="620" height="16" fill="#fff8ee" {O4}/>'
    for i, x in enumerate(range(0, 600, 60)):
        c = PUR2 if i < painted else "#fff8ee"
        out += f'<path d="M{x} {y} V{y-120} L{x+16} {y-136} L{x+32} {y-120} V{y} Z" fill="{c}" {O4}/>'
    return out

P = {}
# cover: Theo with his brush, purple splats everywhere
P["cover"] = svg("#f3ecff", garden("#f3ecff") + fence(430, 5) + can(470, 560, 1.1) + theo("excited", 220, 360, .62) + splats(((90, 520, 1.2), (380, 580, .8), (540, 470, 1.0))))

# p3 I like purple paint: three tins on the table
P["p3"] = svg("#e8f7ff", garden() + f'<rect x="240" y="440" width="340" height="30" rx="8" fill="#c98a4b" {O}/>'
    + can(320, 440, .9) + can(420, 440, 1.0) + can(520, 440, .8) + theo("happy", 160, 360, .62) + splats(((300, 520, .6),)))

# p4 I paint my swing purple: a swing hanging from a branch, half purple
seat = f'<rect x="-90" y="0" width="180" height="26" rx="8" fill="url(#half)" {O}/>'
swing = part("tilt", f'<g transform="translate(400 380)"><path d="M-80 0 V-300 M80 0 V-300" stroke="{K}" stroke-width="6"/>{seat}</g>', "50% 0%")
P["p4"] = svg("#e8f7ff", garden() + f'<path d="M200 70 H610" stroke="{K}" stroke-width="40"/><path d="M200 70 H610" stroke="#8a5a33" stroke-width="26"/>' + swing
    + theo("happy", 170, 360, .6) + splats(((420, 470, .7),)),
    defs=f'<linearGradient id="half"><stop offset=".55" stop-color="{PUR}"/><stop offset=".55" stop-color="#c98a4b"/></linearGradient>')

# p5 I paint the fence purple
P["p5"] = svg("#e8f7ff", garden() + fence(450, 6) + theo("excited", 400, 380, .6) + can(130, 570, .9) + splats(((260, 560, .7), (60, 480, .5))))

# p6 I paint the hose purple
hose = (f'<path d="M80 520 Q80 440 200 440 Q320 440 320 520 Q320 590 200 590 Q100 590 110 520" fill="none" stroke="{K}" stroke-width="30"/>'
        f'<path d="M80 520 Q80 440 200 440 Q320 440 320 520" fill="none" stroke="{PUR}" stroke-width="18"/><path d="M320 520 Q320 590 200 590 Q100 590 110 520" fill="none" stroke="#3fbf7f" stroke-width="18"/>'
        f'<path d="M80 520 L40 520" stroke="{K}" stroke-width="30"/><rect x="0" y="505" width="40" height="30" rx="6" fill="#ffd23f" {O4}/>')
P["p6"] = svg("#e8f7ff", garden() + f'<rect x="-10" y="120" width="200" height="320" fill="#ffd08a" {O}/><rect x="40" y="180" width="100" height="80" fill="#cfeaff" {O4}/>'
    + hose + theo("happy", 440, 380, .6))

# p7 I paint my shoes purple: big purple sneakers
P["p7"] = svg("#f3ecff", garden("#f3ecff") + theo("excited", 300, 300, .6, False)
    + sneaker(230, 560, 1.6, PUR, -6) + sneaker(380, 570, 1.6, PUR, 6) + brush(500, 500, 40, 1.2) + splats(((150, 600, .8), (460, 580, .6))))

# p8 I paint the grass purple: a big purple patch on the lawn
P["p8"] = svg("#e8f7ff", garden("#e8f7ff", 380) + f'<path d="M60 500 Q100 420 260 440 Q420 430 520 500 Q560 580 300 590 Q60 590 60 500 Z" fill="{PUR}" {O}/>'
    + "".join(f'<path d="M{x} {y} l-6 -22 M{x} {y} l0 -26 M{x} {y} l6 -22" stroke="#5a2a8a" stroke-width="5"/>' for x, y in ((140, 520), (240, 500), (360, 540), (450, 510)))
    + theo("happy", 420, 330, .5) + can(120, 420, .7))

# p9 I paint the door purple: the garden shed door, dripping
P["p9"] = svg("#e8f7ff", garden() + f'<path d="M120 460 V200 L300 110 L480 200 V460 Z" fill="#c98a4b" {O}/>' + f'<rect x="230" y="250" width="140" height="210" rx="6" fill="{PUR}" {O}/><circle cx="350" cy="360" r="10" fill="#ffd23f" {O4}/>'
    + part("drift", "".join(f'<path d="M{x} 460 v{h}" stroke="{PUR}" stroke-width="10"/>' for x, h in ((250, 24), (300, 40), (340, 18))))
    + theo("happy", 450, 410, .45) + can(130, 570, .8))

# p10 I paint my mom purple: Mum has purple spots and is not pleased
mum = MF.PEOPLE["mom"]
spots = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PUR}"/>' for x, y, r in ((-60, 30, 14), (40, -50, 12), (70, 40, 10), (-30, 180, 26), (60, 250, 30)))
P["p10"] = svg("#e8f7ff", garden() + KD.kid(mum, "#d9a066", "mad", 400, 300, .7, over=spots) + theo("sorry", 160, 380, .55)
    + splats(((300, 560, .9),)) + can(545, 590, .5))

save("paint-it-purple", P)
