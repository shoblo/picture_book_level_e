"""To the Store — new pictures for Picture books 5th.
Katie (Nina from the roster, in a yellow raincoat-free outfit) loves shopping: a street of shops, the bookstore with
Mom, the food store with Dad, the toy store with Grandpa, the clothing store with Mom, the shoe store with Grandma,
the pet store, and at last a puppy of her own.
Each store is shown inside, with shelves drawn here (shelf_wall), so the pages look different from each other.
Moving parts: eyes blink, the puppy's tail wags, the fish swims, the bird bobs, hearts and stars twinkle."""
from b5lib import *

KATIE = "nina"

def shelf_wall(wall, shelves=3, items=None, x0=40, x1=560, top=110, gap=110, wood="#c98a4b"):
    """a wall of shelves; items(row) returns svg for that row (row y is the shelf's top surface)"""
    g = f'<rect width="600" height="600" fill="{wall}"/>'
    for r in range(shelves):
        y = top + gap * (r + 1)
        g += (items(r, y) if items else "") + f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="16" rx="4" fill="{wood}" {O4}/>'
    return g

def floor(y=470, c="#e6c79a"):
    return f'<rect y="{y}" width="600" height="{600 - y}" fill="{c}"/><path d="M0 {y} H600" stroke="{K}" stroke-width="5"/>'

def books_row(y, x0=60, x1=540, seed=0):
    cols = ("#ef4b3c", "#2f9be1", "#ffd23f", "#3fbf7f", "#7c4dff", "#ff8a3a", "#ff5fa2")
    g, x, i = "", x0, seed
    while x < x1 - 30:
        w, h = 22 + (i * 7) % 16, 60 + (i * 13) % 26
        g += f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" rx="3" fill="{cols[i % 7]}" {O4}/>'
        x += w + 4; i += 1
    return g

def cart(x, y, s=1, load=""):
    return (f'<g transform="translate({x} {y}) scale({s})">{load}<path d="M-120 -150 H-90 L-60 -20 H90 L110 -130 H-80" fill="#cfd8e3" fill-opacity=".6" stroke="{K}" stroke-width="7" stroke-linejoin="round"/>'
            + "".join(f'<path d="M{gx} -130 L{gx + 6} -20" stroke="{K}" stroke-width="3"/>' for gx in (-40, 0, 40, 80))
            + f'<circle cx="-40" cy="0" r="16" fill="#555" {O4}/><circle cx="70" cy="0" r="16" fill="#555" {O4}/></g>')

def coat(x, y, c, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -10 q-10 -20 0 -24 q10 4 0 24" fill="none" stroke="{K}" stroke-width="4"/>'
            f'<path d="M-50 10 L50 10 L70 60 L56 200 H-56 L-70 60 Z" fill="{c}" {O}/><path d="M0 10 V200" stroke="{K}" stroke-width="4"/>'
            + "".join(f'<circle cx="10" cy="{by}" r="6" fill="#fff" {O4}/>' for by in (60, 110, 160)) + '</g>')

def boot(x, y, c="#ef4b3c", s=1, flip=False):
    f = -1 if flip else 1
    return f'<g transform="translate({x} {y}) scale({s * f} {s})"><path d="M-30 -90 H20 V-30 Q60 -24 64 0 H-30 Z" fill="{c}" {O}/><path d="M-30 -80 H20" stroke="#fff" stroke-width="6"/></g>'

P = {}
# cover: Katie skips down the shopping street with a bag
P["cover"] = svg("#dff3ff", street() + shop(20, 470, 260, 330, "#ffd27a", "#ef4b3c", "TOYS", window=ballz(90, 340, 30) + teddy(170, 380, .3)) + shop(320, 470, 260, 330, "#bfe3ff", "#3fbf7f", "PETS", window=fishbowl(100 + 320, 420, .4))
    + person(KATIE, 300, 590, .45, wave=True, over=f'<path d="M-122 -150 q30 -90 60 0" fill="none" stroke="{K}" stroke-width="12"/><rect x="-160" y="-160" width="136" height="160" rx="14" fill="#ff5fa2" {O}/>'))

# p3 Katie likes to go to the store. She likes to shop.  Katie with a shopping list in front of a big store door
P["p3"] = svg("#fff4d6", f'<rect width="600" height="600" fill="#fff4d6"/>' + f'<rect x="60" y="120" width="480" height="380" fill="#ffb3a7" {O}/><rect x="80" y="140" width="440" height="60" rx="10" fill="#fff" {O4}/>' + text(300, 186, "STORE", 46)
    + f'<rect x="200" y="250" width="200" height="250" rx="10" fill="#cfeaff" {O}/><path d="M300 250 V500" stroke="{K}" stroke-width="6"/>' + floor(500, "#c9ced6")
    + person(KATIE, 160, 590, .5, over=f'<g transform="rotate(-8 92 -226)"><rect x="70" y="-330" width="150" height="200" rx="8" fill="#fff" {O}/>' + "".join(f'<path d="M94 {ly} h100" stroke="#9aa" stroke-width="9"/>' for ly in range(-296, -150, 34)) + '</g>')
    + part("twinkle", heart(470, 300, .5)))

# p4 She goes to the bookstore with her mom. She shops for a book.  Shelves of books; Katie and Mom look at a picture book
P["p4"] = svg("#e9f4ff", shelf_wall("#e9f4ff", 3, lambda r, y: books_row(y, seed=r * 5), top=20, gap=120) + floor(470, "#d9b48a")
    + person("mom", 420, 590, .5) + person(KATIE, 210, 590, .42) + bigbook(300, 470, .55))

# p5 She likes going to the food store with her dad. She likes shopping for food.  Dad pushes a cart past fruit bins
fruit = "".join(apple(ax, 190 - (k % 2) * 14, 18, c) for k, (ax, c) in enumerate(((80, "#e53935"), (114, "#e53935"), (148, "#e53935"), (420, "#ff9f1c"), (454, "#ff9f1c"), (488, "#ff9f1c"), (522, "#ff9f1c"))))
P["p5"] = svg("#eafbe6", f'<rect width="600" height="600" fill="#eafbe6"/>' + f'<rect x="50" y="200" width="150" height="80" fill="#c98a4b" {O}/><rect x="400" y="200" width="150" height="80" fill="#c98a4b" {O}/>' + fruit
    + floor(450, "#dfe6ee") + person("dad", 450, 590, .5) + cart(250, 580, .8, food("chicken", -10, -110, .6) + apple(40, -130, 20, "#3fbf7f")) + person(KATIE, 110, 590, .4, wave=True))

# p6 She goes to the toy store with her grandfather. She buys a toy.  Grandpa and Katie at the till, Katie holds up a toy plane
P["p6"] = svg("#fff0f6", shelf_wall("#fff0f6", 2, lambda r, y: (ballz(100, y - 40, 36) + toycar(260, y - 4, .6) + teddy(440, y, .4)) if r == 0 else (toycar(120, y - 4, .6, "#2f9be1") + ballz(320, y - 40, 36, "#ef4b3c")), top=60, gap=130)
    + floor(470) + f'<rect x="330" y="400" width="240" height="120" rx="10" fill="#7c4dff" {O}/>' + person("grandpa", 230, 590, .5) + person(KATIE, 440, 590, .42, wave=True)
    + part("bob", f'<g transform="translate(510 350)"><path d="M-50 0 H50 L60 -10 L50 -20 H-40 Z" fill="#ffd23f" {O4}/><path d="M-10 -10 L10 -60 L24 -60 L20 -10 Z M-10 -10 L10 40 L24 40 L20 -10 Z" fill="#ef4b3c" {O4}/></g>'))

# p7 She goes to the clothing store with her mom. She looks for a coat.  A rail of coats; Katie holds one up to look
P["p7"] = svg("#f4ecff", f'<rect width="600" height="600" fill="#f4ecff"/><path d="M40 130 H560" stroke="#8a8a8a" stroke-width="10"/>'
    + coat(90, 140, "#ef4b3c", .8) + coat(190, 140, "#3fbf7f", .8) + coat(290, 140, "#ffd23f", .8) + coat(390, 140, "#2f6fd0", .8) + coat(490, 140, "#ff5fa2", .8)
    + floor(470, "#e8d7c4") + person("mom", 140, 590, .48) + person(KATIE, 400, 590, .42, over=f'<g transform="translate(0 -350)">{coat(0, 0, "#ff8a3a", 1.2)}</g>'))

# p8 She likes going to the shoe store with her grandmother. She buys new shoes.  Grandma watches as Katie tries on shiny red shoes
P["p8"] = svg("#e8fbff", shelf_wall("#e8fbff", 2, lambda r, y: "".join(sneaker(sx, y - 20, .4, c) for sx, c in ((100, "#2f9be1"), (220, "#3fbf7f"), (340, "#ffd23f"), (460, "#7c4dff"))) if r == 0 else "".join(boot(sx, y, c, .6) for sx, c in ((110, "#8a5a33"), (230, "#ef4b3c"), (350, "#2b2b2b"), (470, "#ff5fa2"))), top=20, gap=140)
    + floor(440, "#d9e0e8") + f'<rect x="60" y="470" width="220" height="60" rx="14" fill="#2f9be1" {O}/>' + grandma(170, 590, .48) + person(KATIE, 420, 590, .42, colors=dict(shoes="#ef4b3c"))
    + stars([(380, 560, .5), (470, 560, .5)]))

# p9 She goes to the pet store. She looks for a pet.  Fish tank, birdcage and puppies in a pen; Katie peers in
P["p9"] = svg("#fff7e0", f'<rect width="600" height="600" fill="#fff7e0"/>' + floor(450, "#e6c79a") + birdcage(110, 300, .6, birds=part("bob", birdie(0, -60, .4, "#ffd23f"))) + f'<path d="M110 60 V110" stroke="{K}" stroke-width="5"/>'
    + fishbowl(480, 330, .55, part("drift", fish(480, 260, .5))) + f'<rect x="380" y="320" width="200" height="20" fill="#c98a4b" {O4}/>'
    + f'<rect x="180" y="420" width="300" height="130" rx="10" fill="#ffe0b8" {O}/>' + runpup(260, 520, .4) + fluffy(400, 530, .35) + "".join(f'<path d="M{px} 420 V550" stroke="{K}" stroke-width="5"/>' for px in range(200, 480, 40))
    + person(KATIE, 100, 590, .42))

# p10 Katie likes the pet store best. She buys a puppy.  Katie hugs her new puppy, hearts all around
P["p10"] = svg("#ffe6ef", f'<rect width="600" height="600" fill="#ffe6ef"/>' + "".join(part("twinkle", heart(hx, hy, .5)) for hx, hy in ((90, 120), (510, 110), (100, 380), (500, 360)))
    + cut_below(bust(KATIE, 300, 330, 1.0, over=fluffy(0, 250, .7)), 600, "katie11"))

save("to-the-store", P)
