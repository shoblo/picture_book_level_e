"""These Shoes — new pictures for Picture books 2nd.
Each page shows a pair of shoes big, on a different floor or path: blue sneakers, red shoes with
straps, wet yellow rain boots, old patched shoes, a girl in her dad's huge shoes, shiny party shoes,
tall boots, and funny frog slippers. Moving parts: sparkles twinkle, drops bob, slipper eyes blink."""
import common, math
from pb2 import K, svg, save, part, stars, cloud, sun, grass
from kids import P, fullkid

O = f'stroke="{K}" stroke-width="6"'
o4 = f'stroke="{K}" stroke-width="4"'

def sneaker(x, y, s=1, c="#2f9be1", flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})"><path d="M-120 0 V-80 Q-110 -130 -50 -130 Q-10 -130 0 -100 L60 -70 Q130 -60 130 -10 V0 Z" fill="{c}" {O}/>'
            f'<path d="M-124 0 H134 V16 H-124 Z" fill="#fff" {O}/><path d="M-60 -110 l20 30 M-40 -116 l20 30 M-20 -110 l20 30" stroke="#fff" stroke-width="6"/>'
            f'<path d="M30 -60 Q60 -40 110 -30" fill="none" stroke="#fff" stroke-width="8"/></g>')

def strap_shoe(x, y, s=1, c="#ef4b3c", flip=False, shine=False):
    f = -1 if flip else 1
    sh = part("twinkle", f'<path d="M-60 -70 q10 -10 30 -8" fill="none" stroke="#fff" stroke-width="8"/><path d="M60 -50 q8 -6 20 -4" fill="none" stroke="#fff" stroke-width="6"/>') if shine else f'<path d="M-60 -60 q10 -8 26 -6" fill="none" stroke="#fff" stroke-width="6" opacity=".6"/>'
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})"><path d="M-120 0 Q-130 -70 -80 -80 Q-20 -40 40 -60 Q120 -70 130 -10 V0 Z" fill="{c}" {O}/>'
            f'<path d="M-40 -56 Q-10 -110 30 -62" fill="none" stroke="{K}" stroke-width="16"/><path d="M-40 -56 Q-10 -110 30 -62" fill="none" stroke="{c}" stroke-width="8"/>'
            f'<circle cx="24" cy="-64" r="8" fill="#ffd23f" {o4}/><path d="M-124 0 H134" stroke="{K}" stroke-width="10"/>' + sh + '</g>')

def boot(x, y, s=1, c="#ffd23f", h=200, flip=False, cowboy=False):
    f = -1 if flip else 1
    deco = (f'<path d="M-40 {-h+60} q20 30 0 60 q-20 30 0 60" fill="none" stroke="#7a4a2e" stroke-width="6"/><path d="M-80 0 L-70 -20 H120 L130 0" fill="#7a4a2e" {o4}/>' if cowboy
            else f'<rect x="-82" y="{-h}" width="104" height="24" rx="8" fill="#fff" {o4}/>')
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})"><path d="M-80 0 V{-h} H20 V-70 Q110 -60 120 -10 V0 Z" fill="{c}" {O}/>' + deco
            + f'<path d="M-84 0 H124 V14 H-84 Z" fill="#555" {o4}/></g>')

def old_shoe(x, y, s=1, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})"><path d="M-120 0 V-80 Q-110 -130 -50 -130 Q-10 -130 0 -100 L60 -70 Q130 -60 130 -10 V0 Z" fill="#9a7a5a" {O}/>'
            f'<rect x="-90" y="-70" width="40" height="34" fill="#c9a36b" {o4}/><path d="M-86 -66 l32 26 M-54 -66 l-32 26" stroke="{K}" stroke-width="2"/>'
            f'<circle cx="80" cy="-30" r="12" fill="#f6d5b8" {o4}/><path d="M-50 -110 q30 10 30 50 M-30 -116 q40 30 10 60" fill="none" stroke="#e8d9b8" stroke-width="5"/>'
            f'<path d="M-124 0 H134 V14 H-124 Z" fill="#7a5a3a" {O}/><path d="M100 14 q10 10 26 0" fill="none" stroke="{K}" stroke-width="4"/></g>')

def frog_slipper(x, y, s=1, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})"><path d="M-120 0 Q-130 -90 -30 -100 Q100 -110 130 -20 V0 Z" fill="#5bbf4a" {O}/>'
            f'<circle cx="60" cy="-100" r="30" fill="#5bbf4a" {O}/><circle cx="110" cy="-80" r="28" fill="#5bbf4a" {O}/>'
            + part("blink", f'<circle cx="60" cy="-104" r="14" fill="#fff" {o4}/><circle cx="62" cy="-104" r="7" fill="{K}"/><circle cx="110" cy="-84" r="13" fill="#fff" {o4}/><circle cx="112" cy="-84" r="6" fill="{K}"/>')
            + f'<path d="M60 -40 Q90 -20 124 -40" fill="none" stroke="{K}" stroke-width="5"/><ellipse cx="40" cy="-50" rx="12" ry="7" fill="#ff8fa3"/>'
            f'<path d="M-124 0 H134 V12 H-124 Z" fill="#3f8f3a" {o4}/></g>')

def floor(c, line="#00000022"):
    return f'<rect width="600" height="600" fill="{c}"/>'

pages = {}
pages["cover"] = svg("#fff3e0", f'<rect width="600" height="600" fill="#fff3e0"/><rect x="40" y="200" width="520" height="20" fill="#a0683a" {O}/><rect x="40" y="420" width="520" height="20" fill="#a0683a" {O}/>'
    + sneaker(170, 200, .6) + strap_shoe(430, 200, .6) + boot(150, 420, .55, "#ffd23f", 200) + frog_slipper(430, 420, .6) + stars([(300, 80, 1), (300, 520, .9)], "#ff8fb1"))
pages["p3"] = svg("#e8f7e0", f'<rect width="600" height="600" fill="#e8f7e0"/>' + cloud(470, 90) + grass(380, "#9edc76") + sneaker(170, 460, .95) + sneaker(410, 520, .95))
pages["p4"] = svg("#fff0f0", f'<rect width="600" height="600" fill="#fff0f0"/><rect x="-10" y="400" width="620" height="210" fill="#e6b77a" {O}/>' + strap_shoe(170, 480, .95) + strap_shoe(420, 530, .95))
wet = part("bob", "".join(f'<path d="M{x} {y} q-10 16 0 22 q10 -6 0 -22 Z" fill="#7cc7ff" stroke="#2f7de1" stroke-width="3"/>' for x, y in ((100, 200), (220, 150), (380, 180), (500, 230), (300, 260))))
pages["p5"] = svg("#c9d6e2", f'<rect width="600" height="600" fill="#c9d6e2"/><rect x="-10" y="420" width="620" height="200" fill="#9aa3ad"/>'
    + f'<ellipse cx="300" cy="520" rx="260" ry="60" fill="#7cc7ff" {O}/>' + wet + boot(200, 520, .9, "#ffd23f", 200) + boot(400, 540, .9, "#ffd23f", 200)
    + part("twinkle", f'<path d="M110 520 q-20 -30 -40 -10 M490 530 q20 -30 40 -10" fill="none" stroke="#fff" stroke-width="6"/>'))
pages["p6"] = svg("#f6ead9", f'<rect width="600" height="600" fill="#f6ead9"/><rect x="-10" y="420" width="620" height="200" fill="#c9a36b" {O}/>' + old_shoe(170, 500, .95) + old_shoe(420, 540, .95)
    + part("bob", f'<g transform="translate(470 330)"><ellipse rx="14" ry="10" fill="{K}"/><ellipse cx="-10" cy="-10" rx="10" ry="6" fill="#cfeaff" stroke="{K}" stroke-width="2"/><ellipse cx="10" cy="-10" rx="10" ry="6" fill="#cfeaff" stroke="{K}" stroke-width="2"/></g>'))
girl = P(style="braids", hair="#2b1a10", shirt="#ff8fb1", bow="#ffd23f")
pages["p7"] = svg("#e9f6ff", f'<rect width="600" height="600" fill="#e9f6ff"/><rect x="-10" y="500" width="620" height="110" fill="#d9b383" {O}/>'
    + fullkid(300, 560, .9, girl, "#c68a5c", ("shirt", "pants"), colors={"shirt": "#ff8fb1", "pants": "#3f6fb5"})
    + sneaker(230, 575, .8, "#5a4a3a") + sneaker(380, 580, .8, "#5a4a3a", flip=False))
pages["p8"] = svg("#2c3466", f'<rect width="600" height="600" fill="#2c3466"/><rect x="-10" y="400" width="620" height="210" fill="#7c4dff" {O}/>'
    + strap_shoe(180, 490, .95, "#141414", shine=True) + strap_shoe(420, 530, .95, "#141414", shine=True) + stars([(80, 90, 1), (300, 60, .8), (520, 100, 1.1), (100, 300, .7), (520, 320, .8)], "#fff6a8"))
pages["p9"] = svg("#fff3d6", f'<rect width="600" height="600" fill="#fff3d6"/>' + sun(510, 80, 36) + grass(470, "#c9d97a") + boot(190, 540, .95, "#a0683a", 300, cowboy=True) + boot(410, 560, .95, "#a0683a", 300, cowboy=True))
pages["p10"] = svg("#e6f7ef", f'<rect width="600" height="600" fill="#e6f7ef"/><rect x="-10" y="420" width="620" height="190" fill="#ffd3e2" {O}/>' + frog_slipper(170, 500, .95) + frog_slipper(420, 540, .95)
    + stars([(90, 100, 1), (510, 120, 1.1)], "#ff8fb1"))

save("these-shoes", pages)
