"""What Do You See? — new pictures for Picture books 5th.
Things that happen by chance make shapes, and if you look closely you see something in them: an ink splat like a
mouse, spilt milk like a rabbit, pencil shavings like a tree, bumps on a trunk like a face, frost like a fern, a cloud
like a running lamb, bark like a heart.  Each shape is drawn first as the real thing (splat, puddle, shavings, …);
on some pages a dotted outline marks the "what I see" shape and twinkles.
Leo with a magnifying glass appears on the cover and the last page.
Moving parts: the dotted outlines twinkle, the cloud drifts, eyes blink."""
from b5lib import *

LEO = "leo"

def dotted(d, c="#ff5fa2", w=6):
    return part("twinkle", f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-dasharray="4 14" stroke-linecap="round"/>')

def magnifier(x, y, s=1, rot=-30):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-10" y="40" width="20" height="90" rx="8" fill="#8a5a33" {O}/>'
            f'<circle r="50" fill="#d6f2ff" fill-opacity=".7" stroke="{K}" stroke-width="16"/><circle r="50" fill="none" stroke="#ffd23f" stroke-width="8"/><path d="M-26 -20 q10 -16 26 -18" fill="none" stroke="#fff" stroke-width="6"/></g>')

def ink_mouse(x, y, s=1):
    """an ink splat that looks like a mouse: round body, head, two ears, a long tail, splash drops"""
    body = blob([(0, 0, 90), (-60, 20, 60), (60, 26, 56), (110, -30, 52), (150, -40, 36)], "#1d1d2b", w=0)
    ears = f'<circle cx="80" cy="-90" r="40" fill="#1d1d2b"/><circle cx="150" cy="-96" r="34" fill="#1d1d2b"/>'
    tail = f'<path d="M-110 40 Q-200 60 -210 -20 Q-215 -70 -170 -80" fill="none" stroke="#1d1d2b" stroke-width="18" stroke-linecap="round"/>'
    drops = "".join(f'<circle cx="{dx}" cy="{dy}" r="{r}" fill="#1d1d2b"/>' for dx, dy, r in ((210, -100, 10), (-40, 110, 12), (40, -130, 8), (-150, 100, 9), (220, 20, 7), (-230, -100, 7)))
    return f'<g transform="translate({x} {y}) scale({s})">{tail}{body}{ears}{drops}<circle cx="170" cy="-50" r="8" fill="#fff"/></g>'

def milk_rabbit(x, y, s=1):
    """a milk puddle shaped like a sitting rabbit (long ears up, round body, fluffy tail)"""
    return (f'<g transform="translate({x} {y}) scale({s})">' + blob([(0, 0, 100), (-80, 30, 70), (80, 50, 60), (110, -80, 60), (-120, 60, 40)], "#ffffff", "#a9b3bf", 5)
            + f'<ellipse cx="96" cy="-200" rx="26" ry="90" fill="#ffffff" stroke="#a9b3bf" stroke-width="5" transform="rotate(-12 96 -200)"/>'
            + f'<ellipse cx="160" cy="-196" rx="26" ry="86" fill="#ffffff" stroke="#a9b3bf" stroke-width="5" transform="rotate(18 160 -196)"/>' 
            + f'<circle cx="140" cy="-90" r="8" fill="#d0d8e0"/></g>')

def shavings_tree(x, y, s=1):
    """three wavy pencil shavings stacked into a cone like a fir tree"""
    def ring(cy, w):
        zig = " ".join(f"L{w - k * w / 6:.0f} {cy + (12 if k % 2 else 0)}" for k in range(13))
        return (f'<path d="M0 {cy - w * .9:.0f} L{w} {cy} {zig} Z" fill="#ff9f43" {O4}/>'
                f'<path d="M{w} {cy} {zig}" fill="none" stroke="#3b2a20" stroke-width="10" stroke-linejoin="round"/>'
                f'<path d="M0 {cy - w * .9:.0f} L{w * .3:.0f} {cy}" stroke="#d9782a" stroke-width="5"/>')
    return f'<g transform="translate({x} {y}) scale({s})">' + ring(0, 160) + ring(-110, 120) + ring(-200, 80) + '</g>'

P = {}
# cover: Leo looks through a magnifying glass at an ink blot on paper
P["cover"] = svg("#f4f4f4", f'<rect width="600" height="600" fill="#e9e6df"/><rect x="60" y="80" width="400" height="300" fill="#fff" {O} transform="rotate(-6 260 230)"/>'
    + ink_mouse(240, 240, .7) + person(LEO, 470, 590, .45, over=f'<g transform="translate(92 -226)">{magnifier(-100, -80, 1.2)}</g>'))

# p3 Ink falls on the paper. What do you see? I see a mouse.  A tipped ink bottle; the splat makes a mouse, with a dotted mouse outline
P["p3"] = svg("#fffaf0", f'<rect width="600" height="600" fill="#fffaf0"/>'
    + f'<g transform="rotate(70 470 120)"><rect x="430" y="60" width="80" height="110" rx="12" fill="#cfe6f7" fill-opacity=".8" {O}/><rect x="450" y="30" width="40" height="36" fill="#555" {O4}/></g>'
    + ink_mouse(280, 330, 1.2))

# p4 Milk spills on the floor. What do you see? I see a rabbit.  Grey tiles, a tipped carton, a white puddle like a rabbit
P["p4"] = svg("#c9ced6", f'<rect width="600" height="600" fill="#c9ced6"/>' + "".join(f'<path d="M{tx} 0 V600 M0 {tx} H600" stroke="#aab1bb" stroke-width="5"/>' for tx in (150, 300, 450))
    + f'<g transform="rotate(80 90 110)"><rect x="50" y="60" width="90" height="130" fill="#ffffff" {O}/><path d="M50 60 L95 20 L140 60" fill="#ef4b3c" {O4}/><rect x="50" y="100" width="90" height="40" fill="#2f9be1"/></g>'
    + milk_rabbit(260, 400, 1.2))

# p5 Pencil pieces fall on the floor. What do you see? I see a tree.  Pencil shavings in a stack like a fir tree, a sharpener and pencil beside it
P["p5"] = svg("#e8f0a8", f'<rect width="600" height="600" fill="#e8f0a8"/>' + shavings_tree(280, 470, 1.3) + f'<rect x="250" y="470" width="60" height="70" fill="#8a5a33" {O4}/>'
    + f'<g transform="rotate(-20 500 520)"><rect x="380" y="500" width="220" height="40" fill="#ffd23f" {O}/><path d="M380 500 L330 520 L380 540 Z" fill="#f2cfa0" {O4}/><path d="M346 514 L330 520 L346 526 Z" fill="{K}"/></g>'
    + dotted("M280 60 L470 420 H90 Z", "#3fae49"))

# p6 Bumps grow on a tree. What do you see? I see a face looking at me.  A trunk with two knots for eyes and a bump for a nose
P["p6"] = svg("#a9c48a", f'<rect width="600" height="600" fill="#a9c48a"/><rect x="110" y="0" width="380" height="600" fill="#9a7650" {O}/>'
    + "".join(f'<path d="M{bx} 0 Q{bx + 20} 300 {bx - 10} 600" fill="none" stroke="#7a5a3a" stroke-width="8"/>' for bx in (150, 230, 380, 450))
    + part("blink", f'<ellipse cx="230" cy="220" rx="40" ry="30" fill="#5a3a24" {O4}/><ellipse cx="370" cy="220" rx="40" ry="30" fill="#5a3a24" {O4}/>')
    + f'<path d="M300 240 Q340 330 300 360 Q270 360 280 330 Z" fill="#b08a60" {O}/><path d="M220 420 Q300 470 380 420" fill="none" stroke="#5a3a24" stroke-width="14" stroke-linecap="round"/>'
    + dotted("M300 110 Q460 110 470 300 Q460 520 300 520 Q140 520 130 300 Q140 110 300 110 Z", "#ffd23f"))

# p7 Ice forms on a window. What do you see? I see a fern.  Frost on a blue window pane grows in fern-like fronds
fern = lambda x, y, s, r: (f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><path d="M0 0 V-300" stroke="#fff" stroke-width="8"/>'
    + "".join(f'<path d="M0 {-k} q{d * 40} -20 {d * (90 - k / 5)} -50" fill="none" stroke="#fff" stroke-width="6"/>' for k in range(20, 290, 26) for d in (-1, 1)) + '</g>')
P["p7"] = svg("#6fa8dc", f'<rect width="600" height="600" fill="#8cbfe8"/>' + fern(200, 600, 1.6, 8) + fern(470, 600, 1.1, -14) + fern(60, 300, .7, 40)
    + frostflakes([(500, 120, 1.2), (380, 80, .9), (560, 300, .8)]) + f'<rect x="10" y="10" width="580" height="580" fill="none" stroke="#c98a4b" stroke-width="20"/><path d="M300 10 V590" stroke="#c98a4b" stroke-width="16"/>')

# p8 A cloud moves across the sky. What do you see? I see a running lamb.  A fluffy cloud with "legs" and a head drifts over a hill
P["p8"] = svg("#5aa8e8", f'<rect width="600" height="600" fill="#5aa8e8"/><path d="M-10 520 Q300 460 610 520 V610 H-10 Z" fill="#cfd6de" {O}/>'
    + part("drift", blob([(260, 250, 80), (180, 270, 60), (340, 260, 70), (420, 200, 64), (470, 170, 46), (130, 250, 40), (200, 330, 30), (330, 340, 30)], "#ffffff", K, 6, "#e3ecf6") + f'<circle cx="482" cy="160" r="7" fill="{K}"/><ellipse cx="450" cy="130" rx="12" ry="26" fill="#fff" {O4} transform="rotate(-40 450 130)"/>' 
    + f'<path d="M190 350 l-30 70 M330 360 l20 70 M230 350 l0 60 M300 360 l-10 64" stroke="#ffffff" stroke-width="18" stroke-linecap="round"/>'))

# p9 Bark grows on a tree. What do you see? I see a heart.  A trunk with mossy edges and a heart-shaped hollow in the bark
P["p9"] = svg("#7fae5a", f'<rect width="600" height="600" fill="#7fae5a"/><rect x="90" y="0" width="420" height="600" fill="#8a6a4a" {O}/><path d="M440 0 Q470 300 450 600 L510 600 V0 Z" fill="#6cc04a"/>'
    + f'<path d="M300 470 Q150 360 170 250 Q190 170 260 190 Q290 200 300 240 Q310 200 340 190 Q410 170 430 250 Q450 360 300 470 Z" fill="#e8d2b0" {O}/>'
    + f'<path d="M300 430 Q190 350 200 260 Q220 220 260 230 Q290 240 300 280 Q310 240 340 230 Q380 220 400 260 Q410 350 300 430 Z" fill="#cfb08a"/>' + part("twinkle", heart(470, 120, .5)))

# p10 Look closely. There is so much to see.  Leo with the magnifying glass among rocks, a cactus and sand ripples
P["p10"] = svg("#fde9c0", f'<rect width="600" height="600" fill="#fde9c0"/><rect y="400" width="600" height="200" fill="#f2d79a"/><path d="M0 400 H600" stroke="{K}" stroke-width="5"/>'
    + "".join(f'<path d="M{rx} {ry} q30 -14 60 0" fill="none" stroke="#d9b06a" stroke-width="6"/>' for rx, ry in ((60, 470), (420, 520), (200, 560), (500, 450)))
    + cactus_tall(110, 430, .55) + f'<path d="M400 410 Q390 260 440 230 Q500 210 520 280 Q540 330 530 410 Z" fill="#c98a6a" {O}/>' + smallcloud(300, 90)
    + person(LEO, 300, 590, .45, over=f'<g transform="translate(92 -226)">{magnifier(40, -60, 1.3, 20)}</g>'))

save("what-do-you-see", P)
