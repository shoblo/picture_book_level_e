"""We Pack a Picnic — new pictures for Picture books 3rd.
(Kept different from "The Picnic": here a bear and a bunny pack a red cool box in the woods.)
Grapes, sandwiches, drinks, apples, cheese, carrots and crackers go in, one by one, and then the
two friends have their picnic on a rug under the trees.
Moving parts: the food bobs into the box, the lid tilts, ears and eyes move, butterflies flap."""
import common, math
from b3lib import *
import animals as A

bfly = borrow("make_spring.py", ["butterfly"])["butterfly"]

def woods(bg="#e9f7ef"):
    return (f'<rect width="600" height="600" fill="{bg}"/>' + pine(60, 420, .9, "#3f8f3a") + pine(560, 420, .8, "#2f7a3a") + cloud(300, 80, .8)
            + f'<path d="M-10 400 Q300 370 610 400 V610 H-10 Z" fill="#8bd46a" {O}/>')

def coolbox(x=300, y=560, s=1, open_=True):
    lid = part("tilt", f'<rect x="-130" y="-190" width="260" height="40" rx="12" fill="#fff" {O}/>', "0% 100%") if open_ else f'<rect x="-130" y="-170" width="260" height="40" rx="12" fill="#fff" {O}/>'
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-120" y="-150" width="240" height="150" rx="16" fill="#ef4b3c" {O}/>'
            f'<rect x="-70" y="-110" width="140" height="50" rx="10" fill="#fff" opacity=".85"/><path d="M-130 -100 h-16 v40 h16 M130 -100 h16 v40 h-16" fill="none" stroke="{K}" stroke-width="8"/>{lid}</g>')

def friends(bx=95, rx=515):
    return A.sitter(bx, 590, .68, "bear") + A.rabbit(rx, 590, .6, pose="sit")

def drop(item, x=300, y=300):
    return part("bob", f'<g transform="translate({x} {y})">{item}</g>', "50% 100%")

grapes = "".join(f'<circle cx="{dx}" cy="{dy}" r="18" fill="#8e44d8" {O4}/>' for dx, dy in ((-36, -40), (0, -40), (36, -40), (-18, -10), (18, -10), (0, 20))) + f'<path d="M0 -60 V-80 q20 -10 30 0" fill="none" stroke="#3f8f3a" stroke-width="6"/>'
sandw = f'<path d="M-90 0 L90 0 L0 -110 Z" fill="#f6d68a" {O}/><path d="M-74 -16 L74 -16" stroke="#5bbf4a" stroke-width="10"/><path d="M-62 -30 L62 -30" stroke="#ff8fb1" stroke-width="8"/>'
drinks = "".join(f'<g transform="translate({dx} 0)"><rect x="-24" y="-110" width="48" height="110" rx="12" fill="{c}" {O4}/><rect x="-10" y="-130" width="20" height="22" fill="#fff" {O4}/><circle cx="0" cy="-50" r="14" fill="#fff"/></g>' for dx, c in ((-40, "#2f9be1"), (40, "#3fbf7f")))
apples = "".join(f'<circle cx="{dx}" cy="{dy}" r="34" fill="{c}" {O}/><path d="M{dx} {dy-34} l4 -14" stroke="{K}" stroke-width="5"/>' for dx, dy, c in ((-40, -30, "#e53935"), (40, -30, "#8bd34a"), (0, -86, "#e53935")))
cheese = f'<path d="M-90 0 L90 0 L90 -70 Z" fill="#ffd23f" {O}/><path d="M90 -70 L-90 0 L-70 -40 L90 -100 Z" fill="#ffe680" {O}/><circle cx="40" cy="-20" r="10" fill="#e8b800"/><circle cx="60" cy="-36" r="7" fill="#e8b800"/>'
carrots = "".join(f'<g transform="rotate({r})"><path d="M-14 -100 H14 L0 0 Z" fill="#ff8a1f" {O4}/><path d="M0 -100 l-10 -24 M0 -100 l0 -28 M0 -100 l10 -24" stroke="#3f8f3a" stroke-width="6"/></g>' for r in (-20, 0, 20))
crackers = f'<rect x="-70" y="-130" width="140" height="130" rx="10" fill="#ff9f1c" {O}/>' + "".join(f'<rect x="{x}" y="{y}" width="34" height="34" rx="4" fill="#f6d68a" {O4}/><circle cx="{x+17}" cy="{y+17}" r="3" fill="#c98a4b"/>' for x, y in ((-50, -110), (-6, -110), (-28, -64)))

P = {}
# cover: the bear carries the cool box, the bunny hops alongside
P["cover"] = svg("#e9f7ef", woods() + coolbox(300, 560, .9, False) + friends() + part("bob", bfly(470, 220, 1.3, "#ff9f1c")))
for key, item in (("p3", grapes), ("p4", sandw), ("p5", drinks), ("p6", apples), ("p7", cheese), ("p8", carrots), ("p9", crackers)):
    P[key] = svg("#e9f7ef", woods() + drop(item, 300, 330) + coolbox() + friends())

# p10 we pack a picnic! eating on the rug under the trees
rug = f'<path d="M40 600 L100 430 H500 L560 600 Z" fill="#ff8fb1" {O}/>' + "".join(f'<path d="M{100+i*80} 430 L{40+i*104} 600" stroke="#fff" stroke-width="8" opacity=".6"/>' for i in range(6))
P["p10"] = svg("#e9f7ef", woods() + rug + coolbox(520, 470, .5)
    + f'<g transform="translate(250 520) scale(.5)">{grapes}</g><g transform="translate(330 540) scale(.45)">{sandw}</g><g transform="translate(400 510) scale(.4)">{apples}</g>'
    + A.sitter(140, 560, .55, "bear") + A.rabbit(470, 590, .45, pose="sit") + part("bob", bfly(300, 220, 1.2, "#7c4dff")) + notes(((230, 330, .6),), "#ef4b3c"))

save("we-pack-a-picnic", P)
