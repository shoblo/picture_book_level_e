"""Mom and I — new pictures for Picture books 2nd.
A mother animal and her baby on each page: one new sitting-animal drawing (front view, like the
pets critters) in many kinds, plus a swimming dolphin. The baby is the same drawing, smaller.
Moving parts: eyes blink, tails and trunks wag, the baby bobs, the joey peeks, water drifts."""
import common, math
from pb2 import K, svg, save, part, stars, cloud, sun, grass, shadow, hills
from animals import sitter, dolphin

O = f'stroke="{K}" stroke-width="6"'

def bubbles(pts):
    return part("bob", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#fff" stroke-width="4"/>' for x, y, r in pts))

def savanna(sky="#ffe9c2", ground="#e3c46a"):
    tree = (f'<path d="M500 420 V300" stroke="{K}" stroke-width="22"/><path d="M500 420 V300" stroke="#8a5a33" stroke-width="12"/>'
            f'<ellipse cx="500" cy="290" rx="100" ry="34" fill="#6cc04a" {O}/>')
    return f'<rect width="600" height="600" fill="{sky}"/>' + sun(100, 90, 40) + tree + f'<path d="M-10 420 Q300 390 610 420 V610 H-10 Z" fill="{ground}" stroke="{K}" stroke-width="5"/>'

def pair(kind, bg, mom=(230, 560, 1.0), kid=(420, 560, .55)):
    return svg("#fff", bg + shadow(mom[0], mom[1] - 6, 110 * mom[2]) + shadow(kid[0], kid[1] - 4, 110 * kid[2])
               + sitter(*mom, kind) + part("bob", sitter(*kid, kind, baby=True), "50% 100%"))

pages = {}
# cover: lion mum and cub cuddling, with hearts
hearts = part("twinkle", "".join(f'<path transform="translate({x} {y}) scale({s})" d="M0 18 C-30 -4 -26 -28 -10 -28 C-3 -28 0 -22 0 -18 C0 -22 3 -28 10 -28 C26 -28 30 -4 0 18 Z" fill="#ff5fa2" stroke="{K}" stroke-width="3"/>' for x, y, s in ((380, 120, 1.4), (460, 200, 1), (110, 160, 1.1))))
pages["cover"] = svg("#fff", savanna("#ffd9b3") + hearts + sitter(250, 560, 1.0, "lion") + part("bob", sitter(400, 560, .6, "lion", True), "50% 100%"))
pages["p3"] = pair("lion", savanna())
pages["p4"] = pair("elephant", savanna("#dff3ff", "#a8cf6a"), (230, 570, .95), (440, 570, .5))
pages["p5"] = pair("giraffe", savanna("#e6f4ff", "#e3c46a"), (220, 580, .95), (430, 580, .55))
pages["p6"] = pair("zebra", savanna("#fff3d6", "#c9d97a"))
river = f'<rect width="600" height="600" fill="#dff1ff"/>' + hills(330, "#8fbf6a", "#6aa84f") + f'<path d="M-10 420 Q300 400 610 430 V610 H-10 Z" fill="#7cc7ff" stroke="{K}" stroke-width="5"/><path d="M-10 480 Q300 460 610 490 V610 H-10 Z" fill="#b9c3cf" stroke="{K}" stroke-width="5"/>'
pages["p7"] = pair("bear", river)
jungle = (f'<rect width="600" height="600" fill="#e3f7d8"/>' + "".join(f'<path d="M{x} -10 V610" stroke="{K}" stroke-width="40"/><path d="M{x} -10 V610" stroke="#a0683a" stroke-width="28"/>' for x in (60, 540))
          + "".join(f'<ellipse cx="{x}" cy="{y}" rx="80" ry="40" fill="#5bbf4a" {O}/>' for x, y in ((80, 40), (520, 60), (300, 20)))
          + f'<path d="M150 40 Q170 200 140 330" fill="none" stroke="#3f8f3a" stroke-width="10"/><path d="M-10 500 H610 V610 H-10 Z" fill="#8bd46a" stroke="{K}" stroke-width="5"/>')
pages["p8"] = pair("ape", jungle)
# kangaroos: the joey peeks out of mum's pouch
joey = part("peek", sitter(0, 0, .32, "kangaroo", True), "50% 100%")
pages["p9"] = svg("#fff", savanna("#ffe3c9", "#e8b96a") + shadow(300, 560, 130) + sitter(300, 560, 1.05, "kangaroo")
    + f'<g transform="translate(300 485)">{joey}</g>' + f'<path d="M248 465 Q300 500 352 465 Q350 520 300 530 Q250 520 248 465 Z" fill="#ecc9a6" stroke="{K}" stroke-width="6"/>')
sea = (f'<rect width="600" height="600" fill="#3fa9e8"/><rect y="0" width="600" height="80" fill="#7fd0f7"/>'
       + part("drift", "".join(f'<path d="M{x} 80 q25 -16 50 0 t50 0" fill="none" stroke="#fff" stroke-width="5"/>' for x in range(-40, 640, 120)))
       + f'<path d="M-10 540 Q150 500 300 540 T610 530 V610 H-10 Z" fill="#f2e2c0"/>')
pages["p10"] = svg("#3fa9e8", sea + bubbles([(120, 200, 10), (140, 160, 7), (470, 420, 9), (500, 380, 6)]) + dolphin(280, 360, 1.05) + part("bob", dolphin(380, 220, .55, False, "#9cc0de")))

save("mom-and-i", pages)
