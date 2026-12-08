"""Shapes in Nature — new pictures for Picture books 2nd.
Circle: a full moon. Square: a crystal cube in a cave. Triangle: a pine tree. Oval: an egg in a nest.
Star: a starfish on the sand. Spiral: an unfurling fern (koru). Heart: a heart-shaped leaf.
A badge in the corner shows the plain shape. Moving parts: the badge twinkles, eyes blink, the fern and leaf sway."""
import common, math
from pb2 import K, svg, save, part, stars, cloud, sun, grass

O = f'stroke="{K}" stroke-width="6"'

SHAPES = {"circle": '<circle r="30"/>', "square": '<rect x="-28" y="-28" width="56" height="56"/>', "triangle": '<path d="M0 -32 L32 26 H-32 Z"/>',
          "oval": '<ellipse rx="22" ry="32"/>', "star": '<path d="M0 -34 L9 -10 L34 -10 L14 6 L22 32 L0 16 L-22 32 L-14 6 L-34 -10 L-9 -10 Z"/>',
          "spiral": '<path d="M0 0 m4 0 a4 4 0 1 1 -8 0 a10 10 0 1 1 20 0 a16 16 0 1 1 -32 0 a22 22 0 1 1 44 0" fill="none"/>',
          "heart": '<path d="M0 28 C-40 0 -30 -30 -12 -30 C-4 -30 0 -22 0 -18 C0 -22 4 -30 12 -30 C30 -30 40 0 0 28 Z"/>'}

def badge(shape):
    return part("twinkle", f'<circle cx="530" cy="80" r="50" fill="#fff" {O}/><g transform="translate(530 80)" fill="#ffd23f" stroke="{K}" stroke-width="5">{SHAPES[shape]}</g>')

def moon(x, y, r):
    return (f'<circle cx="{x}" cy="{y}" r="{r*1.3:.0f}" fill="#fff8c4" opacity=".25"/><circle cx="{x}" cy="{y}" r="{r}" fill="#fff3b0" {O}/>'
            + "".join(f'<circle cx="{x+dx}" cy="{y+dy}" r="{cr}" fill="#efe08a"/>' for dx, dy, cr in ((-40, -30, 22), (30, 20, 30), (-20, 50, 14), (50, -50, 12))))

def pine(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-20" y="-60" width="40" height="70" fill="#8a5a33" {O}/>'
            f'<path d="M0 -380 L170 -50 H-170 Z" fill="#3f8f3a" {O}/><path d="M0 -380 L80 -230 Q0 -200 -80 -230 Z M-120 -140 Q0 -110 120 -140" fill="none" stroke="#2e6b2a" stroke-width="6"/></g>')

def crystal(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-100 -100 L0 -150 L100 -100 V40 L0 90 L-100 40 Z" fill="#ffd27a" {O}/>'
            f'<path d="M-100 -100 L0 -50 L100 -100 M0 -50 V90" fill="none" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-100 -100 L0 -50 V90 L-100 40 Z" fill="#ffe7a8"/><path d="M-100 -100 L0 -50 V90 L-100 40 Z M-100 -100 L0 -150 L100 -100 L0 -50 Z" fill="none" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-70 -70 L-40 -55" stroke="#fff" stroke-width="8"/></g>')

def nest_egg(x, y, s=1):
    straw = "".join(f'<path d="M{-150+i*24} {-10+(i%3)*8} q20 -16 40 4" fill="none" stroke="#a8742f" stroke-width="6"/>' for i in range(13))
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-90" rx="70" ry="96" fill="#cfeaff" {O}/>'
            + "".join(f'<circle cx="{dx}" cy="{dy}" r="7" fill="#7cb3d9"/>' for dx, dy in ((-20, -140), (24, -100), (-30, -60), (10, -40), (30, -150)))
            + f'<path d="M-170 -20 Q-170 70 0 74 Q170 70 170 -20 Z" fill="#d9a352" {O}/>' + straw + '</g>')

def starfish(x, y, s=1):
    pts = " ".join(f'{(150 if i % 2 == 0 else 60)*math.cos(i*math.pi/5 - math.pi/2):.0f},{(150 if i % 2 == 0 else 60)*math.sin(i*math.pi/5 - math.pi/2):.0f}' for i in range(10))
    dots = "".join(f'<circle cx="{r*math.cos(a):.0f}" cy="{r*math.sin(a):.0f}" r="7" fill="#ffd8b0"/>' for a in [i*2*math.pi/5 - math.pi/2 for i in range(5)] for r in (60, 100))
    return (f'<g transform="translate({x} {y}) scale({s}) rotate(10)"><polygon points="{pts}" fill="#ff7a59" stroke="{K}" stroke-width="7" stroke-linejoin="round"/>' + dots
            + part("blink", f'<circle cx="-18" cy="-6" r="8" fill="{K}"/><circle cx="18" cy="-6" r="8" fill="{K}"/>') + f'<path d="M-12 14 Q0 24 12 14" fill="none" stroke="{K}" stroke-width="4"/></g>')

def koru(x, y, s=1):
    d = "M0 300 Q0 120 20 0 Q40 -120 140 -130 Q230 -130 230 -40 Q230 30 160 30 Q110 30 110 -20 Q110 -60 150 -60 Q180 -60 180 -34"
    leaflets = "".join(f'<path d="M{lx} {ly} q-60 -10 -90 20 q50 20 90 -20 Z M{lx} {ly} q60 -10 90 20 q-50 20 -90 -20 Z" fill="#6cc04a" {O}/>' for lx, ly in ((2, 260), (6, 200), (12, 140), (18, 80)))
    return part("tilt", f'<g transform="translate({x} {y}) scale({s})">{leaflets}<path d="{d}" fill="none" stroke="{K}" stroke-width="34" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#8bd46a" stroke-width="22" stroke-linecap="round"/></g>', "50% 100%")

def heart_leaf(x, y, s=1):
    return part("tilt", f'<g transform="translate({x} {y}) scale({s})"><path d="M0 250 V120" stroke="{K}" stroke-width="18"/><path d="M0 250 V120" stroke="#3f8f3a" stroke-width="8"/>'
                f'<path d="M0 120 C-200 -20 -160 -180 -60 -180 C-20 -180 0 -150 0 -120 C0 -150 20 -180 60 -180 C160 -180 200 -20 0 120 Z" fill="#5bbf4a" {O}/>'
                f'<path d="M0 110 V-110 M0 40 L-80 -40 M0 40 L80 -40 M0 -20 L-60 -100 M0 -20 L60 -100" fill="none" stroke="#3f8f3a" stroke-width="6"/></g>', "50% 100%")

def ladybug(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<path d="M{sx*50} {ly} l{sx*36} {ly/4:.0f}" stroke="{K}" stroke-width="8"/>' for sx in (-1, 1) for ly in (-20, 10, 40))
            + f'<circle cx="0" cy="-70" r="34" fill="{K}"/><ellipse cx="0" cy="10" rx="70" ry="80" fill="#ef4b3c" {O}/><path d="M0 -70 V90" stroke="{K}" stroke-width="5"/>'
            + "".join(f'<circle cx="{dx}" cy="{dy}" r="14" fill="{K}"/>' for dx, dy in ((-36, -10), (36, -10), (-30, 40), (30, 40)))
            + part("blink", '<circle cx="-12" cy="-78" r="7" fill="#fff"/><circle cx="12" cy="-78" r="7" fill="#fff"/>') + '</g>')

pages = {}
pages["cover"] = svg("#e9f8e6", '<rect width="600" height="600" fill="#e9f8e6"/>' + heart_leaf(300, 360, 1.1) + ladybug(300, 330, .9)
    + part("twinkle", "".join(f'<g transform="translate({x} {y})" fill="{c}" stroke="{K}" stroke-width="4">{SHAPES[sh]}</g>' for x, y, c, sh in ((80, 90, "#ffd23f", "circle"), (520, 90, "#ff8fb1", "star"), (80, 520, "#7cc7ff", "triangle"), (520, 520, "#b892ff", "square")))))
pages["p3"] = svg("#2c3466", '<rect width="600" height="600" fill="#2c3466"/>' + stars([(80, 90, .8), (200, 60, .6), (480, 520, .7), (100, 400, .6)], "#fff6a8")
    + moon(300, 270, 170) + '<path d="M-10 520 Q150 470 300 520 T610 500 V610 H-10 Z" fill="#3f6b4a" stroke="#2b2118" stroke-width="5"/>' + badge("circle"))
cave = f'<rect width="600" height="600" fill="#5a4a6a"/><path d="M-10 610 V120 Q300 -40 610 120 V610 Z" fill="#7a6a8a"/><path d="M-10 470 Q300 430 610 470 V610 H-10 Z" fill="#8a7a6a" stroke="{K}" stroke-width="5"/>'
pages["p4"] = svg("#5a4a6a", cave + part("twinkle", '<g fill="#fff6a8"><circle cx="190" cy="230" r="6"/><circle cx="420" cy="250" r="5"/><circle cx="330" cy="180" r="4"/></g>') + crystal(300, 420, 1.3) + badge("square"))
pages["p5"] = svg("#dff3ff", '<rect width="600" height="600" fill="#dff3ff"/>' + cloud(120, 90) + grass(500, "#9edc76") + pine(300, 520, 1.15) + badge("triangle"))
pages["p6"] = svg("#e9f8e6", '<rect width="600" height="600" fill="#e9f8e6"/>' + f'<path d="M-10 480 L610 440" stroke="{K}" stroke-width="40"/><path d="M-10 480 L610 440" stroke="#a0683a" stroke-width="28"/>'
    + nest_egg(300, 460, 1.3) + badge("oval"))
pages["p7"] = svg("#dff3ff", '<rect width="600" height="600" fill="#dff3ff"/>' + sun(90, 80, 36) + '<rect x="-10" y="160" width="620" height="90" fill="#5ac8f5"/>'
    + '<path d="M-10 240 Q300 200 610 240 V610 H-10 Z" fill="#f2e2c0" stroke="#2b2118" stroke-width="5"/>' + starfish(300, 420, 1.1)
    + "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="#e6c79a"/>' for x, y in ((80, 520), (520, 560), (480, 300), (110, 330))) + badge("star"))
pages["p8"] = svg("#e6f7ef", '<rect width="600" height="600" fill="#e6f7ef"/>' + grass(540, "#6cc04a") + koru(190, 260, 1.05) + badge("spiral"))
pages["p9"] = svg("#fff0f6", '<rect width="600" height="600" fill="#fff0f6"/>' + grass(540, "#9edc76") + heart_leaf(300, 330, 1.2) + badge("heart"))
# I see shapes: a ladybug with round spots on a heart-shaped leaf, under a pine and a round sun
pages["p10"] = svg("#fff8d6", '<rect width="600" height="600" fill="#fff8d6"/>' + sun(500, 90, 50, face=True) + pine(110, 560, .55) + grass(540, "#9edc76")
    + heart_leaf(330, 370, .9) + ladybug(330, 340, .8) + starfish(520, 560, .3) + stars([(220, 90, 1)], "#ff8fb1"))

save("shapes-in-nature", pages)
