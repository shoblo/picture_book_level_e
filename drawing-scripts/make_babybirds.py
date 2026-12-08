"""Three Baby Birds — new pictures for Picture books 3rd.
A blue mama bird and her three chicks (red, green and orange) in a nest in an apple tree: they hatch,
grow and grow (a height chart on the tree trunk), then fly away one by one, and Mama finally rests
in a little hammock.
Moving parts: wings flap, eyes blink, tails wag, the hammock swings, Zs drift."""
import common, math
from b3lib import *

CH = (("#ef4b3c", "#ffd0c4"), ("#3fbf7f", "#d4f5df"), ("#ff9f1c", "#ffe1b0"))
MAMA = ("#2f9be1", "#cfeaff")

def nest(x, y, s=1):
    tw = "".join(f'<path d="M{-140+i*26} {-10+(i%3)*10} q16 -12 34 4" fill="none" stroke="#7a4f2a" stroke-width="5"/>' for i in range(11))
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-160 -40 Q0 60 160 -40 L150 10 Q0 90 -150 10 Z" fill="#a8742f" {O}/>{tw}</g>'

def tree_scene(bg="#dff3ff", chart=False):
    marks = ("".join(f'<path d="M80 {y} h30" stroke="#fff" stroke-width="5"/><text x="118" y="{y+8}" {FONT} font-size="22" fill="#fff">{n}</text>' for n, y in ((1, 560), (2, 500), (3, 440))) if chart else "")
    return (f'<rect width="600" height="600" fill="{bg}"/>' + cloud(470, 520, .9)
            + f'<rect x="20" y="-10" width="110" height="620" fill="#8a5a33" {O}/>' + marks
            + f'<path d="M120 380 Q330 340 610 380" fill="none" stroke="{K}" stroke-width="44"/><path d="M120 380 Q330 340 610 380" fill="none" stroke="#8a5a33" stroke-width="30"/>'
            + f'<path d="M-10 -10 H610 V90 Q520 150 450 100 Q380 160 300 110 Q220 160 150 100 Q70 150 -10 90 Z" fill="#4fa84a" {O}/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="12" fill="#e53935" {O4}/>' for x, y in ((80, 60), (240, 110), (420, 80), (540, 120))))

def chick(i, x, y, s=.45, fly=False, flip=False):
    c, b = CH[i]
    return birdie(x, y, s, c, b, flip=flip, fly=fly)

def mama(x, y, s=1.0, flip=False, fly=False, hat=""):
    return birdie(x, y, s, *MAMA, flip=flip, fly=fly, hat=hat)

def egg_shell(x, y):
    return f'<path transform="translate({x} {y})" d="M-26 0 L-20 -18 L-10 -8 L0 -22 L10 -8 L20 -18 L26 0 Q20 22 0 24 Q-20 22 -26 0 Z" fill="#fff8ee" {O4}/>'

P = {}
# cover: Mama and three chicks in the nest
P["cover"] = svg("#dff3ff", tree_scene() + chick(0, 270, 370, .5) + chick(1, 340, 360, .55) + chick(2, 410, 370, .5) + nest(340, 390, 1.1) + mama(490, 350, .9, flip=True))

# p3 there were three baby birds: just hatched, egg shells in the nest
P["p3"] = svg("#dff3ff", tree_scene() + chick(0, 280, 380, .35) + chick(1, 340, 375, .35) + chick(2, 400, 380, .35) + nest(340, 390, 1.1)
    + egg_shell(230, 360) + egg_shell(450, 360) + mama(495, 345, .85, flip=True))

# p4 the baby birds grew and grew: the height chart on the trunk
P["p4"] = svg("#dff3ff", tree_scene() + chick(0, 270, 380, .55) + chick(1, 345, 375, .6) + chick(2, 420, 380, .55) + nest(345, 390, 1.15) + mama(495, 345, .8, flip=True))

# p5 one baby bird flew away
P["p5"] = svg("#dff3ff", tree_scene() + chick(1, 310, 375, .6) + chick(2, 390, 380, .55) + nest(345, 390, 1.1)
    + part("bob", chick(0, 470, 230, .55, fly=True), "50% 50%") + f'<path d="M360 330 Q420 280 440 250" fill="none" stroke="{K}" stroke-width="4" stroke-dasharray="8 10" opacity=".4"/>')

# p6 two baby birds grew and grew: Mama brings a worm
worm = f'<path d="M0 0 q12 -14 24 0 t24 0 t24 0" fill="none" stroke="#ff8fb1" stroke-width="10"/>'
P["p6"] = svg("#dff3ff", tree_scene() + chick(1, 300, 380, .72) + chick(2, 390, 385, .68) + nest(345, 390, 1.15)
    + mama(520, 360, .9, flip=True) + f'<g transform="translate(410 270)">{worm}</g>')

# p7 one baby bird flew away
P["p7"] = svg("#dff3ff", tree_scene() + chick(2, 345, 380, .72) + nest(345, 390, 1.1)
    + part("bob", chick(1, 500, 200, .6, fly=True), "50% 50%") + f'<path d="M380 320 Q460 260 480 230" fill="none" stroke="{K}" stroke-width="4" stroke-dasharray="8 10" opacity=".4"/>')

# p8 the last baby bird grew and grew: almost as big as Mama
P["p8"] = svg("#dff3ff", tree_scene() + chick(2, 330, 385, .9) + nest(345, 395, 1.15) + mama(510, 360, .9, flip=True))

# p9 the last baby bird flew away: Mama waves goodbye
P["p9"] = svg("#e9e4ff", tree_scene("#e9e4ff") + nest(320, 395, 1.1) + mama(330, 370, .95)
    + part("bob", chick(2, 500, 200, .65, fly=True), "50% 50%") + chick(0, 560, 470, .3, fly=True) + chick(1, 470, 500, .3, fly=True))

# p10 the mama bird could rest: in a little hammock, with sunglasses
shades = f'<path d="M6 -114 H60" stroke="{K}" stroke-width="5"/><ellipse cx="22" cy="-104" rx="16" ry="12" fill="{K}"/><ellipse cx="50" cy="-104" rx="14" ry="11" fill="{K}"/>'
hammock = part("tilt", f'<path d="M220 370 L250 470 M500 370 L470 470" stroke="{K}" stroke-width="5"/><path d="M240 460 Q360 560 480 460 Q360 520 240 460 Z" fill="#ff8fb1" {O}/>'
               + f'<g transform="translate(350 500) rotate(-15)">' + mama(0, 0, .85, hat=shades) + '</g>', "50% 0%")
P["p10"] = svg("#fff6dc", tree_scene("#fff6dc") + sun(520, 220, 36, face=True) + hammock + zzz(450, 380, .9))

save("three-baby-birds", P)
