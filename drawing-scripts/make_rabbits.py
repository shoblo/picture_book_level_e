"""Rabbits — new pictures for Picture books 2nd.
One new cartoon rabbit in four poses (sit, tall, lop, run) and many colours.
Big is shown next to a tiny carrot, small sits in a teacup, white sits in snow, fast leaps.
Moving parts: ears wag, eyes blink, nose twitches (wag), snow and petals twinkle."""
import common, math
from pb2 import K, svg, save, part, stars, cloud, sun, grass, shadow
from animals import rabbit

O = f'stroke="{K}" stroke-width="6"'

def carrot(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-16 -50 L16 -50 L0 60 Z" fill="#ff8a1f" {O}/>'
            f'<path d="M-6 -50 Q-20 -80 -10 -90 M0 -50 V-92 M6 -50 Q20 -80 10 -90" fill="none" stroke="#3f8f3a" stroke-width="8"/></g>')

def teacup(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="190" ry="34" fill="#fff" {O}/>'
            f'<path d="M150 -150 Q240 -140 220 -80 Q200 -40 140 -60" fill="none" stroke="{K}" stroke-width="26"/><path d="M150 -150 Q240 -140 220 -80 Q200 -40 140 -60" fill="none" stroke="#7cc7ff" stroke-width="14"/>'
            f'<path d="M-150 -170 Q-150 -10 0 -10 Q150 -10 150 -170 Z" fill="#7cc7ff" {O}/>'
            + "".join(f'<circle cx="{px}" cy="-90" r="12" fill="#fff"/>' for px in (-90, -30, 30, 90)) + '</g>')

def meadow(sky="#dff3ff", gy=470, c="#9edc76"):
    return f'<rect width="600" height="600" fill="{sky}"/>' + cloud(470, 90) + grass(gy, c)

def flowers(pts, c="#fff"):
    return part("twinkle", "".join(f'<g transform="translate({x} {y})">' + "".join(f'<circle cx="{9*math.cos(a):.0f}" cy="{9*math.sin(a):.0f}" r="8" fill="{c}" stroke="{K}" stroke-width="2.5"/>' for a in [i*2*math.pi/5 for i in range(5)]) + f'<circle r="5" fill="#ffd23f"/></g>' for x, y in pts))

pages = {}
pages["cover"] = svg("#e6f7ef", meadow("#e6f7ef") + flowers([(70, 520), (530, 540), (120, 580), (470, 500)], "#ff8fb1")
    + shadow(220, 560, 100) + rabbit(220, 560, .95) + shadow(400, 560, 80) + rabbit(410, 560, .7, "#fff", "#fff", flip=True))
# big: a big rabbit and a tiny carrot
pages["p3"] = svg("#fff3d6", meadow("#fff3d6", 480) + shadow(290, 570, 160) + rabbit(290, 570, 1.45) + carrot(510, 540, .5, 20))
# small: a tiny rabbit in a teacup
pages["p4"] = svg("#fdf0ff", f'<rect width="600" height="600" fill="#fdf0ff"/><rect x="-10" y="470" width="620" height="140" fill="#e6b77a" stroke="{K}" stroke-width="6"/>'
    + rabbit(300, 380, .55, "#b9c3cf", "#eef2f6") + teacup(300, 480, 1.0) + stars([(110, 120, 1), (490, 130, .9)], "#ff8fb1"))
# black: a black rabbit among white daisies
pages["p5"] = svg("#e9f8e6", meadow("#e9f8e6") + flowers([(70, 500), (160, 560), (460, 520), (540, 570), (100, 450)]) + shadow(300, 560, 120) + rabbit(300, 560, 1.15, "#3a3a3a", "#6a6a6a", "#d98aa2"))
# white: a white rabbit in the snow
snow = part("twinkle", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/>' for x, y, r in ((60, 80, 7), (180, 140, 5), (420, 70, 8), (540, 170, 6), (90, 280, 6), (500, 300, 7), (300, 40, 5))))
pages["p6"] = svg("#bcd6ee", '<rect width="600" height="600" fill="#bcd6ee"/>' + snow + f'<path d="M-10 460 Q300 410 610 460 V610 H-10 Z" fill="#fff" stroke="{K}" stroke-width="5"/>' + rabbit(300, 560, 1.15, "#ffffff", "#f2f2f2"))
# fluffy
pages["p7"] = svg("#fff0f6", meadow("#fff0f6") + shadow(300, 560, 140) + rabbit(300, 560, 1.15, "#f2d6b8", "#fff4e6", fluffy=True))
# tall: stretching up for a leaf
branch = f'<path d="M610 120 Q420 120 330 90" stroke="{K}" stroke-width="22" fill="none"/><path d="M610 120 Q420 120 330 90" stroke="#a0683a" stroke-width="12" fill="none"/><path d="M340 94 q-30 -30 -10 -60 q30 20 10 60 Z" fill="#5bbf4a" {O}/>'
pages["p8"] = svg("#e6f2ff", meadow("#e6f2ff", 490) + branch + shadow(300, 570, 90) + rabbit(300, 570, 1.15, "#a07850", "#e8d2b0", pose="tall"))
# short: a round, low lop-eared rabbit
pages["p9"] = svg("#f3ecff", meadow("#f3ecff", 470) + shadow(300, 570, 140) + rabbit(300, 570, 1.25, "#e0c6a0", "#fff4e0", pose="lop"))
# fast: leaping across the meadow
pages["p10"] = svg("#e8f7e0", meadow("#e8f7e0", 480) + f'<path d="M40 330 h110 M20 380 h120 M60 430 h80" stroke="{K}" stroke-width="7" opacity=".35"/>' + shadow(330, 560, 130) + rabbit(320, 470, 1.05, pose="run"))

save("rabbits", pages)
