"""I Read a Book — new pictures for Picture books 3rd.
Leo (a new boy with a green top) shares a big book with his family, each in a different place:
Mom at bedtime, Dad on a park bench, Grandma in her armchair, Grandpa on the porch, his aunt in the
garden, his sister in a blanket fort, his baby brother on the rug, and his dog on the beanbag.
The family members are the ones from make_family.py. Moving parts: eyes blink, the book bobs, lights twinkle."""
import common, math
from b3lib import *
import animals as A, kids as KD, make_family as MF

LEO = KD.P(style="messy", hair="#2b2118", shirt="#3fbf7f")
LSK = "#d9a066"
PEO = MF.PEOPLE
GLASSES = (f'<g fill="#fff" fill-opacity=".25" stroke="{K}" stroke-width="5"><circle cx="-36" cy="-6" r="24"/><circle cx="36" cy="-6" r="24"/></g>'
           f'<path d="M-12 -8 Q0 -16 12 -8 M-60 -10 L-92 -18 M60 -10 L92 -18" fill="none" stroke="{K}" stroke-width="5"/>')
TACHE = lambda c: f'<path d="M-44 40 Q-24 18 0 30 Q24 18 44 40 Q22 48 0 38 Q-22 48 -44 40 Z" fill="{c}" stroke="{K}" stroke-width="4"/>'

def person(who, x, y, s=.6, expr="smile"):
    p = PEO[who]
    over = (GLASSES if p.get("glasses") else "") + (TACHE(p["hair"]) if p.get("moustache") or p.get("beard") else "")
    return KD.kid(p, LSK if who in ("mom", "dad", "sis", "bro") else "#f3cfa8", expr, x, y, s, over=over)

def leo(x, y, s=.55, expr="lookdown"):
    return KD.kid(LEO, LSK, expr, x, y, s)

def reading(bg, who, extra_bg="", extra_fg="", lx=200, wx=420, s=.6, book_c="#ef4b3c"):
    return svg(bg, extra_bg + leo(lx, 330, s * .92) + person(who, wx, 300, s) + part("bob", bigbook(310, 500, .95, book_c), "50% 100%") + extra_fg)

P = {}
# cover: Leo reads on the beanbag with his dog
P["cover"] = svg("#fff6c8", roomwall("#fff6c8", "#c9a77a", 470, True, False)
    + f'<ellipse cx="300" cy="520" rx="230" ry="80" fill="#ff9f1c" {O}/>'
    + leo(250, 330, .6, "happy") + A.critter(450, 560, .7, "dog") + part("bob", bigbook(280, 480, .8, "#2f9be1"), "50% 100%"))

# p3 mom: bedtime, the lamp is on and the moon is out
night = (f'<rect width="600" height="600" fill="#3d3a6b"/><rect x="380" y="50" width="170" height="150" rx="10" fill="#1f2a55" {O}/>'
         f'<path d="M500 90 a26 26 0 1 0 22 40 a20 20 0 1 1 -22 -40 Z" fill="#fff36b" {O4}/>' + stars(((410, 80, .4), (430, 170, .3)))
         + f'<path d="M60 600 V330 M20 330 L40 250 H80 L100 330 Z" fill="#ffd23f" stroke="{K}" stroke-width="6"/>'
         + part("twinkle", f'<path d="M60 330 L-40 600 H160 Z" fill="#fff36b" opacity=".2"/>'))
P["p3"] = reading("#3d3a6b", "mom", night + bed(310, 600, 1.5, "#7c4dff", "#ffd23f"))

# p4 dad: on a park bench under a tree
park = (f'<rect width="600" height="600" fill="#e3f4ff"/>' + cloud(110, 80, .8) + tree(520, 420, .8)
        + f'<path d="M-10 420 Q300 390 610 420 V610 H-10 Z" fill="#8bd46a" {O}/>'
        + f'<rect x="60" y="400" width="480" height="30" rx="8" fill="#c98a4b" {O}/>')
P["p4"] = reading("#e3f4ff", "dad", park, extra_fg=A.bird(80, 200, .35, "#ffd23f", "#fff3b0", "#e0a800"), book_c="#2f9be1")

# p5 grandma: in her big orange armchair
chair = f'<path d="M40 600 V250 Q40 170 160 170 H460 Q560 170 560 250 V600 Z" fill="#ff9f1c" {O}/>'
P["p5"] = reading("#f3ecff", "gma", roomwall("#f3ecff", "#c9a77a", 520, False, True) + chair,
    extra_fg=f'<g transform="translate(540 560)"><path d="M-50 0 H50 L40 50 H-40 Z" fill="#c98a4b" {O4}/><circle cx="-14" cy="-6" r="20" fill="#ff5fa2" {O4}/><circle cx="18" cy="-8" r="18" fill="#2fb5a8" {O4}/></g>', book_c="#3fbf7f")

# p6 grandpa: on the porch steps
porch = (f'<rect width="600" height="600" fill="#dff3ff"/>' + sun(520, 80, 36)
         + f'<rect x="-10" y="60" width="620" height="420" fill="#f6d68a" {O}/>' + "".join(f'<path d="M-10 {y} H610" stroke="#e0b86a" stroke-width="4"/>' for y in range(100, 480, 40))
         + f'<rect x="420" y="120" width="140" height="300" rx="8" fill="#ef4b3c" {O}/><circle cx="440" cy="280" r="10" fill="#ffd23f" {O4}/>'
         + f'<rect x="-10" y="470" width="620" height="60" fill="#c98a4b" {O}/><rect x="-10" y="530" width="620" height="80" fill="#a8743f" {O}/>')
P["p6"] = reading("#dff3ff", "gpa", porch, extra_fg=flower(40, 560, .6, "#ff5fa2", 0) + flower(560, 560, .6, "#ffd23f", 0), book_c="#7c4dff")

# p7 my aunt: on a picnic blanket in the garden
AUNT = dict(hair="#d9a43a", style="long", shirt="#2fb5a8", neck="round")
PEO["aunt"] = AUNT
garden = (f'<rect width="600" height="600" fill="#e8f7ff"/>' + cloud(470, 80, .8) + f'<path d="M-10 380 Q300 350 610 380 V610 H-10 Z" fill="#8bd46a" {O}/>'
          + "".join(flower(x, 420, .55, c, 60) for x, c in ((40, "#ff5fa2"), (120, "#ffd23f"), (480, "#7c4dff"), (560, "#ef4b3c"))))
P["p7"] = reading("#e8f7ff", "aunt", garden + f'<path d="M20 600 L80 470 H520 L580 600 Z" fill="#ff8fb1" {O}/>', book_c="#ffd23f")

# p8 my sister: inside a blanket fort with fairy lights
fort = (f'<rect width="600" height="600" fill="#2f3a66"/><path d="M-10 610 L300 40 L610 610 Z" fill="#ff8fb1" {O}/><path d="M60 610 L300 160 L540 610 Z" fill="#ffc2d4"/>'
        + part("twinkle", "".join(f'<circle cx="{300+(i-6)*40}" cy="{60+abs(i-6)*52}" r="9" fill="{c}" {O4}/>' for i, c in zip(range(13), ["#ffd23f", "#ef4b3c", "#3fbf7f", "#2f9be1"] * 4))))
P["p8"] = reading("#2f3a66", "sis", fort, book_c="#2f9be1")

# p9 my brother: Leo reads to his baby brother on the rug, blocks all around
blk = lambda x, y, c, ch: f'<rect x="{x}" y="{y}" width="60" height="60" rx="8" fill="{c}" {O4}/><text x="{x+30}" y="{y+44}" text-anchor="middle" {FONT} font-size="40" fill="#fff">{ch}</text>'
P["p9"] = svg("#fff1e0", roomwall("#fff1e0", "#c9a77a", 440) + f'<ellipse cx="300" cy="540" rx="280" ry="70" fill="#3fbf7f" {O}/>'
    + leo(180, 320, .55, "smile") + KD.kid(KD.P(style="messy", hair="#2b2118", shirt="#ffd23f"), LSK, "excited", 480, 380, .42)
    + part("bob", bigbook(250, 510, .75, "#ef4b3c"), "50% 100%") + blk(400, 490, "#ef4b3c", "A") + blk(40, 500, "#2f9be1", "B"))

# p10 my dog: Leo reads to his dog, who listens with his head on one side
P["p10"] = svg("#e9fbe9", roomwall("#e9fbe9", "#c9a77a", 470) + f'<ellipse cx="420" cy="560" rx="170" ry="50" fill="#ef4b3c" {O}/>'
    + leo(180, 320, .6, "happy") + part("tilt", A.critter(440, 570, .9, "dog"), "50% 100%")
    + part("bob", bigbook(220, 500, .8, "#3fbf7f"), "50% 100%") + notes(((360, 180, .6),), "#ef4b3c"))

save("i-read-a-book", P)
