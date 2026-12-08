"""Tadpole Teasing — new pictures for Picture books 5th.
Taddy (the tadpole with the yellow spots) grows back legs, front legs and loses his tail before the others,
and they tease him — until they start growing legs too and say they will be frogs like him soon.
Taddy's stages use b4lib's tadpole(stage 0..3); the grown-up frogs use the round frog from make_on.py.
Moving parts: tails wag, eyes blink, bubbles bob, weeds tilt, speech bubbles bob."""
from b5lib import *

TADDY = "#7fa34a"

def taddy(x, y, s=1, stage=0, rot=0):
    """Taddy: a tadpole with yellow spots on his back"""
    spots = f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + "".join(f'<circle cx="{sx}" cy="{sy}" r="7" fill="#ffd23f" {O4}/>' for sx, sy in ((-14, -14), (6, 10), (-22, 12))) + '</g>'
    return tadpole(x, y, s, stage, rot, TADDY) + spots

def school(pts, stage=0, s=.6):
    return "".join(tadpole(x, y, s, stage, r) for x, y, r in pts)

def underwater(bg="#7fd0e0", deep="#4fb3c8"):
    return (f'<defs><linearGradient id="uw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{bg}"/><stop offset="1" stop-color="{deep}"/></linearGradient></defs>'
            f'<rect width="600" height="600" fill="url(#uw)"/>' + seabed(520, "#d9c39a") + bubbles([(80, 120, 10), (100, 80, 7), (520, 160, 12), (540, 110, 8)])
            + part("tilt", "".join(f'<path d="M{wx} 600 Q{wx - 20} 520 {wx + 10} 440 T{wx} 360" fill="none" stroke="#3f9f3a" stroke-width="10"/>' for wx in (40, 70, 540, 570)), "50% 100%"))

def say(x, y, words, tail="left", size=34):
    return bubble(x, y, words, size, tail)

P = {}
# cover: Taddy with all four legs sits on the bottom while the school of tadpoles teases above
P["cover"] = svg("#7fd0e0", underwater() + school([(150, 140, 20), (300, 110, 0), (450, 150, -20), (230, 230, 10), (390, 240, -10)], 0, .55)
    + taddy(300, 420, 1.3, 2, -90) + say(440, 320, "Odd!", "left", 32))

# p3 Taddy was like all the other tadpoles.  A whole school swimming the same way; Taddy among them
P["p3"] = svg("#a9e2ee", underwater("#a9e2ee", "#6fc4d6") + school([(130, 150, 0), (300, 120, 0), (470, 160, 0), (190, 280, 0), (420, 300, 0), (140, 420, 0), (470, 430, 0)], 0, .55)
    + taddy(300, 290, .6, 0, 0))

# p4 Then, Taddy grew back legs.  Taddy swims up the middle, little back legs kicking
P["p4"] = svg("#a9e2ee", underwater() + school([(120, 140, 20), (480, 150, 160), (110, 420, -20), (490, 440, 200)], 0, .5) + taddy(300, 300, 1.4, 1, -90))

# p5 "You are strange," the other tadpoles said.  Taddy droops by a rock as they swirl past
P["p5"] = svg("#9fd8e8", underwater("#9fd8e8", "#5ab0c8") + rock(170, 540, 1.6) + taddy(170, 450, .9, 1, 180)
    + school([(330, 160, 160), (450, 130, 170), (520, 250, 190), (380, 300, 200)], 0, .6) + say(320, 70, "Strange!", "left"))

# p6 Next, Taddy grew front legs.  Close-up: Taddy with front and back legs, bubbles rising
P["p6"] = svg("#c2ecf2", underwater("#c2ecf2", "#7fd0e0") + taddy(300, 320, 1.9, 2, -90) + bubbles([(380, 120, 14), (400, 80, 10), (370, 50, 7)]))

# p7 "You are odd," the other tadpoles said.  The school gathers round, pointing their noses at him
P["p7"] = svg("#a9e2ee", underwater() + taddy(300, 440, 1.1, 2, -90) + school([(120, 200, 30), (230, 140, 60), (370, 140, 120), (480, 200, 150)], 0, .6)
    + say(470, 70, "Odd!", "right", 36))

# p8 Next, Taddy's tail became smaller and smaller.  Three Taddys in a row show the tail shrinking
P["p8"] = svg("#c9f0e8", underwater("#c9f0e8", "#8fd8d0") + tadpole(130, 300, .8, 2, -90, TADDY, 110) + tadpole(300, 300, .8, 2, -90, TADDY, 60) + taddy(470, 300, .8, 3, -90)
    + f'<path d="M190 300 h40 M360 300 h40" stroke="{K}" stroke-width="8"/><path d="M226 286 l14 14 l-14 14 M396 286 l14 14 l-14 14" fill="none" stroke="{K}" stroke-width="8"/>')

# p9 "You are strange," the other tadpoles said.  Froglet Taddy swims along with his short tail; the others giggle
P["p9"] = svg("#9fd8e8", underwater("#9fd8e8", "#5ab0c8") + taddy(260, 420, 1.3, 3, -60) + school([(130, 150, 10), (300, 120, -10), (460, 170, 30)], 0, .6)
    + say(460, 290, "Strange!", "left"))

# p10 Then, the other tadpoles grew back legs, too.  Now the whole school has little back legs
P["p10"] = svg("#a9e2ee", underwater() + school([(130, 160, -60), (300, 130, -90), (470, 160, -120), (180, 330, -80), (420, 330, -100)], 1, .75) + taddy(300, 470, .7, 3, -90))

# p11 "You are not odd," ... "You are just growing faster."  Taddy peeks down from a lily pad at the school
P["p11"] = svg("#d9f2c9", f'<rect y="200" width="600" height="400" fill="#7fd0e0"/><path d="M0 200 H600" stroke="{K}" stroke-width="6"/>'
    + f'<ellipse cx="300" cy="200" rx="160" ry="34" fill="#6cc04a" {O}/>' + frog(300, 200, .8) + school([(150, 380, -60), (300, 420, -90), (450, 380, -120)], 2, .7)
    + say(470, 290, "Faster!", "left"))

# p12 "We are excited," ... "We will be frogs like you soon."  Taddy leaps between lily pads; the froglets cheer below
P["p12"] = svg("#cfeaff", smallcloud(470, 70) + f'<rect y="300" width="600" height="300" fill="#7fd0e0"/><path d="M0 300 H600" stroke="{K}" stroke-width="6"/>'
    + f'<ellipse cx="120" cy="300" rx="100" ry="24" fill="#6cc04a" {O}/><ellipse cx="480" cy="300" rx="100" ry="24" fill="#6cc04a" {O}/>'
    + part("bob", frog(300, 220, .7, "up")) + school([(160, 460, -70), (300, 500, -90), (440, 460, -110)], 2, .7) + stars([(220, 120, 1.2), (400, 110, 1)]))

save("tadpole-teasing", P)
