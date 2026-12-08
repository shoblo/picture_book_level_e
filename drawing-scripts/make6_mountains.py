"""In the Mountains — new pictures for Picture books 6th.
A walk up a mountain trail, meeting one animal per page: a striped chipmunk on a pine cone, a grey squirrel,
a furry rabbit in the ferns, a sly fox, an eagle on its cliff-top nest, a proud antlered deer, a hungry
bear eating berries, and all of them together in a meadow below the peaks.
Moving parts: eyes blink, tails wag, the eagle's wings flap, grass and ferns sway (tilt), clouds drift."""
from b6lib import *

F = borrow6("make_forest.py", ["squirrel"])
F.update(borrow6("make_woodsyband.py", ["elk"]))
squirrel, elk = F["squirrel"], F["elk"]

def chipmunk(x, y, s=1, flip=False):
    """the borrowed squirrel recoloured tan, with dark back stripes"""
    body = A.recolor(squirrel(0, 0, 1, flip), [("#e8884a", "#c99a62"), ("#d9773a", "#a8743e"), ("#f0a870", "#e8c896")])
    return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'

def chipstripes(x, y, s=1):
    """three dark back stripes for the chipmunk (centre x,y at the top of the back)"""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-14 0 Q-20 40 -12 80 M0 -4 Q-4 40 2 84 M14 0 Q14 40 16 80" fill="none" stroke="#5a3a20" stroke-width="7"/></g>'

def greysquirrel(x, y, s=1, flip=False):
    return A.recolor(squirrel(x, y, s, flip), [("#e8884a", "#9aa3ad"), ("#d9773a", "#7d8794"), ("#f0a870", "#c7cfd8")])

def peaks(sky="#cfe6ff", gy=430, gc="#9ad66a"):
    return (f'<rect width="600" height="600" fill="{sky}"/><path d="M-20 360 L130 140 L260 300 L400 100 L620 380 Z" fill="#8fa3c0" {O}/>'
            f'<path d="M95 191 L130 140 L165 191 Q148 180 130 198 Q112 180 95 191 Z M355 165 L400 100 L445 160 Q422 150 400 170 Q378 150 355 165 Z" fill="#fff" {O4}/>'
            + f'<path d="M-10 {gy} Q300 {gy - 30} 610 {gy} V610 H-10 Z" fill="{gc}" {O}/>')

def pinecone(x, y, s=1):
    scales = "".join(f'<path d="M{-30 + c * 20 - r * 3} {-r * 18} q10 -14 20 0" fill="#a0683a" stroke="{K}" stroke-width="3"/>' for r in range(5) for c in range(4 - r // 2))
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-40" rx="46" ry="52" fill="#7a4a22" {O}/>{scales}</g>'

def ferns(pts):
    return part("tilt", "".join(f'<g transform="translate({x} {y})">' + "".join(f'<path d="M0 0 Q{d * 30} -60 {d * 70} -90" fill="none" stroke="#3f9f4a" stroke-width="8"/>' for d in (-1, -.4, .4, 1)) + '</g>' for x, y in pts), "50% 100%")

def eaglenest(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-90 -30 Q0 30 90 -30 Q80 10 0 16 Q-80 10 -90 -30 Z" fill="#a0683a" {O}/><path d="M-80 -14 L70 -6 M-70 0 L80 -18" stroke="#7a4a22" stroke-width="5"/></g>'

def berrybush(x, y, s=1):
    b = "".join(f'<circle cx="{bx}" cy="{by}" r="11" fill="#5a3fd0" stroke="{K}" stroke-width="3"/>' for bx, by in ((-60, -60), (-20, -90), (30, -70), (60, -40), (-40, -30), (10, -40)))
    return f'<g transform="translate({x} {y}) scale({s})">' + bush(0, 0, 1.2, "#5fb34a") + b + '</g>'

def eagle(x, y, s=.6, flip=False, flapping=False):
    return A.bird(x, y, s, "#6a4a2a", "#7a5a3a", "#4a3020", beak="#ffd23f", hook=True, flip=flip, flapping=flapping, head="#ffffff")

P = {}
# cover: a bear and a deer stand in a meadow below the snowy peaks; an eagle circles
P["cover"] = svg("#cfe6ff", peaks() + pine(60, 470, .6) + pine(560, 470, .7) + A.sitter(200, 560, 1.0, "bear") + elk(420, 560, .7) + eagle(470, 120, .4, True, True))

# p3 chipmunk: perched on a big pine cone, nibbling, a tiny trail behind
P["p3"] = svg("#d9f0ff", peaks("#d9f0ff", 440) + pine(90, 450, .5) + pinecone(320, 560, 2.0) + chipmunk(330, 420, .9) + chipstripes(318, 322, .6) + ferns([(80, 600), (520, 600)]))

# p4 grey squirrel: up a tall pine trunk, tail curled against the bark
P["p4"] = svg("#dff3ff", peaks("#dff3ff", 470) + f'<rect x="380" y="0" width="90" height="600" fill="#a0683a" {O}/>' + "".join(f'<path d="M{x} {y} q10 20 0 40" fill="none" stroke="#7a4a22" stroke-width="6"/>' for x, y in ((400, 80), (440, 200), (410, 330), (450, 450)))
    + f'<path d="M380 300 L180 260" stroke="{K}" stroke-width="30"/><path d="M380 300 L180 260" stroke="#a0683a" stroke-width="18"/>' + greysquirrel(280, 278, .8) + pine(80, 470, .5))

# p5 rabbit: a soft furry rabbit sits up among the ferns
P["p5"] = svg("#e9f7e0", peaks("#e9f7e0", 460) + ferns([(80, 600), (200, 590), (450, 600), (560, 590)]) + A.rabbit(300, 580, 1.05, "#b9a89a", "#efe6dc", "#f4b6c2", "tall", fluffy=True))

# p6 fox: a sly fox slinks past a tree trunk, peering out with a grin
P["p6"] = svg("#e9f3e0", peaks("#e9f3e0", 460) + f'<rect x="60" y="0" width="100" height="520" fill="#a0683a" {O}/>' + fox(320, 540, 1.2) + ferns([(560, 600)]))

# p7 eagle: on a rocky cliff top, an eagle stands over its big stick nest; another soars far off
P["p7"] = svg("#cfe6ff", f'<rect width="600" height="600" fill="#cfe6ff"/>' + hills(450, "#9ad66a", "#7cc25a") + f'<path d="M260 610 L300 260 Q400 220 520 270 L560 610 Z" fill="#b8b0a6" {O}/>'
    + eaglenest(410, 270, 1.2) + eagle(400, 220, .65) + eagle(120, 120, .3, False, True))

# p8 deer: a proud deer with tall antlers stands among the trees
P["p8"] = svg("#e0f2e9", peaks("#e0f2e9", 450) + pine(80, 470, .8) + pine(520, 480, .7) + elk(290, 570, 1.05))

# p9 bear: a big hungry bear munches berries from a bush
P["p9"] = svg("#e9f7e0", peaks("#e9f7e0", 450) + berrybush(130, 560, 1.2) + A.sitter(360, 580, 1.4, "bear")
    + "".join(f'<circle cx="{x}" cy="{y}" r="10" fill="#5a3fd0" stroke="{K}" stroke-width="3"/>' for x, y in ((300, 450), (420, 470))))

# p10 many animals: all of them in one meadow — can you name them?
P["p10"] = svg("#cfe6ff", peaks("#cfe6ff", 410) + pine(560, 420, .5) + A.sitter(110, 470, .7, "bear") + elk(330, 470, .55) + eagle(520, 130, .35, True, True)
    + fox(480, 560, .7) + A.rabbit(220, 580, .7, "#b9a89a", "#efe6dc", "#f4b6c2", "sit") + chipmunk(80, 590, .45) + greysquirrel(330, 590, .45)
    + text(300, 80, "?", 70, "#7c4dff", extra=f'stroke="{K}" stroke-width="3"'))

save("in-the-mountains", P)
