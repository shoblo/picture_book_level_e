"""Hot and Cold — new pictures for Picture books 2nd.
Hot pages are warm orange/yellow, cold pages icy blue. Kids from kids.py, sun from common.py.
Moving parts: steam rises (bob), snowflakes twinkle, sweat drops bob, the thermometer face blinks."""
import common, math
from pb2 import K, svg, save, part, stars, cloud, sun
from kids import P, kid, arm
import make_family as mf

def flakes(pts, c="#fff"):
    return part("twinkle", "".join(f'<g transform="translate({x} {y}) scale({s})" stroke="{c}" stroke-width="5"><path d="M0 -14 V14 M-12 -7 L12 7 M-12 7 L12 -7"/></g>' for x, y, s in pts))

def steam(x, y, n=3, gap=34):
    return part("bob", "".join(f'<path d="M{x+i*gap} {y} q-16 -24 0 -48 q16 -24 0 -48" fill="none" stroke="#fff" stroke-width="10" opacity=".9"/>' for i in range(n)))

def thermo(x, y, s=1, mood="smile"):
    face = (part("blink", f'<circle cx="-12" cy="-40" r="6" fill="{K}"/><circle cx="12" cy="-40" r="6" fill="{K}"/>')
            + f'<path d="M-12 -22 Q0 -12 12 -22" fill="none" stroke="{K}" stroke-width="4"/>')
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-36" y="-240" width="72" height="250" rx="36" fill="#fff" stroke="{K}" stroke-width="6"/>'
            f'<rect x="-14" y="-200" width="28" height="200" rx="14" fill="#ef4b3c"/><circle cx="0" cy="40" r="52" fill="#ef4b3c" stroke="{K}" stroke-width="6"/>'
            + "".join(f'<path d="M14 {-200+i*30} h14" stroke="{K}" stroke-width="4"/>' for i in range(6)) + f'<g transform="translate(0 70)">{face}</g></g>')

def cactus(x, y, s=1):
    c = "#5bbf4a"
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-26 0 V-200 Q-26 -230 0 -230 Q26 -230 26 -200 V0 Z" fill="{c}" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-26 -90 H-60 Q-80 -90 -80 -110 V-150" fill="none" stroke="{K}" stroke-width="36"/><path d="M-26 -90 H-60 Q-80 -90 -80 -110 V-150" fill="none" stroke="{c}" stroke-width="24"/>'
            f'<path d="M26 -120 H56 Q74 -120 74 -140 V-170" fill="none" stroke="{K}" stroke-width="36"/><path d="M26 -120 H56 Q74 -120 74 -140 V-170" fill="none" stroke="{c}" stroke-width="24"/>'
            f'<circle cx="0" cy="-236" r="12" fill="#ff5fa2" stroke="{K}" stroke-width="4"/></g>')

def penguin(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-80" rx="60" ry="82" fill="#2b3340" stroke="{K}" stroke-width="6"/><ellipse cx="0" cy="-66" rx="40" ry="62" fill="#fff"/>'
            + part("flap", f'<path d="M-56 -100 Q-90 -60 -70 -30 Q-56 -60 -56 -100 Z" fill="#2b3340" stroke="{K}" stroke-width="5"/>', "100% 0%")
            + part("flapR", f'<path d="M56 -100 Q90 -60 70 -30 Q56 -60 56 -100 Z" fill="#2b3340" stroke="{K}" stroke-width="5"/>', "0% 0%")
            + part("blink", f'<circle cx="-16" cy="-118" r="7" fill="{K}"/><circle cx="16" cy="-118" r="7" fill="{K}"/>')
            + f'<path d="M-12 -104 L12 -104 L0 -90 Z" fill="#ff9f1c" stroke="{K}" stroke-width="3"/><path d="M-26 0 h22 M4 0 h22" stroke="#ff9f1c" stroke-width="10"/></g>')

def igloo(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-130 0 A130 130 0 0 1 130 0 Z" fill="#eef6ff" stroke="{K}" stroke-width="6"/>'
            + "".join(f'<path d="M{-130+i*6} {-i*36} H{130-i*6}" stroke="#bcd3e6" stroke-width="4"/>' for i in range(1, 4))
            + f'<path d="M-40 0 V-40 A40 40 0 0 1 40 -40 V0 Z" fill="#5a7fa6" stroke="{K}" stroke-width="6"/></g>')

def lizard(x, y, s=1):
    return part("wag", f'<g transform="translate({x} {y}) scale({s})"><path d="M-80 0 Q-140 10 -160 -10" fill="none" stroke="{K}" stroke-width="20"/><path d="M-80 0 Q-140 10 -160 -10" fill="none" stroke="#3fbf7f" stroke-width="10"/>'
                f'<ellipse cx="0" cy="-4" rx="90" ry="26" fill="#3fbf7f" stroke="{K}" stroke-width="5"/><circle cx="76" cy="-16" r="24" fill="#3fbf7f" stroke="{K}" stroke-width="5"/>'
                f'<circle cx="84" cy="-22" r="5" fill="{K}"/><path d="M-50 18 l-10 16 M40 18 l10 16" stroke="{K}" stroke-width="7"/></g>', "100% 50%")

def soup(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-150 -40 Q-150 70 0 70 Q150 70 150 -40 Z" fill="#ef6f6f" stroke="{K}" stroke-width="6"/>'
            f'<ellipse cx="0" cy="-40" rx="150" ry="34" fill="#ffb347" stroke="{K}" stroke-width="6"/>'
            + "".join(f'<circle cx="{cx}" cy="{cy}" r="10" fill="{c}" stroke="{K}" stroke-width="3"/>' for cx, cy, c in ((-60, -44, "#3fbf7f"), (10, -36, "#ff7a1a"), (60, -46, "#3fbf7f"), (-20, -52, "#ffd23f")))
            + f'<path d="M80 -60 L170 -150" stroke="{K}" stroke-width="18"/><path d="M80 -60 L170 -150" stroke="#c9d1d9" stroke-width="8"/></g>')

def icepop(x, y, s=1, c="#ff5fa2", c2="#ffd23f"):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-14" y="0" width="28" height="90" rx="10" fill="#e6c79a" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-60 10 V-150 Q-60 -200 0 -200 Q60 -200 60 -150 V10 Z" fill="{c}" stroke="{K}" stroke-width="6"/><path d="M-60 -70 H60 V10 H-60 Z" fill="{c2}" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-36 -150 Q-34 -176 -14 -182" fill="none" stroke="#fff" stroke-width="8" opacity=".7"/>'
            + part("blink", f'<circle cx="-18" cy="-110" r="7" fill="{K}"/><circle cx="18" cy="-110" r="7" fill="{K}"/>') + f'<path d="M-14 -92 Q0 -80 14 -92" fill="none" stroke="{K}" stroke-width="4"/></g>')

def icecube(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-40" y="-40" width="80" height="80" rx="16" fill="#cfeeff" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-26 -24 h20" stroke="#fff" stroke-width="7"/></g>')

pages = {}
# cover: hot half and cold half, a thermometer friend in the middle
pages["cover"] = svg("#ffe0a3", '<rect x="300" y="0" width="300" height="600" fill="#cfeaff"/>' + sun(140, 120, 50, face=True)
    + '<path d="M0 470 Q150 440 300 470 V600 H0 Z" fill="#f2c26b"/><path d="M300 470 Q450 440 600 470 V600 H300 Z" fill="#fff" stroke="#2b2118" stroke-width="5"/>'
    + cactus(110, 520, .8) + penguin(490, 530, .9) + flakes([(380, 90, 1.2), (520, 150, 1), (430, 250, .8)], "#7cc7ff") + thermo(300, 430, 1.05))

# p3 things can be hot or cold: a steaming mug and a frosty ice pop, friends
mug = (f'<path d="M80 300 H260 V460 Q260 520 200 520 H140 Q80 520 80 460 Z" fill="#ef4b3c" stroke="{K}" stroke-width="6"/><path d="M260 340 Q320 340 320 400 Q320 450 260 450" fill="none" stroke="{K}" stroke-width="18"/>'
       f'<ellipse cx="170" cy="300" rx="90" ry="20" fill="#7a4a2e" stroke="{K}" stroke-width="6"/>' + part("blink", f'<circle cx="145" cy="390" r="8" fill="{K}"/><circle cx="195" cy="390" r="8" fill="{K}"/>')
       + f'<path d="M150 418 Q170 434 190 418" fill="none" stroke="{K}" stroke-width="5"/>')
pages["p3"] = svg("#fff3e0", '<rect x="300" y="0" width="300" height="600" fill="#e3f3ff"/>' + steam(130, 270) + mug + icepop(450, 400, 1.2, "#7cc7ff", "#b892ff")
    + flakes([(380, 120, 1), (540, 90, .8), (560, 300, .9)], "#7cc7ff"))

# p4 a place can be hot: desert with a sweating sun, cactus and lizard
pages["p4"] = svg("#ffe7a8", sun(470, 120, 70, face=True) + part("bob", '<path d="M405 160 q-8 16 0 22 q8 -6 0 -22 Z" fill="#7cc7ff" stroke="#2f7de1" stroke-width="3"/>')
    + '<path d="M-10 380 Q200 330 400 380 T610 360 V610 H-10 Z" fill="#f2c26b" stroke="#2b2118" stroke-width="5"/><path d="M-10 470 Q300 430 610 480 V610 H-10 Z" fill="#e8a94a" stroke="#2b2118" stroke-width="5"/>'
    + cactus(150, 470, 1.1) + lizard(420, 540, .8))

# p5 a place can be cold: snow, an igloo and penguins
pages["p5"] = svg("#cfe6ff", flakes([(80, 80, 1), (200, 150, .8), (330, 70, 1.1), (470, 140, .9), (560, 60, .7)])
    + '<path d="M-10 400 Q300 360 610 410 V610 H-10 Z" fill="#fff" stroke="#2b2118" stroke-width="5"/>' + igloo(420, 430, 1) + penguin(180, 540, 1.2) + penguin(300, 560, .8))

# p6 food can be hot: a steaming bowl of soup
pages["p6"] = svg("#ffe6d6", '<rect x="-10" y="430" width="620" height="180" fill="#c98a4b" stroke="#2b2118" stroke-width="6"/>' + steam(230, 280, 3, 60) + soup(300, 410, 1.2))

# p7 food can be cold: ice pops and ice cubes
pages["p7"] = svg("#e3f3ff", flakes([(90, 90, 1), (520, 80, 1.1), (80, 380, .8)], "#7cc7ff") + icepop(220, 330, 1.25) + icepop(400, 360, 1.05, "#3fbf7f", "#ffd23f")
    + icecube(110, 520, .9) + icecube(500, 530, .8) + icecube(300, 540, .7))

# p8 people can be hot: a girl with a fan, sweating in the sun
girl = P(style="long", hair="#c0601e", shirt="#ffd23f")
fan = part("wag", f'<g transform="translate(200 120)"><path d="M0 0 L-80 -110 A136 136 0 0 1 80 -110 Z" fill="#ff8fb1" stroke="{K}" stroke-width="5"/>'
           + "".join(f'<path d="M0 0 L{136*math.cos(a):.0f} {136*math.sin(a):.0f}" stroke="{K}" stroke-width="3"/>' for a in [math.radians(d) for d in (-126, -108, -90, -72, -54)]) + '</g>', "50% 100%")
sweat = part("bob", '<g fill="#7cc7ff" stroke="#2f7de1" stroke-width="3"><path d="M-80 -70 q-12 20 0 28 q12 -8 0 -28 Z"/><path d="M90 -40 q-12 20 0 28 q12 -8 0 -28 Z"/></g>')
pages["p8"] = svg("#ffe0b3", sun(90, 90, 50, face=True) + kid(girl, "#f3cfa8", "happy", 300, 320, 1.05,
    over=sweat + arm("M150 230 Q210 200 196 130", girl["shirt"], 196, 124, "#f3cfa8") + fan))

# p9 people can be cold: a boy in a hat and scarf, shivering in the snow
boy = P(style="short", hair="#2b2118", shirt="#2f7de1")
hat = (f'<g transform="translate(0 -26)"><path d="M-104 -20 Q-110 -130 0 -132 Q110 -130 104 -20 Z" fill="#ef4b3c" stroke="{K}" stroke-width="5"/><rect x="-110" y="-34" width="220" height="34" rx="14" fill="#fff" stroke="{K}" stroke-width="5"/>'
       f'<circle cx="0" cy="-140" r="24" fill="#fff" stroke="{K}" stroke-width="5"/></g>')
scarf = f'<path d="M-90 80 Q0 130 90 80 L96 120 Q0 170 -96 120 Z" fill="#3fbf7f" stroke="{K}" stroke-width="5"/><path d="M40 120 L50 230 H96 L80 116 Z" fill="#3fbf7f" stroke="{K}" stroke-width="5"/>'
mf.SKIN = "#c68a5c"
hug = mf.sleeve("M-150 230 Q-40 300 60 240", "#2f7de1") + mf.sleeve("M150 230 Q40 300 -60 240", "#2f7de1") + mf.hand(64, 240) + mf.hand(-64, 240)
pages["p9"] = svg("#d6ebff", flakes([(70, 90, 1.2), (180, 220, .8), (480, 80, 1), (540, 230, .9), (300, 50, .7), (90, 400, .9), (520, 420, 1)])
    + kid(boy, "#c68a5c", "scared", 300, 330, 1.05, hat=hat, over=scarf + hug))

# p10 things can be hot or cold: a seesaw with hot things on one side, cold things on the other
seesaw = part("tilt", f'<path d="M60 420 L540 420" stroke="{K}" stroke-width="30"/><path d="M60 420 L540 420" stroke="#ffb347" stroke-width="18"/>'
              + soup(150, 360, .45) + steam(120, 320, 2, 40) + f'<g transform="translate(220 400) scale(.4)">{sun(0, -120, 60, face=True)}</g>'
              + icepop(380, 360, .5, "#7cc7ff", "#b892ff") + penguin(470, 405, .5), "50% 50%")
pages["p10"] = svg("#f4ecff", '<rect x="0" y="0" width="300" height="600" fill="#fff0dc"/><rect x="300" y="0" width="300" height="600" fill="#e3f3ff"/>'
    + '<path d="M300 430 L240 540 H360 Z" fill="#7c4dff" stroke="#2b2118" stroke-width="6"/><rect x="-10" y="540" width="620" height="70" fill="#9edc76" stroke="#2b2118" stroke-width="5"/>'
    + seesaw + flakes([(450, 120, 1), (540, 200, .8)], "#7cc7ff") + stars([(100, 120, 1), (180, 200, .8)], "#ff9f1c"))

save("hot-and-cold", pages)
