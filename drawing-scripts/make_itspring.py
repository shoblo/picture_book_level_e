"""It Is Spring — new pictures for Picture books 3rd.
Spring pops up everywhere: the sun rises over a hill, tulips open, worms pop out of the soil,
seedlings sprout in rows, a bare branch bursts into leaf and blossom, three chicks hatch, a bear,
a rabbit and a squirrel come out of their homes, and a big spring meadow to finish.
Moving parts: things bob up (pop!), eyes blink, petals tilt, butterflies flap, the sun turns."""
import common, math
from b3lib import *
import animals as A

old = borrow("make_pond.py", ["worm"]) | borrow("make_spring.py", ["butterfly"]) | borrow("make_forest.py", ["squirrel"])

def popbits(pts, c="#ffd23f"):
    return part("twinkle", "".join(f'<path d="M{x} {y} l-14 -14 M{x+10} {y-4} v-20 M{x+20} {y} l14 -14" stroke="{c}" stroke-width="6"/>' for x, y in pts))

def tulip(x, y, s=1, c="#ef4b3c", open_=True):
    head = (f'<path d="M-30 -20 Q-34 -70 -10 -80 L0 -50 L10 -80 Q34 -70 30 -20 Q0 0 -30 -20 Z" fill="{c}" {O4}/>' if open_
            else f'<path d="M-20 -20 Q-24 -70 0 -84 Q24 -70 20 -20 Q0 -6 -20 -20 Z" fill="{c}" {O4}/>')
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V110" stroke="{K}" stroke-width="12"/><path d="M0 0 V110" stroke="#3f8f3a" stroke-width="6"/>'
            f'<path d="M0 80 Q-40 40 -30 10 Q-10 50 0 80 Z" fill="#5bbf4a" {O4}/>' + part("bob", head, "50% 100%") + '</g>')

def chick(x, y, s=1, shell=True):
    sh = f'<path d="M-50 0 L-40 -30 L-24 -14 L-8 -36 L8 -14 L24 -36 L40 -14 L50 -30 L54 0 Q50 50 0 54 Q-50 50 -50 0 Z" fill="#fff8ee" {O}/>' if shell else ""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            + part("bob", f'<circle cx="0" cy="-40" r="40" fill="#ffd84a" {O}/>' + part("blink", f'<circle cx="-12" cy="-48" r="5" fill="{K}"/><circle cx="12" cy="-48" r="5" fill="{K}"/>')
                   + part("talk", f'<path d="M-10 -36 L0 -20 L10 -36 Z" fill="#ff9f1c" {O4}/>', "50% 0%") + f'<path d="M-6 -80 q6 -16 14 -4" fill="none" stroke="{K}" stroke-width="4"/>', "50% 100%")
            + sh + '</g>')

def soil(y=360):
    return f'<rect x="-10" y="{y}" width="620" height="{620-y}" fill="#9b6a3c" {O}/>' + "".join(f'<ellipse cx="{x}" cy="{yy}" rx="14" ry="8" fill="#7a5230"/>' for x, yy in ((80, y + 80), (300, y + 160), (500, y + 90), (200, y + 210), (450, y + 220)))

P = {}
# cover: a tulip and a chick under the spring sun, a butterfly passing
P["cover"] = svg("#e9fbe9", f'<rect width="600" height="600" fill="#e9fbe9"/>' + sun(480, 110, 50, face=True) + cloud(120, 90, .8)
    + f'<path d="M-10 420 Q300 380 610 420 V610 H-10 Z" fill="#8bd46a" {O}/>'
    + tulip(130, 410, 1.2, "#ff5fa2") + tulip(210, 440, 1.0, "#ffd23f") + chick(400, 520, 1.3) + part("bob", old["butterfly"](260, 230, 1.6, "#7c4dff")))

# p3 the sun pops up over the hill
P["p3"] = svg("#ffe9c4", f'<rect width="600" height="600" fill="#ffe9c4"/>'
    + part("bob", sun(300, 300, 110, face=True), "50% 100%") + popbits(((150, 200), (430, 200)), "#ff9f1c")
    + f'<path d="M-10 400 Q300 300 610 400 V610 H-10 Z" fill="#8bd46a" {O}/><path d="M-10 480 Q300 430 610 490 V610 H-10 Z" fill="#6cc04a" {O}/>'
    + cloud(100, 100, .8) + cloud(500, 80, .7))

# p4 the flowers pop out: a row of tulips opening
P["p4"] = svg("#fdf0ff", f'<rect width="600" height="600" fill="#fdf0ff"/>' + cloud(470, 80, .8)
    + f'<path d="M-10 470 Q300 440 610 470 V610 H-10 Z" fill="#8bd46a" {O}/>'
    + "".join(tulip(x, 360, 1.4, c, op) for x, c, op in ((80, "#ef4b3c", True), (200, "#ffd23f", True), (320, "#ff5fa2", False), (440, "#7c4dff", True), (540, "#ff9f1c", True)))
    + popbits(((180, 220), (420, 220))))

# p5 the worms pop up out of the soil
P["p5"] = svg("#e9f6ff", f'<rect width="600" height="600" fill="#e9f6ff"/>' + sun(510, 80, 36)
    + f'<path d="M-10 330 H610" stroke="#5bbf4a" stroke-width="30"/>' + soil(340)
    + "".join(f'<ellipse cx="{x}" cy="{y}" rx="40" ry="14" fill="#5a3a20"/>' for x, y in ((170, 450), (420, 470)))
    + part("bob", f'<g transform="translate(170 450) rotate(-80)">' + old["worm"](0, 0, 1.4) + '</g>', "50% 100%")
    + part("bob", f'<g transform="translate(420 470) rotate(-100)">' + old["worm"](0, 0, 1.4) + '</g>', "50% 100%")
    + popbits(((140, 320), (400, 340)), "#ff8fb1"))

# p6 the plants pop up: seedlings in neat rows
sprout = lambda x, y, s=1: part("bob", f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-40" stroke="#3f8f3a" stroke-width="7"/><path d="M0 -36 Q-30 -56 -40 -36 Q-20 -24 0 -36 Z M0 -36 Q30 -56 40 -36 Q20 -24 0 -36 Z" fill="#6cc04a" {O4}/></g>', "50% 100%")
P["p6"] = svg("#e9f6ff", f'<rect width="600" height="600" fill="#e9f6ff"/>' + cloud(110, 80, .8) + sun(500, 80, 36)
    + soil(220) + "".join(f'<path d="M-10 {y} H610" stroke="#7a5230" stroke-width="10"/>' for y in (330, 440, 550))
    + "".join(sprout(x, y, 1.0 + (y - 330) / 400) for y in (330, 440, 550) for x in range(60, 600, 110)))

# p7 the leaves pop out: a branch bursts into leaves and blossom
lv = [(150, 230), (220, 190), (290, 250), (360, 200), (430, 260), (500, 220), (260, 320), (400, 330), (180, 300)]
P["p7"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + cloud(470, 520, .9)
    + f'<path d="M-10 300 Q200 260 340 270 T610 230" fill="none" stroke="{K}" stroke-width="40"/><path d="M-10 300 Q200 260 340 270 T610 230" fill="none" stroke="#8a5a33" stroke-width="26"/>'
    + f'<path d="M260 270 Q300 360 380 380" fill="none" stroke="{K}" stroke-width="20"/><path d="M260 270 Q300 360 380 380" fill="none" stroke="#8a5a33" stroke-width="10"/>'
    + "".join(part("bob", f'<ellipse cx="{x}" cy="{y}" rx="34" ry="16" transform="rotate({(i*40)%160-80} {x} {y})" fill="#6cc04a" {O4}/>', "50% 50%") for i, (x, y) in enumerate(lv))
    + "".join(flower(x, y, .45, "#ffc2d4", 0) for x, y in ((120, 270), (330, 230), (470, 190), (560, 250)))
    + popbits(((200, 150), (420, 140)), "#5bbf4a"))

# p8 the birds pop out: three chicks hatch in the nest
nest = (f'<path d="M110 430 Q300 540 490 430 L470 480 Q300 580 130 480 Z" fill="#a8742f" {O}/>'
        + "".join(f'<path d="M{130+i*28} {460+(i%3)*10} q18 -12 38 4" fill="none" stroke="#7a4f2a" stroke-width="5"/>' for i, _ in enumerate(range(12))))
P["p8"] = svg("#f0fbe6", f'<rect width="600" height="600" fill="#f0fbe6"/>' + cloud(110, 80, .8)
    + f'<path d="M-10 500 Q300 470 610 520" fill="none" stroke="{K}" stroke-width="44"/><path d="M-10 500 Q300 470 610 520" fill="none" stroke="#9a6235" stroke-width="30"/>'
    + chick(200, 440, 1.1) + chick(300, 430, 1.2) + chick(400, 440, 1.1) + nest + popbits(((190, 300), (300, 280), (410, 300))))

# p9 the animals pop out: a bear from its cave, a rabbit from its burrow, a squirrel from its tree
cave = f'<path d="M-10 470 Q60 220 260 240 Q330 260 360 470 Z" fill="#9aa3ad" {O}/><path d="M60 470 Q90 330 180 330 Q250 340 270 470 Z" fill="#3d3a3a" {O}/>'
P["p9"] = svg("#e9f7ff", f'<rect width="600" height="600" fill="#e9f7ff"/>' + cloud(470, 80, .8)
    + f'<path d="M-10 460 Q300 430 610 460 V610 H-10 Z" fill="#8bd46a" {O}/>' + cave
    + part("bob", A.sitter(170, 520, .55, "bear"), "50% 100%") + tree(520, 460, .7)
    + old["squirrel"](500, 300, .45) + f'<ellipse cx="400" cy="540" rx="60" ry="20" fill="#5a3a20"/>'
    + part("bob", A.rabbit(400, 540, .45), "50% 100%"))

# p10 spring pops out everywhere: the whole meadow at once
P["p10"] = svg("#e6f7ff", f'<rect width="600" height="600" fill="#e6f7ff"/>' + sun(500, 100, 50, face=True) + cloud(140, 90, .8)
    + f'<path d="M-10 400 Q300 360 610 400 V610 H-10 Z" fill="#8bd46a" {O}/>' + tree(90, 440, .6)
    + "".join(tulip(x, 450, .9, c) for x, c in ((210, "#ef4b3c"), (280, "#ffd23f"), (560, "#7c4dff")))
    + chick(420, 560, .8) + A.rabbit(330, 590, .4) + part("bob", old["butterfly"](300, 220, 1.4, "#ff9f1c") + old["butterfly"](380, 300, 1.0, "#2f9be1"))
    + popbits(((150, 260), (450, 300), (250, 340))))

save("it-is-spring", P)
