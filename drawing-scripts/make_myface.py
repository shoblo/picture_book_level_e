"""My Face — new pictures for Picture books 2nd.
A big close-up kid face (kids.py, "smile" face); on each page a magnifying glass sits over one part.
Moving parts: eyes blink, the lens and sparkles twinkle, the whole face nods while reading."""
import common
from pb2 import K, svg, save, part, stars
from kids import P, kid

KID = P(style="short", hair="#2b2118", shirt="#ffd23f")
SKIN = "#a86a45"
FX, FY, FS = 300, 300, 2.3

# where each part is on the head (head units, before scaling)
SPOTS = {"eye": (-36, -4, 34), "eyebrow": (36, -44, 34), "ear": (96, 12, 32), "cheek": (-60, 32, 30),
         "nose": (0, 18, 26), "mouth": (0, 60, 34), "chin": (0, 94, 30)}
BGS = {"eye": "#e9f6ff", "eyebrow": "#fff3d6", "ear": "#f3ecff", "cheek": "#ffe8f0", "nose": "#e8f7e0", "mouth": "#fff0e6", "chin": "#e6f4ff"}

def lens(x, y, r):
    return part("twinkle", f'<g><path d="M{x+r*.7:.0f} {y+r*.7:.0f} L{x+r*1.5:.0f} {y+r*1.5:.0f}" stroke="{K}" stroke-width="34"/><path d="M{x+r*.7:.0f} {y+r*.7:.0f} L{x+r*1.5:.0f} {y+r*1.5:.0f}" stroke="#a0683a" stroke-width="22"/>'
                f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{K}" stroke-width="16"/><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#ffb627" stroke-width="8"/>'
                f'<path d="M{x-r*.55:.0f} {y-r*.3:.0f} Q{x-r*.5:.0f} {y-r*.6:.0f} {x-r*.2:.0f} {y-r*.65:.0f}" fill="none" stroke="#fff" stroke-width="7"/></g>', "50% 50%")

def face(expr="smile"):
    return kid(KID, SKIN, expr, FX, FY, FS)

pages = {}
mirror = (f'<ellipse cx="300" cy="290" rx="250" ry="280" fill="#ffb3d1" stroke="{K}" stroke-width="8"/>'
          f'<ellipse cx="300" cy="290" rx="226" ry="256" fill="#dff1ff" stroke="{K}" stroke-width="5"/>')
pages["cover"] = svg("#fff3c9", mirror + f'<clipPath id="m"><ellipse cx="300" cy="290" rx="222" ry="252"/></clipPath>'
    + f'<g clip-path="url(#m)">{kid(KID, SKIN, "happy", 300, 300, 1.7)}</g>' + stars([(90, 90, 1.1), (520, 100, 1), (80, 500, .9), (520, 500, .9)], "#ff9f1c"))
for i, name in enumerate(("eye", "eyebrow", "ear", "cheek", "nose", "mouth", "chin")):
    hx, hy, r = SPOTS[name]
    x, y = FX + hx * FS, FY + hy * FS
    pages[f"p{i+3}"] = svg(BGS[name], face() + lens(round(x), round(y), round(r * FS)))
pages["p10"] = svg("#fff8d6", face("happy") + stars([(70, 90, 1.3), (530, 90, 1.3), (60, 330, 1), (540, 330, 1)], "#ff9f1c"))

save("my-face", pages)
