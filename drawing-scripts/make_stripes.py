"""What Has These Stripes? — new pictures for Picture books 3rd.
A guessing book: a close-up of some stripes, then the whole animal. Wavy black and white stripes
(a zebra in the long grass), thin yellow and blue stripes (an angelfish on a reef), long stripes on a
coil (a snake in the sand), and two coats with no stripes at all (a lion and a rhino).
Moving parts: question marks twinkle, eyes blink, tails wag, fins flap, bubbles bob."""
import common, math
from b3lib import *
import animals as A

def question(x, y, s=1, c="#7c4dff"):
    return part("twinkle", f'<text x="{x}" y="{y}" text-anchor="middle" {FONT} font-size="{110*s:.0f}" fill="{c}" stroke="{K}" stroke-width="5">?</text>')

def zebra_coat(bg="#fff", c=K):
    out = f'<rect width="600" height="600" fill="{bg}"/>'
    for i, x in enumerate(range(-40, 660, 64)):
        out += f'<path d="M{x} -20 q{30 if i % 2 else -30} 160 0 320 t0 320" fill="none" stroke="{c}" stroke-width="30" stroke-linecap="round"/>'
    return out

def angelfish(x, y, s=1, flip=False):
    """a tall round fish with thin diagonal yellow and blue stripes, facing right"""
    f = -1 if flip else 1
    stripes = "".join(f'<path d="M{sx} -120 L{sx+90} 120" stroke="#2f6fd6" stroke-width="9"/><path d="M{sx+11} -120 L{sx+101} 120" stroke="#dff3ff" stroke-width="4"/>' for sx in range(-170, 120, 26))
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})">'
            + part("wag", f'<path d="M-80 0 L-150 -50 Q-130 0 -150 50 Z" fill="#7be36a" {O}/>', "100% 50%")
            + part("flap", f'<path d="M-30 -80 Q0 -150 50 -90 Z" fill="#2f6fd6" {O}/><path d="M-30 80 Q0 150 50 90 Z" fill="#ffd23f" {O}/>', "50% 50%")
            + f'<defs><clipPath id="angel"><ellipse rx="100" ry="90"/></clipPath></defs>'
            + f'<ellipse rx="100" ry="90" fill="#ffd23f" {O}/><g clip-path="url(#angel)">{stripes}<path d="M50 -90 Q30 0 50 90 L120 90 V-90 Z" fill="#1d3f8f"/></g>'
            + f'<ellipse rx="100" ry="90" fill="none" {O}/>'
            + part("blink", f'<circle cx="68" cy="-22" r="14" fill="#fff" {O4}/><circle cx="71" cy="-22" r="7" fill="{K}"/>')
            + f'<path d="M86 22 Q92 28 98 20" fill="none" stroke="{K}" stroke-width="4"/></g>')

def stripesnake(x, y, s=1, flip=False):
    """a long snake with pale and brown stripes running down its body, head on the right"""
    f = -1 if flip else 1
    d = "M-200 30 Q-150 -50 -100 10 T0 10 T100 0"
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})">'
            + part("wag", f'<path d="M-200 30 Q-220 50 -250 40" fill="none" stroke="{K}" stroke-width="24"/><path d="M-200 30 Q-220 50 -250 40" fill="none" stroke="#efe4cc" stroke-width="12"/>', "100% 0%")
            + f'<path d="{d}" fill="none" stroke="{K}" stroke-width="50"/><path d="{d}" fill="none" stroke="#efe4cc" stroke-width="38"/>'
            + f'<path d="{d}" fill="none" stroke="#6b4a2e" stroke-width="20"/><path d="{d}" fill="none" stroke="#c9a66b" stroke-width="5"/>'
            + f'<path d="M90 6 Q110 -42 150 -42 Q188 -40 184 -16 Q180 8 128 12 Z" fill="#efe4cc" {O}/><path d="M96 -2 Q130 -30 180 -22" fill="none" stroke="#6b4a2e" stroke-width="10"/>'
            + part("talk", f'<path d="M168 -10 h26 l10 -8 M194 -10 l10 6" fill="none" stroke="#ef4b3c" stroke-width="5"/>', "0% 50%")
            + part("blink", f'<circle cx="150" cy="-28" r="7" fill="{K}"/><circle cx="152" cy="-30" r="2.5" fill="#fff"/>') + '</g>')

def rhino(x, y, s=1, flip=False):
    """a big grey rhino standing on the grass, facing right, feet at y=0"""
    f = -1 if flip else 1
    c, c2 = "#a7aeb6", "#8b939c"
    leg = lambda lx, cls: part(cls, f'<rect x="{lx-22}" y="-110" width="44" height="110" rx="14" fill="{c}" {O}/><path d="M{lx-14} -8 h28" stroke="{K}" stroke-width="4"/>', "50% 0%")
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})">' + shadow(0, 2, 160)
            + part("wag", f'<path d="M-150 -150 Q-180 -130 -176 -96" fill="none" stroke="{K}" stroke-width="8"/>', "0% 0%")
            + leg(-100, "wag") + leg(80, "tilt")
            + f'<ellipse cx="-10" cy="-150" rx="150" ry="80" fill="{c}" {O}/><path d="M-60 -220 Q-40 -150 -60 -80 M40 -222 Q60 -150 40 -78" fill="none" stroke="{c2}" stroke-width="6"/>'
            + leg(-60, "tilt") + leg(110, "wag")
            + part("tilt", f'<path d="M110 -200 Q170 -230 230 -170 Q250 -120 220 -100 Q170 -90 120 -110 Z" fill="{c}" {O}/>'
                   f'<path d="M206 -150 L236 -226 L242 -146 Z" fill="#efe6d4" {O4}/><path d="M176 -170 L190 -206 L198 -166 Z" fill="#efe6d4" {O4}/>'
                   f'<ellipse cx="128" cy="-210" rx="14" ry="24" transform="rotate(-20 128 -210)" fill="{c}" {O4}/>'
                   f'<path d="M222 -118 q-8 8 -20 6" fill="none" stroke="{K}" stroke-width="4"/>'
                   + part("blink", f'<circle cx="160" cy="-168" r="7" fill="{K}"/>'), "0% 100%") + '</g>')

P = {}
# cover: a zebra, an angelfish and a snake round a big question mark
P["cover"] = svg("#fff4d9", f'<rect width="600" height="600" fill="#fff4d9"/>' + sun(510, 80, 36)
    + f'<path d="M-10 420 Q300 390 610 420 V610 H-10 Z" fill="#e8c77a" {O}/>'
    + A.sitter(150, 560, .65, "zebra") + angelfish(440, 220, .75) + stripesnake(400, 520, .6) + question(270, 300, 1.2))

# p3 what kind of animal has these stripes? wavy black and white stripes
P["p3"] = svg("#ffffff", zebra_coat() + question(300, 340, 1.4, "#ffd23f"))

# p4 a zebra has these smooth stripes: standing in the long grass
grass = lambda xs, c="#c9a84a": part("drift", "".join(f'<path d="M{gx} 600 l-10 -60 M{gx} 600 l0 -70 M{gx} 600 l10 -60" stroke="{c}" stroke-width="6" stroke-linecap="round"/>' for gx in xs))
P["p4"] = svg("#fff1d6", f'<rect width="600" height="600" fill="#fff1d6"/>' + sun(500, 90, 40) + tree(90, 400, .55)
    + f'<path d="M-10 420 Q300 390 610 420 V610 H-10 Z" fill="#e8c77a" {O}/>' + A.sitter(300, 580, 1.05, "zebra") + grass((40, 110, 470, 540)))

# p5 what kind of animal has these stripes? thin yellow and blue stripes
P["p5"] = svg("#ffd23f", f'<rect width="600" height="600" fill="#ffd23f"/>'
    + "".join(f'<path d="M{sx} -20 L{sx+300} 640" stroke="#2f6fd6" stroke-width="22"/><path d="M{sx+26} -20 L{sx+326} 640" stroke="#dff3ff" stroke-width="8"/>' for sx in range(-400, 640, 64))
    + question(300, 340, 1.4, "#fff"))

# p6 a fish has these thin stripes: on a coral reef
coral = lambda x, c: f'<path d="M{x} 600 V520 M{x} 560 l-30 -40 M{x} 540 l30 -50 M{x-30} 520 v-30 M{x+30} 490 v-26" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="M{x} 600 V520 M{x} 560 l-30 -40 M{x} 540 l30 -50 M{x-30} 520 v-30 M{x+30} 490 v-26" stroke="{c}" stroke-width="12" stroke-linecap="round"/>'
P["p6"] = svg("#2fa3d6", f'<rect width="600" height="600" fill="#2fa3d6"/><path d="M-10 540 Q300 500 610 540 V610 H-10 Z" fill="#f2d98a" {O}/>'
    + coral(90, "#ff6f91") + coral(520, "#ff9f1c") + angelfish(300, 290, 1.4)
    + part("bob", "".join(f'<circle cx="{bx}" cy="{by}" r="{br}" fill="#dff6ff" {O4}/>' for bx, by, br in ((470, 130, 10), (490, 90, 7), (150, 150, 8)))))

# p7 what kind of animal has these stripes? a coil of long pale and brown stripes
coil = "".join(f'<circle cx="300" cy="300" r="{r}" fill="none" stroke="{K}" stroke-width="50"/><circle cx="300" cy="300" r="{r}" fill="none" stroke="#efe4cc" stroke-width="40"/><circle cx="300" cy="300" r="{r}" fill="none" stroke="#6b4a2e" stroke-width="18"/><circle cx="300" cy="300" r="{r}" fill="none" stroke="#c9a66b" stroke-width="4"/>' for r in (370, 320, 270, 220, 170, 120, 70))
P["p7"] = svg("#c98a5a", f'<rect width="600" height="600" fill="#c98a5a"/>' + coil + question(300, 345, 1.0, "#ffd23f"))

# p8 a snake has these long stripes: sliding through the sand and dry grass
P["p8"] = svg("#ffe2b8", f'<rect width="600" height="600" fill="#ffe2b8"/>' + sun(500, 90, 38)
    + f'<path d="M-10 360 Q300 330 610 360 V610 H-10 Z" fill="#e9b97a" {O}/>' + grass((40, 90, 520, 570), "#b5922e")
    + rock(90, 400, .6) + stripesnake(300, 480, 1.15))

# p9 what kinds of animals have no stripes? shaggy tan fur and wrinkly grey skin
fur = "".join(f'<path d="M{fx} {fy} q14 30 -4 60" fill="none" stroke="#b5732a" stroke-width="7" stroke-linecap="round"/>' for fx in range(10, 600, 34) for fy in range(10, 300, 70))
skin = "".join(f'<path d="M{sx} {sy} l30 10 l10 30 l-30 6 Z" fill="none" stroke="#7d858e" stroke-width="5"/>' for sx in range(0, 600, 56) for sy in range(310, 600, 56))
P["p9"] = svg("#ffffff", f'<rect width="600" height="300" fill="#e6a94a"/>{fur}<rect y="300" width="600" height="300" fill="#a7aeb6"/>{skin}'
    + f'<path d="M-10 300 H610" stroke="#fff" stroke-width="14"/>' + question(300, 340, 1.3, "#fff"))

# p10 these animals have no stripes: a lion and a rhino on the grass
P["p10"] = svg("#e9f7ef", f'<rect width="600" height="600" fill="#e9f7ef"/>' + cloud(110, 80, .8) + sun(510, 80, 34)
    + f'<path d="M-10 400 Q300 370 610 400 V610 H-10 Z" fill="#9bd46a" {O}/>'
    + rhino(350, 560, .8) + A.sitter(110, 570, .7, "lion") + question(470, 250, .9))

save("what-has-these-stripes", P)
