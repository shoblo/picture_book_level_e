"""What Has This Tail? — new pictures for Picture books 3rd.
A guessing book: a close-up of a tail, then the whole animal. A curly pink tail (a pig on the farm),
a long brown tail swishing over the flowers (a horse galloping across the meadow), a fluffy white
tail (a rabbit in the vegetable patch), and blue jeans with no tail at all (a girl climbing a big rock).
Moving parts: tails wag, question marks twinkle, eyes blink, the girl waves, flowers sway."""
import common, math
from b3lib import *
import animals as A
import kids as KD

def question(x, y, s=1, c="#7c4dff"):
    return part("twinkle", f'<text x="{x}" y="{y}" text-anchor="middle" {FONT} font-size="{110*s:.0f}" fill="{c}" stroke="{K}" stroke-width="5">?</text>')

def curl(x, y, s=1, c="#ffb3c1"):
    """a curly pig tail: from its base at (x, y) it makes one round loop and flicks up"""
    d = "M0 0 C-30 -6 -56 -36 -40 -64 C-24 -92 18 -80 14 -52 C10 -26 -24 -30 -26 -52 C-28 -76 -6 -100 20 -108"
    return part("wag", f'<g transform="translate({x} {y}) scale({s})"><path d="{d}" fill="none" stroke="{K}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{c}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></g>', "0% 100%")

def longtail(x, y, s=1, c="#5a2f1b", c2="#8a4a2a"):
    """a long swishing horse tail hanging down and to the left from (x, y)"""
    shape = "M10 -10 C-10 80 -60 180 -210 250 C-190 262 -170 266 -150 262 C-170 280 -160 296 -130 300 C-110 300 -90 290 -70 300 C-20 230 40 120 50 0 Z"
    hair = "".join(f'<path d="M{10+k*8} 20 C{-10+k*4} 110 {-60+k*8} 190 {-170+k*30} {262+k*6}" fill="none" stroke="{c2}" stroke-width="5" stroke-linecap="round"/>' for k in range(5))
    return part("wag", f'<g transform="translate({x} {y}) scale({s})"><path d="{shape}" fill="{c}" {O}/>{hair}</g>', "100% 0%")

def puff(x, y, r=60):
    bumps = "".join(f'<circle cx="{x+math.cos(a)*r*.7:.0f}" cy="{y+math.sin(a)*r*.7:.0f}" r="{r*.45:.0f}" fill="#fff" {O4}/>' for a in [i * math.pi / 4 for i in range(8)])
    return part("wag", bumps + f'<circle cx="{x}" cy="{y}" r="{r*.75:.0f}" fill="#fff"/>', "50% 50%")

def meadow(top="#e9f7ef", g="#8bd46a", y=400, dots=True):
    d = "".join(f'<circle cx="{(i*97) % 600}" cy="{y + 30 + (i*53) % (600-y-30)}" r="7" fill="#ffd23f"/>' for i in range(18)) if dots else ""
    return f'<rect width="600" height="600" fill="{top}"/><path d="M-10 {y} Q300 {y-30} 610 {y} V610 H-10 Z" fill="{g}" {O}/>' + part("sway", d)

P = {}
# cover: three tails poke out from behind a big bush
def peek(cx, cy, r, inner, n):
    return (f'<clipPath id="pk{n}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><g clip-path="url(#pk{n})">{inner}</g>'
            + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" {O}/>')
P["cover"] = svg("#fff4d9", f'<rect width="600" height="600" fill="#fff4d9"/>'
    + peek(160, 170, 120, f'<rect width="600" height="600" fill="#4f8f3a"/><circle cx="230" cy="300" r="160" fill="#ffc9d3" {O}/>' + curl(110, 190, .9), 1)
    + peek(440, 200, 120, f'<rect width="600" height="600" fill="#8bd46a"/><circle cx="560" cy="80" r="90" fill="#a8643a" {O}/>' + longtail(500, 120, .62), 2)
    + peek(250, 440, 125, f'<rect width="600" height="600" fill="#f0c48a"/><rect y="520" width="600" height="80" fill="#6cc04a"/>' + puff(250, 470, 70), 3)
    + question(470, 470, 1.2))

# p3 what animal has this tail? a round pink back and a curly little tail
P["p3"] = svg("#cfeac0", f'<rect width="600" height="600" fill="#4f8f3a"/><circle cx="420" cy="560" r="360" fill="#ffc9d3" {O}/>'
    + f'<path d="M180 420 q60 -40 120 -30" fill="none" stroke="#f2a7b6" stroke-width="6"/>' + curl(150, 330, 2.2) + question(470, 200, 1.1, "#fff"))

# p4 a pig has this curly tail: in the farmyard by the mud
P["p4"] = svg("#e3f4ff", meadow("#e3f4ff", "#8bd46a", 420, False) + cloud(450, 80, .8)
    + f'<path d="M20 600 V470 M120 600 V470 M10 490 H140 M10 540 H140" stroke="{K}" stroke-width="22"/><path d="M20 600 V470 M120 600 V470 M10 490 H140 M10 540 H140" stroke="#c98a5a" stroke-width="12"/>'
    + f'<ellipse cx="380" cy="560" rx="190" ry="36" fill="#8a5a33" {O}/>' + A.baby(330, 540, 1.3, "pig"))

# p5 what animal has this tail? a long brown tail swishing over the flowers
P["p5"] = svg("#8bd46a", meadow("#8bd46a", "#8bd46a", -20) + f'<circle cx="620" cy="-40" r="230" fill="#a8643a" {O}/>' + longtail(460, 110, 1.3) + question(150, 160, 1.1, "#fff"))

# p6 a horse has this long tail: galloping across the meadow
P["p6"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/><path d="M-10 260 L120 150 L240 250 L380 120 L610 270 V610 H-10 Z" fill="#3f8f3a" {O}/>'
    + f'<path d="M-10 360 Q300 300 610 360 V610 H-10 Z" fill="#8bd46a" {O}/>'
    + part("sway", "".join(f'<circle cx="{(i*97) % 600}" cy="{390 + (i*53) % 200}" r="7" fill="#ffd23f"/>' for i in range(16)))
    + horse(310, 520, .95))

# p7 what animal has this tail? a fluffy white tail on soft tan fur
P["p7"] = svg("#f0c48a", f'<rect width="600" height="600" fill="#6cc04a"/><ellipse cx="300" cy="180" rx="420" ry="330" fill="#f0c48a" {O}/>'
    + "".join(f'<path d="M{fx} {fy} q10 14 0 28" fill="none" stroke="#d9a35e" stroke-width="5"/>' for fx in range(40, 600, 60) for fy in range(30, 420, 70))
    + puff(300, 470, 110) + question(470, 160, 1.1, "#fff")
    + part("sway", "".join(f'<ellipse cx="{lx}" cy="580" rx="40" ry="20" fill="#3f8f3a" {O4}/>' for lx in (60, 160, 440, 550))))

# p8 a rabbit has this short tail: in the vegetable patch
carrot = lambda x: f'<path d="M{x-14} 470 L{x} 530 L{x+14} 470 Z" fill="#ff8a1f" {O4}/><path d="M{x} 470 l-14 -36 M{x} 470 l0 -40 M{x} 470 l14 -36" stroke="#3f8f3a" stroke-width="8" stroke-linecap="round"/>'
P["p8"] = svg("#e9f7ef", f'<rect width="600" height="600" fill="#e9f7ef"/>' + cloud(470, 80, .8)
    + f'<rect x="-10" y="460" width="620" height="150" fill="#9b6b43" {O}/>' + "".join(carrot(x) for x in (60, 140, 470, 550))
    + A.rabbit(300, 560, 1.25, c="#e7b583", flip=True) + puff(392, 505, 34))

# p9 what animal has no tail? the back of some blue jeans
jeans = (f'<rect width="600" height="600" fill="#5b8fd6"/><rect width="600" height="150" fill="#bcd6f5"/><path d="M-10 150 H610" stroke="{K}" stroke-width="8"/>'
         + f'<rect x="-10" y="150" width="620" height="40" fill="#4a7cc4" {O4}/>' + "".join(f'<rect x="{bx}" y="140" width="24" height="60" rx="6" fill="#4a7cc4" {O4}/>' for bx in (80, 288, 496))
         + "".join(f'<path d="M{px} 260 h170 v130 l-85 40 l-85 -40 Z" fill="#4f84cf" stroke="#ffb347" stroke-width="5" stroke-dasharray="12 8"/>' for px in (40, 390))
         + f'<path d="M300 190 V600" stroke="#ffb347" stroke-width="5" stroke-dasharray="12 8"/>')
P["p9"] = svg("#5b8fd6", jeans + question(300, 560, 1, "#fff"))

# p10 a person has no tail: a girl climbing up a big rock
girl = KD.fullkid(300, 385, .45, KD.P(style="braids", hair="#7a4a22", bow="#ef4b3c", shirt="#9cc7f5"), "#f1c27d", wear=("shirt", "pants", "shoes"), expr="excited", wave="both",
                  colors=dict(shirt="#9cc7f5", pants="#3f6fb5", shoes="#7a4a22"))
P["p10"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + cloud(110, 80, .8) + sun(510, 80, 34)
    + pine(70, 470, .8) + pine(540, 460, .7) + f'<path d="M-10 500 Q300 480 610 500 V610 H-10 Z" fill="#8bd46a" {O}/>'
    + f'<path d="M110 600 Q130 400 300 375 Q470 400 490 600 Z" fill="#b8a48c" {O}/><path d="M200 470 q30 20 60 0 M330 510 q30 -20 60 6" fill="none" stroke="#8f7c64" stroke-width="6"/>'
    + bush(150, 590, .8) + girl)

save("what-has-this-tail", P)
