"""Animal Tongues — new pictures for Picture books 5th.
Each animal shows its tongue at work: an anteater in an ant hill, a lizard tasting the air, a giraffe
pulling leaves, a turtle wiggling its worm-like tongue at a fish, a frog snapping a fly, a cat washing
with its brush tongue, and Mia and her puppy poking their tongues out.
Moving parts: eyes blink, tongues bob/tilt, tails wag, ants and flies drift, leaves sway, stars twinkle."""
from b5lib import *

PINK, PINK2 = "#ff7aa2", "#e0507d"

def tongue(d, c=PINK, w=14):
    return f'<path d="{d}" fill="none" stroke="{K}" stroke-width="{w + 10}"/><path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"/>'

def eye(x, y, r=12):
    return part("blink", f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" {O4}/><circle cx="{x + r * .2:.0f}" cy="{y}" r="{r * .55:.0f}" fill="{K}"/><circle cx="{x + r * .35:.0f}" cy="{y - r * .3:.0f}" r="{r * .2:.0f}" fill="#fff"/>')

def anteater(x, y, s=1, lick=True):
    """side view facing right, feet at y; the tongue reaches down-right to (x+250, y+20)*s"""
    c, c2 = "#9b8b7a", "#6e6052"
    t = (part("wag", f'<path d="M-90 -110 Q-230 -230 -250 -90 Q-200 -40 -110 -60 Z" fill="{c2}" {O}/><path d="M-200 -150 q30 30 70 30 M-220 -110 q40 20 90 10" fill="none" stroke="{K}" stroke-width="4" opacity=".5"/>', "100% 80%")
         + "".join(f'<rect x="{lx}" y="-80" width="34" height="80" rx="14" fill="{c2}" {O}/><path d="M{lx - 4} -2 h42" stroke="{K}" stroke-width="6"/>' for lx in (-80, -30, 50, 96))
         + f'<ellipse cx="0" cy="-110" rx="140" ry="74" fill="{c}" {O}/>'
         + f'<path d="M30 -176 Q-20 -120 40 -60 L80 -64 Q40 -120 76 -170 Z" fill="{K}"/><path d="M76 -170 Q40 -120 80 -64 L96 -70 Q60 -120 92 -164 Z" fill="#fff4e0"/>'
         + f'<path d="M100 -160 Q160 -170 190 -130 L290 -86 Q300 -76 288 -72 L180 -88 Q120 -80 100 -100 Z" fill="{c}" {O}/>'
         + f'<path d="M128 -170 l-6 -26 l22 14" fill="{c}" {O4}/>' + eye(160, -136, 10))
    if lick:
        t += part("bob", tongue("M290 -78 Q330 -40 300 0 Q290 20 320 30", PINK, 7))
    return f'<g transform="translate({x} {y}) scale({s})">{t}</g>'

def anthill(x, y, s=1):
    ants = "".join(f'<g transform="translate({ax} {ay})"><ellipse cx="0" cy="0" rx="7" ry="5" fill="{K}"/><circle cx="9" cy="-1" r="5" fill="{K}"/><circle cx="-9" cy="0" r="5" fill="{K}"/></g>'
                   for ax, ay in ((-60, -10), (-30, -40), (10, -70), (40, -30), (70, -8)))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-110 0 Q-60 -110 0 -110 Q60 -110 110 0 Z" fill="#c9783a" {O}/>'
            f'<ellipse cx="0" cy="-104" rx="18" ry="8" fill="{K}"/>' + part("drift", ants) + '</g>')

def lizard(x, y, s=1):
    """a green lizard lying along a rock, facing right; forked blue tongue at the front"""
    c, c2 = "#5cbf4a", "#3f8f3a"
    spots = "".join(f'<circle cx="{sx}" cy="{sy}" r="9" fill="#ff9f1c" {O4}/>' for sx, sy in ((-120, -36), (-70, -48), (-20, -46), (30, -50), (-170, -24)))
    g = (part("wag", f'<path d="M-170 -30 Q-260 -20 -300 30 Q-310 40 -296 40 Q-250 0 -170 -6 Z" fill="{c}" {O}/>', "100% 50%")
         + "".join(f'<path d="M{lx} -16 l-20 30 l-14 2 M{lx - 20} 14 l8 6 M{lx - 20} 14 l-2 8" fill="none" stroke="{K}" stroke-width="16"/><path d="M{lx} -16 l-20 30" stroke="{c2}" stroke-width="8"/>' for lx in (-110, 40))
         + f'<path d="M-180 -30 Q-120 -80 20 -70 Q90 -64 110 -40 Q90 -4 20 -4 Q-100 0 -180 -6 Z" fill="{c}" {O}/>' + spots
         + f'<path d="M90 -60 Q150 -76 190 -46 Q196 -30 186 -22 Q150 -12 92 -16 Z" fill="{c}" {O}/>' + eye(140, -50, 11)
         + f'<path d="M168 -28 h20" stroke="{K}" stroke-width="4"/>'
         + part("bob", tongue("M188 -26 L232 -30 M232 -30 l18 -14 M232 -30 l20 6", "#5a6fd8", 6)))
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'

def giraffe(x, y, s=1, tongue_out=True):
    """side view facing right, feet at y, head top near y-560*s at x+170*s"""
    c, sp = "#f2c46a", "#c9783a"
    legs = "".join(f'<rect x="{lx}" y="-230" width="26" height="230" rx="10" fill="{c}" {O}/><rect x="{lx - 2}" y="-22" width="30" height="22" rx="6" fill="{K}"/>' for lx in (-110, -70, 60, 96))
    spots = "".join(f'<path d="M{px} {py} l18 -6 l12 12 l-6 16 l-20 2 Z" fill="{sp}"/>' for px, py in ((-80, -300), (-30, -320), (20, -296), (-60, -260), (40, -260), (90, -300), (140, -400), (150, -460), (126, -340)))
    g = (legs + part("wag", f'<path d="M-140 -290 Q-170 -250 -168 -200" fill="none" stroke="{K}" stroke-width="10"/><circle cx="-168" cy="-196" r="12" fill="{K}"/>', "100% 0%")
         + f'<path d="M-140 -330 Q0 -360 130 -330 Q150 -250 120 -230 Q0 -214 -120 -230 Q-150 -260 -140 -330 Z" fill="{c}" {O}/>'
         + f'<path d="M80 -330 L150 -500 Q170 -520 196 -500 L170 -300 Z" fill="{c}" {O}/>' + spots
         + f'<path d="M100 -480 Q100 -420 120 -330" fill="none" stroke="{sp}" stroke-width="12"/>'
         + f'<path d="M150 -540 Q200 -560 260 -530 Q280 -510 262 -494 Q220 -480 160 -490 Q140 -510 150 -540 Z" fill="{c}" {O}/>'
         + f'<path d="M160 -548 l-4 -40 M180 -552 l4 -40" stroke="{K}" stroke-width="8"/><circle cx="156" cy="-590" r="9" fill="{sp}" {O4}/><circle cx="184" cy="-594" r="9" fill="{sp}" {O4}/>'
         + f'<path d="M150 -536 q-24 -16 -36 -4 q10 18 34 14" fill="{c}" {O4}/>' + eye(200, -524, 10)
         + f'<circle cx="256" cy="-514" r="4" fill="{K}"/>')
    if tongue_out:
        g += part("tilt", tongue("M262 -500 Q300 -520 300 -560 Q300 -580 286 -584", "#4a3f8f", 12), "0% 100%")
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'

def acacia(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-10 0 Q-6 -160 -60 -260 M-6 -150 Q40 -220 100 -250" fill="none" stroke="{K}" stroke-width="30"/>'
            f'<path d="M-10 0 Q-6 -160 -60 -260 M-6 -150 Q40 -220 100 -250" fill="none" stroke="#a0683a" stroke-width="18"/>'
            + blob([(-120, -280, 60), (-40, -300, 70), (50, -290, 70), (130, -270, 56), (0, -250, 60)], "#6cc04a", shade="#4fa53a") + '</g>')

def leafbunch(x, y, s=1):
    return part("tilt", f'<g transform="translate({x} {y}) scale({s})">' + "".join(
        f'<ellipse cx="{lx}" cy="{ly}" rx="22" ry="12" fill="#5bbf4a" {O4} transform="rotate({r} {lx} {ly})"/>'
        for lx, ly, r in ((-30, -6, -20), (0, 8, 20), (30, -10, -10), (-6, 30, 40), (24, 26, -30))) + f'<path d="M0 -40 V20" stroke="{K}" stroke-width="5"/></g>', "50% 0%")

def turtle(x, y, s=1):
    """a snapping turtle seen from the front, mouth wide open with a wiggly pink tongue"""
    sh, sk = "#7a6a3a", "#9a8f5a"
    g = (f'<path d="M-230 40 Q-200 -170 0 -180 Q200 -170 230 40 Z" fill="{sh}" {O}/>'
         + "".join(f'<path d="M{a} {b} l40 -60 l60 0 l40 60 l-40 50 l-60 0 Z" fill="none" stroke="{K}" stroke-width="5" opacity=".5"/>' for a, b in ((-190, -30), (-70, -90), (50, -30)))
         + f'<ellipse cx="-180" cy="40" rx="50" ry="30" fill="{sk}" {O}/><ellipse cx="180" cy="40" rx="50" ry="30" fill="{sk}" {O}/>'
         + f'<path d="M-110 20 Q-120 -110 0 -116 Q120 -110 110 20 Q60 80 0 80 Q-60 80 -110 20 Z" fill="{sk}" {O}/>'
         + f'<path d="M-70 0 Q0 -30 70 0 Q60 66 0 70 Q-60 66 -70 0 Z" fill="#6b2a3a" {O}/>'
         + eye(-50, -60, 14) + eye(50, -60, 14) + f'<path d="M-8 -30 q8 -10 16 0" fill="none" stroke="{K}" stroke-width="5"/>'
         + part("bob", tongue("M-26 40 q8 -20 18 0 t18 0 t16 -6", "#ff4f6d", 10)))
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'

def catface(x, y, s=1, c="#ff9f43", c2="#ffd2a1"):
    """a big ginger cat face licking a raised paw (centre x,y)"""
    g = (f'<path d="M-150 -60 L-170 -220 L-60 -150 Z M150 -60 L170 -220 L60 -150 Z" fill="{c}" {O}/><path d="M-140 -90 L-150 -180 L-90 -140 Z M140 -90 L150 -180 L90 -140 Z" fill="#ffb3c1"/>'
         + f'<ellipse cx="0" cy="0" rx="190" ry="160" fill="{c}" {O}/>'
         + f'<path d="M-40 -150 l10 50 M0 -158 v54 M40 -150 l-10 50" stroke="#d9782a" stroke-width="12"/>'
         + part("blink", f'<path d="M-100 -30 Q-70 -56 -40 -30" fill="none" stroke="{K}" stroke-width="9"/><path d="M40 -30 Q70 -56 100 -30" fill="none" stroke="{K}" stroke-width="9"/>')
         + f'<ellipse cx="0" cy="56" rx="80" ry="56" fill="{c2}" {O4}/><path d="M-14 26 L14 26 L0 42 Z" fill="#ff7aa2" {O4}/>'
         + f'<path d="M-170 40 l-80 -10 M-170 60 l-80 10 M170 40 l80 -10 M170 60 l80 10" stroke="{K}" stroke-width="4"/>'
         + part("bob", f'<path d="M-6 60 Q20 110 60 120 Q90 116 84 90 Q60 70 30 66 Z" fill="{PINK}" {O4}/><path d="M30 80 q14 8 30 18" stroke="{PINK2}" stroke-width="4" fill="none"/>')
         + f'<path d="M60 220 Q60 120 100 90 Q160 60 190 110 Q200 160 160 220 Z" fill="{c}" {O}/>'
         + "".join(f'<path d="M{px} 96 v18" stroke="{K}" stroke-width="5"/>' for px in (120, 146, 170)))
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'

def zoom(cx, cy, r, inner, cid):
    """a magnifying circle showing inner (drawn in the circle's own space)"""
    return (in_circle(inner, cx, cy, r, cid) + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#7c4dff" stroke-width="12"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r + 6}" fill="none" stroke="{K}" stroke-width="5"/>')

def dogtongue(x, y, s=1):
    """a tongue hanging from the mouth of fluffy(x, y, s)"""
    return f'<path transform="translate({x} {y - 150 * s:.0f}) scale({s})" d="M-14 0 Q-16 34 0 40 Q16 34 14 0 Z" fill="{PINK}" {O4}/>'

def lilypad(x, y, rx=120, ry=34):
    return f'<path d="M{x} {y} L{x + rx * .9:.0f} {y - ry * .5:.0f} A{rx} {ry} 0 1 1 {x + rx * .9:.0f} {y + ry * .2:.0f} Z" fill="#6cc04a" {O}/>'

def pond(top=380):
    return f'<rect y="{top}" width="600" height="{600 - top}" fill="#5ab8e6"/><path d="M0 {top} H600" stroke="{K}" stroke-width="6"/>' + waves(top + 60, "#7fcff0", "#9fe0f8")

P = {}
# cover: a stage of tongues — the frog, the giraffe and the cat all poke their tongues out under twinkling stars
P["cover"] = svg("#fff1d6", f'<rect y="430" width="600" height="170" fill="#ffcf6b"/><path d="M0 430 H600" stroke="{K}" stroke-width="6"/>'
    + stars([(70, 80, 1.6), (530, 70, 1.4), (380, 190, 1.1)])
    + giraffe(150, 470, .7) + frog(450, 440, 1.1, "wave") + tongue("M450 316 Q460 352 490 352", PINK, 12)
    + catface(300, 500, .36))

# p3 Animals have many kinds of tongues... to get and eat food.  A puppy laps water, a frog grabs a fly, a giraffe pulls leaves
P["p3"] = svg("#dff3ff", yard("#dff3ff", 400) + acacia(150, 410, .9) + giraffe(140, 560, .62)
    + bowlfood(450, 575, .7, "#2f9be1", "#9fd8ff") + fluffy(450, 520, .9) + dogtongue(450, 520, .9)
    + rock(560, 430, .7) + fly(560, 270, .9, 10))

# p4 This anteater has a long, thin tongue.  It licks ants out of an ant hill on red earth
P["p4"] = svg("#fde3b4", f'<rect y="430" width="600" height="170" fill="#e8a86a"/><path d="M0 430 H600" stroke="{K}" stroke-width="6"/>'
    + sun(500, 90, 46) + tuft(80, 440, 1) + tuft(560, 440, .8) + anteater(250, 500, .9) + anthill(500, 540, .8))

# p5 This lizard has a tongue with two parts.  A spotty lizard on a desert rock at sunset, tasting the air
P["p5"] = svg("#ffd9b0", f'<circle cx="440" cy="250" r="110" fill="#ffb347" {O}/><path d="M0 330 Q150 290 300 320 T600 300 V600 H0 Z" fill="#f2c46a" {O}/>'
    + f'<path d="M40 470 Q60 380 220 370 Q420 360 520 420 Q560 470 540 520 H60 Z" fill="#c9a27a" {O}/>' + lizard(260, 390, .95)
    + f'<path d="M90 560 v-60 m0 20 h-20 v-20 m20 30 h20 v-30" fill="none" stroke="{K}" stroke-width="20"/><path d="M90 560 v-60 m0 20 h-20 v-20 m20 30 h20 v-30" fill="none" stroke="#5bbf4a" stroke-width="10"/>')

# p6 This giraffe has a dark, strong tongue.  A tall giraffe twists its purple tongue round leaves high in a tree
P["p6"] = svg("#cfeaff", yard("#cfeaff", 470, "#c7d96a") + acacia(470, 480, 1.05) + giraffe(180, 560, .86) + leafbunch(462, 104, 1))

# p7 This turtle has a tongue like a worm.  Under water, a turtle wiggles its pink tongue and a little fish swims up
P["p7"] = svg("#2f86d0", sea() + seabed(500) + bubbles([(120, 120, 14), (140, 80, 10), (480, 150, 12)]) + turtle(300, 430, 1.1)
    + littlefish(500, 330, 1.2, "#ffd23f", True) + f'<path d="M40 500 q20 -80 0 -160 M70 500 q-20 -70 10 -130" fill="none" stroke="#3fbf7f" stroke-width="12"/>')

# p8 This frog has a long, sticky tongue.  On a lily pad the frog's tongue shoots up to a fly
P["p8"] = svg("#e9f7ef", pond(400) + lilypad(280, 470, 150, 40) + frog(280, 470, 1.25, "sit")
    + part("bob", tongue("M282 345 Q330 260 430 190", PINK, 16) + f'<circle cx="432" cy="186" r="18" fill="{PINK}" {O4}/>') + fly(470, 160, 1.1, -20)
    + flower(80, 400, 1, "#ff5fa2", 120) + flower(540, 400, .9, "#ffd23f", 100))

# p9 This cat has a tongue like a brush.  The cat washes its paw; a magnifier shows the tiny bristles
bristles = f'<rect x="0" y="0" width="600" height="600" fill="{PINK}"/>' + "".join(f'<path d="M{bx} {by} q8 -14 16 -6" fill="none" stroke="{PINK2}" stroke-width="6"/>' for bx in range(0, 600, 28) for by in range(14 + (bx // 28 % 2) * 14, 600, 28))
P["p9"] = svg("#e8f0ff", rug(300, 560, 280, 50, "#ffd23f") + catface(220, 350, 1.0) + zoom(500, 110, 80, bristles, "brushzoom"))

# p10 What is your tongue like?  Mia and her puppy both poke their tongues out in the park
P["p10"] = svg("#ffe9f0", yard("#ffe9f0", 440, "#8bd46a") + tree(520, 450, .9) + person("mia", 230, 570, .95, hat=f'<path d="M-22 50 Q-24 96 0 104 Q24 96 22 50 Z" fill="{PINK}" {O4}/>')
    + fluffy(400, 560, 1.1) + dogtongue(400, 560, 1.1) + heart(360, 200, .7))

save("animal-tongues", P)
