"""I Pick Up — new pictures for Picture books 3rd.
Mia (a new girl with a bun and a purple top) tidies her messy bedroom: she picks up her ball, book,
shoes, hat, teddy bear, toy cars and blanket, and the last page shows the tidy room.
Moving parts: things bob in her hands, eyes blink, the toy-box lid tilts, stars twinkle."""
import common, math
from b3lib import *
import kids as KD
from make_toys import teddy

MIA = KD.P(style="bun", hair="#2b1a10", shirt="#9b6bff")
SK = "#a8673f"

def mia(expr="happy", x=300, y=290, s=.8, item="", hat=""):
    hands = KD.arm("M-150 250 Q-120 212 -70 214", MIA["shirt"], -64, 212, SK) + KD.arm("M150 250 Q120 212 70 214", MIA["shirt"], 64, 212, SK)
    it = part("bob", f'<g transform="translate(0 190)">{item}</g>', "50% 100%") if item else ""
    return KD.kid(MIA, SK, expr, x, y, s, arms=(it + hands) if item else "", hat=hat)

def mess(skip=()):
    things = {"ball": ballz(90, 560, 30), "book": f'<g transform="translate(200 575) rotate(-10) scale(.45)">{bigbook(0, 0, 1, "#3fbf7f")}</g>',
              "shoes": sneaker(470, 575, .7, "#ef4b3c", 10) + sneaker(540, 560, .7, "#ef4b3c", -20),
              "car": toycar(340, 580, .7, "#ffd23f", -8), "hat": f'<g transform="translate(560 500) rotate(20)"><path d="M-40 0 Q-40 -50 0 -50 Q40 -50 40 0 Z" fill="#2fb5a8" {O4}/><path d="M30 0 H70" stroke="{K}" stroke-width="10"/></g>'}
    return "".join(v for k, v in things.items() if k not in skip)

P = {}
# cover: Mia in her messy room, toys all over the floor
P["cover"] = svg("#ffe9f0", roomwall() + bed(160, 470, .8)
    + KD.kid(MIA, SK, "sorry", 330, 300, .75) + mess() + f'<g transform="translate(470 480)">{part("tilt", toybox(0, 0, .7), "0% 100%")}</g>')

# p3 ball
P["p3"] = svg("#ffe9f0", roomwall("#e9f6ff") + mia("happy", 300, 280, .85, ballz(0, 0, 64)) + mess(("ball",)))

# p4 book
P["p4"] = svg("#fff3e0", roomwall("#fff3e0") + mia("smile", 300, 280, .85, bigbook(0, 0, .55, "#3fbf7f")) + mess(("ball", "book")))

# p5 shoes
P["p5"] = svg("#f0fbe6", roomwall("#f0fbe6") + mia("happy", 300, 280, .85, sneaker(-60, 10, 1.0, "#ef4b3c", -10) + sneaker(60, 10, 1.0, "#ef4b3c", 10)) + mess(("ball", "book", "shoes")))

# p6 hat: she puts her hat on her head
hat = f'<path d="M-104 -60 Q-100 -170 0 -172 Q100 -170 104 -60 Z" fill="#2fb5a8" stroke="{K}" stroke-width="6"/><path d="M60 -70 H170 Q170 -50 100 -50 H60 Z" fill="#2fb5a8" stroke="{K}" stroke-width="6"/><circle cx="0" cy="-172" r="14" fill="#ffd23f" stroke="{K}" stroke-width="5"/>'
P["p6"] = svg("#f3ecff", roomwall("#f3ecff") + mia("excited", 300, 300, .85, hat=part("bob", hat, "50% 100%")) + mess(("ball", "book", "shoes", "hat")))

# p7 teddy bear: a big hug
P["p7"] = svg("#ffeede", roomwall("#ffeede") + KD.kid(MIA, SK, "happy", 300, 280, .85)
    + part("bob", teddy(300, 470, .7, "#d99a5b"), "50% 100%") + mess(("ball", "book", "shoes", "hat")))

# p8 cars: she drops the toy cars into the toy box
P["p8"] = svg("#e8f7ff", roomwall("#e8f7ff") + KD.kid(MIA, SK, "smile", 200, 290, .75)
    + toybox(420, 560, 1.1, "#ef4b3c") + part("bob", toycar(420, 380, .9, "#ffd23f", 20) + toycar(330, 430, .7, "#3fbf7f", -15), "50% 100%"))

# p9 blanket: she hugs a big folded blanket
blanket = f'<rect x="-120" y="-60" width="240" height="150" rx="30" fill="#2f9be1" {O}/><path d="M-120 -10 H120 M-120 40 H120" stroke="#1d6fb0" stroke-width="8"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="#ffd23f"/>' for x, y in ((-80, -36), (0, 16), (70, -36), (-40, 66), (80, 66)))
P["p9"] = svg("#fff6dc", roomwall("#fff6dc") + bed(470, 470, .6, "#7c4dff", "#fff")
    + mia("happy", 280, 280, .85, f'<g transform="translate(0 40)">{blanket}</g>'))

# p10 my room is all picked up: neat and tidy, Mia cheers
shelf = f'<rect x="40" y="250" width="200" height="16" fill="#c98a4b" {O4}/>' + bigbook(80, 225, .15, "#3fbf7f") + ballz(140, 222, 26) + toycar(200, 246, .4, "#ffd23f")
P["p10"] = svg("#e9fbe9", roomwall("#e9fbe9") + shelf + bed(170, 480, .7, "#7c4dff", "#2f9be1") + toybox(500, 560, .8)
    + sneaker(380, 580, .5) + sneaker(440, 580, .5)
    + KD.kid(MIA, SK, "excited", 340, 330, .7, arms=part("wag", KD.arm("M150 230 Q220 140 210 40", MIA["shirt"], 210, 30, SK), "0% 100%") + part("wag", KD.arm("M-150 230 Q-220 140 -210 40", MIA["shirt"], -210, 30, SK), "100% 100%"))
    + stars(((240, 120, .9), (520, 300, .8), (60, 380, .7)), "#fff36b"))

save("i-pick-up", P)
