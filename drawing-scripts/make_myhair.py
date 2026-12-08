"""My Hair — new pictures for Picture books 2nd.
Seven kids (kids.py) show their hair: curly (new curl cloud), straight, black, blond, braided,
short and extra long. Each stands by a different hair thing (comb, brush, clips, mirror).
Moving parts: eyes blink, the brush and comb wag, sparkles twinkle, hair clips bob."""
import common, math
from pb2 import K, svg, save, part, stars
from kids import P, kid, arm

O = f'stroke="{K}" stroke-width="5"'

def curls_back(x, y, s, c):
    pts = [(-110, -60), (-120, 0), (-110, 60), (-80, -110), (-30, -130), (30, -130), (80, -110), (110, -60), (120, 0), (110, 60), (-90, 100), (90, 100)]
    return f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<circle cx="{px}" cy="{py}" r="42" fill="{c}" {O}/>' for px, py in pts) + '</g>'

def curls_front(c):
    return "".join(f'<circle cx="{px}" cy="{py}" r="24" fill="{c}" {O}/>' for px, py in ((-70, -70), (-34, -90), (4, -96), (42, -90), (76, -66)))

def long_back(x, y, s, c):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-110 -40 Q-120 200 -140 360 H140 Q120 200 110 -40 Z" fill="{c}" {O}/><path d="M-60 100 Q-70 250 -80 350 M60 100 Q70 250 80 350" fill="none" stroke="#5a3418" stroke-width="5"/></g>'

def long_front(c):
    """long locks falling over the shoulders, in front of the body (drawn with the head)"""
    return (f'<path d="M-96 60 Q-150 200 -130 330 H-62 Q-74 200 -60 90 Z M96 60 Q150 200 130 330 H62 Q74 200 60 90 Z" fill="{c}" {O}/>'
            f'<path d="M-100 140 Q-110 220 -100 300 M100 140 Q110 220 100 300" fill="none" stroke="#5a3418" stroke-width="4"/>')

def comb(x, y, rot=0):
    return part("wag", f'<g transform="translate({x} {y}) rotate({rot})"><rect x="-70" y="-14" width="140" height="28" rx="8" fill="#ff8fb1" {O}/>'
                + "".join(f'<path d="M{tx} 14 V44" stroke="{K}" stroke-width="7"/><path d="M{tx} 14 V44" stroke="#ff8fb1" stroke-width="3"/>' for tx in range(-60, 70, 15)) + '</g>', "50% 50%")

def brush(x, y, rot=0):
    return part("wag", f'<g transform="translate({x} {y}) rotate({rot})"><rect x="-14" y="0" width="28" height="110" rx="12" fill="#7c4dff" {O}/>'
                f'<ellipse cx="0" cy="-30" rx="48" ry="40" fill="#b892ff" {O}/>' + "".join(f'<circle cx="{bx}" cy="{by}" r="4" fill="{K}"/>' for bx in (-24, -8, 8, 24) for by in (-44, -28, -12)) + '</g>', "50% 100%")

def clip(x, y, c="#ffd23f"):
    return part("bob", f'<g transform="translate({x} {y})"><path d="M-26 -10 L0 0 L-26 10 Z M26 -10 L0 0 L26 10 Z" fill="{c}" {O}/><circle r="7" fill="{c}" {O}/></g>')

def bg(c, dots="#ffffff"):
    return f'<rect width="600" height="600" fill="{c}"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="10" fill="{dots}" opacity=".6"/>' for x in range(40, 600, 110) for y in range(40, 300, 110))

CURLY = P(style="short", hair="#3b2414", shirt="#ff5fa2")
STRAIGHT = P(style="long", hair="#d9541c", shirt="#3fbf7f")
BLACK = P(style="long", hair="#141414", shirt="#ffd23f")
BLOND = P(style="messy", hair="#f2cf5b", shirt="#2f9be1")
BRAID = P(style="braids", hair="#6b3a1e", shirt="#7c4dff", bow="#ff5fa2")
SHORT = P(style="short", hair="#2b2118", shirt="#ff9f1c")
LONG = P(style="long", hair="#8a5a33", shirt="#2fb5a8")

pages = {}
# cover: four friends, four kinds of hair
pages["cover"] = svg("#fff3c9", bg("#fff3c9", "#ffd98a") + curls_back(150, 260, .6, "#3b2414") + kid(CURLY, "#8d5a3b", "happy", 150, 260, .6, hat=curls_front("#3b2414"))
    + kid(BLOND, "#f6d5b8", "happy", 440, 250, .6) + kid(BRAID, "#e0ac7e", "happy", 170, 520, .55) + long_back(430, 500, .55, "#8a5a33") + kid(LONG, "#f3cfa8", "happy", 430, 500, .55, over=long_front("#8a5a33")))

pages["p3"] = svg("#e6f7ef", bg("#e6f7ef") + curls_back(300, 300, 1.0, "#3b2414") + kid(CURLY, "#8d5a3b", "happy", 300, 300, 1.0, hat=curls_front("#3b2414") + "".join(f'<g transform="translate({cx} {cy})">' + clip(0, 0, "#ffd23f") + '</g>' for cx, cy in ((-100, -60), (100, -60))))
    + stars([(70, 90, 1), (530, 100, 1.1)], "#ff5fa2"))
pages["p4"] = svg("#fff0e6", bg("#fff0e6") + kid(STRAIGHT, "#f3cfa8", "happy", 280, 300, 1.0, arms=arm("M150 230 Q220 150 200 40", "#3fbf7f", 198, 30, "#f3cfa8")) + brush(478, 232, 10) + stars([(80, 90, 1)], "#ff9f1c"))
pages["p5"] = svg("#f3ecff", bg("#f3ecff") + kid(BLACK, "#f3cfa8", "happy", 300, 300, 1.0, hat='<g transform="translate(70 -60)">' + "".join(f'<circle cx="{10*math.cos(a):.0f}" cy="{10*math.sin(a):.0f}" r="12" fill="#ff8fb1" {O}/>' for a in [i*2*math.pi/5 for i in range(5)]) + f'<circle r="8" fill="#ffd23f" {O}/></g>')
    + comb(110, 480, -20) + stars([(520, 100, 1.1)], "#b892ff"))
freckles = "".join(f'<circle cx="{fx}" cy="{fy}" r="3.5" fill="#c97a4a"/>' for fx, fy in ((-62, 20), (-50, 30), (-70, 34), (62, 20), (50, 30), (70, 34)))
pages["p6"] = svg("#e9f6ff", bg("#e9f6ff") + kid(BLOND, "#f6d5b8", "happy", 300, 300, 1.0, hat=freckles) + stars([(80, 100, 1.2), (520, 90, 1.1), (100, 300, .8)], "#ffd23f"))
pages["p7"] = svg("#fdf0ff", bg("#fdf0ff") + kid(BRAID, "#e0ac7e", "happy", 300, 300, 1.0) + comb(500, 470, 15) + stars([(80, 100, 1)], "#7c4dff"))
pages["p8"] = svg("#fff6dc", bg("#fff6dc") + kid(SHORT, "#c68a5c", "happy", 300, 300, 1.0, arms=arm("M150 230 Q220 150 190 40", "#ff9f1c", 186, 30, "#c68a5c")) + comb(470, 310, -40))
pages["p9"] = svg("#e6f4ff", bg("#e6f4ff") + long_back(300, 290, 1.0, "#8a5a33") + kid(LONG, "#f3cfa8", "happy", 300, 290, 1.0, over=long_front("#8a5a33"), hat=f'<path d="M-96 -40 Q0 -120 96 -40" fill="none" stroke="{K}" stroke-width="18"/><path d="M-96 -40 Q0 -120 96 -40" fill="none" stroke="#ffd23f" stroke-width="10"/>')
    + stars([(70, 90, 1), (530, 90, 1)], "#2fb5a8"))
# What is your hair like? an empty mirror for the reader, friends around it
mirror = (f'<ellipse cx="300" cy="280" rx="170" ry="210" fill="#ffb3d1" stroke="{K}" stroke-width="8"/><ellipse cx="300" cy="280" rx="146" ry="186" fill="#e9f8ff" {O}/>'
          f'<path d="M210 170 Q220 120 270 110" fill="none" stroke="#fff" stroke-width="14"/>'
          + part("bob", f'<text x="300" y="340" text-anchor="middle" font-family="Fredoka,Arial,sans-serif" font-weight="700" font-size="170" fill="#7cc7ff" stroke="{K}" stroke-width="5">?</text>')
          + f'<rect x="280" y="488" width="40" height="70" fill="#ff8fb1" {O}/>')
heads = (curls_back(80, 140, .4, "#3b2414") + kid(CURLY, "#8d5a3b", "happy", 80, 140, .4, body=False, hat=curls_front("#3b2414"))
         + kid(BLOND, "#f6d5b8", "happy", 520, 140, .4, body=False) + kid(BRAID, "#e0ac7e", "happy", 80, 450, .4, body=False)
         + kid(SHORT, "#c68a5c", "happy", 520, 450, .4, body=False))
pages["p10"] = svg("#fff8d6", bg("#fff8d6", "#ffe680") + mirror + heads)

save("my-hair", pages)
