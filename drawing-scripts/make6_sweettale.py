"""A Sweet Tale — new pictures for Picture books 6th.
Mrs. Beaver (lilac apron) bakes a holiday loaf in the stick lodge, sets it on a snowy rock to cool, and
Mr. Beaver (red beanie) fells a birch right on top of it.  Our own front-facing beavers from b6lib.biped.
Moving parts: eyes blink, snow twinkles, steam and wood chips bob, Mr. Beaver chews (talk), tails wag."""
from b6lib import *
import b3lib as B3                         # B3.bed is the bed with a quilt colour (b4lib.bed is another one)

LILAC = b_apron()

def mrs(x, y, s=1, hands=((-80, -100), (80, -100)), expr="happy", held="", hat="", tilt=0, flip=False):
    return biped(x, y, s, "beaver", hands, expr, hat=hat, over=LILAC, held=held, tilt=tilt, flip=flip)

def mr(x, y, s=1, hands=((-80, -100), (80, -100)), expr="happy", held="", tilt=0, flip=False):
    return biped(x, y, s, "beaver", hands, expr, hat=b_beanie(), held=held, tilt=tilt, flip=flip, colors=("#8f5530", "#d9a874", "#5e3a1f"))

def lodge(bg="#f3d9a6", fy=470, floor="#c08a52"):
    """inside the stick lodge: crossing sticks on the wall and a plank floor"""
    random.seed(4)
    sticks = "".join(f'<path d="M{x} {y} l{dx} {dy}" stroke="#d9b277" stroke-width="12"/>' for x, y, dx, dy in
                     [(random.randint(-40, 600), random.randint(-20, fy - 40), random.choice((-1, 1)) * random.randint(90, 160), random.randint(30, 90)) for _ in range(26)])
    return (f'<rect width="600" height="600" fill="{bg}"/>{sticks}<rect y="{fy}" width="600" height="{600 - fy}" fill="{floor}"/>'
            f'<path d="M0 {fy} H600" stroke="{K}" stroke-width="6"/>' + "".join(f'<path d="M{x} {fy} V600" stroke="{K}" stroke-width="3" opacity=".25"/>' for x in range(80, 600, 110)))

def snowscape(sky="#d7ecff", gy=430, pond=True):
    g = f'<rect width="600" height="600" fill="{sky}"/><path d="M-10 {gy} Q300 {gy - 30} 610 {gy} V610 H-10 Z" fill="#ffffff" {O}/>'
    if pond:
        g += f'<ellipse cx="420" cy="{gy + 110}" rx="230" ry="60" fill="#a9dcf5" {O}/><path d="M300 {gy + 104} h60 M430 {gy + 126} h80" stroke="#fff" stroke-width="6"/>'
    return g

def snowfall(pts):
    return part("twinkle", "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#fff" stroke="{K}" stroke-width="2"/>' for x, y in pts))

def window(x, y, w=150, h=130, inner=""):
    cid = f"win{x}{y}"
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#cfe9ff" {O}/>'
            f'<g clip-path="url(#{cid})">{inner}</g><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14"/></clipPath>'
            f'<path d="M{x + w / 2} {y} V{y + h} M{x} {y + h / 2} H{x + w}" stroke="#a0683a" stroke-width="8"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="none" stroke="{K}" stroke-width="6"/>')

def loaf(x, y, s=1, flat=False):
    if flat:
        return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="86" ry="22" fill="#e9b25a" {O}/>'
                f'<path d="M-60 -4 Q-30 -12 0 -4 Q30 4 60 -4" fill="none" stroke="#c98a3a" stroke-width="5"/></g>')
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 0 Q-74 -76 0 -80 Q74 -76 70 0 Z" fill="#e9b25a" {O}/>'
            f'<path d="M-40 -50 q14 -10 26 0 M0 -60 q14 -10 26 0 M-24 -24 q14 -10 26 0" fill="none" stroke="#c98a3a" stroke-width="5"/><path d="M-76 0 H76" stroke="{K}" stroke-width="6"/></g>')

def steam(x, y, s=1):
    return part("bob", f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="#fff" stroke-width="7" opacity=".9">'
                '<path d="M-24 0 q-14 -20 0 -40 q14 -20 0 -40"/><path d="M0 -6 q-14 -20 0 -40 q14 -20 0 -40"/><path d="M24 0 q-14 -20 0 -40 q14 -20 0 -40"/></g>')

def flourbag(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-46 0 L-40 -110 Q0 -124 40 -110 L46 0 Z" fill="#f6efe2" {O}/>'
            f'<path d="M-40 -110 L-30 -130 H30 L40 -110" fill="#efe4cf" {O4}/><path d="M-20 -60 Q0 -76 20 -60 Q0 -44 -20 -60 Z" fill="#f2c46a" {O4}/></g>')

def sugarjar(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-44" y="-76" width="88" height="76" rx="18" fill="#ffd23f" {O}/>'
            f'<rect x="-36" y="-96" width="72" height="22" rx="8" fill="#ffb627" {O4}/><circle cx="0" cy="-102" r="10" fill="#ffb627" {O4}/>'
            f'<path d="M-30 -40 h60" stroke="#fff" stroke-width="8" opacity=".6"/></g>')

def jug(x, y, s=1, c="#7cc7ff"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-34 0 L-40 -86 Q-36 -100 -20 -100 L26 -100 L44 -110 L34 -86 L34 0 Z" fill="{c}" {O}/>'
            f'<path d="M34 -80 Q66 -70 60 -40 Q56 -20 34 -24" fill="none" stroke="{K}" stroke-width="10"/><path d="M-28 -60 H26" stroke="#fff" stroke-width="7" opacity=".6"/></g>')

def bottle(x, y, s=1, rot=0, c="#ffe26b"):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-22 0 V-60 Q-22 -80 -10 -90 V-112 H10 V-90 Q22 -80 22 -60 V0 Z" fill="{c}" {O4}/>'
            f'<rect x="-12" y="-124" width="24" height="16" rx="4" fill="#3fbf7f" {O4}/><path d="M-12 -50 V-16" stroke="#fff" stroke-width="6" opacity=".6"/></g>')

def carton(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-30 0 V-80 L0 -108 L30 -80 V0 Z" fill="#fff" {O4}/>'
            f'<path d="M-30 -80 H30" stroke="{K}" stroke-width="4"/><rect x="-22" y="-62" width="44" height="34" rx="6" fill="#2f9be1" {O4}/></g>')

def egg(x, y, s=1, rot=0):
    return f'<ellipse cx="{x}" cy="{y}" rx="{20 * s}" ry="{26 * s}" fill="#fff8ea" {O4} transform="rotate({rot} {x} {y})"/>'

def butter(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-40 -10 L40 -10 L52 6 L-28 6 Z" fill="#fff36b" {O4}/>'
            f'<path d="M-40 -10 V-34 H40 V-10 M40 -34 L52 -18 V6" fill="#ffe24a" {O4}/></g>')

def spoon_in(x, y, s=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 0 L0 -110" stroke="{K}" stroke-width="16"/><path d="M0 0 L0 -110" stroke="#e0a85a" stroke-width="8"/><ellipse cx="0" cy="6" rx="16" ry="22" fill="#e0a85a" {O4}/></g>'

def birch(x, y, h=420, w=46, top=True):
    bark = "".join(f'<path d="M{x - w / 2} {y - k} h{w * .45:.0f}" stroke="{K}" stroke-width="6"/>' for k in range(40, h, 70))
    return (f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" fill="#f4f1ea" {O}/>{bark}'
            + (f'<path d="M{x} {y - h + 30} l-60 -70 M{x} {y - h + 70} l70 -60" stroke="{K}" stroke-width="10"/>' if top else ""))

def chips(x, y, n=7, seed=1):
    random.seed(seed)
    return part("bob", "".join(f'<path d="M{x + random.randint(-70, 70)} {y + random.randint(-60, 40)} l14 -6 l4 12 Z" fill="#f2c46a" stroke="{K}" stroke-width="3"/>' for _ in range(n)))

P = {}
# cover: Mrs. Beaver lifts a tall golden loaf, snow falling past the round window
P["cover"] = svg("#f3d9a6", lodge() + window(400, 70, 150, 130, snowscape("#bfdcf5", 100, False) + snowfall([(430, 100), (500, 130), (460, 170)]))
    + mrs(230, 580, 1.2, hands=((60, -250), (190, -250)), held=loaf(125, -262, .9) + steam(125, -350, .8)) + snowfall([(70, 90), (130, 300)]))

# p3 got up early: Mrs. Beaver opens the curtains on a snowy sunrise; Mr. Beaver still asleep under a quilt
P["p3"] = svg("#f3d9a6", lodge("#f3d9a6", 480) + window(330, 60, 220, 180, snowscape("#ffd9a8", 150, False) + sun(440, 150, 46))
    + f'<path d="M320 52 Q300 160 336 250 L300 250 Q290 150 310 52 Z M560 52 Q580 160 544 250 L580 250 Q590 150 570 52 Z" fill="#ff9fc0" {O4}/>'
    + B3.bed(180, 580, 1.05, "#a0683a", "#7cc7ff")
    + cut_below(biped(110, 560, .55, "beaver", hands=((-60, -60), (60, -60)), expr="sleepy", hat=b_nightcap(), colors=("#8f5530", "#d9a874", "#5e3a1f")), 452, "sleeper")
    + f'<path d="M40 446 Q200 426 350 440 V530 H40 Z" fill="#7cc7ff" {O}/><path d="M150 466 h40 M230 460 h50 M180 492 h60" stroke="#fff" stroke-width="6"/>' + zzz(120, 250, .9)
    + mrs(440, 590, .95, hands=((-120, -330), (120, -330)), expr="proud"))

# p4 mixing: flour pours from the sack while she stirs; a sugar jar and a water jug wait on the table
P["p4"] = svg("#f3d9a6", lodge("#f3d9a6", 430) + mrs(330, 500, 1.1, hands=((-190, -230), (-40, -150)),
    held=f'<g transform="translate(-200 -250) rotate(110)">{flourbag(0, 0, .7)}</g>')
    + part("bob", f'<path d="M176 250 Q190 300 200 350" stroke="#fff" stroke-width="14" stroke-dasharray="4 10"/>')
    + table(300, 600, 520, 170, "#d99a5a") + bowl(230, 412, 1.0, "#2f9be1", "#fff4d6") + spoon_in(250, 356, .9, 20)
    + sugarjar(430, 412, .9) + jug(520, 412, .8))

# p5 added: oil, eggs, milk and butter tumble in an arc into the bowl
P["p5"] = svg("#ffe9c9", lodge("#ffe9c9", 470) + table(300, 600, 500, 140, "#d99a5a")
    + mrs(130, 520, .9, hands=((-60, -140), (120, -260)), expr="look") + bowl(330, 442, 1.2, "#2f9be1", "#fff4d6")
    + part("bob", bottle(300, 230, .9, 150) + egg(390, 160, 1.1, 20) + egg(440, 210, 1, -20) + carton(520, 270, .9, 30) + butter(480, 360, .9, -10))
    + f'<path d="M270 140 Q420 60 540 220" fill="none" stroke="#fff" stroke-width="8" stroke-dasharray="16 14"/>')

# p6 rolling: a big floury dough ball under her paws, flour puffs around
P["p6"] = svg("#f6e4c4", lodge("#f6e4c4", 440) + mrs(300, 470, 1.0, hands=((-110, -60), (110, -60)), expr="proud")
    + table(300, 600, 560, 130, "#d99a5a") + f'<circle cx="300" cy="380" r="92" fill="#fff6e0" {O}/><path d="M240 360 Q270 330 300 350" fill="none" stroke="#e9d9b0" stroke-width="8"/>'
    + sparkle([(150, 330, 1), (460, 300, .8), (480, 420, .7)], "#ffffff") + flourbag(110, 444, .6))

def fireplace(x, y, w=300, h=280):
    stones = "".join(f'<rect x="{x - w / 2 + cx}" y="{y - h + cy}" width="58" height="34" rx="8" fill="#b8b0a6" stroke="{K}" stroke-width="4"/>'
                     for cy in range(0, h - 20, 40) for cx in ((0, 60, 120, 180, 240) if cy % 80 == 0 else (30, 90, 150, 210)) if cx + 58 <= w)
    return (f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" fill="#d7d0c6" {O}/>{stones}'
            f'<path d="M{x - 90} {y} V{y - 130} Q{x} {y - 190} {x + 90} {y - 130} V{y} Z" fill="#3a2a24" {O}/>'
            + part("bob", f'<path d="M{x - 50} {y - 10} Q{x - 40} {y - 90} {x} {y - 120} Q{x + 10} {y - 60} {x + 50} {y - 10} Z" fill="#ff8a1f" {O4}/><path d="M{x - 20} {y - 10} Q{x - 10} {y - 60} {x + 10} {y - 80} Q{x + 20} {y - 40} {x + 24} {y - 10} Z" fill="#ffd23f"/>'))

# p7 cooking: a pot of hot oil hangs over the fire; the loaf bubbles inside
P["p7"] = svg("#f3d9a6", lodge("#f3d9a6", 500) + fireplace(200, 500, 320, 330)
    + f'<path d="M110 300 H300" stroke="{K}" stroke-width="10"/><path d="M200 300 V330" stroke="{K}" stroke-width="6"/>'
    + f'<path d="M130 330 H270 L256 420 Q200 440 144 420 Z" fill="#3d4b5c" {O}/><ellipse cx="200" cy="332" rx="70" ry="14" fill="#ffd96b" {O4}/>'
    + loaf(200, 338, .6) + part("twinkle", "".join(f'<circle cx="{cx}" cy="{cy}" r="7" fill="#fff7c2" stroke="{K}" stroke-width="2"/>' for cx, cy in ((150, 322), (250, 318), (236, 300))))
    + steam(200, 280, .7) + mrs(450, 590, 1.0, hands=((-140, -230), (90, -120)), held=f'<g transform="translate(-160 -240) rotate(-60)">{spoon_in(0, 0, .9)}</g>'))

# p8 cooling: the loaf steams on a rock by the frozen pond; she waddles back toward the lodge
def lodge_out(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-150 0 Q-140 -170 0 -180 Q140 -170 150 0 Z" fill="#a0683a" {O}/>'
            + "".join(f'<path d="M{a} {b} l{c} {d}" stroke="#7a4a26" stroke-width="10"/>' for a, b, c, d in ((-120, -40, 90, -60), (-60, -120, 120, 40), (20, -30, 100, -50), (-90, -90, 60, 50)))
            + f'<path d="M-160 0 Q-150 -190 0 -196 Q150 -190 160 0" fill="none" stroke="#fff" stroke-width="18"/><path d="M-36 0 V-60 Q0 -86 36 -60 V0 Z" fill="#3a2a24" {O4}/></g>')

P["p8"] = svg("#d7ecff", snowscape("#d7ecff", 400) + lodge_out(120, 420, .8) + birch(560, 420, 330, 40)
    + rock(420, 540, 1.6) + loaf(420, 476, .8) + steam(420, 410, .8)
    + mrs(200, 560, .7, hands=((-110, -260), (80, -110)), expr="happy", flip=True) + snowfall([(60, 90), (300, 60), (480, 140), (250, 220)]))

# p9 chewing: Mr. Beaver gnaws a birch, chips flying; the loaf cools on the rock below
P["p9"] = svg("#e2f1ff", snowscape("#e2f1ff", 420) + birch(250, 500, 520, 62, True)
    + f'<path d="M219 330 Q250 300 281 330 Q250 360 219 330 Z" fill="#f2c46a" {O4}/>' + chips(260, 300, 8, 3)
    + mr(380, 560, .95, hands=((-140, -210), (-110, -150)), expr="chew") + rock(140, 560, 1.4) + loaf(140, 500, .7) + steam(140, 440, .6))

# p10 crash: the birch smacks down on the rock; a CRASH burst; snow puffs
P["p10"] = svg("#e2f1ff", snowscape("#e2f1ff", 430, False) + rock(320, 560, 1.9) + loaf(330, 482, 1.1, True)
    + f'<g transform="rotate(-62 520 520)">{birch(520, 520, 560, 60, True)}</g>' 
    + mr(540, 590, .55, hands=((-120, -330), (120, -330)), expr="surprised")
    + f'<path d="M380 470 l30 -40 l10 50 l50 -20 l-30 40" fill="none" stroke="{K}" stroke-width="6"/>' + soundword(170, 170, "CRASH!", 60, "#fff", -10, "#ff6b5b")
    + part("bob", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" {O4}/>' for x, y, r in ((200, 470, 22), (450, 450, 18), (240, 420, 14), (480, 500, 16)))))

# p11 flat as my tail: she holds the flattened loaf up beside her own flat tail
P["p11"] = svg("#d7ecff", snowscape("#d7ecff", 440, False) + birch(80, 600, 600, 50, False)
    + mrs(300, 570, 1.05, hands=((-190, -310), (100, -120)), expr="upset", held=loaf(-190, -330, .9, True))
    + text(470, 120, "Oh, no!", 64, "#ef3b2c", extra=f'stroke="{K}" stroke-width="3"'))

# p12 who will eat it?  She holds out the flat bread; three little beavers come running with big smiles
kids = "".join(biped(x, 590, s, "beaver", hands=((-120, -260), (120, -260)), expr="happy", tilt=t) for x, s, t in ((100, .5, -8), (500, .55, 8), (420, .45, 6)))
P["p12"] = svg("#e9f4ff", snowscape("#e9f4ff", 440, False) + lodge_out(470, 420, .7)
    + mrs(260, 520, .9, hands=((-40, -220), (140, -230)), expr="look", held=loaf(120, -240, .7, True))
    + kids + heart(80, 250, .6) + heart(540, 260, .5) + thought(140, 100, 160, 110, text(140, 120, "?", 70, "#7c4dff"), (210, 190)))

save("a-sweet-tale", P)
