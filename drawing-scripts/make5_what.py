"""What? — new pictures for Picture books 5th.
Curious Cat (a yellow kitten with a blue bandana) keeps asking what there is to eat, and Mother Cat (a big brown
cat in a pink flowered smock) always answers "Fish": fish popping out of the toaster at breakfast, a jar of fish
crackers for morning snack, a fish sandwich at a picnic for lunch, a fish caught at the pond for afternoon snack,
a fish on a platter for dinner — until Curious Cat, sitting among fish bones, begs for pizza.
Moving parts: eyes blink, tails wag, the toaster fish bob, the question mark bobs, hearts twinkle, ripples drift."""
from b5lib import *

def kitchen(wall="#fff3d6", floor="#e6c79a", fy=470):
    return (f'<rect width="600" height="600" fill="{wall}"/>' + "".join(f'<rect x="{tx}" y="60" width="40" height="40" fill="#ffe2a8"/>' for tx in range(20, 600, 80))
            + f'<rect y="{fy}" width="600" height="{600 - fy}" fill="{floor}"/><path d="M0 {fy} H600" stroke="{K}" stroke-width="5"/>')

def counter(y=420, x0=-10, x1=610, c="#c98a4b"):
    return f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="{610 - y}" fill="{c}" {O}/><rect x="{x0}" y="{y - 16}" width="{x1 - x0}" height="22" rx="6" fill="#e8b468" {O}/>'

def ask(x, y, s=1):
    return part("bob", text(x, y, "?", int(90 * s), "#2f9be1"))

def fishy(x, y, s=1, rot=0, c="#ffd23f"):
    return f'<g transform="rotate({rot} {x} {y})">' + fish(x, y, s, c, "#ff9f43") + '</g>'

P = {}
# cover: Curious Cat and Mother Cat; two fish leap out of a toaster
P["cover"] = svg("#c9f0b0", kitchen("#c9f0b0", "#c98a4b", 480) + counter(470) + curious(130, 560, .8) + mothercat(330, 560, 1.0)
    + toaster(500, 470, .8) + part("bob", fishy(470, 300, .7, -60) + fishy(540, 240, .7, 60)))

# p3 "What?" asked Curious Cat.  Curious Cat looks up at Mother Cat with a big question mark
P["p3"] = svg("#ffe9f2", f'<rect width="600" height="600" fill="#ffe9f2"/><rect y="500" width="600" height="100" fill="#f7c6d9"/>' + mothercat(390, 580, 1.4) + curious(140, 580, .9) + ask(120, 200, 1.3))

# p4 "What is for breakfast?" ... "Fish," said Mother Cat.  Breakfast: fish pop up out of the toaster
P["p4"] = svg("#fff3d6", kitchen() + counter(430) + toaster(300, 430, 1.0) + part("bob", fishy(270, 240, .8, -70) + fishy(340, 210, .8, -110))
    + mothercat(500, 600, .9) + curious(110, 600, .7) + ask(110, 330, .8))

# p5 "What is for morning snack?" ... Mother Cat said, "Fish."  A glass jar of fish crackers on the table
P["p5"] = svg("#e6f4ff", kitchen("#e6f4ff", "#b9d4e8") + table(300, 470, 460, 130, "#e8b468") + f'<rect x="230" y="230" width="140" height="160" rx="20" fill="#e6f6ff" fill-opacity=".7" {O}/><rect x="240" y="210" width="120" height="30" rx="8" fill="#ef4b3c" {O4}/>'
    + "".join(fishy(fx, fy, .35, r, "#e8a050") for fx, fy, r in ((270, 360, 10), (330, 350, -20), (290, 310, 30), (340, 290, 0), (280, 260, -10)))
    + mothercat(480, 590, .8) + curious(110, 590, .65) + ask(100, 360, .7))

# p6 "What can I have for lunch?" ... "Fish is for lunch," said Mother Cat.  A picnic on a checked blanket: a fish sandwich
sandwich = (f'<g transform="translate(300 430)"><ellipse rx="90" ry="26" fill="#e8b060" {O4}/>' + fishy(0, -24, .6, 0, "#ff9f43") + f'<path d="M-90 -40 Q0 -100 90 -40 Z" fill="#e8b060" {O4}/>'
            + "".join(f'<circle cx="{sx}" cy="-60" r="4" fill="#fff8e0"/>' for sx in (-40, 0, 40)) + '</g>')
P["p6"] = svg("#d6f0ff", f'<rect width="600" height="600" fill="#d6f0ff"/>' + hills(360, "#9fdc6a", "#7fc35a") + tree(80, 380, .7)
    + f'<path d="M80 600 L170 400 H450 L540 600 Z" fill="#ef4b3c" {O}/>' + "".join(f'<path d="M{100 + k * 40} 600 L{180 + k * 26} 400" stroke="#fff" stroke-width="10" opacity=".6"/>' for k in range(11))
    + sandwich + curious(130, 560, .55) + mothercat(480, 580, .75) + ask(120, 320, .7))

# p7 "What is for afternoon snack?" ... "Fish," said Mother Cat.  By the pond Mother Cat lands a fish on her rod; Curious holds a bucket
P["p7"] = svg("#cfeaff", f'<rect width="600" height="600" fill="#cfeaff"/>' + sun(510, 80, 36) + f'<rect y="360" width="600" height="240" fill="#5ab8d6"/><path d="M0 360 H600" stroke="{K}" stroke-width="5"/>'
    + part("drift", f'<path d="M80 440 q20 -8 40 0 t40 0 M380 520 q20 -8 40 0 t40 0" fill="none" stroke="#fff" stroke-width="5"/>')
    + f'<path d="M-10 600 Q100 440 340 460 Q380 520 390 610 Z" fill="#8bd46a" {O}/>'
    + mothercat(220, 560, .9) + f'<path d="M300 420 L470 200" stroke="#7a5030" stroke-width="10" stroke-linecap="round"/><path d="M470 200 Q490 260 480 320" fill="none" stroke="{K}" stroke-width="3"/>'
    + part("bob", fishy(480, 350, .8, 80, "#ff8a7a")) + curious(80, 580, .5) + ask(70, 380, .6))

# p8 "What are we having for dinner?" ... "For dinner we are having fish," said Mother Cat.  a big fish on a platter is on the table
P["p8"] = svg("#ffe9cc", kitchen("#ffe9cc", "#d9a066") + table(260, 500, 420, 120, "#c98a4b") + chair(110, 520, .8) + curious(110, 470, .55)
    + mothercat(470, 590, .95) + f'<ellipse cx="300" cy="350" rx="150" ry="24" fill="#ffffff" {O}/>' + fish(300, 326, 1.0, "#b98a5a", "#8a6a4a")
    + part("twinkle", f'<path d="M250 250 q-10 -30 0 -50 M300 240 q-10 -30 0 -50 M350 250 q-10 -30 0 -50" fill="none" stroke="#c9ced6" stroke-width="6" stroke-linecap="round"/>'))

# p9 "Fish, fish, fish," said Curious Cat. "All we have is fish."  Curious Cat sits in a heap of fish bones, fed up
bones = "".join(fishbones(bx, by, .9, r) for bx, by, r in ((120, 470, 20), (480, 470, -20), (150, 300, -30), (450, 290, 30), (300, 560, 0), (90, 560, 10), (510, 560, -10)))
P["p9"] = svg("#eef6e0", f'<rect width="600" height="600" fill="#eef6e0"/>' + bones + curious(300, 520, 1.1)
    + part("bob", f'<path d="M400 120 q30 -20 50 10 q20 30 -20 40 q-40 10 -20 40" fill="none" stroke="{K}" stroke-width="8" stroke-linecap="round"/><path d="M180 140 l40 30 M220 140 l-40 30" stroke="{K}" stroke-width="8" stroke-linecap="round"/>'))

# p10 "Please, please can I have pizza? No more fish, please," said Curious Cat.  Curious Cat dreams of pizza in a big thought bubble
P["p10"] = svg("#fff4d6", f'<rect width="600" height="600" fill="#fff4d6"/><rect y="500" width="600" height="100" fill="#ffd9a8"/>' + curious(180, 580, 1.0)
    + f'<circle cx="270" cy="330" r="14" fill="#fff" {O4}/><circle cx="310" cy="290" r="20" fill="#fff" {O4}/>' + blob([(420, 170, 100), (330, 160, 70), (510, 160, 70), (420, 100, 70), (420, 230, 70)], "#ffffff", K, 6)
    + pizza(420, 170, 1.0) + "".join(part("twinkle", heart(hx, hy, .4)) for hx, hy in ((80, 120), (560, 380), (60, 340))))

save("what", P)
