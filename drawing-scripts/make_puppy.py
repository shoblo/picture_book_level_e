"""Playful Puppy — new pictures for Picture books 3rd.
Pip (a white puppy with black patches, drawn with b3lib.sniffer) explores the back garden with Ruby
(a new girl with fair braids): a mouse by the flower pots, a frog by the pond, a turtle under a bush,
and a little ball. Ruby says "Let it be" three times, then throws the ball for Pip.
Moving parts: Pip's tail wags, sniff lines twinkle, Ruby's arm wags, the mouse, frog and turtle bob."""
import common, math
from b3lib import *
import animals as A, kids as KD

old = borrow("make_opposites.py", ["mouse"]) | borrow("make_pond.py", ["frog", "lily"])
RUBY = KD.P(style="braids", hair="#d9a43a", bow="#3fbf7f", shirt="#ff5fa2")
RSK = "#f3cfa8"

def pip(x, y, s=.7, flip=False, head_dy=40):
    return sniffer(x, y, s, flip, c="#ffffff", patch="#2b2b2b", head_dy=head_dy)

def ruby(x, y, s=.45, expr="smile"):
    return KD.fullkid(x, y, s, RUBY, RSK, wear=("shirt", "pants", "shoes"), expr=expr, wave=True, colors=dict(shirt="#ff5fa2", pants="#7cc7ff", shoes="#3fbf7f"))

def yard(bg="#e8f7ff", gy=420):
    return (f'<rect width="600" height="600" fill="{bg}"/>' + cloud(110, 80, .8) + cloud(480, 60, .7)
            + f'<path d="M-10 {gy} Q300 {gy-30} 610 {gy} V610 H-10 Z" fill="#8bd46a" {O}/>')

def flowerpot(x, y, s=1, c="#ef4b3c"):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 0 L-60 -80 H60 L50 0 Z" fill="#d9734a" {O}/></g>' + flower(x, y - 80 * s, .7 * s, c, 0)

P = {}
# cover: Pip bounds after a butterfly
bfly = borrow("make_spring.py", ["butterfly"])["butterfly"]
P["cover"] = svg("#e8f7ff", yard() + part("bob", bfly(470, 220, 1.5, "#ff9f1c")) + pip(260, 560, 1.0, head_dy=-40)
    + flower(80, 470, .6, "#ff5fa2", 60) + flower(540, 480, .6, "#7c4dff", 60))

# p3 Puppy sees a little mouse by the flower pots
P["p3"] = svg("#fff3e0", yard("#fff3e0") + flowerpot(450, 470, .9) + flowerpot(545, 480, .7, "#ffd23f")
    + part("bob", old["mouse"](420, 520, .6)) + pip(200, 560, .9, head_dy=50))

# p4 Let it be, Puppy: Ruby wags her finger, the mouse runs home
hole = f'<path d="M500 470 Q540 400 580 470 Z" fill="#3d2a1e" {O}/>'
P["p4"] = svg("#fff3e0", yard("#fff3e0") + f'<rect x="420" y="250" width="200" height="220" fill="#c9b8a2" {O}/>' + hole
    + part("bob", old["mouse"](490, 470, .4)) + ruby(160, 580, .5) + pip(330, 580, .6, head_dy=-10))

# p5 Puppy sees a little frog on a log by the pond
P["p5"] = svg("#e3f4ff", yard("#e3f4ff", 380) + f'<ellipse cx="460" cy="520" rx="200" ry="70" fill="#5ac8f5" {O}/>'
    + f'<rect x="300" y="420" width="200" height="50" rx="25" fill="#a0683a" {O}/>' + part("bob", old["frog"](420, 425, .6))
    + "".join(f'<path d="M{x} 470 Q{x-6} 400 {x+4} 340" fill="none" stroke="#3f8f3a" stroke-width="8"/><rect x="{x-2}" y="330" width="14" height="40" rx="7" fill="#8a5a33" {O4}/>' for x in (540, 570))
    + pip(160, 560, .9, head_dy=0))

# p6 Let it be, Puppy: splash! the frog jumps into the pond
splash = part("twinkle", "".join(f'<path d="M{440+dx} 500 q{dx*.3:.0f} -40 {dx*.7:.0f} -60" fill="none" stroke="#bfe6ff" stroke-width="10"/>' for dx in (-60, -20, 20, 60)))
P["p6"] = svg("#e3f4ff", yard("#e3f4ff", 380) + f'<ellipse cx="460" cy="520" rx="200" ry="70" fill="#5ac8f5" {O}/>' + splash
    + old["lily"](520, 540, .8) + ruby(150, 580, .5) + pip(300, 590, .55, head_dy=-10))

# p7 Puppy sees a little turtle under the bush
P["p7"] = svg("#e9f7ef", yard("#e9f7ef") + bush(470, 500, 1.6) + part("bob", tortoise(430, 540, .5)) + pip(180, 560, .9, head_dy=60))

# p8 Let it be, Puppy: the turtle walks away slowly
P["p8"] = svg("#e9f7ef", yard("#e9f7ef") + bush(520, 470, 1.2) + tortoise(470, 560, .45, flip=False) + ruby(140, 580, .5) + pip(300, 590, .55, head_dy=-10)
    + part("drift", f'<path d="M370 540 h-30 M370 556 h-24" stroke="{K}" stroke-width="5"/>'))

# p9 Puppy sees a little ball in the grass
P["p9"] = svg("#fff6dc", yard("#fff6dc") + f'<rect x="-10" y="230" width="620" height="170" fill="#c98a4b" {O}/>' + "".join(f'<path d="M{x} 230 V400" stroke="#a8743f" stroke-width="5"/>' for x in range(40, 600, 70))
        + f'<path d="M-10 420 Q300 390 610 420 V610 H-10 Z" fill="#8bd46a" {O}/>' + part("bob", ballz(450, 530, 30, "#ef4b3c", "#fff"), "50% 100%") + pip(230, 570, .9, head_dy=50))

# p10 Get the ball, Puppy! Ruby throws, Pip runs after it
P["p10"] = svg("#e8f7ff", yard() + KD.fullkid(130, 580, .5, RUBY, RSK, wear=("shirt", "pants", "shoes"), expr="excited", wave="both", colors=dict(shirt="#ff5fa2", pants="#7cc7ff", shoes="#3fbf7f"))
    + f'<path d="M200 240 Q350 120 480 300" fill="none" stroke="{K}" stroke-width="4" stroke-dasharray="10 12" opacity=".5"/>'
    + part("bob", ballz(480, 320, 26, "#ef4b3c", "#fff"), "50% 100%") + pip(400, 580, .75, head_dy=-30) + lines(260, 470, 3, 180, 40))

save("playful-puppy", P)
