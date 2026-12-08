"""My Body — new pictures for Picture books 2nd.
One whole kid (kids.fullkid, T-shirt and shorts, bare feet); on each page a glowing ring and
sparkles show the body part. Moving parts: the glow twinkles, eyes blink, the waving arm wags."""
import common
from pb2 import K, svg, save, part, stars, cloud, sun
from kids import P, fullkid

BOY = P(style="messy", hair="#1f1a17", shirt="#3fbf7f")
SKIN = "#8d5a3b"
COLS = {"vest": "#3fbf7f", "shorts": "#ffb627"}
X, Y, S = 300, 572, .95

# part: (glow centre x, y, rx, ry in the kid's own units, wave)
PARTS = {"foot": (36, -16, 50, 32, False), "leg": (32, -108, 32, 80, False), "belly": (0, -284, 70, 34, False),
         "chest": (0, -345, 74, 34, False), "hand": (128, -478, 40, 40, True), "arm": (96, -418, 46, 76, True),
         "head": (0, -478, 88, 86, False)}
BGS = {"foot": "#e9f6ff", "leg": "#fff3d6", "belly": "#f3ecff", "chest": "#e8f7e0", "hand": "#fff0e6", "arm": "#e6f4ff", "head": "#fdf0ff"}

def glow(cx, cy, rx, ry):
    gx, gy = X + cx * S, Y + cy * S
    return part("twinkle", f'<ellipse cx="{gx:.0f}" cy="{gy:.0f}" rx="{rx*S:.0f}" ry="{ry*S:.0f}" fill="#fff36b" fill-opacity=".35" stroke="#ff9f1c" stroke-width="7" stroke-dasharray="14 10"/>')

def floor(bg):
    return f'<rect width="600" height="600" fill="{bg}"/><rect x="-10" y="560" width="620" height="60" fill="#c9e7a8" stroke="{K}" stroke-width="5"/>'

pages = {}
pages["cover"] = svg("#fff3c9", stars([(90, 90, 1.2), (510, 90, 1.3), (80, 330, .9), (520, 330, .9)], "#ff9f1c")
    + floor("#fff3c9") + part("bob", fullkid(X, 545, .9, BOY, SKIN, (), wave="both", colors=COLS), "50% 100%"))
for i, name in enumerate(("foot", "leg", "belly", "chest", "hand", "arm", "head")):
    cx, cy, rx, ry, wave = PARTS[name]
    gx, gy = X + cx * S, Y + cy * S
    pages[f"p{i+3}"] = svg(BGS[name], floor(BGS[name]) + fullkid(X, Y, S, BOY, SKIN, (), wave=wave, colors=COLS) + glow(cx, cy, rx, ry)
        + stars([(gx - rx * S - 34, gy - 20, 1.2), (gx + rx * S + 34, gy + 10, 1.0)], "#ff9f1c"))
# p10 my body: jumping for joy, the whole body glows
pages["p10"] = svg("#e9fbe9", floor("#e9fbe9") + part("twinkle", f'<ellipse cx="300" cy="300" rx="190" ry="270" fill="#fff36b" opacity=".4" stroke="#ffb627" stroke-width="6" stroke-dasharray="14 10"/>')
    + stars([(70, 90, 1.2), (530, 90, 1.2), (60, 420, 1), (540, 420, 1)], "#ff9f1c") + fullkid(X, 540, .9, BOY, SKIN, (), wave="both", colors=COLS))

save("my-body", pages)
