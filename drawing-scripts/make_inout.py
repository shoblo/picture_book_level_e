"""In and Out — new pictures for Picture books 2nd.
Dogs, cats, cows and pigs jump into a mud puddle and climb out muddy.
Dogs and cats are the pets critters (animals.critter); cows and pigs come from animals.baby.
Moving parts: tails wag, eyes blink, mud drops fly (bob), splashes twinkle."""
import common
from pb2 import K, svg, save, part, stars, cloud, sun
from animals import critter, baby, KITTENS

MUD = "#8a6440"
DOG1 = [("#c98a4b", "#d9a066"), ("#f3dcb8", "#f7e6cc"), ("#7a4f2a", "#8a5a33")]
DOG2 = [("#c98a4b", "#ffffff"), ("#f3dcb8", "#fff7ea"), ("#7a4f2a", "#2b2118")]

def yard(sky="#dff3ff"):
    fence = "".join(f'<rect x="{x}" y="250" width="34" height="150" rx="6" fill="#fff4e0" stroke="{K}" stroke-width="5"/>' for x in range(10, 600, 70))
    return (f'<rect width="600" height="600" fill="{sky}"/>' + sun(110, 110, 44) + cloud(470, 100) + cloud(300, 170, .6) + fence
            + f'<rect x="-10" y="290" width="620" height="20" fill="#fff4e0" stroke="{K}" stroke-width="5"/>'
            f'<rect x="-10" y="370" width="620" height="240" fill="#8bd46a" stroke="{K}" stroke-width="5"/>')

def puddle(cx=300, cy=500, rx=230, ry=70):
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{MUD}" stroke="{K}" stroke-width="6"/>'
            f'<path d="M{cx-120} {cy-10} q30 -20 60 0 M{cx+40} {cy+20} q30 -20 60 0 M{cx-40} {cy+36} q20 -12 40 0" fill="none" stroke="#6b4a2e" stroke-width="6"/>')

def drops(pts, c=MUD):
    return part("bob", "".join(f'<path d="M{x} {y} q-10 16 0 22 q10 -6 0 -22 Z" fill="{c}" stroke="{K}" stroke-width="3"/>' for x, y in pts))

def lines(x, y):
    return f'<path d="M{x} {y} l-60 -60 M{x+30} {y-10} l-60 -60 M{x-20} {y+30} l-50 -50" stroke="{K}" stroke-width="6" opacity=".4"/>'

def splash(cx, cy):
    """mud drops jumping up out of the puddle"""
    d = "".join(f'<ellipse cx="{cx+dx}" cy="{cy-dy}" rx="{r}" ry="{r*1.3:.0f}" fill="{MUD}" stroke="{K}" stroke-width="3"/>'
                for dx, dy, r in ((-120, 30, 10), (-70, 70, 13), (-20, 90, 9), (40, 80, 12), (90, 60, 10), (130, 26, 8)))
    return part("twinkle", d)

def spots(pts, r=16):
    return "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.75:.0f}" fill="{MUD}" opacity=".9"/>' for x, y in pts)

def jumper(svg_body, x, y, rot):
    return f'<g transform="translate({x} {y}) rotate({rot})">{svg_body}</g>'

def muddy_critter(x, y, s, kind, cols):
    return f'<g transform="translate({x} {y}) scale({s})">' + critter(0, 0, 1, kind, cols) + spots([(-40, -40), (30, -70), (10, -10), (-20, -150), (50, -20)]) + '</g>'

def muddy_baby(x, y, s, kind, flip=False):
    sp = spots([(-60, -150), (10, -130), (60, -170), (-20, -60), (60, -40), (110, -220)], 18)
    f = -1 if flip else 1
    return f'<g transform="translate({x} {y}) scale({s*f} {s})">' + baby(0, 0, 1, kind) + sp + '</g>'

pages = {}
pages["cover"] = svg("#e6f4ff", yard("#e6f4ff") + puddle(300, 500, 250, 80) + splash(300, 470)
    + jumper(critter(0, 0, .6, "dog", DOG1), 200, 360, -25) + jumper(critter(0, 0, .55, "cat", KITTENS[0]), 420, 340, 25)
    + baby(110, 590, .55, "pig") + baby(490, 595, .55, "cow", flip=True) + drops([(240, 380), (360, 370), (300, 340)]))

# dogs go in / out
pages["p3"] = svg("#e6f4ff", yard() + puddle() + splash(300, 480) + lines(200, 230)
    + jumper(critter(0, 0, .75, "dog", DOG1), 230, 420, -30) + jumper(critter(0, 0, .65, "dog", DOG2), 430, 330, -20))
pages["p4"] = svg("#e6f4ff", yard() + puddle(300, 520, 170, 50)
    + muddy_critter(140, 580, .8, "dog", DOG1) + muddy_critter(470, 580, .72, "dog", DOG2) + drops([(90, 300), (220, 290), (400, 300), (520, 320)]))
# cats go in / out
pages["p5"] = svg("#f3ecff", yard("#f3ecff") + puddle() + splash(300, 480) + lines(190, 220)
    + jumper(critter(0, 0, .72, "cat", KITTENS[1]), 230, 420, -30) + jumper(critter(0, 0, .65, "cat", KITTENS[0]), 430, 330, -25))
pages["p6"] = svg("#f3ecff", yard("#f3ecff") + puddle(300, 520, 170, 50)
    + muddy_critter(140, 580, .78, "cat", KITTENS[1]) + muddy_critter(470, 580, .72, "cat", KITTENS[0]) + drops([(100, 320), (230, 300), (400, 310), (520, 330)]))
# cows go in / out
pages["p7"] = svg("#e9f8e6", yard("#e9f8e6") + puddle(300, 520, 260, 70) + splash(320, 500) + lines(120, 260)
    + jumper(baby(0, 0, .7, "cow"), 130, 420, 18) + jumper(baby(0, 0, .62, "cow"), 380, 330, 22))
pages["p8"] = svg("#e9f8e6", yard("#e9f8e6") + puddle(300, 530, 160, 45)
    + muddy_baby(120, 590, .72, "cow") + muddy_baby(480, 595, .66, "cow", flip=True) + drops([(110, 300), (250, 320), (420, 300), (540, 340)]))
# pigs go in
pages["p9"] = svg("#fff0e6", yard("#fff0e6") + puddle(300, 520, 260, 70) + splash(320, 500) + lines(120, 260)
    + jumper(baby(0, 0, .8, "pig"), 150, 450, 20) + jumper(baby(0, 0, .7, "pig"), 390, 360, 25))
# oh boy, mud! pigs happily rolling in it
roll = f'<g transform="translate(450 350) rotate(180)">' + baby(0, 0, .65, "pig") + spots([(-30, -60), (40, -50), (0, -100)]) + '</g>'
pages["p10"] = svg("#fff0e6", yard("#fff0e6") + puddle(300, 500, 270, 90)
    + f'<g transform="translate(190 540) scale(.75)">' + baby(0, 0, 1, "pig") + spots([(-40, -80), (30, -60), (90, -200), (-60, -120)], 20) + '</g>'
    + roll + drops([(100, 300), (200, 260), (320, 280), (450, 250), (540, 300)]) + stars([(80, 80, 1), (300, 60, .8)], "#ff8fb1"))

save("in-and-out", pages)
