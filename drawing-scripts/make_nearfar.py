"""Near and Far Away — new pictures for Picture books 3rd.
Pairs of pages: an animal close up (big, filling the picture), then the same kind of animal tiny in a
wide landscape far away: a lion (savanna), an owl (night wood), a wolf (grey recoloured fox from
make_forest.py, on a far rock under the moon) and a deer (from make_forest.py, across a valley).
Moving parts: eyes blink, tails wag, grass drifts, stars twinkle."""
import common, math
from b3lib import *
import animals as A

old = borrow("make_forest.py", ["deer", "fox"]) | borrow("make_birdcolors.py", ["owl"])

def wolf(x, y, s=1, flip=False):
    return (old["fox"](x, y, s, flip).replace("#ef7a2a", "#8f9aa8").replace("#ff9f43", "#8f9aa8").replace("#fff3e0", "#e6ebf0").replace("#ffe0bd", "#e6ebf0"))

def wolf_face(x, y, s=1):
    c, c2 = "#8f9aa8", "#e6ebf0"
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-130 -60 L-110 -220 L-40 -120 Z M130 -60 L110 -220 L40 -120 Z" fill="{c}" {O}/><path d="M-112 -90 L-104 -180 L-70 -120 Z M112 -90 L104 -180 L70 -120 Z" fill="#ffc2d4"/>'
            f'<path d="M-160 -20 Q-150 -150 0 -150 Q150 -150 160 -20 Q170 80 90 120 L0 170 L-90 120 Q-170 80 -160 -20 Z" fill="{c}" {O}/>'
            f'<path d="M-60 40 Q-40 -10 0 -10 Q40 -10 60 40 Q60 120 0 160 Q-60 120 -60 40 Z" fill="{c2}" {O4}/>'
            + part("blink", f'<ellipse cx="-60" cy="-40" rx="18" ry="14" fill="#ffd23f" {O4}/><ellipse cx="60" cy="-40" rx="18" ry="14" fill="#ffd23f" {O4}/><circle cx="-58" cy="-40" r="7" fill="{K}"/><circle cx="62" cy="-40" r="7" fill="{K}"/>')
            + f'<ellipse cx="0" cy="60" rx="24" ry="17" fill="{K}"/><path d="M0 78 V100 M-24 110 Q0 126 24 110" fill="none" stroke="{K}" stroke-width="6"/></g>')

def lion_face(x, y, s=1):
    mane = "".join(f'<circle cx="{math.cos(a)*150:.0f}" cy="{math.sin(a)*150:.0f}" r="56" fill="#c27a1c" {O}/>' for a in [i * math.pi / 7 for i in range(14)])
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("tilt", mane, "50% 50%")
            + f'<circle r="150" fill="#f2b03c" {O}/><circle cx="-110" cy="-110" r="34" fill="#f2b03c" {O}/><circle cx="110" cy="-110" r="34" fill="#f2b03c" {O}/>'
            + f'<ellipse cx="0" cy="60" rx="80" ry="60" fill="#fbe0a8" {O4}/>'
            + part("blink", f'<circle cx="-56" cy="-30" r="14" fill="{K}"/><circle cx="56" cy="-30" r="14" fill="{K}"/><circle cx="-52" cy="-35" r="5" fill="#fff"/><circle cx="60" cy="-35" r="5" fill="#fff"/>')
            + f'<path d="M-24 24 H24 L0 50 Z" fill="#8a4a2a" {O4}/><path d="M0 50 V70 M-34 80 Q0 100 34 80" fill="none" stroke="{K}" stroke-width="6"/></g>')

def deer_face(x, y, s=1):
    c, c2 = "#b5773c", "#f2d9b8"
    ant = "".join(f'<path d="M{sx*50} -140 Q{sx*70} -240 {sx*150} -280 M{sx*80} -210 L{sx*40} -270 M{sx*120} -255 L{sx*110} -320" fill="none" stroke="{K}" stroke-width="22"/>'
                  f'<path d="M{sx*50} -140 Q{sx*70} -240 {sx*150} -280 M{sx*80} -210 L{sx*40} -270 M{sx*120} -255 L{sx*110} -320" fill="none" stroke="#e8d3a8" stroke-width="10"/>' for sx in (-1, 1))
    ears = "".join(part("wag" if sx < 0 else "tilt", f'<ellipse cx="{sx*150}" cy="-90" rx="70" ry="34" transform="rotate({sx*-25} {sx*150} -90)" fill="{c}" {O}/><ellipse cx="{sx*150}" cy="-90" rx="44" ry="18" transform="rotate({sx*-25} {sx*150} -90)" fill="#ffc2d4"/>', "50% 50%") for sx in (-1, 1))
    return (f'<g transform="translate({x} {y}) scale({s})">' + ant + ears
            + f'<path d="M-110 -60 Q-110 -170 0 -170 Q110 -170 110 -60 Q100 60 60 140 Q0 190 -60 140 Q-100 60 -110 -60 Z" fill="{c}" {O}/>'
            + f'<path d="M-50 80 Q0 50 50 80 Q50 150 0 170 Q-50 150 -50 80 Z" fill="{c2}" {O4}/>'
            + part("blink", f'<circle cx="-50" cy="-40" r="16" fill="{K}"/><circle cx="50" cy="-40" r="16" fill="{K}"/><circle cx="-45" cy="-46" r="5" fill="#fff"/><circle cx="55" cy="-46" r="5" fill="#fff"/>')
            + f'<ellipse cx="0" cy="110" rx="26" ry="18" fill="{K}"/></g>')

def savanna(bg="#ffe9c4"):
    return (f'<rect width="600" height="600" fill="{bg}"/>' + sun(470, 120, 50)
            + f'<path d="M-10 380 Q300 360 610 380 V610 H-10 Z" fill="#e8c77a" {O}/>' + part("drift", "".join(f'<path d="M{x} {y} l-6 -24 M{x} {y} l0 -28 M{x} {y} l6 -24" stroke="#b5922e" stroke-width="5"/>' for x, y in ((40, 520), (180, 580), (330, 540), (520, 590), (560, 470), (100, 430)))))

def acacia(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-10 0 L-6 -120 L-40 -170 M-6 -120 L30 -175" fill="none" stroke="{K}" stroke-width="16"/><path d="M-10 0 L-6 -120 L-40 -170 M-6 -120 L30 -175" fill="none" stroke="#8a5a33" stroke-width="8"/><ellipse cx="0" cy="-190" rx="120" ry="34" fill="#6cc04a" {O}/></g>'

def nightwood():
    return (f'<rect width="600" height="600" fill="#2f3a66"/><circle cx="480" cy="110" r="60" fill="#fff6c8" {O}/>' + stars(((80, 70, .6), (220, 120, .4), (330, 60, .5), (560, 250, .4)))
            + f'<path d="M-10 470 Q300 430 610 470 V610 H-10 Z" fill="#3f6b4a" {O}/>' + "".join(pine(x, 480, s, "#2a5a3a") for x, s in ((60, .9), (170, .7), (520, .8), (420, .6))))

P = {}
# cover: a rabbit up close, and a far-away mountain with a tiny house
P["cover"] = svg("#e6f4ff", f'<rect width="600" height="600" fill="#e6f4ff"/>' + cloud(120, 80, .8)
    + f'<path d="M260 330 L400 160 L540 330 Z" fill="#9fb0cc" {O}/><path d="M370 196 L400 160 L430 196 Z" fill="#fff"/>'
    + f'<path d="M-10 330 Q300 300 610 330 V610 H-10 Z" fill="#8bd46a" {O}/>' + f'<rect x="460" y="300" width="30" height="24" fill="#ef4b3c" {O4}/>'
    + A.rabbit(180, 590, 1.25))

# p3 this lion is near: a huge friendly face
P["p3"] = svg("#ffe9c4", f'<rect width="600" height="600" fill="#ffe9c4"/>' + lion_face(300, 330, 1.35))

# p4 that lion is far away: a tiny lion under a far tree
P["p4"] = svg("#ffe9c4", savanna() + acacia(400, 385, .5) + A.sitter(330, 390, .16, "lion") + acacia(100, 600, 1.2))

# p5 this owl is near
P["p5"] = svg("#2f3a66", f'<rect width="600" height="600" fill="#2f3a66"/>' + stars(((80, 70, .7), (520, 80, .6)))
    + f'<path d="M-10 560 H610" stroke="{K}" stroke-width="40"/><path d="M-10 560 H610" stroke="#8a5a33" stroke-width="26"/>' + old["owl"](300, 520, 2.1))

# p6 that owl is far away: a tiny owl flies past the moon
P["p6"] = svg("#2f3a66", nightwood() + part("bob", old["owl"](470, 150, .22)))

# p7 this wolf is near
P["p7"] = svg("#dfe6ee", f'<rect width="600" height="600" fill="#dfe6ee"/>' + wolf_face(300, 330, 1.35))

# p8 that wolf is far away: howling on a far red rock
P["p8"] = svg("#ffe9d6", f'<rect width="600" height="600" fill="#ffe9d6"/>' + f'<circle cx="460" cy="110" r="50" fill="#fff6c8" {O}/>'
    + f'<path d="M260 380 L300 300 H420 L460 380 Z" fill="#d9734a" {O}/><path d="M-10 380 Q300 360 610 380 V610 H-10 Z" fill="#e8a06a" {O}/>'
    + wolf(360, 302, .18) + bush(80, 600, 1.0, "#7fae4a") + bush(540, 610, .9, "#7fae4a"))

# p9 this deer is near: antlers fill the picture
P["p9"] = svg("#e9f7ef", f'<rect width="600" height="600" fill="#e9f7ef"/>' + "".join(flower(x, 560, .7, "#ffd23f", 0) for x in (60, 140, 470, 550))
    + deer_face(300, 360, 1.15))

# p10 that deer is far away: across the valley by the trees
P["p10"] = svg("#e9f7ef", f'<rect width="600" height="600" fill="#e3f2ff"/>' + cloud(120, 80, .8)
    + f'<path d="M-10 300 Q300 260 610 300 V610 H-10 Z" fill="#9ccf5a" {O}/><path d="M-10 420 Q300 380 610 420 V610 H-10 Z" fill="#8bd46a" {O}/>'
    + "".join(pine(x, 300, .35, "#3f8f3a") for x in (380, 420, 460, 500)) + old["deer"](330, 310, .2) + tree(90, 600, .8))

save("near-and-far-away", P)
