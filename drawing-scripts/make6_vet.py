"""The Vet — new pictures for Picture books 6th.
Dr. Ray, the vet (white coat, stethoscope, bow tie), treats one patient a page on his blue exam table:
a dog with a bandaged paw, a hamster with a thermometer and an ice pack, a parrot with a wing sling, a
snake with an eye patch, a turtle with a plaster over a cracked shell, a rabbit with a splinted leg, a
lizard with a bite mark, a cat with a wrapped tail and a goat with a booted hoof. On the last page the vet
has the fever, and the people doctor comes, while his patients bring a get-well card.
Moving parts: eyes blink, tails wag, heat lines and hearts bob, the fish in the bowl drifts."""
from b6lib import *

J = borrow6("make6_doctorjen.py", ["exambed", "thermometer", "heat"])
exambed, thermometer, heat = J["exambed"], J["thermometer"], J["heat"]
L = borrow6("make5_nolily.py", ["lizard"])["lizard"]
GOAT = borrow6("make_farm3.py", ["goat"])["goat"]

BOWTIE = '<path d="M0 -384 l-22 -12 v24 Z M0 -384 l22 -12 v24 Z" fill="#ef3b2c" stroke="#2b2118" stroke-width="4"/>'

def vet(x, y=600, s=.7, expr="happy", wave=False, held=""):
    return person("uncle", x, y, s, expr=expr, wave=wave, over=coat() + stethoscope() + BOWTIE + held)

def doctor(x, y=592, s=.6, expr="happy", wave=False):
    return person("aunt", x, y, s, expr=expr, wave=wave, over=coat("#dff3ff") + stethoscope())

def vetroom(wall="#fff1d6", fy=470, floor="#b8d8e8"):
    paw = lambda x, y, s: (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="10" rx="22" ry="18" fill="#c98a4b"/>'
                           + "".join(f'<circle cx="{dx}" cy="{dy}" r="9" fill="#c98a4b"/>' for dx, dy in ((-24, -16), (-8, -28), (8, -28), (24, -16))) + '</g>')
    poster = f'<rect x="36" y="60" width="120" height="140" rx="8" fill="#fff" {O4}/>' + paw(96, 132, 1.1)
    shelf = (f'<rect x="430" y="150" width="150" height="14" rx="4" fill="#c98a4b" {O4}/>'
             + "".join(f'<rect x="{bx}" y="{150 - h}" width="22" height="{h}" rx="5" fill="{c}" {O4}/>' for bx, h, c in ((444, 40, "#7cc7ff"), (474, 54, "#ff8fb1"), (504, 34, "#9be07a")))
             + f'<circle cx="556" cy="118" r="30" fill="#cfeaff" fill-opacity=".85" {O4}/>' + part("drift", f'<path d="M546 120 q10 -10 20 0 q-10 10 -20 0 Z M546 120 l-8 -6 v12 Z" fill="#ff9f1c"/>'))
    return (f'<rect width="600" height="600" fill="{wall}"/><rect y="{fy}" width="600" height="{600 - fy}" fill="{floor}"/>'
            f'<path d="M0 {fy} H600" stroke="{K}" stroke-width="6"/>' + poster + shelf)

def plaster(x, y, rot=0, s=1):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-34" y="-12" width="68" height="24" rx="12" fill="#ffd8a8" {O4}/>'
            f'<rect x="-12" y="-9" width="24" height="18" rx="4" fill="#f7c38a"/></g>')

def wrap(x, y, w=40, h=34, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="10" fill="#fff" {O4}/>'
            f'<path d="M{-w / 2 + 6} {-h / 6} H{w / 2 - 6} M{-w / 2 + 6} {h / 6} H{w / 2 - 6}" stroke="#c9d1d9" stroke-width="3"/></g>')

def ouch(x, y, s=1):
    """a small red 'hurt' star"""
    return part("twinkle", f'<path d="M{x} {y - 18 * s} l{6 * s} {12 * s} l{12 * s} {2 * s} l{-9 * s} {9 * s} l{3 * s} {13 * s} l{-12 * s} {-6 * s} l{-12 * s} {6 * s} l{3 * s} {-13 * s} l{-9 * s} {-9 * s} l{12 * s} {-2 * s} Z" fill="#ff5b5b" {O4}/>')

TOP = 310   # exam-table top when exambed(.., 470)

P = {}
# cover: Dr. Ray waves beside his table, a dog with a bandaged paw, a parrot and a turtle around him
P["cover"] = svg("#e6f7f0", vetroom("#e6f7f0") + exambed(400, 470, 300) + vet(140, 600, .72, "smile", True)
    + standdog(400, TOP + 4, .62) + wrap(436, TOP - 10, 26, 22) + A.bird(500, 150, .55, "#3fbf5f", "#9be07a", "#2f9f4f", crest="#ffd23f", hook=True, flip=True)
    + tortoise(330, 560, .55) + heart(280, 250, .7))

# p3 a dog has a hurt paw: the dog holds up a sore front paw while the vet winds a bandage
P["p3"] = svg("#fff1d6", vetroom() + exambed(310, 470, 320) + standdog(310, TOP + 4, .75, flip=True)
    + wrap(254, TOP - 12, 30, 26) + ouch(230, TOP - 60, .9) + vet(530, 600, .7, "happy"))

# p4 a hamster is sick: thermometer in its mouth, an ice pack on its head, heat lines rising
P["p4"] = svg("#e8f4ff", vetroom("#e8f4ff", floor="#f2d79a") + exambed(330, 470, 280) + A.critter(330, TOP, 1.05, "hamster")
    + thermometer(362, TOP - 120, 70) + f'<rect x="292" y="{TOP - 230}" width="76" height="34" rx="14" fill="#7cc7ff" {O4}/>' + heat(330, TOP - 250)
    + vet(110, 600, .7, "lookdown"))

# p5 a bird has a broken wing: the parrot wears a white sling; a feather lies on the table
P["p5"] = svg("#fff1d6", vetroom() + exambed(380, 470, 300)
    + A.bird(390, TOP - 70, .8, "#3fbf5f", "#9be07a", "#2f9f4f", crest="#ffd23f", hook=True, flip=True)
    + f'<path d="M352 190 Q330 250 372 268" fill="none" stroke="{K}" stroke-width="16"/><path d="M352 190 Q330 250 372 268" fill="none" stroke="#fff" stroke-width="8"/>'
    + f'<g transform="rotate(-30 405 245)"><rect x="360" y="232" width="90" height="28" rx="12" fill="#fff" {O4}/><path d="M380 238 v16 M400 238 v16 M420 238 v16" stroke="#c9d1d9" stroke-width="3"/></g>'
    + f'<path d="M470 {TOP - 6} q20 -24 44 -8 q-24 6 -44 8 Z" fill="#2f9f4f" {O4}/>' + vet(140, 600, .7, "excited"))

# p6 a snake has a hurt eye: an eye patch; the vet holds up a tiny bottle of eye drops
DROPS = f'<g transform="translate(92 -226)"><rect x="-10" y="-40" width="20" height="36" rx="5" fill="#7cc7ff" {O4}/><rect x="-5" y="-54" width="10" height="16" rx="3" fill="#fff" {O4}/></g>'
P["p6"] = svg("#f0e8ff", vetroom("#f0e8ff") + exambed(360, 470, 330) + snake(380, TOP - 6, .8, "#3fbf7f", "#ffd23f", True)
    + f'<path d="M250 {TOP - 40} L290 {TOP - 10}" stroke="{K}" stroke-width="4"/><circle cx="268" cy="{TOP - 26}" r="10" fill="{K}"/>'
    + vet(110, 600, .7, "happy", held=DROPS))

# p7 a turtle has a crack in its shell: a zig-zag crack and a big plaster across it
P["p7"] = svg("#e6f7f0", vetroom("#e6f7f0", floor="#f2d79a") + exambed(360, 470, 320) + tortoise(360, TOP, 1.0)
    + f'<path d="M392 {TOP - 100} l12 18 l-10 14 l14 18" fill="none" stroke="{K}" stroke-width="5"/>' + plaster(320, TOP - 60, -20, 1.0)
    + vet(110, 600, .7, "smile"))

# p8 a rabbit can't hop: its back leg is splinted; a little crutch leans by the table
P["p8"] = svg("#fff1d6", vetroom() + exambed(380, 470, 300) + A.rabbit(380, TOP, .75)
    + wrap(404, TOP - 12, 40, 26) + f'<path d="M520 300 V460 M500 316 H540" stroke="{K}" stroke-width="14" stroke-linecap="round"/><path d="M520 300 V460 M500 316 H540" stroke="#c98a4b" stroke-width="7" stroke-linecap="round"/>'
    + vet(130, 600, .7, "lookdown"))

# p9 a lizard has a bite mark: the vet looks through a magnifying glass at the little tooth marks
GLASS = f'<g transform="translate(92 -226)"><path d="M0 0 L80 -150" stroke="{K}" stroke-width="14" stroke-linecap="round"/><circle cx="100" cy="-190" r="44" fill="#dff3ff" fill-opacity=".6" stroke="{K}" stroke-width="10"/></g>'
P["p9"] = svg("#e8f4ff", vetroom("#e8f4ff") + exambed(390, 470, 320) + L(410, TOP - 4, 1.3)
    + "".join(f'<path d="M{x} {TOP - 24} l5 9 l5 -9" fill="none" stroke="#ef3b2c" stroke-width="3"/>' for x in (424, 436, 448))
    + vet(150, 600, .7, "lookdown", held=GLASS))

# p10 a cat has a hurt tail: the tail is wrapped in a striped bandage
P["p10"] = svg("#f0e8ff", vetroom("#f0e8ff", floor="#f2d79a") + exambed(360, 470, 300) + sitcat(340, TOP, .95)
    + wrap(430, TOP - 60, 30, 40, 20) + ouch(470, TOP - 120) + vet(110, 600, .7, "happy"))

# p11 a goat has a problem with its hoof: the goat stands on the floor; one hoof wears a blue boot
P["p11"] = svg("#e6f7f0", vetroom("#e6f7f0") + GOAT(380, 560, .9) + f'<rect x="408" y="532" width="44" height="34" rx="10" fill="#2f9be1" {O4}/>'
    + vet(110, 600, .7, "smile"))

# p12 the vet has a fever: Dr. Ray sits wrapped in a blanket with a thermometer;
# the people doctor checks him while the dog and the cat bring a get-well card
CARD = (f'<g transform="translate(510 400) rotate(8) scale(.8)"><rect x="-60" y="-44" width="120" height="88" rx="6" fill="#fff" {O}/>'
        + text(0, -6, "Get", 26, "#ef3b2c") + text(0, 26, "well!", 26, "#ef3b2c") + '</g>')
P["p12"] = svg("#fff1d6", vetroom() + armchair(220, 560, 1.05) + cut_below(vet(220, 640, .55, "sleepy"), 470, "chair")
    + f'<path d="M140 460 Q220 420 300 460 L310 560 H130 Z" fill="#ff8fb1" {O}/>' + thermometer(244, 386, 70) + heat(220, 300)
    + doctor(390, 596, .55, "happy") + CARD + standdog(505, 594, .42, flip=True) + sitcat(568, 596, .38))

save("the-vet", P)
