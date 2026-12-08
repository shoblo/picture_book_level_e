"""Feelings — new pictures for Picture books 4th.
Sam (messy dark hair, blue top) shows each feeling with the kids.py faces (smile, excited, sorry, sad, mad,
scared): smelling a flower, jumping for joy, rain at the window, a dropped ice cream, a toppled tower,
a stormy temper, a tiny spider and a thunderstorm. Face balloons (make_faces.py) frame the first and last pages.
Moving parts: eyes blink, balloons and tears bob, confetti, steam and lightning twinkle, the spider bobs."""
from b4lib import *

def sam(x, y=580, s=.5, expr="happy", **k): return kid("sam", x, y, s, expr, **k)

UP_L = arm("sam", "M-120 190 Q-210 130 -220 10", -222, 0)
UP_R = arm("sam", "M120 190 Q210 130 220 10", 222, 0)
def face(x, y, s, expr, arms=""):
    """a big bust of Sam so the feeling reads clearly (body runs off the bottom of the picture)"""
    return bust("sam", x, y, s, expr, arms=arms)

def spider(x, y, s=1, thread_top=0):
    legs = "".join(f'<path d="M0 0 Q{d*40} {-30+i*18} {d*64} {-10+i*22}" fill="none" stroke="{K}" stroke-width="6"/>' for d in (-1, 1) for i in range(4))
    return part("bob", f'<path d="M{x} {thread_top} V{y}" stroke="{K}" stroke-width="2"/>'
                f'<g transform="translate({x} {y}) scale({s})">{legs}<circle r="30" fill="#4a4a5a" {O4}/>'
                f'<circle cx="-10" cy="-4" r="7" fill="#fff"/><circle cx="10" cy="-4" r="7" fill="#fff"/><circle cx="-10" cy="-3" r="3.5" fill="{K}"/><circle cx="10" cy="-3" r="3.5" fill="{K}"/>'
                f'<path d="M-8 12 q8 6 16 0" fill="none" stroke="#fff" stroke-width="3"/></g>')

def steam(x, y):
    return part("twinkle", "".join(f'<path transform="translate({x+dx} {y}) rotate({r})" d="M0 0 q-14 -20 0 -40 q14 -20 0 -40" fill="none" stroke="#fff" stroke-width="12"/>' for dx, r in ((-60, -20), (0, 0), (60, 20))))

def raindrops(x0, x1, y0, y1, n=14, seed=4):
    import random
    r = random.Random(seed)
    return part("drift", "".join(f'<path d="M{r.randint(x0, x1)} {r.randint(y0, y1)} l-6 18" stroke="#5aa9e6" stroke-width="5"/>' for _ in range(n)))

def window_(x, y, w=220, h=200, sky="#9fb4c8", inner=""):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{sky}" {O}/>' + inner
            + f'<path d="M{x+w/2} {y} V{y+h} M{x} {y+h/2} H{x+w}" stroke="{K}" stroke-width="7"/><rect x="{x-14}" y="{y+h}" width="{w+28}" height="18" rx="6" fill="#fff" {O4}/>')

P = {}
# cover: Sam in the middle of four face balloons (happy, sad, angry, surprised)
P["cover"] = svg("#fff4d6", balloon(110, 150, "#ffd23f", "happy", 1.1) + balloon(490, 150, "#7cc7ff", "sad", 1.1)
    + balloon(90, 360, "#ff6b5b", "mad", 1.0) + balloon(510, 360, "#b98cff", "wow", 1.0) + face(300, 380, .78, "excited"))

# p3 I have many feelings. My feelings change from time to time.  Sam thinks about a row of feeling faces and a clock
faces = "".join(part("bob", balloon(bx, 150, bc, ex, .75, string=False)) for bx, bc, ex in ((100, "#ffd23f", "happy"), (225, "#7cc7ff", "sad"), (375, "#ff6b5b", "mad"), (500, "#b98cff", "wow")))
arrows = f'<path d="M150 230 Q300 280 450 230" fill="none" stroke="{K}" stroke-width="6" stroke-dasharray="14 12"/><path d="M440 216 L462 228 L442 244" fill="none" stroke="{K}" stroke-width="6"/>'
P["p3"] = svg("#eef7ff", room("#eef7ff", "#c9a77a", 470) + faces + arrows + face(300, 400, .72, "smile"))

# p4 Sometimes I feel kind of happy.  Sam smiles at a flower in the garden
P["p4"] = svg("#e6f7e0", yard("#e6f7e0", 450) + sun(510, 90, 40, face=True) + face(240, 360, .75, "smile") + flower(450, 400, 1.1, "#ff5fa2", 220) + flower(530, 450, .8, "#ffd23f", 170))

# p5 Sometimes I feel very happy.  Sam jumps for joy, confetti flies
P["p5"] = svg("#fff0f6", yard("#fff0f6", 470, "#8bd46a", False) + face(300, 390, .72, "excited", UP_L + UP_R) + confetti(28, 11, 30, 380)
    + stars([(90, 120, 1.2), (510, 110, 1.1), (120, 330, .8), (490, 330, .9)]))

# p6 Sometimes I feel kind of sad.  Rain outside the window, Sam leans on the sill
rain_in = greycloud(450, 110, .7) + raindrops(360, 560, 150, 280, 10)
P["p6"] = svg("#dfe7f0", room("#dfe7f0", "#b9a38a", 470) + window_(340, 70, 230, 220, "#9fb4c8", rain_in)
    + bust("sam", 200, 300, .6, "sorry") + f'<rect x="20" y="430" width="360" height="40" rx="8" fill="#a0683a" {O}/><rect y="470" width="600" height="130" fill="#b9a38a"/>')

# p7 Sometimes I feel very sad.  His ice cream fell on the ground
splat = (f'<ellipse cx="420" cy="560" rx="70" ry="20" fill="#ff8fb1" {O}/><circle cx="400" cy="548" r="26" fill="#ff8fb1" {O}/>'
         f'<path d="M430 520 L470 470 L490 500 Z" fill="#e8b468" {O4}/>')
P["p7"] = svg("#e3ecf5", yard("#e3ecf5", 470, "#9fd47a") + face(220, 360, .74, "sad") + splat)

# p8 Sometimes I feel kind of angry.  The dog knocked over his block tower
tumble = block(380, 520, 64, "#ef4b3c", "A") + block(460, 540, 56, "#2f9be1", "B") + part("bob", block(420, 440, 56, "#ffd23f", "C"))
P["p8"] = svg("#fff3e0", room("#fff3e0", "#c9a77a", 470) + tumble + face(190, 360, .74, "mad") + runpup(470, 600, .45, "#8a5a33"))

# p9 Sometimes I feel very angry.  Red face, steam, stomping feet, zig-zags all round
zig = part("twinkle", "".join(f'<path transform="translate({zx} {zy}) rotate({zr})" d="M0 0 l14 -20 l14 20 l14 -20 l14 20" fill="none" stroke="#b3261e" stroke-width="7"/>' for zx, zy, zr in ((70, 300, -20), (480, 300, 20), (90, 470, 10), (470, 470, -10))))
P["p9"] = svg("#ffb3a3", f'<rect width="600" height="600" fill="#ffb3a3"/><circle cx="300" cy="320" r="250" fill="#ff8a75"/>' + zig + steam(300, 120)
    + face(300, 380, .8, "mad") + f'<circle cx="300" cy="380" r="76" fill="#ff3b30" opacity=".2"/>')

# p10 Sometimes I feel kind of scared.  A tiny spider drops down in front of him
P["p10"] = svg("#f2ecff", room("#f2ecff", "#c9a77a", 470) + face(220, 370, .76, "scared") + spider(460, 250, 1.0, 0))

# p11 Sometimes I feel very scared.  Thunder and lightning: Sam hides under his blanket
storm = greycloud(150, 110, .8, "#5a6472") + greycloud(320, 90, .7, "#5a6472") + part("twinkle", bolt(250, 140, 1.1))
P["p11"] = svg("#3a4466", f'<rect width="600" height="600" fill="#3a4466"/>' + window_(70, 40, 460, 240, "#28304a", storm)
    + bust("sam", 300, 318, .62, "scared") + f'<path d="M40 440 Q300 330 560 440 L600 600 H0 Z" fill="#7c4dff" {O}/>'
    + "".join(f'<circle cx="{x}" cy="{y}" r="12" fill="#ffd23f"/>' for x, y in ((120, 500), (240, 470), (380, 480), (480, 530), (200, 560), (330, 560))))

# p12 I have many different feelings. Do you have many different feelings, too?  Sam waves among all the faces
ring = "".join(part("bob", balloon(bx, by, bc, ex, .8, string=False)) for bx, by, bc, ex in (
    (100, 110, "#ffd23f", "happy"), (300, 80, "#7cc7ff", "sad"), (500, 110, "#ff6b5b", "mad"), (90, 300, "#b98cff", "wow"), (510, 300, "#9ee07a", "sleepy")))
P["p12"] = svg("#fff4d6", ring + text(300, 230, "?", 100, "#7c4dff", extra=f'stroke="{K}" stroke-width="3"') + face(300, 430, .62, "happy", UP_R))

save("feelings", P)
