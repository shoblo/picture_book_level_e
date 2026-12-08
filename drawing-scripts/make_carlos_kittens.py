"""Carlos Counts Kittens — new pictures for Picture books 2nd.
Carlos (kids.py) sits on the rug of a sunny room while kittens (animals.py, recoloured pets cats)
join him one by one. A number badge in the corner helps counting.
Moving parts: Carlos and the kittens blink, kitten tails wag, the badge twinkles."""
import common
from pb2 import K, svg, save, part, stars, cloud
from kids import P, kid, arm
from animals import critter, KITTENS

CARLOS = P(style="messy", hair="#1f1a17", shirt="#2fb5a8")
SKIN = "#c68a5c"

def room(wall="#fff1d6"):
    return (f'<rect width="600" height="600" fill="{wall}"/>'
            f'<rect x="380" y="60" width="170" height="150" rx="12" fill="#bfe6ff" stroke="{K}" stroke-width="6"/><path d="M465 60 V210 M380 135 H550" stroke="{K}" stroke-width="6"/>'
            + cloud(440, 110, .5) +
            f'<rect x="-10" y="420" width="620" height="200" fill="#d9a86c" stroke="{K}" stroke-width="6"/>'
            f'<ellipse cx="380" cy="530" rx="230" ry="60" fill="#ff8fb1" stroke="{K}" stroke-width="6"/><ellipse cx="380" cy="530" rx="170" ry="40" fill="none" stroke="#fff" stroke-width="6" opacity=".6"/>')

def badge(n):
    return part("twinkle", f'<circle cx="530" cy="290" r="44" fill="#ffd23f" stroke="{K}" stroke-width="6"/>'
                f'<text x="530" y="312" text-anchor="middle" font-family="Fredoka,Arial,sans-serif" font-weight="700" font-size="60" fill="{K}">{n}</text>')

SPOTS = [(420, 568), (315, 578), (530, 572), (370, 478), (480, 476), (560, 470), (265, 488)]

def kittens(n, s=.42):
    return "".join(critter(x, y, s, "cat", KITTENS[i % len(KITTENS)]) for i, (x, y) in enumerate(SPOTS[:n]))

def carlos(expr="happy", arms="", x=150, y=330, s=.9):
    return kid(CARLOS, SKIN, expr, x, y, s, arms=arms)

pages = {}
pages["cover"] = svg("#e8f7d8", stars([(80, 80, 1), (300, 60, .8)], "#ffb627")
    + f'<rect x="-10" y="440" width="620" height="200" fill="#9edc76"/>'
    + carlos("excited", x=190, y=300, s=.95) + critter(440, 540, .5, "cat", KITTENS[0]) + critter(540, 450, .38, "cat", KITTENS[3]) + critter(350, 560, .4, "cat", KITTENS[2])
    + critter(500, 220, .32, "cat", KITTENS[1]))

# p3 one kitten, held up in Carlos's hands
hold = arm("M-150 250 Q-120 210 -66 214", CARLOS["shirt"], -60, 212, SKIN) + arm("M150 250 Q120 210 66 214", CARLOS["shirt"], 60, 212, SKIN)
pages["p3"] = svg("#fff1d6", room() + badge(1)
    + kid(CARLOS, SKIN, "happy", 250, 260, .95, over=critter(0, 260, .52, "cat", KITTENS[0]) + hold))
for n in range(2, 8):
    expr = "happy" if n < 6 else "excited"
    pages[f"p{n+2}"] = svg("#fff1d6", room(["#fff1d6", "#e9f6ff", "#f3ecff", "#e8f7d8", "#fff0f0", "#fff6cc"][n-2]) + badge(n) + carlos(expr) + kittens(n))
# p10 too many kittens! kittens everywhere, even on his head
lots = kittens(7) + critter(150, 212, .32, "cat", KITTENS[4]) + critter(60, 460, .34, "cat", KITTENS[5]) + critter(250, 330, .3, "cat", KITTENS[6])
pages["p10"] = svg("#ffe6d6", room("#ffe6d6") + stars([(300, 60, 1), (90, 90, .8)], "#ff8fb1")
    + carlos("excited", arms=arm("M-150 230 Q-200 120 -190 20", CARLOS["shirt"], -190, 10, SKIN) + arm("M150 230 Q200 120 190 20", CARLOS["shirt"], 190, 10, SKIN)) + lots)

save("carlos-counts-kittens", pages)
