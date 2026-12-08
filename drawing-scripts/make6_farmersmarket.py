"""Hooray for the Farmer's Market! — new pictures for Picture books 6th.
Sam and his puppy wander the Saturday market: a fruit farmer, a vegetable farmer, the cookie baker and the
cake baker, a flower gardener, a painter and a potter, a little street band, and a dance with new friends.
Each stall has a striped awning in its own colours.  Moving parts: eyes blink, the puppy's tail wags,
bunting sways (tilt), notes and sparkles twinkle, balloons bob."""
from b6lib import *
import fruits as FR
from common import sunflower

W = borrow6("make_woodsyband.py", ["banjo", "drum", "fiddle"])

def market_bg(sky="#dff3ff", gy=470):
    bunting = part("tilt", f'<path d="M-10 40 Q300 90 610 40" fill="none" stroke="{K}" stroke-width="4"/>' + "".join(f'<path d="M{x} {40 + int(50 * math.sin(x / 600 * math.pi) * .7)} l16 34 l16 -34 Z" fill="{c}" {O4}/>' for x, c in zip(range(20, 600, 60), ("#ef4b3c", "#ffd23f", "#2f9be1", "#3fbf7f", "#ff5fa2") * 2)), "50% 0%")
    return f'<rect width="600" height="600" fill="{sky}"/><rect y="{gy}" width="600" height="{600 - gy}" fill="#e0c9a6"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="6"/>' + bunting

def stall(x, y, w=380, c="#ef4b3c", c2="#fff", goods="", sign=""):
    """a market stall: striped awning, posts and a counter with goods; bottom-centre x,y"""
    l = x - w / 2
    stripes = "".join(f'<path d="M{l + k * w / 8:.0f} {y - 360} h{w / 8:.0f} v60 q-{w / 16:.0f} 20 -{w / 8:.0f} 0 Z" fill="{c if k % 2 == 0 else c2}" {O4}/>' for k in range(8))
    g = f'<rect x="{l + 10}" y="{y - 330}" width="16" height="330" fill="#a0683a" {O4}/><rect x="{l + w - 26}" y="{y - 330}" width="16" height="330" fill="#a0683a" {O4}/>' + stripes
    g += f'<rect x="{l}" y="{y - 150}" width="{w}" height="150" fill="#c98a4b" {O}/><path d="M{l} {y - 110} H{l + w} M{l} {y - 70} H{l + w}" stroke="#a0683a" stroke-width="5"/>'
    g += goods
    if sign:
        g += f'<rect x="{x - 70}" y="{y - 100}" width="140" height="44" rx="8" fill="#fff6c8" {O4}/>' + text(x, y - 68, sign, 26)
    return g

def crate(x, y, items, c="#d9a066"):
    return f'{items}<rect x="{x - 60}" y="{y - 40}" width="120" height="40" rx="4" fill="{c}" {O4}/><path d="M{x - 60} {y - 20} H{x + 60}" stroke="{K}" stroke-width="3"/>'

def sam_and_pup(x, y, s=.5, wave=False, expr="happy", over=""):
    return person("sam", x, y, s, wave=wave, expr=expr, over=over) + runpup(x + 110 * s / .5, y + 4, .4 * s / .5)

def easel(x, y, art):
    return (f'<path d="M{x - 60} {y} L{x} {y - 300} L{x + 60} {y} M{x} {y - 300} V{y}" fill="none" stroke="{K}" stroke-width="12"/><path d="M{x - 60} {y} L{x} {y - 300} L{x + 60} {y}" stroke="#a0683a" stroke-width="6" fill="none"/>'
            f'<rect x="{x - 80}" y="{y - 280}" width="160" height="130" fill="#fff" {O}/>{art}')

def bowl_pot(x, y, s=1, c="#7cc7ff"):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 -40 Q-46 0 0 0 Q46 0 50 -40 Z" fill="{c}" {O4}/><ellipse cx="0" cy="-40" rx="50" ry="10" fill="#fff" {O4}/><path d="M-40 -22 Q0 -12 40 -22" stroke="#fff" stroke-width="5" fill="none"/></g>'

def cookie(x, y, r=18):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#d9a066" {O4}/><circle cx="{x - 5}" cy="{y - 4}" r="3.5" fill="#5a3a24"/><circle cx="{x + 6}" cy="{y + 4}" r="3.5" fill="#5a3a24"/>'

P = {}
# cover: the market under bunting, a fruit stall and a flower stall, Sam and his pup running in
P["cover"] = svg("#dff3ff", market_bg() + stall(170, 470, 300, "#ef4b3c", "#fff", crate(110, 330, apple(90, 300, 18) + apple(125, 296, 18)) + crate(230, 330, FR.fruit("orange", 230, 300, .3, False)))
    + stall(450, 470, 280, "#ff5fa2", "#fff6c8", part("tilt", "".join(flower(fx, 320, .5, fc, 40) for fx, fc in ((390, "#ef4b3c"), (440, "#ffd23f"), (490, "#7c4dff"))), "50% 100%"))
    + sam_and_pup(250, 590, .5, wave=True))

# p3 what makes it great?  A crowd of stalls; Sam points, wondering
P["p3"] = svg("#dff3ff", market_bg() + stall(130, 450, 240, "#3fbf7f") + stall(330, 450, 200, "#2f9be1", "#fff") + stall(520, 450, 220, "#ffd23f", "#ef4b3c")
    + person("mom", 470, 590, .5) + person("ben", 560, 590, .48) + sam_and_pup(170, 590, .58, wave=True, expr="lookup") + text(330, 260, "?", 70, "#7c4dff", extra=f'stroke="{K}" stroke-width="3"'))

# p4 the fruit farmer: a farmer in a straw hat hands Sam a red apple over crates of fruit
fruitgoods = crate(150, 330, "".join(FR.fruit("apple", fx, 300, .26, False) for fx in (120, 160))) + crate(300, 330, "".join(FR.fruit("banana", fx, 300, .28, False) for fx in (280, 320))) + crate(450, 330, "".join(FR.fruit("pear", fx, 300, .26, False) for fx in (430, 470)))
P["p4"] = svg("#e6f7d8", market_bg("#e6f7d8") + cut_below(person("uncle", 300, 525, .62, hat=strawhat()), 330, "farmer1") + stall(300, 470, 460, "#3fbf7f", "#fff", fruitgoods)
    + sam_and_pup(200, 590, .5, expr="excited") + apple(270, 310, 20))

# p5 another farmer: carrots, peppers and lettuce; the farmer weighs a bag of greens
veg = crate(150, 330, "".join(f'<path d="M{cx} 300 l-10 -36 h20 Z" fill="#ff8a1f" {O4}/><path d="M{cx} 264 l-8 -16 M{cx} 264 l8 -16" stroke="#3fbf7f" stroke-width="6"/>' for cx in (130, 150, 170)))
veg += crate(300, 330, "".join(food("pepper", px, 300, .35) for px in (280, 320))) + crate(450, 330, f'<circle cx="440" cy="300" r="26" fill="#8bd34a" {O4}/><circle cx="465" cy="304" r="22" fill="#6cc04a" {O4}/>')
P["p5"] = svg("#fff4e0", market_bg("#fff4e0") + cut_below(person("dad", 300, 525, .64, hat=strawhat("#e0b070", "#3f6fb5")), 330, "farmer2") + stall(300, 470, 460, "#ff8a1f", "#fff", veg)
    + sam_and_pup(400, 590, .5, wave=True))

# p6 the baker: a baker in a chef's hat offers a tray of cookies
cookies = "".join(cookie(x, 316) for x in range(180, 440, 44))
P["p6"] = svg("#fff1f8", market_bg("#fff1f8") + cut_below(person("aunt", 300, 525, .62, hat=chefhat()), 330, "baker1") + stall(300, 470, 440, "#ff5fa2", "#fff", f'<rect x="160" y="328" width="280" height="12" rx="6" fill="#9aa3ad" {O4}/>' + cookies, "COOKIES")
    + sam_and_pup(130, 590, .5, expr="excited"))

# p7 another baker: three cakes on stands, one with a cherry on top
P["p7"] = svg("#f1e7ff", market_bg("#f1e7ff") + cut_below(person("ben", 340, 525, .6, hat=chefhat()), 330, "baker2")
    + stall(300, 470, 460, "#7c4dff", "#fff", cake(150, 330, .38, "#ffd23f", "#fff", 0, False) + cake(245, 330, .4, "#ff8fb1", "#fff", 3) + cake(455, 330, .38, "#a0683a", "#fff", 0, False))
    + sam_and_pup(470, 590, .5, wave=True))

# p8 the gardener: buckets of flowers spill out of the stall; the gardener hands Sam a sunflower
blooms = part("tilt", "".join(flower(fx, 320, .55, fc, 50) for fx, fc in zip(range(140, 470, 50), ("#ef4b3c", "#ffd23f", "#ff5fa2", "#7c4dff", "#ff8a1f", "#2f9be1", "#ef4b3c"))), "50% 100%")
P["p8"] = svg("#e9f7e0", market_bg("#e9f7e0") + cut_below(person("nina", 300, 525, .6, hat=strawhat("#ffd23f", "#3fbf7f")), 330, "gard") + stall(300, 470, 460, "#3fbf7f", "#ffd23f", blooms)
    + sam_and_pup(180, 590, .5, expr="excited") + sunflower(270, 470, .4, 120))

# p9 the artist: a painter with a beret stands by an easel and paintings of a dog, a sun and a boat
art = (f'<circle cx="420" cy="240" r="26" fill="#ffd23f" {O4}/><path d="M360 300 Q420 260 480 300" fill="none" stroke="#3fbf7f" stroke-width="10"/>')
pictures = "".join(f'<rect x="{x}" y="{y}" width="100" height="80" fill="#fff" stroke="#c98a4b" stroke-width="10"/>' for x, y in ((40, 120), (40, 230)))
P["p9"] = svg("#fff4e0", f'<rect width="600" height="600" fill="#fff4e0"/><rect y="470" width="600" height="130" fill="#e0c9a6"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>' + pictures
    + f'<g transform="translate(90 200) scale(.25)">{sitcat(0, 0, 1)}</g>' + sun(90, 270, 18) + easel(420, 470, art)
    + person("uncle", 270, 590, .58, hat=f'<ellipse cx="0" cy="-90" rx="100" ry="34" fill="#ef4b3c" {O}/><circle cx="20" cy="-124" r="10" fill="#ef4b3c" {O4}/>', over=f'<path d="M92 -226 l50 -60" stroke="{K}" stroke-width="10"/>')
    + sam_and_pup(110, 590, .45, wave=True))

# p10 another artist: a potter shapes a bowl on her wheel; finished bowls line the shelf
shelf = f'<rect x="60" y="200" width="480" height="16" fill="#a0683a" {O4}/>' + "".join(bowl_pot(x, 200, .8, c) for x, c in ((120, "#7cc7ff"), (230, "#ff8fb1"), (340, "#3fbf7f"), (450, "#ffd23f")))
wheel = f'<rect x="300" y="430" width="200" height="40" rx="10" fill="#9aa3ad" {O}/><ellipse cx="400" cy="420" rx="80" ry="16" fill="#7d8794" {O4}/>' + part("spin", f'<g transform="translate(400 420)"><path d="M-40 -6 Q-36 -50 0 -50 Q36 -50 40 -6 Z" fill="#c98a5a" {O4}/></g>', "50% 50%")
P["p10"] = svg("#e8f6ff", f'<rect width="600" height="600" fill="#e8f6ff"/><rect y="470" width="600" height="130" fill="#e0c9a6"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>' + shelf
    + granny(520, 590, .55) + wheel + sam_and_pup(150, 590, .5, expr="excited"))

# p11 the band: a fiddler, a banjo player and a drummer play on a little stage; Sam claps along
P["p11"] = svg("#fff1d6", market_bg("#fff1d6") + f'<rect x="40" y="420" width="520" height="60" rx="10" fill="#c98a4b" {O}/>'
    + person("dad", 140, 430, .5, over=W["fiddle"](80, -260, .8)) + person("aunt", 300, 430, .5, over=W["banjo"](40, -230, .7)) + person("ben", 450, 430, .5) + W["drum"](450, 420, .8)
    + notes([(120, 130, 1), (300, 100, 1.2), (480, 140, 1)]) + sam_and_pup(250, 600, .38, wave=True))

# p12 I can make friends!  Sam, Mia and Zoe dance in a ring while the pup leaps
P["p12"] = svg("#dff3ff", market_bg() + balloons([(90, 150, "#ef4b3c"), (520, 140, "#ffd23f")], None)
    + person("mia", 160, 580, .55, wave=True, expr="excited") + person("sam", 300, 590, .58, wave=True, expr="excited") + person("zoe", 440, 580, .55, wave=True, expr="excited")
    + runpup(540, 590, .45, flip=True) + confetti(14, 4, 40, 300))

save("hooray-for-the-farmers-market", P)
