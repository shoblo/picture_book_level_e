"""Two Little Dicky Birds — new pictures for Picture books 3rd.
Jack (a blue bird in a green cap) and Jill (a yellow bird with a pink bow) meet on a round green hill,
fly away one after the other, and come back when Nina scatters seeds for them.
Moving parts: wings flap, tails wag, eyes blink, clouds drift, seeds twinkle."""
import common, math
from b3lib import *
import kids as KD

CAP = f'<path d="M-40 -130 Q-30 -170 20 -168 Q56 -160 50 -126 Z" fill="#3fbf7f" stroke="{K}" stroke-width="5"/><path d="M44 -130 H90 Q86 -118 50 -118 Z" fill="#3fbf7f" stroke="{K}" stroke-width="5"/>'
BOW = f'<path d="M-10 -140 L-46 -162 L-46 -118 Z M-10 -140 L26 -162 L26 -118 Z" fill="#ff5fa2" stroke="{K}" stroke-width="5"/><circle cx="-10" cy="-140" r="10" fill="#ff5fa2" stroke="{K}" stroke-width="5"/>'
NINA = KD.P(style="long", hair="#5a2f1b", shirt="#7c4dff")
NSK = "#d9a066"

def jack(x, y, s=1, flip=False, fly=False):
    return birdie(x, y, s, "#2f9be1", "#cfeaff", flip=flip, fly=fly, hat=CAP)

def jill(x, y, s=1, flip=False, fly=False):
    return birdie(x, y, s, "#ffd23f", "#fff3b0", flip=flip, fly=fly, hat=BOW)

def hill(bg="#dff3ff", top=330):
    return (f'<rect width="600" height="600" fill="{bg}"/>' + part("drift", cloud(110, 90, .9) + cloud(480, 70, .8))
            + f'<path d="M-10 610 Q-10 {top} 300 {top} Q610 {top} 610 610 Z" fill="#8bd46a" {O}/>'
            + "".join(flower(x, y, .45, c, 0) for x, y, c in ((90, 520, "#ff5fa2"), (520, 500, "#ffd23f"), (180, 430, "#fff"), (430, 420, "#ef4b3c"))))

def seeds(x, y):
    return part("twinkle", "".join(f'<ellipse cx="{x+dx}" cy="{y+dy}" rx="6" ry="4" fill="#c98a4b" {O4}/>' for dx, dy in ((0, 0), (24, 8), (-20, 10), (44, -4), (-40, -2), (10, 18))))

P = {}
# cover: Jack and Jill side by side on top of the hill
P["cover"] = svg("#dff3ff", hill() + sun(500, 110, 40, face=True) + jack(200, 340, 1.1) + jill(410, 340, 1.1, flip=True))

# p3 there were two little dicky birds: on a branch
P["p3"] = svg("#e8f7ff", f'<rect width="600" height="600" fill="#e8f7ff"/>' + cloud(470, 90, .8)
    + f'<path d="M-10 420 Q300 360 610 400" fill="none" stroke="{K}" stroke-width="40"/><path d="M-10 420 Q300 360 610 400" fill="none" stroke="#8a5a33" stroke-width="26"/>'
    + "".join(f'<ellipse cx="{x}" cy="{y}" rx="36" ry="16" transform="rotate({r} {x} {y})" fill="#5bbf4a" {O4}/>' for x, y, r in ((70, 440, 30), (530, 420, -20), (570, 360, 40)))
    + jack(200, 396, 1.15) + jill(400, 388, 1.15, flip=True))

# p4 they met on a hill: flying in from both sides
P["p4"] = svg("#dff3ff", hill() + jack(150, 230, .8, fly=True) + jill(450, 210, .8, flip=True, fly=True)
    + f'<path d="M40 330 Q90 260 130 240 M560 300 Q510 240 470 220" fill="none" stroke="{K}" stroke-width="4" stroke-dasharray="8 10" opacity=".4"/>')

# p5 one was named Jack: Jack takes a bow
P["p5"] = svg("#e3f2ff", hill("#e3f2ff") + jack(280, 360, 1.6) + jill(500, 360, .7, flip=True)
    + part("twinkle", stars(((150, 160, .8), (400, 130, .6)), "#fff36b")))

# p6 the other was named Jill: Jill twirls
P["p6"] = svg("#fdf0ff", hill("#fdf0ff") + jill(320, 360, 1.6, flip=True) + jack(100, 360, .7)
    + part("twinkle", stars(((480, 160, .8), (220, 130, .6)), "#fff36b")))

# p7 fly away, Jack!
P["p7"] = svg("#dff3ff", hill() + jill(200, 340, 1.0) + jack(460, 150, .7, fly=True)
    + f'<path d="M250 260 Q360 200 420 170" fill="none" stroke="{K}" stroke-width="4" stroke-dasharray="8 10" opacity=".4"/>')

# p8 fly away, Jill! the hill is empty
P["p8"] = svg("#dff3ff", hill() + jill(140, 150, .7, flip=True, fly=True) + jack(520, 90, .35, fly=True)
    + f'<path d="M300 330 Q240 220 190 180" fill="none" stroke="{K}" stroke-width="4" stroke-dasharray="8 10" opacity=".4"/>')

# p9 come back, Jack! Nina scatters seeds
P["p9"] = svg("#e8f7ff", hill("#e8f7ff", 380) + KD.fullkid(150, 590, .5, NINA, NSK, wear=("shirt", "pants", "shoes"), expr="excited", wave=True, colors=dict(shirt="#7c4dff", pants="#3b4a8f", shoes="#ef4b3c"))
    + seeds(330, 540) + jack(430, 230, .7, flip=True, fly=True))

# p10 come back, Jill! both birds peck at the seeds
P["p10"] = svg("#fff6dc", hill("#fff6dc", 380) + KD.fullkid(130, 590, .5, NINA, NSK, wear=("shirt", "pants", "shoes"), expr="happy", wave=True, colors=dict(shirt="#7c4dff", pants="#3b4a8f", shoes="#ef4b3c"))
    + seeds(380, 560) + jack(320, 560, .6) + jill(470, 240, .6, flip=True, fly=True))

save("two-little-dicky-birds", P)
