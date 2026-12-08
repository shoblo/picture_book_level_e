"""Tools — new pictures for Picture books 4th.
Zoe and her family use tools around the house and garden: a pencil for writing, a rake for leaves, a hammer
and nail, a shovel for a hole, a knife for bread and a wheelbarrow full of soil, then a whole shed wall of tools.
Moving parts: eyes blink, tools wag (rake, hammer, shovel), leaves drift, the wheelbarrow wheel spins."""
from b4lib import *

def pencil_(x, y, s=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-10" y="-120" width="20" height="120" fill="#ffd23f" {O4}/><path d="M-10 0 L0 30 L10 0 Z" fill="#f6d28a" {O4}/><rect x="-10" y="-140" width="20" height="20" fill="#ff8fa8" {O4}/></g>'
def rake_(x, y, s=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-6" y="-300" width="12" height="300" rx="5" fill="#c98a4a" {O4}/><path d="M-60 0 H60" stroke="{K}" stroke-width="10"/>' + "".join(f'<path d="M{rx} 0 v26" stroke="{K}" stroke-width="6"/>' for rx in range(-54, 60, 18)) + '</g>'
def hammer_(x, y, s=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-8" y="-20" width="16" height="150" rx="6" fill="#c98a4a" {O4}/><path d="M-50 -40 H40 L50 -20 H-50 Z" fill="#9aa3ad" {O}/></g>'
def shovel_(x, y, s=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-6" y="-300" width="12" height="230" rx="5" fill="#c98a4a" {O4}/><rect x="-30" y="-320" width="60" height="24" rx="8" fill="#c98a4a" {O4}/><path d="M-40 -80 H40 V-20 Q0 30 -40 -20 Z" fill="#9aa3ad" {O}/></g>'
def knife_(x, y, s=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-70" y="-10" width="60" height="20" rx="8" fill="#a0683a" {O4}/><path d="M-10 -12 H110 Q130 -12 120 10 H-10 Z" fill="#dfe5ea" {O4}/></g>'
def wheelbarrow_(x, y, s=1, load="#8a5a33"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-160 -150 L-60 -110 M-60 -60 L-80 0" stroke="{K}" stroke-width="12"/>'
            f'<path d="M-120 -150 Q-10 -200 110 -150 Z" fill="{load}" {O4}/><path d="M-130 -150 H120 L80 -60 H-90 Z" fill="#3fbf7f" {O}/></g>' + wheel4(x + 110 * s, y - 40 * s, 40 * s))

def garden(sky="#dff3ff"):
    return yard(sky, 430) + f'<rect x="420" y="250" width="180" height="180" fill="#c98a4b" {O}/><path d="M400 260 L510 180 L620 260 Z" fill="#a0683a" {O}/>'

P = {}
# cover: tools laid out like a toolbox spread
P["cover"] = svg("#fff4d6", f'<rect width="600" height="600" fill="#fff4d6"/><rect x="40" y="60" width="520" height="480" rx="20" fill="#c9a77a" {O}/>'
    + rake_(120, 400, .9, 10) + shovel_(220, 460, .85, -5) + hammer_(360, 200, 1.0, -30) + pencil_(470, 240, 1.0, 30) + knife_(380, 400, 1.0, -10) + wheelbarrow_(380, 530, .5))

# p3 I see tools everywhere. Tools help us work.  Zoe in the garden with a rake, shovel and wheelbarrow
P["p3"] = svg("#dff3ff", garden() + rake_(90, 560, .7, -8) + shovel_(170, 560, .65, 6) + wheelbarrow_(520, 580, .6) + kid("zoe", 330, 590, .48, "happy", wave=True))

# p4 Here is a tool. It is a pencil for writing.
paper = f'<rect x="150" y="420" width="300" height="140" rx="6" fill="#fff" {O}/>' + "".join(f'<path d="M170 {450+i*28} H430" stroke="#9cc8f0" stroke-width="3"/>' for i in range(4)) + f'<path d="M180 470 q20 -20 40 0 t40 0 t40 0" fill="none" stroke="{K}" stroke-width="4"/>'
P["p4"] = svg("#e8f0ff", room("#e8f0ff", "#c9a77a", 470) + cut_below(bust("zoe", 300, 280, .5, "lookdown"), 430, "zw") + table(300, 600, 560, 160, "#e8b468") + paper
    + part("wag", pencil_(340, 470, 1.1, 30), "50% 100%"))

# p5 Here is a tool. It is a rake for raking.  Zoe rakes red and yellow leaves into a pile
pile = "".join(leaf(lx, ly, .5, r, c) for lx, ly, r, c in ((420, 560, 20, "#ef4b3c"), (470, 550, -30, "#ffd23f"), (440, 530, 60, "#ff9f1c"), (500, 570, 10, "#ef4b3c")))
P["p5"] = svg("#fff1d6", yard("#fff1d6", 450, "#b9cf6a") + tree(520, 470, .7, "#ff9f1c") + pile + kid("zoe", 220, 590, .5, "smile")
    + part("wag", rake_(300, 580, .8, 25), "50% 100%") + falling_leaves([(100, 200, .5, 20, "#ef4b3c"), (400, 150, .5, -30, "#ffd23f")]))

# p6 Here is a tool. It is a hammer for pounding.  Dad hammers a nail into a plank
plank = f'<rect x="140" y="440" width="320" height="50" rx="6" fill="#d99a52" {O}/><path d="M300 440 V410" stroke="#9aa3ad" stroke-width="8"/>'
P["p6"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 470) + cut_below(bust("dad", 200, 280, .5, "smile"), 430, "dh") + table(300, 600, 560, 160, "#a0683a") + plank
    + part("wag", hammer_(330, 360, 1.0, -40), "0% 100%"))

# p7 Here is a tool. It is a shovel for digging.
hole = f'<ellipse cx="420" cy="540" rx="90" ry="26" fill="#5a3a24" {O4}/><path d="M300 540 q30 -50 70 -20 q-20 30 -70 20 Z" fill="#8a5a33" {O4}/>'
P["p7"] = svg("#e3f4d6", yard("#e3f4d6", 450) + hole + kid("zoe", 220, 590, .5, "excited") + part("wag", shovel_(330, 560, .8, 25), "50% 100%"))

# p8 Here is a tool. It is a knife for cutting.  Mom slices bread on a board
bread = f'<path d="M180 450 Q180 380 260 380 H400 Q450 380 450 450 Z" fill="#e8a65a" {O}/>' + "".join(f'<path d="M{bx} 400 q10 20 0 40" fill="none" stroke="#c98a3a" stroke-width="5"/>' for bx in (240, 290, 340))
P["p8"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 470) + cut_below(bust("mom", 300, 270, .5, "smile"), 430, "mk") + table(300, 600, 560, 160, "#e8b468")
    + f'<rect x="150" y="440" width="320" height="24" rx="8" fill="#c98a4b" {O4}/>' + bread + part("wag", knife_(410, 420, 1.0, -30), "0% 50%"))

# p9 Here is a tool. It is a wheelbarrow for carrying.
P["p9"] = svg("#dff3ff", garden() + kid("zoe", 160, 590, .5, "happy") + wheelbarrow_(380, 590, 1.0))

# p10 I see tools everywhere. What tools do you see?  The shed wall with every tool on its hook
wall = (f'<rect width="600" height="600" fill="#c98a4b"/>' + "".join(f'<path d="M0 {y} H600" stroke="#a0683a" stroke-width="4"/>' for y in range(60, 600, 70))
        + rake_(90, 520, .8) + shovel_(190, 540, .8) + hammer_(300, 180, 1.0) + pencil_(300, 400, 1.0, 90) + knife_(450, 200, 1.0) + wheelbarrow_(450, 560, .55))
P["p10"] = svg("#c98a4b", wall + text(470, 380, "?", 100, "#ffd23f", extra=f'stroke="{K}" stroke-width="3"'))

save("tools", P)
