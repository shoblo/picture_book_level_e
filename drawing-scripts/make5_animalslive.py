"""Where Animals Live — new pictures for Picture books 5th.
A cut-away view of a hillside shows the four kinds of home (above, in, on the ground, and in the water); then pairs of
animals share each home: bird and monkey in the trees, frog and turtle in a pond, prairie dog and woodchuck in
burrows, bats and a bear in a cave, a deer and a fox in the woods, an octopus and a whale in the ocean — and two
children, Mandy (Mia) and Michael (Sam), in front of their house.
Moving parts: eyes blink, wings flap, tails wag, ripples and bubbles drift, the whale's spout bobs, leaves tilt."""
from b5lib import *

def pad(x, y, rx=90):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx * .36:.0f}" fill="#6cc04a" {O4}/><path d="M{x} {y} L{x + rx} {y - rx * .1:.0f}" stroke="#3f9f3a" stroke-width="5"/>'

def branch(x0, y0, x1, y1, w=26):
    return f'<path d="M{x0} {y0} L{x1} {y1}" stroke="{K}" stroke-width="{w + 12}" stroke-linecap="round"/><path d="M{x0} {y0} L{x1} {y1}" stroke="#8a5a33" stroke-width="{w}" stroke-linecap="round"/>'

def burrowhole(x, y, rx=70):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx * .4:.0f}" fill="#a8743f" {O}/><ellipse cx="{x}" cy="{y}" rx="{rx * .7:.0f}" ry="{rx * .26:.0f}" fill="#3b2a20"/>'

P = {}
# cover: a sunny valley with a tree, a burrow, a pond and a deer
P["cover"] = svg("#cfeaff", smallcloud(460, 90) + hills(330, "#9fdc6a", "#7fc35a") + f'<ellipse cx="420" cy="480" rx="170" ry="60" fill="#5ab8d6" {O}/>' + tree(110, 400, .9)
    + part("flap", birdie(130, 160, .4, "#ef4b3c", "#ffe0d0", fly=True)) + deer(270, 470, .5) + burrowhole(140, 540, 50) + part("drift", fish(420, 490, .5, "#ff9f43", "#ffd23f")))

# p3 Animals live in many different places. Some live above the ground. Some live in the ground. Some live on the ground. Some live in the water.
#    A cut-away hillside: a bird in a tree (above), a prairie dog in its tunnel (in), a rabbit on the grass (on), a fish in the lake (water)
P["p3"] = svg("#cfeaff", f'<rect width="600" height="260" fill="#cfeaff"/><path d="M0 260 H380 Q420 260 430 300 V600 H0 Z" fill="#a8743f"/><path d="M0 260 H380" stroke="#5bbf4a" stroke-width="20"/>'
    + f'<path d="M0 260 H380 Q420 260 430 300 V600" fill="none" {O}/><rect x="430" y="300" width="170" height="300" fill="#5ab8d6"/><path d="M430 300 H600" stroke="{K}" stroke-width="5"/>'
    + f'<path d="M60 300 Q120 330 140 400 Q160 460 260 470 Q320 470 330 520" fill="none" stroke="#5a3a24" stroke-width="70" stroke-linecap="round"/>'
    + tree(90, 270, .7) + part("flap", birdie(90, 110, .3, "#2f9be1")) + A.rabbit(300, 262, .45, "#c9a27a", "#f2e2cc") + burrower(250, 495, .45)
    + part("drift", fish(510, 450, .6, "#ff9f43", "#ffd23f")) + part("drift", bubbles([(540, 380, 8), (560, 340, 6)])))

# p4 This bird lives in the trees. The monkey lives in the trees, too.  Treetops: a parrot on a branch, a monkey hanging on
P["p4"] = svg("#cfeaff", f'<rect width="600" height="600" fill="#cfeaff"/>' + f'<rect x="60" y="0" width="70" height="600" fill="#8a5a33" {O}/>'
    + branch(100, 360, 600, 300) + branch(120, 150, 450, 100, 20) + blob([(40, 40, 80), (180, 20, 70), (520, 40, 90), (600, 160, 70)], "#5bbf4a", K, 6)
    + monkey(380, 290, .85) + part("flap", birdie(560, 250, .4, "#ef4b3c", "#ffd23f")) + part("tilt", blob([(560, 420, 40), (600, 450, 40)], "#6cc04a", K, 5), "0% 0%"))

# p5 This frog lives in a pond. The turtle lives in a pond, too.  Looking down into the pond: frog on a pad, turtle paddling below
P["p5"] = svg("#5ab8d6", f'<rect width="600" height="600" fill="#5ab8d6"/>' + part("drift", "".join(f'<ellipse cx="{rx}" cy="{ry}" rx="{r}" ry="{r * .5}" fill="none" stroke="#fff" stroke-width="4" opacity=".7"/>' for rx, ry, r in ((150, 450, 70), (150, 450, 110), (450, 150, 60))))
    + pad(430, 300, 150) + frog(430, 300, .8) + tortoise(170, 460, .8) + part("tilt", "".join(f'<path d="M{wx} 600 q-20 -60 10 -120" fill="none" stroke="#2f7a3a" stroke-width="10"/>' for wx in (40, 300, 560)), "50% 100%"))

# p6 This prairie dog lives in a burrow. The woodchuck lives in a burrow, too.  Two burrows on a grassy prairie
P["p6"] = svg("#d6f0ff", f'<rect width="600" height="600" fill="#d6f0ff"/>' + hills(330, "#b5e27e", "#9fd46a") + burrowhole(170, 520, 90) + burrowhole(440, 540, 110)
    + burrower(170, 520, .9) + burrower(440, 540, .9, "woodchuck", True) + grass(600, "#8bc46a"))

# p7 These bats live in a cave. This bear lives in a cave, too.  Inside a rocky cave: bats hang and flap, a bear lumbers in
P["p7"] = svg("#3b3550", f'<rect width="600" height="600" fill="#a8b4c4"/><path d="M-10 610 V200 Q60 40 300 30 Q540 40 610 200 V610 Z" fill="#4a4460" {O}/><rect y="500" width="600" height="110" fill="#7a6a5a"/>'
    + "".join(f'<path d="M{sx} 60 l14 60 l14 -60" fill="#6a6480" {O4}/>' for sx in (150, 260, 400))
    + flybat(180, 190, .7) + flybat(300, 140, .6) + flybat(420, 220, .65) + A.sitter(330, 560, .8, "bear"))

# p8 This deer lives in the woods. The fox lives in the woods, too.  Among tall trunks, a deer looks back at a fox
P["p8"] = svg("#d9f0d0", f'<rect width="600" height="600" fill="#d9f0d0"/>' + "".join(f'<rect x="{tx}" y="-10" width="{w}" height="620" fill="#8a5a33" {O}/>' for tx, w in ((20, 50), (520, 60), (300, 36)))
    + f'<rect y="480" width="600" height="120" fill="#7fc35a"/><path d="M0 480 H600" stroke="{K}" stroke-width="5"/>' + bush(90, 520, .8) + bush(560, 530, .7)
    + deer(400, 560, .85, True) + fox(150, 560, .6))

# p9 This octopus lives in the ocean. The whale lives in the ocean, too.  Deep blue sea: a whale glides above, an octopus on the seabed
P["p9"] = svg("#2f7fc8", f'<rect width="600" height="600" fill="#2f7fc8"/><rect width="600" height="70" fill="#9fd8ff"/><path d="M0 70 H600" stroke="{K}" stroke-width="5"/>' + seabed(530, "#e0c58a")
    + whale(330, 230, .9) + octopus(170, 470, .8, "#ff8a7a") + part("drift", bubbles([(260, 420, 10), (280, 380, 7), (470, 420, 9)])))

# p10 Mandy and Michael live in a house. People are animals, too.  The two children stand in front of their red house
P["p10"] = svg("#cfeaff", f'<rect width="600" height="600" fill="#cfeaff"/>' + smallcloud(500, 80) + f'<rect y="440" width="600" height="160" fill="#8bd46a"/><path d="M0 440 H600" stroke="{K}" stroke-width="5"/>'
    + house(30, 460, 300, 250, "#d9443a", "#7a4a30", "#ffd23f") + person("mia", 420, 590, .42, wave=True) + person("sam", 530, 590, .44))

save("where-animals-live", P)
