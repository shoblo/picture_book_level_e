"""The Woodsy Band Jam — new pictures for Picture books 4th.
Spring in the woods: Woodchuck (a recoloured pets hamster with a bow tie and baton) calls a jam, and out come
Elk with a horn, Bear (animals.sitter) with a banjo, Owl with a fiddle, Rabbit (animals.rabbit) with a fife,
Raccoon with a drum and Fox, who sings. Then everyone plays together.
Moving parts: notes twinkle, eyes blink, tails wag, the baton and drumsticks wag, flowers sway."""
from b4lib import *

def woods(sky="#dff3ff", gy=440):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + tree(70, gy + 20, .9, "#4fae4a") + tree(540, gy + 10, .8, "#5bbf4a")
            + f'<path d="M-10 {gy} Q300 {gy-30} 610 {gy} V610 H-10 Z" fill="#9fd47a" {O}/>' + "".join(part("wag", flower(fx, 590, .45, fc, 40), "50% 100%") for fx, fc in ((150, "#ffd23f"), (450, "#7cc7ff"), (300, "#ff5fa2"))))

def woodchuck(x, y, s=1):
    g = A.critter(0, 0, 1, "hamster", wag=False)
    g = A.recolor(g, [("#f0a35e", "#a8743a"), ("#fff2de", "#e8c89a")])
    tie = f'<g transform="translate(0 -118)"><path d="M0 0 L-24 -14 V14 Z M0 0 L24 -14 V14 Z" fill="#ef4b3c" {O4}/><circle r="7" fill="#ef4b3c" {O4}/></g>'
    baton = part("wag", f'<path d="M50 -80 L120 -190" stroke="{K}" stroke-width="10"/><path d="M50 -80 L120 -190" stroke="#fff" stroke-width="5"/>', "0% 100%")
    return f'<g transform="translate({x} {y}) scale({s})">{g}{tie}{baton}</g>'

def elk(x, y, s=1):
    g = A.recolor(A.baby(0, 0, 1, "foal"), [("#d79a52", "#b98a5e"), ("#5a3418", "#6a4a2a")])
    a = "M95 -275 L60 -390 M75 -340 L20 -370 M68 -370 L40 -420 M125 -275 L160 -390 M145 -340 L200 -365 M152 -370 L185 -420"
    antler = f'<path d="{a}" fill="none" stroke="{K}" stroke-width="18"/><path d="{a}" fill="none" stroke="#e8d2a8" stroke-width="9"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{antler}{g}</g>'

def raccoon(x, y, s=1):
    g = A.critter(0, 0, 1, "cat", [("#ff9f43", "#9aa3ad"), ("#ffe0bd", "#e6e9ee"), ("#d9782a", "#5a6472")])
    mask = (f'<path d="M-60 -196 Q0 -220 60 -196 Q50 -170 0 -178 Q-50 -170 -60 -196 Z" fill="#3d4450"/>'
            + part("blink", f'<circle cx="-28" cy="-190" r="11" fill="#fff"/><circle cx="28" cy="-190" r="11" fill="#fff"/><circle cx="-28" cy="-190" r="6" fill="{K}"/><circle cx="28" cy="-190" r="6" fill="{K}"/>'))
    return f'<g transform="translate({x} {y}) scale({s})">{g}{mask}</g>'

def fox(x, y, s=1):
    g = A.critter(0, 0, 1, "cat", [("#ff9f43", "#f07a2a"), ("#ffe0bd", "#ffffff"), ("#d9782a", "#c95a1a")])
    return f'<g transform="translate({x} {y}) scale({s})">{g}<circle cx="130" cy="-136" r="16" fill="#fff" {O4}/></g>'

# instruments (drawn in picture coordinates)
def horn(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 Q60 -10 80 -60 Q90 -90 70 -100" fill="none" stroke="{K}" stroke-width="20"/><path d="M0 0 Q60 -10 80 -60 Q90 -90 70 -100" fill="none" stroke="#ffd23f" stroke-width="11"/><path d="M60 -110 L110 -150 L120 -96 Z" fill="#ffd23f" {O4}/></g>'
def banjo(x, y, s=1, rot=-30):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-8" y="-200" width="16" height="170" rx="4" fill="#a0683a" {O4}/><circle r="50" fill="#fff8e6" {O}/><circle r="50" fill="none" stroke="#c9d1d9" stroke-width="8"/><path d="M-3 -190 V40 M3 -190 V40" stroke="#9aa3ad" stroke-width="2"/></g>'
def fiddle(x, y, s=1, rot=-40):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-30 -40 Q-50 -20 -30 0 Q-50 20 -30 40 H30 Q50 20 30 0 Q50 -20 30 -40 Z" fill="#c9783a" {O}/>'
            f'<rect x="-6" y="-110" width="12" height="70" fill="#5a3418" {O4}/></g>' + part("wag", f'<path d="M{x-70} {y+20} L{x+70} {y-50}" stroke="{K}" stroke-width="5"/>', "100% 0%"))
def fife(x, y, s=1, rot=-10):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-90" y="-8" width="180" height="16" rx="8" fill="#c9d1d9" {O4}/>' + "".join(f'<circle cx="{hx}" cy="0" r="3" fill="{K}"/>' for hx in (-20, 0, 20, 40)) + '</g>'
def drum(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-60" y="-40" width="120" height="70" fill="#ef4b3c" {O}/><ellipse cx="0" cy="-40" rx="60" ry="18" fill="#fff8e6" {O}/>'
            f'<path d="M-60 -20 L-30 30 L0 -20 L30 30 L60 -20" fill="none" stroke="#ffd23f" stroke-width="5"/></g>'
            + part("wag", f'<path d="M{x-20*s:.0f} {y-50*s:.0f} l{-40*s:.0f} {-60*s:.0f} M{x+20*s:.0f} {y-50*s:.0f} l{40*s:.0f} {-60*s:.0f}" stroke="{K}" stroke-width="{8*s:.0f}"/>', "50% 100%"))

NOTES = lambda pts, c="#7c4dff": notes(pts, c)

P = {}
# cover: the whole band in a clearing
P["cover"] = svg("#dff3ff", woods() + A.sitter(300, 560, .45, "bear") + banjo(320, 530, .6, -50) + woodchuck(140, 560, .55) + fox(470, 560, .55)
    + NOTES([(120, 160, .9), (300, 110, 1), (480, 170, .9)]))

# p3 "Spring is here," said Woodchuck. "Let's jam!" he said.  On a tree stump, baton up
stump = f'<path d="M180 580 L200 470 H360 L380 580 Z" fill="#a0683a" {O}/><ellipse cx="280" cy="470" rx="80" ry="18" fill="#e8c88a" {O}/>'
P["p3"] = svg("#dff3ff", woods() + stump + woodchuck(280, 470, .9) + NOTES([(470, 150, 1), (520, 260, .8)]) + part("bob", borrow("make_spring.py", ["butterfly"])["butterfly"](460, 120, 1, "#ff9f1c")))

# p4 Out came Elk. "I'll play my horn," said Elk.
P["p4"] = svg("#dff3ff", woods() + elk(250, 580, .9) + horn(395, 385, 1.0) + NOTES([(500, 220, 1), (540, 140, .8)], "#ff9f1c"))

# p5 Out came Bear. "I'll play my banjo," said Bear.
P["p5"] = svg("#dff3ff", woods() + A.sitter(300, 580, .8, "bear") + banjo(330, 530, .9, -50) + NOTES([(130, 200, 1), (480, 160, .9)], "#2f9be1"))

# p6 Out came Owl. "I'll play my fiddle," said Owl.  On a branch
branch = f'<path d="M-10 470 Q300 440 610 470" fill="none" stroke="{K}" stroke-width="40"/><path d="M-10 470 Q300 440 610 470" fill="none" stroke="#8a5a33" stroke-width="28"/>'
P["p6"] = svg("#cfe8ff", f'<rect width="600" height="600" fill="#cfe8ff"/>' + tree(520, 600, 1.2) + branch + owl(260, 470, 1.0) + fiddle(430, 400, 1.0, -20) + NOTES([(120, 180, 1), (470, 140, .9)]))

# p7 Out came Rabbit. "I'll play my fife," said Rabbit.
P["p7"] = svg("#dff3ff", woods() + A.rabbit(270, 580, 1.0) + fife(340, 400, 1.0, -5) + NOTES([(470, 220, 1), (520, 300, .8)], "#3fbf7f"))

# p8 Out came Raccoon. "I'll play my drum," said Raccoon.
P["p8"] = svg("#dff3ff", woods() + raccoon(260, 560, .85) + drum(400, 540, 1.0) + NOTES([(470, 220, 1), (130, 170, .9)], "#ef4b3c"))

# p9 Out came Fox. "I'll sing," said Fox.  Mouth open, notes pouring out
sing = f'<ellipse cx="300" cy="426" rx="14" ry="12" fill="#b3261e" {O4}/>'
P["p9"] = svg("#dff3ff", woods() + fox(300, 560, .95) + sing + NOTES([(380, 240, 1.1), (440, 170, .9), (200, 200, 1), (500, 280, .8)], "#ff5fa2"))

# p10 "Let's jam!"  Everyone plays together
band = (A.sitter(300, 470, .4, "bear") + banjo(315, 450, .5, -50) + owl(110, 330, .5) + woodchuck(110, 560, .45) + elk(470, 470, .45)
        + raccoon(230, 590, .4) + drum(330, 580, .55) + fox(470, 590, .45) + A.rabbit(560, 590, .45))
P["p10"] = svg("#ffefc2", woods("#ffefc2", 400) + band + NOTES([(200, 120, .9), (300, 80, 1), (420, 120, .9), (520, 200, .8)], "#ef4b3c"))

save("the-woodsy-band-jam", P)
