"""What's in That Pouch? — new pictures for Picture books 6th.
Australian animal mums and their babies in the red-earth outback: a kangaroo with a sleeping joey, a koala
in a gum tree with a baby peeking out, a grey wallaby and her joey by the woods, a bilby with two babies
near her burrow, a joey waving from the pouch, a kangaroo bounding through the bushes, and at the end
every baby pops up — "Me! Me! Me! Me! Me!"
Moving parts: eyes blink, babies bob, tails wag, leaves sway, the sun twinkles, zzz drift."""
from b6lib import *

RED, SAND = "#e07a4a", "#f2b27a"
WALLABY = ("#9a9aa6", "#e2e0e6", "#6a6a76")

def outback(sky="#ffe9c2", gy=430, ground=SAND, night=False):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + part("twinkle", moon(520, 90, 36) if night else sun(520, 90, 40))
            + f'<path d="M0 {gy - 40} Q120 {gy - 110} 240 {gy - 50} Q330 {gy - 80} 420 {gy - 40} Q520 {gy - 90} 600 {gy - 50} V{gy} H0 Z" fill="{RED}" {O}/>'
            f'<rect y="{gy}" width="600" height="{600 - gy}" fill="{ground}"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="5"/>'
            + "".join(f'<path d="M{x} {gy + 40 + (x * 7) % 90} q8 -18 16 0" fill="none" stroke="#c9884a" stroke-width="5"/>' for x in (60, 190, 330, 470)))

def gumtree(x, y, s=1, branch=None):
    g = (f'<path d="M-20 0 Q-10 -150 -30 -300 M-24 -220 Q60 -260 120 -250 M-28 -260 Q-90 -300 -140 -290" fill="none" stroke="{K}" stroke-width="40" stroke-linecap="round"/>'
         f'<path d="M-20 0 Q-10 -150 -30 -300 M-24 -220 Q60 -260 120 -250 M-28 -260 Q-90 -300 -140 -290" fill="none" stroke="#e8e0d4" stroke-width="28" stroke-linecap="round"/>'
         + part("sway", "".join(f'<ellipse cx="{lx}" cy="{ly}" rx="70" ry="40" fill="#7fb38a" {O}/>' for lx, ly in ((-130, -320), (130, -280), (-20, -350), (40, -330))), "50% 100%"))
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'

def bushes(pts):
    return "".join(bush(x, y, s, "#8bb04a") for x, y, s in pts)

def joey(x, y, s=1, c="#c98a4b", soft="#f2d7b0", sleep=False, wave=False):
    """a joey's head (and paws) peeking up, chin at x,y"""
    eyes = (f'<path d="M-22 -40 q8 6 16 0 M6 -40 q8 6 16 0" fill="none" stroke="{K}" stroke-width="4"/>' if sleep
            else part("blink", f'<circle cx="-14" cy="-42" r="6" fill="{K}"/><circle cx="14" cy="-42" r="6" fill="{K}"/>'))
    g = (f'<ellipse cx="-20" cy="-86" rx="11" ry="28" transform="rotate(-18 -20 -86)" fill="{c}" {O4}/><ellipse cx="20" cy="-86" rx="11" ry="28" transform="rotate(18 20 -86)" fill="{c}" {O4}/>'
         f'<ellipse cx="0" cy="-36" rx="38" ry="36" fill="{c}" {O}/><ellipse cx="0" cy="-20" rx="22" ry="16" fill="{soft}"/>' + eyes
         + f'<ellipse cx="0" cy="-28" rx="7" ry="5" fill="{K}"/><circle cx="-24" cy="2" r="10" fill="{c}" {O4}/><circle cx="24" cy="2" r="10" fill="{c}" {O4}/>')
    if wave:
        g += part("wag", f'<path d="M30 -4 Q60 -30 56 -70" fill="none" stroke="{K}" stroke-width="20" stroke-linecap="round"/><path d="M30 -4 Q60 -30 56 -70" fill="none" stroke="{c}" stroke-width="10" stroke-linecap="round"/>', "0% 100%")
    return part("bob", f'<g transform="translate({x} {y}) scale({s})">{g}</g>')

def pouch(c="#c98a4b", dark="#8a5a2a", inner=""):
    """a pouch drawn over a biped body (body coordinates), with something peeking out of it"""
    return inner + f'<path d="M-56 -120 Q0 -100 56 -120 Q60 -40 0 -36 Q-60 -40 -56 -120 Z" fill="{c}" {O}/><path d="M-44 -108 Q0 -92 44 -108" fill="none" stroke="{dark}" stroke-width="4"/>'

def kangaroo(x, y, s=1, baby="", colors=None, flip=False, hands=((-80, -130), (80, -130)), expr="happy"):
    c, soft, dark = colors or ("#c98a4b", "#f2d7b0", "#8a5a2a")
    return biped(x, y, s, "kangaroo", hands, expr, over=pouch(c, dark, baby), flip=flip, colors=colors)

def koala(x, y, s=1, baby=False, munch=False, flip=False):
    """a koala sitting, seen from the front, bottom at x,y"""
    c, soft, dark = "#9aa3ad", "#e8ecf0", "#6a737d"
    ear = lambda ex: f'<circle cx="{ex}" cy="-212" r="44" fill="{c}" {O}/><circle cx="{ex}" cy="-212" r="26" fill="#f4dfe4"/>'
    g = (f'<ellipse cx="0" cy="-80" rx="90" ry="86" fill="{c}" {O}/><ellipse cx="0" cy="-70" rx="56" ry="60" fill="{soft}"/>'
         f'<ellipse cx="-56" cy="-6" rx="34" ry="18" fill="{c}" {O4}/><ellipse cx="56" cy="-6" rx="34" ry="18" fill="{c}" {O4}/>'
         + ear(-80) + ear(80) + f'<circle cx="0" cy="-190" r="82" fill="{c}" {O}/>'
         + part("blink", f'<circle cx="-34" cy="-200" r="9" fill="{K}"/><circle cx="34" cy="-200" r="9" fill="{K}"/>')
         + f'<path d="M-24 -190 Q-28 -140 0 -136 Q28 -140 24 -190 Q0 -204 -24 -190 Z" fill="#3d3a40" {O4}/>')
    if munch:
        g += part("bob", f'<path d="M10 -130 q30 -10 60 -40" stroke="#4f8a3a" stroke-width="6"/>' + "".join(f'<ellipse cx="{lx}" cy="{ly}" rx="16" ry="7" transform="rotate(-40 {lx} {ly})" fill="#7fb38a" {O4}/>' for lx, ly in ((40, -150), (64, -172))))
    g += f'<ellipse cx="-70" cy="-110" rx="22" ry="44" transform="rotate(30 -70 -110)" fill="{c}" {O}/><ellipse cx="70" cy="-110" rx="22" ry="44" transform="rotate(-30 70 -110)" fill="{c}" {O}/>'
    if baby:
        g = (f'<g transform="translate(-86 -250) scale(.42)">' + koala_head() + '</g>') + g if baby == "back" else g + part("bob", f'<g transform="translate(0 -46) scale(.38)">' + koala_head() + '</g>')
    f = -1 if flip else 1
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{g}</g>'

def koala_head():
    c = "#9aa3ad"
    return (f'<circle cx="-70" cy="-40" r="40" fill="{c}" {O}/><circle cx="70" cy="-40" r="40" fill="{c}" {O}/><circle cx="-70" cy="-40" r="22" fill="#f4dfe4"/><circle cx="70" cy="-40" r="22" fill="#f4dfe4"/>'
            f'<circle cx="0" cy="0" r="74" fill="{c}" {O}/>' + part("blink", f'<circle cx="-30" cy="-10" r="10" fill="{K}"/><circle cx="30" cy="-10" r="10" fill="{K}"/>')
            + f'<path d="M-20 0 Q-24 44 0 46 Q24 44 20 0 Q0 -10 -20 0 Z" fill="#3d3a40" {O4}/>')

def bilby(x, y, s=1, flip=False, babies=0, sniff=False):
    """a bilby side view facing right, feet at x,y: grey fur, tall pink-lined ears, a long nose, a black-and-white tail"""
    c, soft = "#a8a4b4", "#ece8f2"
    g = (part("wag", f'<path d="M-90 -50 Q-170 -40 -200 -10" fill="none" stroke="{K}" stroke-width="26" stroke-linecap="round"/><path d="M-90 -50 Q-170 -40 -200 -10" fill="none" stroke="{K}" stroke-width="12" stroke-linecap="round"/>'
                     f'<path d="M-160 -30 Q-185 -20 -200 -10" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round"/>', "100% 50%")
         + f'<ellipse cx="-60" cy="-6" rx="34" ry="12" fill="{c}" {O4}/><ellipse cx="40" cy="-6" rx="22" ry="10" fill="{c}" {O4}/>'
         f'<ellipse cx="-20" cy="-60" rx="96" ry="58" fill="{c}" {O}/><ellipse cx="-10" cy="-36" rx="60" ry="24" fill="{soft}"/>')
    for k in range(babies):
        g += joey(-30 + k * 50, -20, .42, c, soft)
    nose_y = -40 if sniff else -70
    g += (f'<path d="M70 -130 L60 -236 Q86 -240 96 -130 Z M100 -130 L120 -230 Q146 -220 124 -126 Z" fill="{c}" {O}/>'
          f'<path d="M72 -140 L68 -214 L84 -140 Z M106 -140 L124 -212 L116 -136 Z" fill="#f4b6c2"/>'
          f'<path d="M50 -110 Q90 -150 130 -110 L210 {nose_y} Q190 {nose_y + 20} 120 -70 Q60 -60 50 -110 Z" fill="{c}" {O}/>'
          f'<circle cx="210" cy="{nose_y}" r="10" fill="#f48fb1" {O4}/>' + part("blink", f'<circle cx="112" cy="-104" r="8" fill="{K}"/>'))
    f = -1 if flip else 1
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{g}</g>'

def leaves_held(x, y, s=1):
    """a leafy sprig in the paws of a biped standing at x,y with hands held in front"""
    hx, hy = x, y - 176 * s
    return part("sway", f'<path d="M{hx} {hy + 20} V{hy - 50}" stroke="#4f8a3a" stroke-width="6"/>'
                + "".join(f'<ellipse cx="{hx + dx}" cy="{hy + dy}" rx="16" ry="8" transform="rotate({r} {hx + dx} {hy + dy})" fill="#6cc04a" {O4}/>' for dx, dy, r in ((-14, -40, 30), (14, -30, -30), (-12, -10, 20))), "50% 100%")

def burrow(x, y, s=1):
    return f'<ellipse cx="{x}" cy="{y}" rx="{70 * s}" ry="{30 * s}" fill="#c96a3a" {O}/><ellipse cx="{x}" cy="{y + 4 * s}" rx="{50 * s}" ry="{18 * s}" fill="#4a2a1a"/>'

def hopmarks(x, y):
    return part("drift", f'<path d="M{x} {y} q-40 -60 -90 -10 M{x - 110} {y + 4} q-30 -40 -60 -6" fill="none" stroke="{K}" stroke-width="5" stroke-dasharray="10 10"/>')

P = {}
# cover: a kangaroo mum with her joey peeking out, a red rock behind
P["cover"] = svg("#ffe9c2", outback() + gumtree(500, 470, .8) + kangaroo(260, 580, 1.15, joey(0, -100, .9)) + bushes([(90, 560, .9)]))

# p3 some animal moms carry their babies in a pouch: the joey rides along fast asleep — zzz
P["p3"] = svg("#ffe9c2", outback() + bushes([(520, 470, 1), (80, 480, .8)]) + kangaroo(300, 580, 1.1, joey(0, -100, .9, sleep=True), expr="happy") + zzz(400, 320))

# p4 what's in that pouch? A baby koala!
P["p4"] = svg("#e8f4ff", outback("#e8f4ff") + gumtree(300, 600, 1.4) + koala(290, 330, .75, baby="pouch"))

# p5 a koala sits in trees and eats leaves
P["p5"] = svg("#e8f4ff", outback("#e8f4ff") + gumtree(220, 600, 1.4) + koala(110, 226, .55, munch=True) + koala(340, 266, .5, baby="back", flip=True))

# p6 what's in that pouch? A baby wallaby!
P["p6"] = svg("#ffe9c2", outback() + bushes([(500, 480, 1.1)]) + kangaroo(260, 580, 1.0, joey(0, -100, .8, WALLABY[0], WALLABY[1], wave=True), WALLABY))

# p7 a wallaby lives near the woods and eats plants
P["p7"] = svg("#e6f2d8", outback("#e6f2d8", ground="#c9b47a") + gumtree(110, 520, 1.0) + gumtree(520, 500, .8)
    + kangaroo(330, 580, .85, "", WALLABY, hands=((-34, -160), (34, -160))) + bushes([(240, 590, .7), (440, 590, .6)])
    + leaves_held(330, 580, .85))

# p8 what's in that pouch? Two baby bilbies!
P["p8"] = svg("#ffd9b0", outback("#ffd9b0") + burrow(470, 540, 1.1) + bilby(250, 560, 1.2, babies=2))

# p9 a bilby lives in the desert and eats bugs and seeds
P["p9"] = svg("#3b3f7a", outback("#3b3f7a", night=True) + stars([(80, 80, .8), (200, 50, .6), (330, 110, .7)]) + burrow(120, 540, .9)
    + bilby(300, 570, 1.0, sniff=True) + beetle(530, 560, .5) + "".join(f'<ellipse cx="{x}" cy="575" rx="5" ry="3" fill="#5a3a24"/>' for x in (470, 490, 505)))

# p10 I'm in my mom's pouch! I'm a baby kangaroo! A close-up of the joey waving
P["p10"] = svg("#ffe9c2", outback() + cut_below(kangaroo(300, 700, 1.6, joey(0, -100, 1.0, wave=True)), 600, "zoom"))

# p11 a kangaroo hops in the bushes and eats plants
P["p11"] = svg("#ffe9c2", outback() + bushes([(90, 520, 1.0), (520, 540, 1.1), (300, 590, .8)])
    + part("hop", f'<g transform="rotate(-10 330 420)">{kangaroo(330, 470, .8, "")}</g>') + hopmarks(200, 560))

# p12 what's in that pouch? Me! Me! Me! Me! Me! — every baby pops up at once
P["p12"] = svg("#ffe9c2", outback() + gumtree(500, 470, .7) + koala(500, 230, .38, baby="pouch")
    + kangaroo(150, 580, .75, joey(0, -100, .8, wave=True)) + kangaroo(330, 590, .6, joey(0, -100, .8, WALLABY[0], WALLABY[1], wave=True), WALLABY)
    + bilby(470, 590, .6, babies=2) + bubble(220, 80, "Me! Me! Me! Me! Me!", 26))

save("whats-in-that-pouch", P)
