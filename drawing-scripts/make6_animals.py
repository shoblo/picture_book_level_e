"""Animals, Animals — new pictures for Picture books 6th.
A tour of eight animals in their own places: an elk racing below snowy peaks, two giraffes at an acacia,
an elephant lifting a log, a camel crossing the dunes, a fox at its den, zebras in tall grass, hippos at
the river, and a polar bear on the sea ice.  Animals come from our own earlier books (animals.py sitters,
b3lib camel and polar bear, b5lib fox, borrowed elk, giraffe, hippo) in new scenes.
Moving parts: eyes blink, tails wag, grass sways (tilt), snow and sun twinkle, water ripples drift."""
from b6lib import *

B = borrow6("make_woodsyband.py", ["elk"])
B.update(borrow6("make5_tongues.py", ["giraffe", "eye", "acacia"]))
B.update(borrow6("make_zoo4.py", ["hippo"]))
B.update(borrow6("make5_animalslive.py", ["burrowhole"]))
elk, giraffe, acacia, hippo, burrowhole = B["elk"], B["giraffe"], B["acacia"], B["hippo"], B["burrowhole"]

def peaks(sky="#cfe6ff"):
    return (f'<rect width="600" height="600" fill="{sky}"/><path d="M-20 380 L140 150 L260 330 L380 120 L620 400 Z" fill="#8fa3c0" {O}/>'
            f'<path d="M100 207 L140 150 L180 207 Q160 196 140 214 Q120 196 100 207 Z M330 191 L380 120 L430 186 Q404 176 380 196 Q356 176 330 191 Z" fill="#fff" {O4}/>')

def dunes(sky="#ffe7b0"):
    return (f'<rect width="600" height="600" fill="{sky}"/><path d="M-10 380 Q150 300 320 370 Q460 320 610 360 V610 H-10 Z" fill="#f2c46a" {O}/>'
            f'<path d="M-10 460 Q200 400 400 470 Q520 440 610 470 V610 H-10 Z" fill="#e8b04f" {O}/>')

def tallgrass(y, n=14, c="#6cb83a", seed=2):
    random.seed(seed)
    return part("tilt", "".join(f'<path d="M{x} {y} q{random.randint(-20, 20)} -60 {random.randint(-30, 30)} -{random.randint(70, 120)}" fill="none" stroke="{c}" stroke-width="9"/>' for x in range(10, 600, 600 // n)), "50% 100%")

def seal(x, y, s=1, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})"><path d="M-110 0 Q-120 -50 -60 -60 Q10 -90 60 -60 Q90 -40 70 0 Z" fill="#8a96a8" {O}/>'
            f'<path d="M-110 0 L-150 -26 L-140 10 Z" fill="#8a96a8" {O4}/><circle cx="60" cy="-80" r="38" fill="#8a96a8" {O}/>'
            + part("blink", f'<circle cx="72" cy="-90" r="8" fill="{K}"/>') + f'<ellipse cx="94" cy="-74" rx="10" ry="7" fill="{K}"/><path d="M84 -66 l26 4 M84 -62 l24 12" stroke="{K}" stroke-width="3"/></g>')

def floe(x, y, w=260):
    return f'<path d="M{x - w / 2} {y} L{x - w / 2 + 20} {y - 40} H{x + w / 2 - 10} L{x + w / 2} {y} Z" fill="#fff" {O}/><path d="M{x - w / 2} {y} H{x + w / 2} V{y + 20} H{x - w / 2} Z" fill="#cfeaff" {O4}/>'

def speedlines(x, y, n=3):
    return "".join(f'<path d="M{x} {y + k * 40} h-{70 - k * 10}" stroke="#fff" stroke-width="10"/>' for k in range(n))

P = {}
# cover: a jungle-gym line-up of sitters: a zebra, an elephant and a giraffe, with a lion cub peeking in
P["cover"] = svg("#ffe6a8", f'<rect width="600" height="600" fill="#ffe6a8"/>' + sun(510, 100, 46, True) + f'<path d="M-10 480 Q300 440 610 480 V610 H-10 Z" fill="#b8d65a" {O}/>'
    + A.sitter(110, 530, .78, "zebra") + A.sitter(490, 530, .8, "giraffe") + A.sitter(300, 570, .95, "elephant"))

# p3 elk: an elk gallops across a high meadow below snowy peaks
P["p3"] = svg("#cfe6ff", peaks() + f'<path d="M-10 420 Q300 390 610 420 V610 H-10 Z" fill="#9ad66a" {O}/>' + pine(60, 440, .6) + pine(540, 450, .7)
    + speedlines(170, 380) + elk(320, 540, 1.0))

# p4 giraffes: a tall giraffe and a young one under an acacia tree
P["p4"] = svg("#ffe9b8", f'<rect width="600" height="600" fill="#ffe9b8"/>' + f'<path d="M-10 500 Q300 470 610 500 V610 H-10 Z" fill="#d9c46a" {O}/>'
    + acacia(450, 500, 1.1) + giraffe(220, 580, .82, False) + giraffe(430, 580, .52, False))

# p5 elephants: a strong elephant hoists a log with its trunk beside a waterhole
logpile = f'<rect x="380" y="440" width="200" height="50" rx="25" fill="#a0683a" {O}/><ellipse cx="570" cy="465" rx="16" ry="25" fill="#e0b07a" {O4}/>'
P["p5"] = svg("#ffefc9", f'<rect width="600" height="600" fill="#ffefc9"/><path d="M-10 460 Q300 430 610 460 V610 H-10 Z" fill="#d9c46a" {O}/>'
    + f'<ellipse cx="460" cy="540" rx="150" ry="40" fill="#7ccbe8" {O}/>' + A.sitter(220, 560, 1.4, "elephant") + logpile)

# p6 camels: a camel plods over the dunes under a hot sun, a little cactus nearby
P["p6"] = svg("#ffe7b0", dunes() + sun(100, 110, 52, True) + cactus_tall(520, 470, .5) + camel(300, 500, 1.15))

# p7 foxes: a fox with a big bushy tail sits by its den; a kit peeks out of the hole
P["p7"] = svg("#e8f5d6", f'<rect width="600" height="600" fill="#e8f5d6"/><path d="M-10 400 Q300 360 610 400 V610 H-10 Z" fill="#9ad66a" {O}/>'
    + f'<path d="M300 520 Q330 380 470 380 Q600 380 610 520 Z" fill="#b5793f" {O}/>' + burrowhole(460, 500, 80)
    + fox(470, 498, .6) + fox(300, 540, 1.2, sit=True) + bush(560, 380, .7))

# p8 zebras: two zebras stand in the tall grass of the plain
P["p8"] = svg("#fff2c9", f'<rect width="600" height="600" fill="#fff2c9"/>' + acacia(520, 400, .6) + f'<path d="M-10 420 Q300 400 610 420 V610 H-10 Z" fill="#c9e07a" {O}/>'
    + A.sitter(200, 540, 1.1, "zebra") + A.sitter(420, 520, .9, "zebra") + tallgrass(600, 16))

# p9 hippos: one hippo on the muddy bank, another wallowing in the river with only eyes and back showing
P["p9"] = svg("#d9f0ff", f'<rect width="600" height="600" fill="#d9f0ff"/><path d="M-10 320 H610 V610 H-10 Z" fill="#5ab8e6" {O}/>'
    + part("drift", '<path d="M60 380 q20 -10 40 0 M440 560 q20 -10 40 0" fill="none" stroke="#fff" stroke-width="6"/>')
    + hippo(440, 470, .8) + f'<path d="M300 470 H610 V610 H300 Z" fill="#5ab8e6"/>'
    + f'<path d="M-10 420 Q140 380 300 440 Q230 520 -10 540 Z" fill="#b8925a" {O}/>' + hippo(150, 470, .9))

# p10 polar bears: on the sea ice, a polar bear eyes a seal on the next floe; snow drifts down
P["p10"] = svg("#cfe9ff", f'<rect width="600" height="600" fill="#cfe9ff"/>' + iceberg(500, 330, .8) + f'<rect y="330" width="600" height="270" fill="#5aa9e6"/>'
    + floe(180, 470, 320) + polarbear(180, 460, 1.0) + floe(470, 520, 220) + seal(470, 510, .7, True)
    + part("twinkle", "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#fff" stroke="{K}" stroke-width="2"/>' for x, y in ((60, 60), (220, 140), (340, 70), (560, 180)))))

save("animals-animals", P)
