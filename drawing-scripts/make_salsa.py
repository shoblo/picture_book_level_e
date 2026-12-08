"""Making Salsa! — new pictures for Picture books 4th.
Sam makes salsa in the kitchen: peppers, an onion, a tomato, salt, black pepper, cilantro and lemon juice drop
into his big bowl one by one (b4lib.food), then he and Mom eat it with chips.
Moving parts: eyes blink, the falling food bobs, stirring spoon wags, the salt shaker drifts."""
from b4lib import *

def counter(wall="#ffe9c9"):
    tiles = "".join(f'<rect x="{x}" y="{y}" width="40" height="40" fill="{("#2f9be1", "#ffd23f")[(x // 40 + y // 40) % 2]}" opacity=".25"/>' for x in range(0, 600, 40) for y in range(260, 420, 40))
    window = (f'<rect x="40" y="40" width="180" height="150" rx="10" fill="#bfe6ff" {O}/><path d="M130 40 V190 M40 115 H220" stroke="{K}" stroke-width="6"/>' + sun(180, 80, 18)
              + f'<rect x="300" y="130" width="280" height="16" fill="#a0683a" {O4}/>'
              + "".join(f'<rect x="{jx}" y="70" width="50" height="60" rx="10" fill="{jc}" {O4}/><rect x="{jx+6}" y="60" width="38" height="14" rx="4" fill="#c9783a" {O4}/>' for jx, jc in ((320, "#ffb3a3"), (390, "#c9f2a0"), (460, "#ffe08a"), (530, "#cfe8ff"))))
    return (f'<rect width="600" height="600" fill="{wall}"/>' + window + tiles + f'<rect y="420" width="600" height="30" fill="#e8b468" {O}/><rect y="450" width="600" height="150" fill="#c98a4b" {O}/>'
            + "".join(f'<rect x="{x}" y="470" width="130" height="110" rx="8" fill="#d99a52" {O4}/>' for x in (20, 170, 320, 470)))

def bigbowl(x=360, y=470, s=1.0, contents=""):
    """the salsa bowl on the counter; contents are bits of salsa drawn inside"""
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-120" rx="150" ry="32" fill="#ffefef" {O}/>' + contents
            + f'<path d="M-150 -120 Q-140 0 0 0 Q140 0 150 -120 Q140 -96 0 -88 Q-140 -96 -150 -120 Z" fill="#c9a2e8" {O}/>'
            + f'<path d="M-130 -70 Q0 -50 130 -70" fill="none" stroke="#fff" stroke-width="8"/></g>')

def bits(n, cols=("#ef4b3c", "#5bbf4a", "#e8b46a", "#e53935")):
    import random
    r = random.Random(n)
    return "".join(f'<rect x="{r.randint(-120, 110)}" y="{r.randint(-136, -112)}" width="16" height="12" rx="3" fill="{cols[i % len(cols)]}" stroke="{K}" stroke-width="2"/>' for i in range(n))

def sam(expr="happy", x=150, y=310, s=.58, **k): return cut_below(bust("sam", x, y, s, expr, **k), 420, "samc")

def dropping(kind, x=360, y=230, s=.8):
    return part("bob", food(kind, x, y, s)) + part("twinkle", f'<path d="M{x} {y+70} v40 M{x-16} {y+90} l16 20 l16 -20" fill="none" stroke="{K}" stroke-width="5"/>')

P = {}
# cover: Sam proudly holds up a spoon of salsa over the full bowl, chips beside it
P["cover"] = svg("#ffe9c9", counter() + sam("excited") + bigbowl(380, 470, 1.0, bits(30)) + food("chips", 180, 450, .9) + food("pepper", 520, 260, .7) + food("tomato", 520, 380, .5))

P["p3"] = svg("#ffe9c9", counter() + sam("happy") + bigbowl(380, 470, 1.0, bits(4)) + dropping("pepper", 330, 220, .7) + dropping("greenpepper", 440, 200, .6))
P["p4"] = svg("#ffe9c9", counter() + sam("smile") + bigbowl(380, 470, 1.0, bits(8)) + dropping("onion", 380, 220, .8))
P["p5"] = svg("#ffe9c9", counter() + sam("excited") + bigbowl(380, 470, 1.0, bits(12)) + dropping("tomato", 380, 230, .8))
salt = part("drift", B3.shaker(390, 230, 1.0, 150, "#fff")) + part("twinkle", "".join(f'<circle cx="{sx}" cy="{sy}" r="4" fill="#fff" stroke="{K}" stroke-width="1"/>' for sx, sy in ((360, 300), (380, 320), (350, 330), (400, 310))))
P["p6"] = svg("#ffe9c9", counter() + sam("smile") + bigbowl(380, 470, 1.0, bits(16)) + salt)
grinder = part("wag", f'<g transform="translate(400 220) rotate(160)"><rect x="-24" y="-80" width="48" height="110" rx="14" fill="#3d3d3d" {O}/><rect x="-14" y="30" width="28" height="30" rx="6" fill="#c9d1d9" {O4}/></g>', "50% 0%") + part("twinkle", "".join(f'<circle cx="{sx}" cy="{sy}" r="4" fill="{K}"/>' for sx, sy in ((390, 310), (410, 330), (380, 340))))
P["p7"] = svg("#ffe9c9", counter() + sam("happy") + bigbowl(380, 470, 1.0, bits(20)) + grinder)
P["p8"] = svg("#ffe9c9", counter() + sam("smile") + bigbowl(380, 470, 1.0, bits(24, ("#ef4b3c", "#5bbf4a", "#3f8f3a", "#e53935"))) + dropping("cilantro", 380, 230, 1.0))
squeeze = part("bob", food("lemon", 380, 220, .8)) + part("twinkle", "".join(f'<path d="M{dx} 280 q-4 10 0 16 q4 -6 0 -16 Z" fill="#ffd23f" stroke="{K}" stroke-width="2"/>' for dx in (360, 380, 400)))
P["p9"] = svg("#ffe9c9", counter() + sam("excited") + bigbowl(380, 470, 1.0, bits(28)) + squeeze)

# p10 I mix the salsa. We eat chips and salsa!  Sam and Mom dip chips at the table
spoon_ = part("wag", B3.spoon(300, 330, 1.2, 30), "50% 100%")
P["p10"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 470) + cut_below(bust("sam", 160, 300, .5, "excited") + bust("mom", 450, 290, .52, "happy"), 470, "eat")
    + table(300, 600, 600, 130, "#e8b468", "#ef4b3c") + bigbowl(300, 480, .7, bits(30)) + spoon_ + food("chips", 130, 460, .8) + food("chips", 470, 462, .8))

save("making-salsa", P)
