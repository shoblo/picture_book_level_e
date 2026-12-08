"""Different Kinds of Sharks — new pictures for Picture books 4th.
Friendly cartoon sharks (b4lib.sharkk / angelshark) instead of photos: a hammerhead, whale shark, tiger shark,
zebra shark, blue shark, angel shark and great white, with little fish, bubbles and seaweed.
Moving parts: tails wag, eyes blink, fish and light beams drift, bubbles bob, seaweed sways, angel-shark fins flap."""
from b4lib import *

P = {}
# cover: three sharks circle in the blue sea
P["cover"] = svg("#5ab8f0", sea() + sharkk(330, 150, .55, "hammer") + sharkk(260, 320, .7, "grey", flip=True) + sharkk(340, 480, .5, "lemon")
    + bubbles([(90, 100, 12), (110, 60, 8), (520, 260, 10), (540, 220, 7)]) + littlefish(90, 420, 1, "#ffd23f") + littlefish(520, 560, .9, "#ff7a59", True))

# p3 There are many different kinds of sharks: a hammerhead, a nurse shark and a lemon shark
P["p3"] = svg("#5ab8f0", sea() + seabed(520) + sharkk(320, 130, .55, "hammer") + sharkk(260, 300, .55, "lemon", flip=True) + sharkk(330, 470, .5, "nurse")
    + bubbles([(500, 300, 10), (520, 270, 7)]))

# p4 A whale shark is very big: it fills the picture, little fish beside it for size
P["p4"] = svg("#3f9be0", sea("#3f9be0", "#1f6fb0") + sharkk(330, 320, 1.15, "whale") + littlefish(90, 120, .8, "#ffd23f") + littlefish(150, 520, .7, "#ff7a59")
    + littlefish(500, 540, .6, "#ffd23f", True) + bubbles([(560, 120, 12), (540, 80, 8)]))

# p5 A tiger shark has light stripes
P["p5"] = svg("#5ab8f0", sea() + seabed(530) + sharkk(310, 300, .95, "tiger") + littlefish(500, 120, .8, "#ffd23f", True) + bubbles([(80, 120, 10), (100, 80, 7)]))

# p6 A zebra shark has dark spots: resting on the sandy sea floor
P["p6"] = svg("#6cc3ee", sea("#6cc3ee") + seabed(450, "#f6dfae") + sharkk(370, 420, .75, "zebra")
    + littlefish(120, 140, .8, "#ff5fa2") + littlefish(450, 120, .8, "#ffd23f", True) + bubbles([(500, 300, 9)]))

# p7 A blue shark is very fast: speed lines behind it
speed = part("drift", f'<path d="M30 260 h90 M10 300 h120 M40 340 h80" stroke="#ffffff" stroke-width="10" opacity=".8"/>')
P["p7"] = svg("#4aa8ec", sea("#4aa8ec") + speed + sharkk(340, 300, .95, "blue") + bubbles([(520, 120, 10), (90, 480, 9), (120, 520, 6)]))

# p8 An angel shark has wide fins: flat on the sea floor, seen from above
P["p8"] = svg("#e9d7a8", f'<rect width="600" height="600" fill="#e9d7a8"/>'
    + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#d4bf8a"/>' for x, y, r in ((60, 80, 14), (520, 60, 10), (80, 520, 12), (540, 500, 16), (300, 560, 8), (460, 300, 9), (120, 300, 7)))
    + part("wag", f'<path d="M40 600 q-20 -50 0 -100 q20 -50 0 -100" fill="none" stroke="{K}" stroke-width="16"/><path d="M40 600 q-20 -50 0 -100 q20 -50 0 -100" fill="none" stroke="#3fbf7f" stroke-width="8"/>', "50% 100%")
    + angelshark(290, 250, .98, rot=0) + littlefish(500, 160, .8, "#2f9be1", True))

# p9 A great white shark has sharp teeth
P["p9"] = svg("#2f86d0", sea("#3f9be0", "#1f6fb0") + sharkk(300, 300, 1.15, "white", mouth="teeth") + bubbles([(80, 100, 10), (100, 60, 7), (530, 520, 9)]))

# p10 All sharks live in water: the sea surface with the sun above, sharks swimming below
surface = (f'<rect width="600" height="160" fill="#bfe6ff"/>' + sun(500, 70, 34)
           + f'<path d="M-10 150 q40 -20 80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 V610 H-10 Z" fill="#4aa8ec" {O}/>')
P["p10"] = svg("#4aa8ec", surface + sharkk(170, 270, .45, "blue") + sharkk(420, 360, .5, "tiger", flip=True) + sharkk(220, 480, .45, "hammer")
    + seabed(560) + bubbles([(500, 500, 10), (520, 460, 7)]) + littlefish(520, 230, .7, "#ffd23f", True))

save("different-kinds-of-sharks", P)
