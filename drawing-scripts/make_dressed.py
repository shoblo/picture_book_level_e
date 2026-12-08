"""Getting Dressed — new pictures for Picture books 2nd.
A girl (kids.fullkid) puts on one more thing on each page; sparkles twinkle next to the new piece.
Moving parts: eyes blink, sparkles twinkle, the waving arm on the cover wags."""
import common
from pb2 import K, svg, save, part, stars, cloud, sun, grass
from kids import P, fullkid

GIRL = P(style="braids", hair="#2b1a10", shirt="#ff7a59", bow="#7c4dff")
SKIN = "#a86a45"
ORDER = ["shirt", "pants", "belt", "socks", "shoes", "glasses", "jacket", "backpack"]
SPARK_Y = {"shirt": 290, "pants": 450, "belt": 330, "socks": 500, "shoes": 560, "glasses": 140, "jacket": 280, "backpack": 230}
WALLS = ["#fff1d6", "#e9f6ff", "#f3ecff", "#e8f7e0", "#ffe9e0", "#fff6cc", "#e6f4ff", "#f0ffe8"]

def bedroom(wall):
    return (f'<rect width="600" height="600" fill="{wall}"/><rect x="-10" y="500" width="620" height="110" fill="#d9a86c" stroke="{K}" stroke-width="6"/>'
            f'<rect x="440" y="250" width="130" height="250" rx="10" fill="#c98a4b" stroke="{K}" stroke-width="6"/><path d="M505 250 V500" stroke="{K}" stroke-width="5"/>'
            f'<circle cx="492" cy="380" r="7" fill="#ffd23f" stroke="{K}" stroke-width="3"/><circle cx="518" cy="380" r="7" fill="#ffd23f" stroke="{K}" stroke-width="3"/>'
            f'<ellipse cx="300" cy="560" rx="180" ry="26" fill="#7cc7ff" opacity=".6"/>')

def icon(item):
    """the new piece of clothing, big, in a round badge (top right)"""
    o = f'stroke="{K}" stroke-width="5"'
    d = {"shirt": f'<path d="M-50 -40 L-20 -50 Q0 -38 20 -50 L50 -40 L66 -10 L44 0 V50 H-44 V0 L-66 -10 Z" fill="#ff7a59" {o}/><path d="M0 -40 V50" stroke="{K}" stroke-width="3"/>',
         "pants": f'<path d="M-40 -50 H40 L46 54 H10 L2 -10 L-2 -10 L-10 54 H-46 Z" fill="#3f6fb5" {o}/>',
         "belt": f'<rect x="-66" y="-12" width="132" height="24" rx="6" fill="#8a5a33" {o}/><rect x="-18" y="-18" width="36" height="36" rx="6" fill="#ffd23f" {o}/>',
         "socks": f'<path d="M-46 -50 H-14 V20 Q-14 46 -40 46 H-62 Q-70 30 -46 22 Z M14 -50 H46 V20 Q46 46 20 46 H-2 Q-10 30 14 22 Z" fill="#ffd23f" {o}/>',
         "shoes": f'<path d="M-64 30 Q-64 -6 -34 -6 Q-4 -6 -4 30 Z M4 30 Q4 -6 34 -6 Q64 -6 64 30 Z" fill="#ef4b3c" {o}/><path d="M-64 30 H-4 M4 30 H64" stroke="#fff" stroke-width="8"/>',
         "glasses": f'<g fill="#fff" fill-opacity=".4" stroke="#2f7de1" stroke-width="7"><circle cx="-30" cy="0" r="24"/><circle cx="30" cy="0" r="24"/></g><path d="M-8 -2 Q0 -8 8 -2" fill="none" stroke="#2f7de1" stroke-width="7"/>',
         "jacket": f'<path d="M-50 -40 L-20 -50 L-10 50 H-44 V0 L-66 -10 Z M50 -40 L20 -50 L10 50 H44 V0 L66 -10 Z" fill="#3fbf7f" {o}/>',
         "backpack": f'<rect x="-46" y="-40" width="92" height="96" rx="24" fill="#7c4dff" {o}/><path d="M-24 -40 Q0 -70 24 -40" fill="none" stroke="{K}" stroke-width="8"/><rect x="-30" y="0" width="60" height="36" rx="8" fill="#a98bff" {o}/>'}[item]
    return part("tilt", f'<g transform="translate(500 140)"><circle r="82" fill="#fff" stroke="{K}" stroke-width="6"/>{d}</g>', "50% 50%")

pages = {}
pages["cover"] = svg("#dff3ff", cloud(110, 90) + sun(510, 90, 36) + grass(500, "#9edc76")
    + part("bob", fullkid(300, 580, .95, GIRL, SKIN, ORDER, wave=True), "50% 100%"))
for i, item in enumerate(ORDER):
    y = SPARK_Y[item]
    pages[f"p{i+3}"] = svg(WALLS[i], bedroom(WALLS[i]) + fullkid(270, 580, .95, GIRL, SKIN, ORDER[:i+1])
        + stars([(150, y, 1.1), (395, y - 20, 1.2), (380, y + 30, .7)], "#ffd23f") + icon(item))

save("getting-dressed", pages)
