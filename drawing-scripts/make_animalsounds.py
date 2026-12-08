"""Animal Sounds — new pictures for Picture books 3rd.
Each animal says its sound in a speech bubble: a dog at the garden gate, a cat on the windowsill,
a cow by the barn, a pig in the mud, a mother bird feeding chicks, a duck family, a snake on a
rock, bees at the hive, a lion on a rock, and Dad asleep in his armchair.
Moving parts: bubbles bob, tails wag, eyes blink, wings flap, notes twinkle, Zs drift."""
import common, math
from b3lib import *
import animals as A, kids as KD, make_family as MF

old = borrow("make_pond.py", ["duck", "lily"]) | borrow("make_farm.py", ["barn"])

def field(bg, gy=420, gc="#8bd46a"):
    return f'<rect width="600" height="600" fill="{bg}"/>' + cloud(120, 90, .85) + cloud(460, 70, .7) + f'<path d="M-10 {gy} Q300 {gy-40} 610 {gy} V610 H-10 Z" fill="{gc}" {O}/>'

def fence(y=420, c="#fff8ee"):
    return (f'<rect x="-10" y="{y-80}" width="620" height="16" fill="{c}" {O4}/><rect x="-10" y="{y-40}" width="620" height="16" fill="{c}" {O4}/>'
            + "".join(f'<path d="M{x} {y} V{y-110} L{x+16} {y-126} L{x+32} {y-110} V{y} Z" fill="{c}" {O4}/>' for x in range(0, 600, 60)))

P = {}
# cover: farmyard sing-along
P["cover"] = svg("#e3f4ff", field("#e3f4ff", 400) + old["barn"](150, 420, .75)
    + A.baby(390, 520, .9, "cow") + hen(140, 560, .8) + old["duck"](300, 575, .6)
    + notes(((300, 180, 1), (380, 120, .8), (470, 200, .9)), "#ef4b3c"))

# p3 dogs bark: a dog at the garden gate
P["p3"] = svg("#e9f6ff", field("#e9f6ff", 430) + fence(440) + bush(80, 450, .9) + bush(520, 460, .8, "#5bbf4a")
    + A.critter(300, 570, 1.05, "dog") + bubble(450, 190, "Woof!", 50, "left") + lines(390, 300, 3, -30, 34))

# p4 cats meow: a cat on the windowsill next to its bowl
win = (f'<rect width="600" height="600" fill="#ffe9d2"/>'
       f'<rect x="90" y="40" width="420" height="330" rx="16" fill="#cfeaff" {O}/>' + cloud(220, 140, .8) + sun(420, 120, 34)
       + f'<path d="M300 40 V370 M90 205 H510" stroke="{K}" stroke-width="10"/><path d="M300 40 V370 M90 205 H510" stroke="#fff" stroke-width="4"/>'
       + f'<path d="M40 30 Q70 200 50 380 H100 Q80 200 110 30 Z" fill="#ff8fb1" {O}/><path d="M560 30 Q530 200 550 380 H500 Q520 200 490 30 Z" fill="#ff8fb1" {O}/>'
       + f'<rect x="20" y="370" width="560" height="40" rx="10" fill="#d99a5b" {O}/><rect x="-10" y="410" width="620" height="200" fill="#f6dcb8" {O}/>')
P["p4"] = svg("#ffe9d2", win + A.critter(270, 375, .95, "cat", A.KITTENS[2])
    + f'<path d="M420 330 H520 Q514 370 470 370 Q426 370 420 330 Z" fill="#ef4b3c" {O}/><ellipse cx="470" cy="330" rx="50" ry="8" fill="#fff" {O4}/>'
    + bubble(140, 470, "Meow!", 50, "right"))

# p5 cows moo: a cow in the field, the barn far behind
P["p5"] = svg("#e8f7ff", field("#e8f7ff", 380) + old["barn"](480, 380, .5) + bush(70, 400, .7)
    + A.baby(250, 550, 1.15, "cow") + bubble(150, 190, "Moo!", 54, "right")
    + "".join(flower(x, 560, .6, c, 0) for x, c in ((470, "#ffd23f"), (540, "#ff5fa2"), (60, "#fff"))))

# p6 pigs oink: a pig splashing in the mud
P["p6"] = svg("#fff3e0", field("#fff3e0", 400, "#a8d86a") + fence(400, "#f0c890")
    + f'<ellipse cx="300" cy="520" rx="250" ry="60" fill="#9b6a3c" {O}/>'
    + part("bob", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#9b6a3c" {O4}/>' for x, y, r in ((110, 460, 12), (500, 450, 10), (470, 420, 7))))
    + A.baby(300, 530, 1.25, "pig") + bubble(140, 200, "Oink!", 50, "right"))

# p7 birds chirp: mother bird brings a worm to three hungry chicks
def chick(x, y, c="#ffd84a"):
    return (f'<g transform="translate({x} {y})"><circle r="30" fill="{c}" {O}/>'
            + part("talk", f'<path d="M-10 -40 L0 -70 L10 -40 Z" fill="#ff9f1c" {O4}/>', "50% 100%")
            + part("blink", f'<circle cx="-12" cy="-12" r="5" fill="{K}"/><circle cx="12" cy="-12" r="5" fill="{K}"/>') + '</g>')
nest = (f'<path d="M180 400 Q300 470 420 400 L410 440 Q300 500 190 440 Z" fill="#a8742f" {O}/>'
        + "".join(f'<path d="M{190+i*24} {420+(i%3)*8} q16 -10 34 4" fill="none" stroke="#7a4f2a" stroke-width="5"/>' for i in range(10)))
P["p7"] = svg("#e9fbe9", f'<rect width="600" height="600" fill="#e9fbe9"/>' + cloud(110, 90, .8)
    + f'<path d="M-10 470 Q300 420 610 480" fill="none" stroke="{K}" stroke-width="42"/><path d="M-10 470 Q300 420 610 480" fill="none" stroke="#9a6235" stroke-width="28"/>'
    + "".join(f'<ellipse cx="{x}" cy="{y}" rx="36" ry="16" transform="rotate({r} {x} {y})" fill="#6cc04a" {O4}/>' for x, y, r in ((80, 500, 20), (540, 510, -20), (500, 430, 30)))
    + chick(240, 400) + chick(300, 390, "#ffe47a") + chick(360, 400) + nest
    + A.bird(470, 230, .7, "#ef4b3c", "#ffd0c4", "#b8321f", flip=True, flapping=True)
    + f'<path d="M350 240 q10 -14 20 0 t20 0" fill="none" stroke="#ff8fb1" stroke-width="8"/>'
    + bubble(170, 200, "Chirp!", 46, "right"))

# p8 ducks quack: a duck family swims across the pond
P["p8"] = svg("#e3f6ff", f'<rect width="600" height="600" fill="#e3f6ff"/>' + sun(500, 80, 36)
    + f'<path d="M-10 290 Q300 250 610 290 V330 H-10 Z" fill="#8bd46a" {O}/><rect x="-10" y="320" width="620" height="290" fill="#5ac8f5" {O}/>'
    + part("drift", "".join(f'<path d="M{x} {y} q20 -10 40 0 t40 0" fill="none" stroke="#fff" stroke-width="6"/>' for x, y in ((60, 380), (420, 560), (180, 560))))
    + old["lily"](100, 470, 1.0) + old["duck"](330, 450, 1.2) + old["duck"](480, 500, .6) + old["duck"](560, 530, .5)
    + bubble(190, 200, "Quack!", 48, "right"))

# p9 snakes hiss: a snake on a warm rock in the desert
cactus = lambda x, y, s: f'<g transform="translate({x} {y}) scale({s})"><rect x="-22" y="-160" width="44" height="160" rx="22" fill="#5bbf4a" {O}/><path d="M-22 -80 H-50 V-120" fill="none" stroke="{K}" stroke-width="30"/><path d="M-22 -80 H-50 V-120" fill="none" stroke="#5bbf4a" stroke-width="18"/></g>'
P["p9"] = svg("#fff1d6", f'<rect width="600" height="600" fill="#fff1d6"/>' + sun(90, 90, 40, face=True)
    + f'<path d="M-10 380 Q300 340 610 380 V610 H-10 Z" fill="#f2c97a" {O}/>' + cactus(530, 400, .9)
    + rock(290, 510, 2.4, "#d1a27a") + snake(260, 380, 1.05, "#8bd34a", "#3f8f3a") + bubble(420, 200, "Hiss!", 50, "left"))

# p10 bees buzz: bees around the hive and the flowers
P["p10"] = svg("#fffbe0", field("#fffbe0", 440, "#9ccf5a")
    + f'<path d="M-10 150 H260" stroke="{K}" stroke-width="30"/><path d="M-10 150 H260" stroke="#9a6235" stroke-width="18"/>' + hive(150, 390, .9)
    + "".join(flower(x, y, .9, c) for x, y, c in ((330, 470, "#ff5fa2"), (430, 440, "#7c4dff"), (530, 480, "#ef4b3c"), (80, 500, "#ff9f1c")))
    + bee(320, 260, .9, -10) + bee(470, 330, .8, 15) + bee(270, 380, .7, 0) + bubble(450, 160, "Buzz!", 48, "left"))

# p11 lions roar: a lion on a rock on the savanna
P["p11"] = svg("#ffe9c4", f'<rect width="600" height="600" fill="#ffe9c4"/>' + sun(500, 100, 50)
    + f'<path d="M-10 420 Q300 380 610 420 V610 H-10 Z" fill="#e8c77a" {O}/>'
    + f'<path d="M430 430 V330" stroke="{K}" stroke-width="22"/><path d="M430 430 V330" stroke="#8a5a33" stroke-width="12"/><ellipse cx="430" cy="320" rx="110" ry="26" fill="#6cc04a" {O}/>'
    + rock(230, 540, 2.4, "#c9b8a2") + A.sitter(230, 400, 1.0, "lion")
    + lines(340, 130, 3, -20, 40) + lines(120, 130, 3, 200, 40) + bubble(470, 220, "Roar!", 56, "left"))

# p12 dads snore: Dad asleep in his armchair, a kitten curled on his lap
dad = MF.PEOPLE["dad"]
tache = f'<path d="M-44 40 Q-24 18 0 30 Q24 18 44 40 Q22 48 0 38 Q-22 48 -44 40 Z" fill="{dad["hair"]}" stroke="{K}" stroke-width="4"/>'
lamp = f'<path d="M520 560 V250" stroke="{K}" stroke-width="10"/><path d="M470 250 L490 180 H550 L570 250 Z" fill="#ffd23f" {O}/><ellipse cx="520" cy="565" rx="40" ry="10" fill="#555" {O4}/>'
P["p12"] = svg("#e9e4ff", f'<rect width="600" height="600" fill="#e9e4ff"/>'
    + f'<rect x="60" y="60" width="150" height="110" rx="10" fill="#cfeaff" {O}/>' + "".join(stars(((100, 100, .6), (170, 130, .5))))
    + f'<path d="M100 85 a20 20 0 1 0 22 30 a16 16 0 1 1 -22 -30 Z" fill="#fff36b" {O4}/>'
    + f'<rect x="-10" y="500" width="620" height="110" fill="#c9a36b" {O}/>' + lamp
    + f'<rect x="90" y="190" width="320" height="330" rx="70" fill="#3fae49" {O}/>'
    + KD.kid(dad, "#c98a5a", "sleepy", 250, 300, .8, over=f'<g transform="translate(0 2)">{tache}</g>')
    + f'<rect x="40" y="360" width="100" height="200" rx="40" fill="#2f9be1" {O}/><rect x="360" y="360" width="100" height="200" rx="40" fill="#2f9be1" {O}/>'
    + f'<rect x="120" y="440" width="260" height="110" rx="20" fill="#2f9be1" {O}/>'
    + A.critter(250, 520, .55, "cat", A.KITTENS[0]) + zzz(380, 220, 1.1))

save("animal-sounds", P)
