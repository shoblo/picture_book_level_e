"""What Has These Spots? — new pictures for Picture books 3rd.
A guessing book: a close-up of some fur or shell, then the whole animal. Golden fur with black spots
(a cheetah on a log), brown fur with white spots (a fawn in the forest), a red shell with black spots
(a ladybug on a daisy), and plain grey fur with no spots at all (a ring-tailed lemur).
Moving parts: question marks twinkle, eyes blink, tails wag, the magnifying glass tilts."""
import common, math, re
from b3lib import *

old = borrow("make_forest.py", ["deer"]) | borrow("make_shapes.py", ["ladybug"])

def fawn(x, y, s=1):
    """the forest deer from make_forest.py without antlers, with extra white spots"""
    g = re.sub(r'<path d="M120 -330[^>]*/>', "", old["deer"](0, 0, 1))
    extra = "".join(f'<circle cx="{dx}" cy="{dy}" r="6" fill="#fff"/>' for dx, dy in ((-100, -170), (-45, -210), (15, -180), (55, -205), (70, -175), (-15, -170)))
    return f'<g transform="translate({x} {y}) scale({s})">' + g.replace("</g>", extra + "</g>", 1) + '</g>'

def question(x, y, s=1, c="#7c4dff"):
    return part("twinkle", f'<text x="{x}" y="{y}" text-anchor="middle" {FONT} font-size="{110*s:.0f}" fill="{c}" stroke="{K}" stroke-width="5">?</text>')

def coat(bg, spot, r=14, step=56, seed=0, ring=False):
    out = f'<rect width="600" height="600" fill="{bg}"/>'
    for j, y in enumerate(range(20, 600, step)):
        for i, x in enumerate(range(20 + (j % 2) * step // 2, 620, step)):
            rr = r * (0.7 + ((i * 7 + j * 3 + seed) % 5) / 8)
            out += f'<ellipse cx="{x}" cy="{y}" rx="{rr:.0f}" ry="{rr*.8:.0f}" fill="{spot}"/>'
    return out

def magnifier(x=430, y=430):
    return part("tilt", f'<g transform="translate({x} {y})"><circle r="90" fill="#fff" fill-opacity=".25" stroke="{K}" stroke-width="12"/><path d="M64 64 L150 150" stroke="{K}" stroke-width="30"/><path d="M64 64 L150 150" stroke="#ef4b3c" stroke-width="18"/></g>', "50% 50%")

def daisy(x, y, s=1):
    pet = "".join(f'<ellipse cx="{math.cos(a)*60:.0f}" cy="{math.sin(a)*60:.0f}" rx="40" ry="18" transform="rotate({math.degrees(a):.0f} {math.cos(a)*60:.0f} {math.sin(a)*60:.0f})" fill="#fff" {O4}/>' for a in [i * math.pi / 6 for i in range(12)])
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V400" stroke="{K}" stroke-width="16"/><path d="M0 0 V400" stroke="#3f8f3a" stroke-width="8"/>{pet}<circle r="40" fill="#ffd23f" {O}/></g>'

P = {}
# cover: three spotty circles and a magnifying glass
circ = lambda x, y, r, bg, sp, sr: (f'<clipPath id="c{x}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath><g clip-path="url(#c{x})">' + coat(bg, sp, sr, 40, x) + '</g>' + f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" {O}/>')
P["cover"] = svg("#e9f7ef", f'<rect width="600" height="600" fill="#e9f7ef"/>' + circ(160, 180, 110, "#f2c14e", K, 9) + circ(440, 200, 100, "#c9783a", "#fff", 8) + circ(250, 430, 110, "#ef4b3c", K, 16)
    + magnifier(470, 450) + question(470, 470, .9))

# p3 what kind of animal has these spots? golden fur, black spots
P["p3"] = svg("#f2c14e", coat("#f2c14e", K, 13, 54) + f'<path d="M-10 520 Q300 480 610 520 V610 H-10 Z" fill="#c9b04a" {O}/>' + question(300, 330, 1.4, "#fff"))

# p4 a cheetah has these black spots: standing on a log in the long grass
P["p4"] = svg("#fff1d6", f'<rect width="600" height="600" fill="#fff1d6"/>' + sun(500, 90, 40)
    + f'<path d="M-10 430 Q300 400 610 430 V610 H-10 Z" fill="#e8c77a" {O}/>'
    + f'<rect x="60" y="500" width="480" height="60" rx="30" fill="#a0683a" {O}/>' + bigcat(290, 510, 1.1, "cheetah")
    + part("drift", "".join(f'<path d="M{x} 600 l-6 -40 M{x} 600 l0 -46 M{x} 600 l6 -40" stroke="#b5922e" stroke-width="5"/>' for x in (30, 90, 520, 570))))

# p5 what kind of animal has these spots? brown fur, white spots
P["p5"] = svg("#c9783a", coat("#c9783a", "#fff8ee", 11, 52, 3) + f'<path d="M-10 500 Q300 460 610 500 V610 H-10 Z" fill="#fff3e0" {O}/>' + question(300, 330, 1.4, "#fff"))

# p6 a fawn has these white spots: in the forest
P["p6"] = svg("#e9f7ef", f'<rect width="600" height="600" fill="#e9f7ef"/>' + pine(70, 430, .9, "#2f7a3a") + pine(540, 420, .8, "#3f8f3a")
    + f'<path d="M-10 430 Q300 400 610 430 V610 H-10 Z" fill="#8bd46a" {O}/>' + fawn(290, 570, 1.15)
    + flower(110, 560, .5, "#ff5fa2", 0) + flower(500, 570, .5, "#ffd23f", 0))

# p7 what kind of animal has these spots? a shiny red shell, black spots
shell = (f'<path d="M-10 -10 H620 V620 H-10 Z" fill="#ef4b3c"/><path d="M300 -10 V620" stroke="{K}" stroke-width="14"/>'
         + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{K}"/>' for x, y, r in ((150, 140, 60), (450, 170, 55), (170, 420, 70), (440, 450, 60), (300, 290, 50)))
         + f'<ellipse cx="120" cy="60" rx="80" ry="24" fill="#fff" opacity=".35" transform="rotate(-20 120 60)"/>')
P["p7"] = svg("#ef4b3c", shell + question(300, 560, 1.1, "#fff"))

# p8 a bug has these tiny spots: a ladybug on a daisy
P["p8"] = svg("#e3f4ff", f'<rect width="600" height="600" fill="#e3f4ff"/>' + cloud(110, 80, .8) + daisy(300, 300, 1.4) + old["ladybug"](320, 270, .7))

# p9 what kind of animal has no spots? soft plain grey fur
fur = "".join(f'<path d="M{x} {y} q10 -20 20 0" fill="none" stroke="#9aa3ad" stroke-width="5"/>' for x in range(0, 600, 46) for y in range(30, 600, 50))
P["p9"] = svg("#b8c0c8", f'<rect width="600" height="600" fill="#b8c0c8"/>' + fur + question(300, 340, 1.4, "#fff"))

# p10 a lemur has no spots: sitting on the grass with its stripy tail up
P["p10"] = svg("#e9f7ef", f'<rect width="600" height="600" fill="#e9f7ef"/>' + tree(90, 440, .6) + cloud(470, 80, .8)
    + f'<path d="M-10 430 Q300 400 610 430 V610 H-10 Z" fill="#8bd46a" {O}/>' + lemur(330, 580, 1.3))

save("what-has-these-spots", P)
