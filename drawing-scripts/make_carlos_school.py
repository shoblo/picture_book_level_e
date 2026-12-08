"""Carlos Goes to School — new pictures for Picture books 2nd.
Carlos (same as in make_carlos_kittens.py) gets ready for school, holding one thing on each page.
Uses the school building (make_school), backpack, pencil and crayon (make_classroom), kids.py.
Moving parts: eyes blink, hearts twinkle, car wheels turn, hands/items wag."""
import common
from pb2 import K, svg, save, part, stars, cloud, sun, grass
from kids import P, kid, arm
from make_classroom import backpack, pencil, crayon
from make_school import building
from fruits import fruit

CARLOS = P(style="messy", hair="#1f1a17", shirt="#2fb5a8")
SIS = P(style="braids", hair="#1f1a17", shirt="#ff8fb1", bow="#ffd23f")
MOM = P(style="long", hair="#2b1a10", shirt="#ffc93c")
SKIN = "#c68a5c"

def hold(shirt=CARLOS["shirt"], y=212):
    return arm(f"M-150 250 Q-120 {y} -70 {y+2}", shirt, -64, y, SKIN) + arm(f"M150 250 Q120 {y} 70 {y+2}", shirt, 64, y, SKIN)

def wall(c="#e9f6ff", floor="#c99a6b"):
    return f'<rect width="600" height="600" fill="{c}"/><rect x="-10" y="470" width="620" height="140" fill="{floor}" stroke="{K}" stroke-width="6"/>'

def carlos(expr="happy", x=300, y=300, s=1.0, arms="", over="", p=CARLOS):
    return kid(p, SKIN, expr, x, y, s, arms=arms, over=over)

pages = {}
# cover: Carlos with his backpack straps, waving in front of the school
straps = f'<path d="M-110 120 Q-100 200 -100 320 M110 120 Q100 200 100 320" stroke="{K}" stroke-width="30"/><path d="M-110 120 Q-100 200 -100 320 M110 120 Q100 200 100 320" stroke="#ef4b3c" stroke-width="18"/>'
wave = part("wag", arm("M150 230 Q220 140 200 30", CARLOS["shirt"], 200, 20, SKIN), "0% 100%")
pages["cover"] = svg("#dff3ff", cloud(100, 80) + sun(520, 80, 34) + building(80, 470, 440, 230) + grass(470, "#9edc76")
    + carlos("happy", 300, 380, .8, arms=wave, over=straps))

# p3 backpack: lifted up high
bag = part("wag", backpack(390, 500, .6, "#ef4b3c"), "50% 0%")
pages["p3"] = svg("#e9f6ff", wall()
    + carlos("happy", 220, 320, .95, arms=arm("M150 230 Q200 120 185 10", CARLOS["shirt"], 185, 0, SKIN)) + bag)

# p4 pencils: a pot of pencils
pot = (pencil(-40, 150, .32, -14, "#ef4b3c") + pencil(0, 140, .32, 0, "#ffd23f") + pencil(40, 150, .32, 14, "#2f9be1")
       + f'<path d="M-70 170 L-60 250 H60 L70 170 Z" fill="#7c4dff" stroke="{K}" stroke-width="6"/>')
pages["p4"] = svg("#fff6dc", wall("#fff6dc") + carlos("happy", 300, 290, 1.0, over=pot + hold(y=220)))

# p5 ruler: held across his chest
ticks = "".join(f'<path d="M{x} 196 v{14 if x % 40 == 0 else 8}" stroke="{K}" stroke-width="3"/>' for x in range(-160, 170, 20))
ruler = f'<rect x="-180" y="190" width="360" height="54" rx="6" fill="#ffd23f" stroke="{K}" stroke-width="6"/>' + ticks
pages["p5"] = svg("#e8f7e0", wall("#e8f7e0") + carlos("excited", 300, 290, 1.0, over=ruler + hold(y=218)))

# p6 eraser: rubbing out a mistake on paper
paper = f'<rect x="360" y="380" width="200" height="150" rx="8" fill="#fff" stroke="{K}" stroke-width="5" transform="rotate(-6 460 455)"/><path d="M390 420 h120 M390 450 h90" stroke="#9aa3ad" stroke-width="5"/>'
eraser = part("wag", f'<g transform="translate(470 470) rotate(-20)"><rect x="-40" y="-22" width="80" height="44" rx="10" fill="#ff8fb1" stroke="{K}" stroke-width="5"/><rect x="-40" y="-22" width="34" height="44" rx="8" fill="#7cc7ff" stroke="{K}" stroke-width="5"/></g>'
               + '<g fill="#ff8fb1"><circle cx="420" cy="510" r="4"/><circle cx="436" cy="522" r="3"/><circle cx="520" cy="515" r="4"/></g>', "50% 50%")
pages["p6"] = svg("#f3ecff", wall("#f3ecff", "#b9a4d9") + paper
    + carlos("happy", 200, 300, .95, arms=arm("M150 230 Q230 260 280 190", CARLOS["shirt"], 284, 184, SKIN)) + eraser)

# p7 crayons: a box of crayons
cbox = ("".join(crayon(x, 150, c, -90) for x, c in ((-45, "#ef4b3c"), (-15, "#ffd23f"), (15, "#3fbf7f"), (45, "#2f9be1")))
        + f'<rect x="-75" y="150" width="150" height="110" rx="8" fill="#ffd23f" stroke="{K}" stroke-width="6"/><path d="M-75 190 Q0 160 75 190" fill="none" stroke="#3fbf7f" stroke-width="12"/>')
pages["p7"] = svg("#ffeede", wall("#ffeede") + carlos("happy", 300, 290, 1.0, over=cbox + hold(y=230)))

# p8 sweater: a cosy knitted sweater, pulled down over his shirt
SW = dict(CARLOS, shirt="#ff7a2e", neck="round")
knit = "".join(f'<path d="M{x} 150 q-12 20 0 40 q12 20 0 40 q-12 20 0 40 q12 20 0 40" fill="none" stroke="#d9541c" stroke-width="6"/>' for x in (-90, -30, 30, 90)) + '<path d="M-172 380 H172" stroke="#d9541c" stroke-width="16"/>'
pages["p8"] = svg("#e6f4ff", wall() + kid(SW, SKIN, "happy", 300, 280, 1.0, over=knit
    + arm("M-150 230 Q-230 200 -210 90", SW["shirt"], -210, 80, SKIN) + arm("M150 230 Q230 200 210 90", SW["shirt"], 210, 80, SKIN)))

# p9 sister: holding hands with his little sister
pages["p9"] = svg("#fff0f6", wall("#fff0f6", "#e6b77a")
    + carlos("happy", 190, 290, .95, arms=arm("M150 240 Q200 330 260 330", CARLOS["shirt"], 266, 330, SKIN))
    + kid(SIS, SKIN, "happy", 440, 350, .8, arms=arm("M-150 240 Q-200 280 -215 255", SIS["shirt"], -215, 250, SKIN)))

# p10 lunch: a lunch box with an apple
lunch = (f'<path d="M-40 150 Q-40 110 0 110 Q40 110 40 150" fill="none" stroke="{K}" stroke-width="12"/>'
         f'<rect x="-100" y="150" width="200" height="120" rx="18" fill="#3fbf7f" stroke="{K}" stroke-width="6"/><path d="M-100 190 H100" stroke="{K}" stroke-width="5"/>'
         f'<circle cx="0" cy="190" r="10" fill="#ffd23f" stroke="{K}" stroke-width="4"/>')
pages["p10"] = svg("#fffbe0", wall("#fffbe0") + fruit("apple", 500, 440, .9) + carlos("happy", 290, 290, 1.0, over=lunch + hold(y=230)))

# p11 hug: Mum hugs Carlos and his sister
hearts = part("twinkle", "".join(f'<path transform="translate({x} {y}) scale({s})" d="M0 18 C-30 -4 -26 -28 -10 -28 C-3 -28 0 -22 0 -18 C0 -22 3 -28 10 -28 C26 -28 30 -4 0 18 Z" fill="#ff5fa2" stroke="{K}" stroke-width="3"/>' for x, y, s in ((80, 90, 1.4), (520, 80, 1.6), (480, 230, 1), (110, 260, 1))))
hug = arm("M-150 230 Q-260 380 -120 420", MOM["shirt"], -110, 418, SKIN) + arm("M150 230 Q260 380 120 420", MOM["shirt"], 110, 418, SKIN)
pages["p11"] = svg("#ffe6ef", hearts + kid(MOM, SKIN, "happy", 300, 200, .95)
    + carlos("happy", 205, 420, .75) + kid(SIS, SKIN, "happy", 400, 440, .68))

# p12 ride: Mum drives Carlos and his sister to school
car = (f'<g transform="translate(300 470)">'
       f'<path d="M-250 -20 Q-252 -100 -170 -110 L-110 -200 Q-96 -220 -60 -220 H120 Q150 -220 166 -196 L210 -110 Q260 -104 262 -40 V-20 Q262 0 240 0 H-230 Q-252 0 -250 -20 Z" fill="#2f9be1" stroke="{K}" stroke-width="6"/>'
       f'<path d="M-150 -112 L-100 -192 H0 V-112 Z M20 -112 V-192 H120 Q140 -192 150 -176 L186 -112 Z" fill="#cfeaff" stroke="{K}" stroke-width="5"/>'
       '<g transform="translate(-50 -146) scale(.37)">' + kid(CARLOS, SKIN, "happy", 0, 0, 1, body=False) + '</g>'
       '<g transform="translate(-108 -140) scale(.32)">' + kid(SIS, SKIN, "happy", 0, 0, 1, body=False) + '</g>'
       '<g transform="translate(80 -146) scale(.37)">' + kid(MOM, SKIN, "happy", 0, 0, 1, body=False) + '</g>'
       f'<path d="M-150 -112 L-100 -192 H0 V-112 Z M20 -112 V-192 H120 Q140 -192 150 -176 L186 -112 Z" fill="none" stroke="{K}" stroke-width="5"/>'
       f'<rect x="230" y="-70" width="24" height="18" rx="5" fill="#ffd23f" stroke="{K}" stroke-width="4"/>'
       + "".join(part("spin", f'<circle cx="{wx}" cy="0" r="44" fill="{K}"/><circle cx="{wx}" cy="0" r="20" fill="#d7dde3"/><path d="M{wx} -38 V38 M{wx-38} 0 H{wx+38}" stroke="#d7dde3" stroke-width="6"/>') for wx in (-150, 160))
       + '</g>')
pages["p12"] = svg("#dff3ff", cloud(110, 90) + sun(510, 90, 34) + '<rect x="-10" y="470" width="620" height="140" fill="#7d8792" stroke="#2b2118" stroke-width="5"/>'
    + "".join(f'<rect x="{dx}" y="540" width="50" height="10" rx="4" fill="#fff"/>' for dx in range(10, 600, 100)) + car)

save("carlos-goes-to-school", pages)
