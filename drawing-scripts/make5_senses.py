"""Senses — new pictures for Picture books 5th.
A girl with long black hair (Hana, a new face drawn with the roster kid parts) explores her garden with all
five senses: she sees a bird and a bee, hears singing and buzzing, smells flowers, touches a fuzzy caterpillar
and tastes a sweet strawberry.  Close-ups alternate with wide garden pages.
Moving parts: eyes blink, the bee buzzes (bob), notes and sparkles twinkle, the caterpillar crawls (drift), flowers tilt."""
from b5lib import *

HANA = KD.P(style="long", hair="#1a1410", shirt="#e06fb4")
SKIN = SKINS["light"]

def hana(x, y, s=1, expr="happy", hat="", over=""):
    """head and shoulders (body runs down, put it behind something or let the card edge cut it)"""
    return KD.kid(HANA, SKIN, expr, x, y, s, hat=hat, over=over)

def hana_full(x, y, s=1, wave=False, expr="happy"):
    return KD.fullkid(x, y, s, HANA, SKIN, wear=("shirt", "shoes"), wave=wave, expr=expr, colors=dict(shirt="#e06fb4", shorts="#7c4dff", shoes="#ffd23f"))

def bee_(x, y, s=1, rot=0):
    return part("bob", bee(x, y, s, rot) + f'<path d="M{x - 60 * s:.0f} {y + 10 * s:.0f} q20 -14 40 0" fill="none" stroke="{K}" stroke-width="3" stroke-dasharray="6 6"/>')

def songbird(x, y, s=1, flip=False, sing=True):
    """a yellow bird facing right (flip=True: facing left), notes rising from its beak side"""
    g = birdie(x, y, s, "#ffd23f", "#fff3b0")
    if flip:
        g = f'<g transform="translate({2 * x} 0) scale(-1 1)">{g}</g>'
    if sing:
        d = -1 if flip else 1
        g += notes([(x + d * 110 * s, y - 30 * s, s), (x + d * 160 * s, y - 80 * s, s), (x + d * 110 * s, y - 130 * s, s)])
    return g

def caterpillar_(x, y, s=1):
    return part("drift", caterpillar(x, y, s, "#ffcf6b", "#c98a4b"))

def strawberry(x, y, s=1):
    seeds = "".join(f'<ellipse cx="{sx}" cy="{sy}" rx="3" ry="5" fill="#ffe9a8"/>' for sx, sy in ((-14, -10), (8, -16), (-4, 4), (14, 2), (-16, 14), (4, 20)))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-34 -20 Q-36 30 0 50 Q36 30 34 -20 Q0 -36 -34 -20 Z" fill="#ef3b2c" {O}/>{seeds}'
            f'<path d="M-24 -26 L-8 -40 L0 -26 L10 -42 L24 -24 Z" fill="#3f9f3a" {O4}/></g>')

def gardenbg(bg="#9fe8ff", gy=430):
    return f'<rect width="600" height="600" fill="{bg}"/><path d="M-10 {gy} Q300 {gy - 26} 610 {gy} V610 H-10 Z" fill="#6cc04a" {O}/>'

def redflowers(pts, s=.8):
    return part("tilt", "".join(flower(x, y, s, "#ef3b2c", 60) for x, y in pts), "50% 100%")

def hand(x, y, rot=0, s=1):
    """a pointing hand with sleeve coming from the right edge"""
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 0 Q120 -10 360 -40" fill="none" stroke="{K}" stroke-width="80"/><path d="M0 0 Q120 -10 360 -40" fill="none" stroke="{SKIN}" stroke-width="66"/>'
            f'<path d="M180 -24 Q280 -40 360 -50" fill="none" stroke="{K}" stroke-width="120"/><path d="M180 -24 Q280 -40 360 -50" fill="none" stroke="#e06fb4" stroke-width="106"/>'
            f'<path d="M-6 -6 Q-40 -10 -60 -2" fill="none" stroke="{K}" stroke-width="28"/><path d="M-6 -6 Q-40 -10 -60 -2" fill="none" stroke="{SKIN}" stroke-width="16"/></g>')

P = {}
# cover: Hana smiles at a singing yellow bird while a bee buzzes past
P["cover"] = svg("#9fe8ff", gardenbg("#9fe8ff", 470) + redflowers([(500, 520), (560, 480), (60, 520)]) + songbird(430, 230, 1.0, flip=True)
    + bee_(300, 120, .8) + hana(200, 380, .9))

# p3 I like to learn about things... I use my five senses.  Hana with arms wide in the middle of her garden
P["p3"] = svg("#9fe8ff", gardenbg() + tree(530, 450, .8) + redflowers([(60, 470), (120, 500), (450, 500), (520, 470)])
    + hana_full(300, 590, .7, wave="both") + bee_(450, 200, .6) + stars([(150, 160, 1.2), (300, 80, .9)]))

# p4 I use my eyes to see. I see birds and bees.  Close-up: wide eyes looking at a bird on a branch and a bee
P["p4"] = svg("#b8ecff", f'<path d="M0 120 Q160 100 260 130" fill="none" stroke="#a0683a" stroke-width="16"/>' + songbird(170, 150, .9, sing=False)
    + bee_(250, 300, 1.0) + redflowers([(60, 520), (140, 560)]) + cut_below(hana(430, 360, 1.0, expr="lookup"), 600, "h4"))

# p5 I use my ears to hear. I hear birds singing. I hear bees buzzing.  Hana cups her ear; notes from the bird, zig-zags from the bee
P["p5"] = svg("#b8ecff", gardenbg("#b8ecff", 500) + cut_below(hana(170, 330, .9, over=f'<ellipse cx="-116" cy="14" rx="26" ry="42" fill="{SKIN}" {O}/><path d="M-130 -10 h-14 M-132 10 h-16 M-130 30 h-14" stroke="{K}" stroke-width="4"/>'), 600, "h5")
    + songbird(450, 240, 1.0, flip=True) + bee_(380, 450, .8) + part("twinkle", f'<path d="M330 420 l10 -16 l10 16 l10 -16 M330 470 l10 16 l10 -16 l10 16" fill="none" stroke="{K}" stroke-width="4"/>'))

# p6 I use my nose to smell. I smell pretty flowers.  Eyes closed, she breathes in a big bunch of red flowers
P["p6"] = svg("#c9f2c9", cut_below(hana(300, 280, 1.0, expr="smile"), 600, "h6") + f'<rect y="480" width="600" height="120" fill="#6cc04a"/>'
    + redflowers([(200, 470), (250, 440), (300, 470), (350, 440), (400, 470), (450, 500), (150, 500)], 1.1)
    + heart(120, 360, .6) + heart(480, 340, .5))

# p7 I use my fingers to touch. I touch the fuzzy caterpillar.  A finger gently touches a fuzzy caterpillar on a rock
P["p7"] = svg("#b8ecff", gardenbg("#b8ecff", 380) + rock(250, 560, 2.4) + caterpillar_(200, 400, 1.6) + hand(330, 360, 0, 1.0)
    + redflowers([(70, 420), (520, 520)]) + part("twinkle", f'<path d="M260 330 l-10 -20 M290 330 l6 -22" stroke="{K}" stroke-width="5"/>'))

# p8 I use my tongue to taste. I taste sweet berries.  Hana licks a big strawberry, a basket of berries below
P["p8"] = svg("#ffe2ea", cut_below(hana(300, 300, 1.05, over=f'<path d="M-14 50 Q0 92 16 52 Z" fill="#ff7aa2" {O4}/>'), 600, "h8") + strawberry(400, 330, 1.6)
    + basket(120, 590, 1.0) + strawberry(90, 510, .6) + strawberry(150, 505, .6) + sparkle([(460, 220, 1.2)]))

# p9 I like to go to my garden. I use my five senses. I use them to see and hear.  Hana walks the garden path; bird on the fence
P["p9"] = svg("#9fe8ff", gardenbg() + "".join(f'<rect x="{fx}" y="320" width="14" height="110" fill="#fff" {O4}/>' for fx in range(10, 600, 50)) + f'<path d="M0 350 H600 M0 390 H600" stroke="#fff" stroke-width="10"/>'
    + songbird(470, 300, .8, flip=True) + f'<path d="M200 600 Q260 520 300 440 H340 Q330 520 400 600 Z" fill="#d9b47a"/>' + hana_full(300, 590, .62, wave=True)
    + redflowers([(80, 540), (130, 500), (500, 540)]) + bee_(160, 200, .7))

# p10 I use them to smell and taste. I use them to touch. I learn a lot from my senses.  Sitting among flowers with a daisy, the caterpillar beside her
P["p10"] = svg("#c9f2c9", gardenbg("#c9f2c9", 440) + redflowers([(60, 470), (110, 500), (480, 480), (540, 500), (520, 440)])
    + cut_below(hana(300, 330, .75), 520, "h10") + f'<ellipse cx="300" cy="520" rx="150" ry="40" fill="#e06fb4" {O}/>'
    + caterpillar_(170, 560, .9) + flower(400, 440, .8, "#ffd23f", 60) + stars([(470, 120, 1.2), (130, 160, 1)]))

save("senses", P)
