"""Space — new pictures for Picture books 4th.
Sam looks up: a blue day sky, then the night sky full of space — stars, the Moon, planets, a comet and a satellite
(cartoon pictures instead of photos). At the end he looks through his telescope: what do you see?
Moving parts: stars twinkle, clouds and the comet drift, the satellite's panels tilt, eyes blink."""
from b4lib import *

def night(bg="#1b2147"):
    import random
    r = random.Random(7)
    dots = "".join(f'<circle cx="{r.randint(5, 595)}" cy="{r.randint(5, 595)}" r="{r.choice((1.5, 2, 2.5))}" fill="#fff"/>' for _ in range(70))
    return f'<rect width="600" height="600" fill="{bg}"/>' + dots

def planet(x, y, r, c, c2=None, ring=None):
    bands = f'<path d="M{x-r} {y-r*.2:.0f} Q{x} {y:.0f} {x+r} {y-r*.2:.0f} M{x-r*.9:.0f} {y+r*.35:.0f} Q{x} {y+r*.55:.0f} {x+r*.9:.0f} {y+r*.35:.0f}" fill="none" stroke="{c2}" stroke-width="{r*.16:.0f}"/>' if c2 else ""
    rg_back = f'<path d="M{x-r*1.7:.0f} {y} A{r*1.7:.0f} {r*.45:.0f} 0 0 1 {x+r*1.7:.0f} {y}" fill="none" stroke="{ring}" stroke-width="{r*.22:.0f}"/>' if ring else ""
    rg_front = f'<path d="M{x-r*1.7:.0f} {y} A{r*1.7:.0f} {r*.45:.0f} 0 0 0 {x+r*1.7:.0f} {y}" fill="none" stroke="{ring}" stroke-width="{r*.22:.0f}"/>' if ring else ""
    cid = f"pl{x}{y}"
    return (rg_back + f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {O}/>' + f'<clipPath id="{cid}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath><g clip-path="url(#{cid})">{bands}</g>'
            + f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" {O}/>' + rg_front)

def bigmoon(x, y, r):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e9e6dc" {O}/>' + "".join(f'<circle cx="{x+dx*r:.0f}" cy="{y+dy*r:.0f}" r="{rr*r:.0f}" fill="#cfcabc" {O4}/>' for dx, dy, rr in ((-.35, -.3, .18), (.3, .1, .24), (-.1, .45, .12), (.35, -.45, .1), (-.5, .2, .1))))

def comet(x, y, s=1):
    return part("drift", f'<g transform="translate({x} {y}) scale({s}) rotate(-30)"><path d="M0 -30 Q-260 -40 -360 0 Q-260 40 0 30 Z" fill="#8fdcff" opacity=".7"/>'
                f'<path d="M0 -16 Q-180 -16 -260 0 Q-180 16 0 16 Z" fill="#fff" opacity=".85"/><circle r="36" fill="#dff4ff" {O}/></g>')

def satellite(x, y, s=1):
    panel = lambda dx: f'<rect x="{dx}" y="-30" width="120" height="60" fill="#2f7de1" {O4}/>' + "".join(f'<path d="M{dx+k*30} -30 V30" stroke="#9cc8f0" stroke-width="3"/>' for k in range(1, 4))
    return (f'<g transform="translate({x} {y}) scale({s}) rotate(-15)">' + part("tilt", panel(-200) + panel(80), "50% 50%")
            + f'<path d="M-80 0 H80" stroke="{K}" stroke-width="8"/><rect x="-50" y="-60" width="100" height="120" rx="14" fill="#c9d1d9" {O}/>'
            + f'<circle cx="0" cy="-90" r="26" fill="#fff" {O4}/><path d="M0 -64 V-60" stroke="{K}" stroke-width="6"/>' + '</g>')

def earthcurve():
    return (f'<path d="M-50 600 Q300 380 650 600 Z" fill="#2f86d0" {O}/>'
            + f'<path d="M60 560 Q120 500 200 520 Q220 560 160 580 Z M330 470 Q400 450 450 490 Q420 520 360 510 Z" fill="#5bbf4a" {O4}/>')

def telescope(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 L-50 120 M0 0 L50 120 M0 0 V120" stroke="{K}" stroke-width="10"/>'
            f'<g transform="rotate(-35)"><rect x="-30" y="-24" width="190" height="48" rx="10" fill="#7c4dff" {O}/><rect x="150" y="-32" width="30" height="64" rx="6" fill="#9b78ff" {O}/></g></g>')

P = {}
# cover: a ringed planet, the Moon and a comet in the starry sky
P["cover"] = svg("#1b2147", night() + stars([(90, 90, 1), (500, 70, .8), (520, 420, .9), (110, 480, .7)]) + planet(330, 330, 120, "#f2a65a", "#d97f3a", "#ffd27a")
    + bigmoon(110, 160, 50) + comet(500, 180, .5))

# p3 In the day, you see the sky.  Blue sky, sun and clouds; Sam looks up from the grass
P["p3"] = svg("#7cc7ff", f'<rect width="600" height="600" fill="#7cc7ff"/>' + sun(450, 120, 60, face=True) + part("drift", cloud(130, 140, 1.1) + cloud(330, 260, .9))
    + f'<path d="M-10 480 Q300 450 610 480 V610 H-10 Z" fill="#8bd46a" {O}/>' + kid("sam", 200, 590, .45, "lookup", wave=True))

# p4 In the night, you can see space.  The same hill at night, the sky full of stars
P["p4"] = svg("#1b2147", night() + stars([(120, 120, 1), (300, 80, .8), (480, 150, 1.1), (210, 250, .7), (420, 300, .8)])
    + f'<path d="M-10 480 Q300 450 610 480 V610 H-10 Z" fill="#2f5a3a" {O}/>' + kid("sam", 200, 590, .45, "lookup", wave=True))

# p5 The stars are in space.  Big twinkling stars
P["p5"] = svg("#141a3a", night("#141a3a") + stars([(100, 120, 2.2), (300, 220, 3.0), (480, 110, 1.8), (170, 400, 1.6), (430, 430, 2.4), (300, 520, 1.2), (540, 290, 1.4)]))

# p6 The Moon is in space.
P["p6"] = svg("#1b2147", night() + bigmoon(300, 300, 200) + stars([(80, 80, .8), (530, 520, .8)]))

# p7 Planets are in space.
P["p7"] = svg("#1b2147", night() + planet(200, 230, 110, "#f2a65a", "#d97f3a", "#ffd27a") + planet(450, 160, 60, "#ef6f4c", "#c9503a")
    + planet(420, 440, 85, "#5b8fe0", "#3d6fc0") + planet(120, 480, 40, "#c9a2e8"))

# p8 Comets are in space.
P["p8"] = svg("#1b2147", night() + comet(430, 220, 1.1) + planet(150, 470, 70, "#5b8fe0", "#3d6fc0") + stars([(90, 90, .8), (530, 480, .8)]))

# p9 Satellites are in space.  A satellite above the curve of the Earth
P["p9"] = svg("#1b2147", night() + earthcurve() + satellite(300, 240, 1.0))

# p10 What do you see in space?  Sam at his telescope, a question mark among the stars
P["p10"] = svg("#1b2147", night() + stars([(400, 120, 1.2), (520, 220, .9)]) + bigmoon(490, 110, 50) + planet(380, 260, 40, "#f2a65a", None, "#ffd27a")
    + f'<path d="M-10 500 Q300 470 610 500 V610 H-10 Z" fill="#2f5a3a" {O}/>' + telescope(290, 420, 1.0) + kid("sam", 160, 590, .45, "lookup")
    + text(220, 200, "?", 100, "#ffd23f", extra=f'stroke="{K}" stroke-width="3"'))

save("space", P)
