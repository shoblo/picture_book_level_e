"""City Animals — new pictures for Picture books 6th.
Animals that share the city with people: pigeons on the plaza, a mouse with a dropped cracker, geese and
ducks on the park pond, a squirrel building a leafy nest, a girl feeding pigeons, an opossum on a fence at
night, a hawk's nest on a skyscraper ledge, dogs in the park, a raccoon in a trash bin, and a boy at his
window spotting the animals in his own street.  Moving parts: eyes blink, wings flap, tails wag, pigeons
peck (tilt), stars twinkle, water drifts."""
from b6lib import *

F = borrow6("make_forest.py", ["squirrel"])
F.update(borrow6("make_opposites.py", ["mouse"]))
squirrel, mouse = F["squirrel"], F["mouse"]

def pigeon(x, y, s=.45, flip=False, flapping=False):
    return A.bird(x, y, s, "#9aa6b8", "#c7cfdb", "#7d889c", beak="#e0a06a", flip=flip, flapping=flapping, head="#7d8fb0")

def hawk(x, y, s=.6, flip=False, flapping=False):
    return A.bird(x, y, s, "#a0683a", "#f2e2cc", "#7a4a22", beak="#ffd23f", hook=True, flip=flip, flapping=flapping)

def goose(x, y, s=1, flip=False):
    return duck(x, y, s, flip, c="#a8988a", head="#2b2b2b")

def opossum(x, y, s=1, flip=False):
    """an opossum walking, side view facing right, feet at y"""
    f = -1 if flip else 1
    g = (part("wag", f'<path d="M-90 -50 Q-160 -40 -170 -110 Q-172 -130 -150 -126" fill="none" stroke="{K}" stroke-width="20"/><path d="M-90 -50 Q-160 -40 -170 -110 Q-172 -130 -150 -126" fill="none" stroke="#f4b6c2" stroke-width="11"/>', "100% 50%")
         + "".join(f'<rect x="{lx}" y="-40" width="22" height="40" rx="8" fill="#3d3d48" {O4}/>' for lx in (-70, -30, 30, 60))
         + f'<ellipse cx="0" cy="-70" rx="100" ry="56" fill="#b9bcc4" {O}/><path d="M-60 -110 q20 -10 40 0 M0 -120 q20 -10 40 0" fill="none" stroke="#fff" stroke-width="6"/>'
         + f'<path d="M80 -110 Q140 -120 170 -70 Q150 -56 120 -60 Q90 -50 70 -70 Z" fill="#f6f2ec" {O}/><circle cx="170" cy="-72" r="9" fill="#ff8fa3" {O4}/>'
         + f'<circle cx="86" cy="-128" r="20" fill="#2b2b3b" {O4}/>' + part("blink", f'<circle cx="118" cy="-96" r="7" fill="{K}"/>'))
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{g}</g>'

def trashbin(x, y, s=1, lid_open=False):
    lid = (f'<path d="M-70 -150 L60 -230 L76 -214 L-54 -134 Z" fill="#3f8f5a" {O4}/>' if lid_open else f'<rect x="-80" y="-170" width="160" height="22" rx="8" fill="#3f8f5a" {O4}/>')
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 0 L-80 -150 H80 L70 0 Z" fill="#5fb37a" {O}/>'
            f'<path d="M-40 -130 L-34 -20 M0 -130 V-20 M40 -130 L34 -20" stroke="{K}" stroke-width="4" opacity=".4"/>{lid}</g>')

def peel(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 Q-30 -10 -40 30 M0 0 Q30 -10 40 30 M0 0 Q0 -10 4 36" fill="none" stroke="#ffd84a" stroke-width="16"/><path d="M-6 -20 h12 v22 h-12 Z" fill="#ffd84a" {O4}/></g>'

def park(sky="#dff3ff", gy=430):
    return f'<rect width="600" height="600" fill="{sky}"/>' + skyline(gy - 20, seed=3) + f'<path d="M-10 {gy} Q300 {gy - 20} 610 {gy} V610 H-10 Z" fill="#9ad66a" {O}/>'

def parkbench(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-110" y="-120" width="220" height="20" rx="6" fill="#c98a4b" {O4}/><rect x="-110" y="-90" width="220" height="20" rx="6" fill="#c98a4b" {O4}/>'
            f'<rect x="-120" y="-56" width="240" height="22" rx="6" fill="#c98a4b" {O4}/><path d="M-96 -34 V0 M96 -34 V0" stroke="{K}" stroke-width="10"/></g>')

def nest(x, y, s=1, eggs=0):
    e = "".join(f'<ellipse cx="{ex}" cy="-26" rx="13" ry="16" fill="#e8f0d8" {O4}/>' for ex in (-18, 4, 26)[:eggs])
    return f'<g transform="translate({x} {y}) scale({s})">{e}<path d="M-70 -24 Q0 20 70 -24 Q60 6 0 10 Q-60 6 -70 -24 Z" fill="#b5793f" {O}/><path d="M-60 -12 L50 -4 M-50 0 L60 -14" stroke="#7a4a22" stroke-width="4"/></g>'

def seeds(pts):
    return "".join(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="3" fill="#c9a25a" stroke="{K}" stroke-width="2"/>' for x, y in pts)

P = {}
# cover: in a city park a squirrel sits on a bench, pigeons strut below, and a raccoon peeks from a bin
P["cover"] = svg("#dff3ff", park() + parkbench(250, 520, 1.1) + squirrel(250, 386, .55) + pigeon(120, 560, .42) + pigeon(390, 570, .38, True)
    + trashbin(510, 580, .9) + biped(510, 470, .38, "raccoon", ((-80, -280), (80, -280)), "look"))

# p3 many people and animals: on a busy sidewalk a man walks his dog, kids pass by, pigeons hop and a sparrow perches
P["p3"] = svg("#dff3ff", street("#dff3ff", 470) + "".join(building(x, 470, w, h, c) for x, w, h, c in ((-10, 140, 330, "#9bb7d4"), (140, 120, 260, "#ffd27a"), (270, 150, 380, "#b9a0e8"), (430, 180, 300, "#9ad6c8")))
    + person("dad", 110, 590, .55) + standdog(220, 590, .55) + person("zoe", 380, 590, .45, wave=True) + person("leo", 470, 590, .48)
    + pigeon(300, 600, .35) + pigeon(560, 596, .33, True) + A.bird(80, 250, .3, "#c9783a", "#f2e2cc", "#8a4b2a"))

# p4 mice: by the wall of an alley, a grey mouse nibbles a dropped cracker under a bench
P["p4"] = svg("#f0e6d8", f'<rect width="600" height="600" fill="#f0e6d8"/>' + "".join(f'<rect x="{x}" y="{y}" width="110" height="50" fill="#e0a07a" stroke="#c47a5a" stroke-width="4"/>' for y in range(0, 420, 56) for x in range(-50 + (y // 56 % 2) * 55, 600, 115))
    + f'<rect y="420" width="600" height="180" fill="#b8b0a6"/><path d="M0 420 H600" stroke="{K}" stroke-width="6"/>' + parkbench(390, 560, 1.4)
    + mouse(260, 560, 1.4) + f'<rect x="120" y="520" width="70" height="56" rx="6" fill="#f2c46a" {O4} transform="rotate(-12 155 548)"/>'
    + "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#c9a25a"/>' for x, y in ((150, 590), (200, 580), (220, 592))))

# p5 geese and ducks: on the park pond, two geese and a mother duck with ducklings glide by
P["p5"] = svg("#dff3ff", park("#dff3ff", 380) + f'<ellipse cx="300" cy="490" rx="330" ry="120" fill="#5ab8e6" {O}/>'
    + part("drift", '<path d="M100 520 q20 -10 40 0 M420 560 q20 -10 40 0" fill="none" stroke="#fff" stroke-width="6"/>')
    + goose(140, 470, .9) + goose(270, 440, .7) + duck(430, 520, .8, True) + duck(540, 540, .45, True, baby=True) + duck(500, 470, .4, True, baby=True))

# p6 squirrels: a squirrel climbs a tree with a mouthful of leaves to its round leafy nest
drey = f'<circle cx="380" cy="190" r="56" fill="#c98a4b" {O}/>' + "".join(f'<ellipse cx="{380 + dx}" cy="{190 + dy}" rx="20" ry="10" fill="#e8a44a" {O4} transform="rotate({r} {380 + dx} {190 + dy})"/>' for dx, dy, r in ((-30, -20, 30), (20, -30, -20), (0, 10, 10), (30, 20, 40), (-20, 30, -30)))
P["p6"] = svg("#e8f6ff", f'<rect width="600" height="600" fill="#e8f6ff"/>' + skyline(560, seed=5) + f'<rect x="230" y="60" width="90" height="560" fill="#a0683a" {O}/>'
    + f'<path d="M300 260 L470 170 M260 380 L100 300" stroke="{K}" stroke-width="30"/><path d="M300 260 L470 170 M260 380 L100 300" stroke="#a0683a" stroke-width="18"/>'
    + drey + f'<circle cx="120" cy="80" r="70" fill="#5bbf4a" {O}/><circle cx="520" cy="110" r="70" fill="#5bbf4a" {O}/>'
    + f'<g transform="rotate(-70 270 420)">{squirrel(270, 420, .6)}</g>')

# p7 pigeons: Zoe scatters seed in the plaza and pigeons crowd around; one flutters down
P["p7"] = svg("#fff4e0", f'<rect width="600" height="600" fill="#fff4e0"/>' + skyline(420, seed=1) + f'<rect y="420" width="600" height="180" fill="#d7dde3"/>'
    + "".join(f'<path d="M{x} 420 L{x - 60} 600" stroke="#b8c0ca" stroke-width="4"/>' for x in range(60, 700, 120))
    + person("zoe", 180, 580, .6, wave=True) + seeds([(300, 520), (340, 540), (380, 510), (420, 560), (260, 560)])
    + part("tilt", pigeon(330, 590, .4) + pigeon(450, 560, .38, True), "50% 90%") + pigeon(530, 600, .42, True) + pigeon(420, 260, .4, True, True))

# p8 opossums: under the moon an opossum creeps along a backyard fence
P["p8"] = svg("#2c3a6b", nightsky("#2c3a6b") + moon(480, 100, 46) + f'<rect y="420" width="600" height="180" fill="#3f6a4a"/>'
    + "".join(f'<path d="M{x} 520 V340 l30 -30 l30 30 V520 Z" fill="#c9a77a" {O4}/>' for x in range(-20, 620, 70)) + f'<rect x="-10" y="372" width="620" height="22" fill="#b8925a" {O4}/>'
    + opossum(300, 372, .9) + part("twinkle", stars([(100, 90, .8), (240, 160, .6), (360, 60, .7)], "#fff36b")))

# p9 hawks: on a skyscraper ledge high above the street, a hawk guards a nest with three chicks
chicks = "".join(A.bird(x, 300, .22, "#f2e2cc", "#fff8ea", "#e0c9a6", beak="#ffd23f") for x in (330, 380, 430))
P["p9"] = svg("#cfe6ff", f'<rect width="600" height="600" fill="#cfe6ff"/>' + cloud(120, 120, .8) + building(240, 640, 360, 560, "#9bb7d4", "#dfefff", 8, 5)
    + f'<rect x="220" y="320" width="400" height="30" fill="#7d8fb0" {O}/>' + chicks + nest(380, 330, 1.2) + hawk(160, 260, .7, False, True))

# p10 dogs: in the park a girl walks her pup, a man throws a ball and his dog runs for it
P["p10"] = svg("#e8f7d6", park("#e8f7d6", 420) + tree(80, 460, .6) + person("nina", 160, 590, .55, over=f'<path d="M92 -226 Q200 -150 260 -60" fill="none" stroke="#ef4b3c" stroke-width="6"/>')
    + runpup(260, 585, .55) + person("uncle", 540, 580, .55, wave=True) + runpup(430, 596, .45, "#5a3a24", "#2f9be1") + part("bob", f'<circle cx="420" cy="230" r="18" fill="#ffd23f" {O4}/>'))

# p11 raccoons: at night a masked raccoon pops out of a trash bin holding a banana peel
P["p11"] = svg("#2c3a6b", nightsky("#2c3a6b") + moon(100, 90, 40) + f'<rect y="440" width="600" height="160" fill="#7d8794"/><path d="M0 440 H600" stroke="{K}" stroke-width="6"/>'
    + "".join(building(x, 440, w, h, "#4a5a8a", "#ffe37a") for x, w, h in ((170, 140, 300), (330, 120, 220), (470, 150, 340)))
    + biped(300, 470, .75, "raccoon", ((-150, -260), (120, -250)), "look", held=peel(-160, -280, 1.1)) + trashbin(300, 590, 1.3, lid_open=True)
    + trashbin(500, 590, .9))

# p12 do you see animals where you live?  Sam looks out of his window at a cat on the fence, a robin and a squirrel
view = (yard("#dff3ff", 380, "#9ad66a", False) + f'<rect x="60" y="330" width="480" height="20" fill="#c9a77a" {O4}/>' + sitcat(200, 330, .45)
        + A.bird(400, 330, .3, "#8a5a33", "#ff8a4a", "#6a4a2a") + squirrel(470, 460, .45, True) + tree(500, 380, .5))
P["p12"] = svg("#ffe9c9", f'<rect width="600" height="600" fill="#ffe9c9"/>' + in_circle(view, 300, 260, 230, "winview")
    + f'<circle cx="300" cy="260" r="230" fill="none" stroke="#c98a4b" stroke-width="24"/><circle cx="300" cy="260" r="230" fill="none" {O}/><path d="M70 260 H530 M300 30 V490" stroke="#c98a4b" stroke-width="14"/>'
    + cut_below(bust("sam", 300, 470, .6, expr="lookup"), 560, "samwin") + f'<rect x="40" y="540" width="520" height="60" rx="10" fill="#c98a4b" {O}/>'
    + text(520, 80, "?", 80, "#7c4dff", extra=f'stroke="{K}" stroke-width="3"'))

save("city-animals", P)
