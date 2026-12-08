"""Maria Counts Pumpkins — new pictures for Picture books 2nd.
Maria (kids.py, a bun and a purple top) sits on wooden porch steps on an autumn day; one more pumpkin
(fruits.py) appears on each page, with a number badge to count along.
Moving parts: pumpkin faces blink, autumn leaves fall (bob), the badge twinkles."""
import common
from pb2 import K, svg, save, part, stars, cloud
from kids import P, kid, arm
from fruits import fruit

MARIA = P(style="bun", hair="#2b1a10", shirt="#7c4dff")
SKIN = "#d9a066"

def porch(wall="#ffe9c9"):
    steps = "".join(f'<rect x="{-10}" y="{y}" width="620" height="54" fill="{c}" stroke="{K}" stroke-width="5"/>'
                    for y, c in ((380, "#c98a4b"), (434, "#b5773c"), (488, "#c98a4b"), (542, "#b5773c")))
    door = f'<rect x="60" y="60" width="150" height="320" rx="10" fill="#7a4a2e" stroke="{K}" stroke-width="6"/><circle cx="185" cy="230" r="9" fill="#ffd23f" stroke="{K}" stroke-width="3"/>'
    leaves = part("bob", "".join(f'<path transform="translate({x} {y}) rotate({r})" d="M0 0 Q14 -20 34 -14 Q22 6 0 0 Z" fill="{c}" stroke="{K}" stroke-width="3"/>'
                                 for x, y, r, c in ((300, 70, 20, "#ef4b3c"), (420, 140, -30, "#ffb627"), (260, 200, 60, "#ff7a1a"), (540, 60, 10, "#d9541c"))))
    return f'<rect width="600" height="600" fill="{wall}"/>' + door + steps + leaves

def badge(n):
    return part("twinkle", f'<circle cx="530" cy="90" r="44" fill="#ffd23f" stroke="{K}" stroke-width="6"/>'
                f'<text x="530" y="112" text-anchor="middle" font-family="Fredoka,Arial,sans-serif" font-weight="700" font-size="60" fill="{K}">{n}</text>')

# where the pumpkins sit on the steps (x, y, size)
SPOTS = [(110, 440, .9), (520, 440, .85), (80, 530, .9), (200, 545, .8), (530, 540, .9), (420, 560, .75), (130, 360, .7)]

def maria(expr="happy", over=""):
    return kid(MARIA, SKIN, expr, 320, 300, .85, over=over)

pages = {}
patch = "".join(fruit("pumpkin", x, y, s) for x, y, s in ((90, 470, 1.1), (510, 470, 1.15), (190, 560, 1.0), (420, 570, 1.0), (300, 560, .7), (40, 570, .8), (580, 560, .9)))
pages["cover"] = svg("#e6f4ff", cloud(470, 90) + '<rect x="-10" y="400" width="620" height="210" fill="#a8cf6a"/>' + kid(MARIA, SKIN, "excited", 300, 330, .85) + patch)

hold = arm("M-150 250 Q-120 210 -70 214", MARIA["shirt"], -64, 212, SKIN) + arm("M150 250 Q120 210 70 214", MARIA["shirt"], 64, 212, SKIN)
pages["p3"] = svg("#ffe9c9", porch() + badge(1) + maria("happy", over=fruit("pumpkin", 0, 220, 1.3) + hold))
for n in range(2, 8):
    pk = "".join(fruit("pumpkin", x, y, s) for x, y, s in SPOTS[:n])
    pages[f"p{n+2}"] = svg("#ffe9c9", porch(["#ffe9c9", "#fff3d6", "#f3ecff", "#e9f6ff", "#fff0e6", "#f0f8e6"][n - 2]) + badge(n) + maria("happy" if n < 6 else "excited") + pk)
# too many pumpkins! they fill the steps, one is even on top of the door
heap = "".join(fruit("pumpkin", x, y, s) for x, y, s in (SPOTS + [(240, 590, .8), (590, 470, .7), (20, 450, .7), (360, 600, .7), (470, 470, .7), (135, 50, .7)]))
pages["p10"] = svg("#ffe6d6", porch("#ffe6d6") + stars([(300, 60, 1), (420, 120, .8)], "#ff7a1a")
    + kid(MARIA, SKIN, "excited", 320, 300, .85, arms=arm("M-150 230 Q-200 120 -190 20", MARIA["shirt"], -190, 10, SKIN) + arm("M150 230 Q200 120 190 20", MARIA["shirt"], 190, 10, SKIN)) + heap)

save("maria-counts-pumpkins", pages)
