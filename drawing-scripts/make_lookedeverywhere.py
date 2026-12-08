"""I Looked Everywhere — new pictures for Picture books 4th.
Zoe has lost one red shoe (one foot is only in a striped sock). Mom asks where she looked: under the bed,
in the toy box, in the closet... and in the closet it is, at last.
Moving parts: eyes blink, question marks bob, the ball and teddy bob, a waving arm, stars twinkle."""
from b4lib import *

def onesock(x, y, s):
    """covers Zoe's right shoe with a white striped sock (kids.fullkid foot positions)"""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M18 -100 V-24 Q18 -2 40 -2 Q74 -2 72 -20 L54 -30 V-100 Z" fill="#fff" {O}/>'
            f'<path d="M18 -86 H54 M18 -70 H54" stroke="#ff5fa2" stroke-width="6"/></g>')

def zoe(x, y=590, s=.48, expr="happy", **k):
    return kid("zoe", x, y, s, expr, colors=dict(shoes="#ef4b3c"), **k) + onesock(x, y, s)

def mom(x, y=590, s=.62, expr="smile", **k): return kid("mom", x, y, s, expr, colors=dict(pants="#2f7de1", shoes="#7a4a3a"), **k)

def q(x, y, s=1, c="#7c4dff", mark="?"):
    return part("bob", text(x, y, mark, 70 * s, c, extra=f'stroke="{K}" stroke-width="3"'))

def hallway(wall="#fff1d6"):
    return (room(wall, "#c9a77a", 470) + f'<rect x="420" y="160" width="140" height="310" rx="6" fill="#a0683a" {O}/><circle cx="440" cy="320" r="8" fill="#ffd23f" {O4}/>'
            + f'<rect x="60" y="80" width="120" height="90" rx="6" fill="#fff" {O}/><path d="M74 156 L110 110 L140 140 L166 120" fill="none" stroke="#3fbf7f" stroke-width="8"/>')

def bedroom(wall="#e8f0ff"):
    return room(wall, "#c9a77a", 470, window=(60, 70))

def bedside(x, y, s=1, under=""):
    """a bed seen from the side with space underneath (things under it go in 'under')"""
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-200" y="-240" width="30" height="240" fill="#a0683a" {O}/><rect x="170" y="-170" width="30" height="170" fill="#a0683a" {O}/></g>'
            + under + f'<g transform="translate({x} {y}) scale({s})"><rect x="-190" y="-150" width="380" height="50" rx="10" fill="#c98a4b" {O}/>'
            f'<rect x="-180" y="-200" width="370" height="54" rx="20" fill="#7cc7ff" {O}/><rect x="-170" y="-236" width="110" height="44" rx="20" fill="#fff" {O}/></g>')

def closet(x, y, s=1, inside=""):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-140" y="-380" width="280" height="380" fill="#6a4a3a" {O}/>'
            f'<path d="M-130 -340 H130" stroke="#c9ced6" stroke-width="8"/>'
            + "".join(f'<path d="M{hx} -340 l-30 30 h60 Z" fill="none" stroke="{K}" stroke-width="4"/><path d="M{hx-40} -310 h80 l10 140 h-100 Z" fill="{c}" {O4}/>' for hx, c in ((-70, "#ff8fb1"), (10, "#7cc7ff"), (85, "#ffd23f")))
            + '</g>' + inside
            + f'<g transform="translate({x} {y}) scale({s})"><path d="M140 -380 L230 -350 V-20 L140 0 Z" fill="#c98a4b" {O}/><circle cx="160" cy="-190" r="8" fill="#ffd23f" {O4}/></g>')

shoe = lambda x, y, s=.5, r=0: sneaker(x, y, s, "#ef4b3c", r)

P = {}
# cover: Zoe with one shoe and one sock, shrugging, question marks around her
P["cover"] = svg("#ffe9a8", f'<rect width="600" height="600" fill="#ffe9a8"/><rect y="490" width="600" height="110" fill="#e0b85a"/>'
    + zoe(300, 590, .62, "sad", wave="both") + q(120, 180, 1.2) + q(480, 160, 1.0, "#ef4b3c") + q(500, 360, .8, "#2f9be1"))

# p3 Did you look for your shoe?  Mom asks at the front door; Zoe has one sock on
P["p3"] = svg("#fff1d6", hallway() + mom(200, 590, .64, "smile") + zoe(390, 590, .46, "sorry") + q(470, 230, .9))

# p4 I looked everywhere. My shoe is not there.
P["p4"] = svg("#fff1d6", hallway() + zoe(260, 590, .55, "sad", wave="both") + q(140, 260) + q(420, 140, .9, "#ef4b3c"))

# p5 Did you look under the bed?  Mom kneels to peek under it: a ball, a teddy and a block, but no shoe
under = part("bob", f'<circle cx="230" cy="530" r="30" fill="#ef4b3c" {O}/><path d="M204 520 q26 18 52 0" fill="none" stroke="#fff" stroke-width="5"/>') + teddy(330, 530, .3) + block(390, 520, 46, "#3fbf7f", "B")
P["p5"] = svg("#e8f0ff", bedroom() + bedside(320, 590, 1.0, under) + cut_below(bust("mom", 100, 470, .42, "lookdown"), 590, "momk") + zoe(520, 590, .42, "lookdown"))

# p6 I looked everywhere. My shoe is not there.  (in her bedroom)
P["p6"] = svg("#e8f0ff", bedroom() + bedside(420, 590, .8) + zoe(200, 590, .55, "sad", wave="both") + q(330, 150) + q(80, 260, .8, "#ef4b3c"))

# p7 Did you look in your toy box?  Toys tumble out, but no shoe
P["p7"] = svg("#e9f7ef", room("#e9f7ef", "#c9a77a", 470) + toybox(300, 560, 1.1, "#ff9f1c") + part("bob", teddy(260, 390, .35)) + robot(350, 380, .28)
    + mom(100, 590, .6, "smile") + zoe(500, 590, .46, "lookdown"))

# p8 I looked everywhere. My shoe is not there.  (in the playroom)
P["p8"] = svg("#e9f7ef", room("#e9f7ef", "#c9a77a", 470) + toybox(470, 560, .8, "#ff9f1c") + zoe(230, 590, .55, "sad", wave="both") + q(420, 200, .9) + q(80, 220, .8, "#2f9be1"))

# p9 Did you look in your closet?  Mom points at the closet door
P["p9"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 470) + closet(380, 470, .9) + mom(140, 590, .6, "smile", wave=True) + zoe(290, 590, .44, "lookup"))

# p10 Oh, no! I did not look everywhere. I did not look there.  There it is, on the closet floor!
found = sneaker(340, 455, .6, "#2f9be1") + sneaker(420, 455, .6, "#ffd23f")
P["p10"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 470) + closet(380, 470, .9, found) + stars([(300, 240, .9), (330, 330, .7)])
    + zoe(150, 590, .55, "excited", wave="both") + part("bob", shoe(270, 300, .8, -20)) + q(140, 170, .9, "#ef4b3c", "!"))

save("i-looked-everywhere", P)
