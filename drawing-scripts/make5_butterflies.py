"""Welcome Back, Butterflies — new pictures for Picture books 5th.
Zoe loves monarch butterflies.  They fly south in the fall and north in the spring (a little globe with an arrow shows
which way); they need the right plants for their eggs, so Zoe plants seeds in her yard, waters them, watches them
sprout and grow — and the butterflies come back.
Moving parts: wings flap, plants and leaves tilt, leaves drift, eyes blink, stars twinkle."""
from b5lib import *

ZOE = "zoe"
YELLOW = "#ffd23f"

def can(x, y, s=1, c="#2f9be1", pour=True):
    g = (f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 -60 H40 L34 20 H-44 Z" fill="{c}" {O}/><path d="M-30 -60 Q-6 -110 20 -60" fill="none" stroke="{K}" stroke-width="10"/>'
         f'<path d="M36 -30 L100 -70" stroke="{K}" stroke-width="18" stroke-linecap="round"/><path d="M36 -30 L100 -70" stroke="{c}" stroke-width="9" stroke-linecap="round"/><circle cx="104" cy="-72" r="12" fill="{c}" {O4}/></g>')
    if pour:
        g += part("drift", "".join(f'<path d="M{x + 110 * s + k * 10} {y - 60 * s + k * 4} l{14 + k * 4} {50 + k * 8}" stroke="#4fb3e8" stroke-width="5" stroke-linecap="round"/>' for k in range(3)))
    return g

def yard(sky="#cfeaff", gy=420):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + "".join(f'<rect x="{fx}" y="{gy - 130}" width="56" height="140" fill="#c98a4b" {O4}/>' for fx in range(0, 600, 60))
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#7fc35a"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="5"/>')

P = {}
# cover: Zoe reaches up as monarchs flutter round her
P["cover"] = svg("#cfeaff", hills(430, "#9fdc6a", "#7fc35a") + person(ZOE, 300, 590, .5, wave=True)
    + monarch(150, 140, .8, -20) + monarch(470, 110, .9, 15) + monarch(470, 330, .5, 30) + monarch(110, 360, .45, -10, YELLOW) + flower(60, 600, .6) + flower(540, 590, .6, "#ff5fa2"))

# p3 I love butterflies. I love the orange and black ones.  A huge monarch, a yellow one, and Zoe grinning below
P["p3"] = svg("#d8f1ff", f'<rect width="600" height="600" fill="#d8f1ff"/>' + monarch(320, 200, 2.0, -8) + monarch(80, 330, .5, -25, YELLOW) + monarch(510, 480, .55, 20, YELLOW)
    + cut_below(bust(ZOE, 150, 470, .55), 600, "zoe3"))

# p4 In the fall, they fly south. They fly away from me.  Autumn tree dropping leaves; the butterflies fly off; the globe's arrow points down (south)
P["p4"] = svg("#fde9c8", f'<rect width="600" height="600" fill="#fde9c8"/><rect y="450" width="600" height="150" fill="#d9b25a"/><path d="M0 450 H600" stroke="{K}" stroke-width="5"/>'
    + f'<path d="M140 460 V200 M140 300 L60 220 M140 260 L220 170" stroke="#7a5030" stroke-width="22" stroke-linecap="round"/>'
    + part("drift", "".join(f'<path d="M{lx} {ly} q12 -14 24 0 q-12 14 -24 0 Z" fill="{c}" {O4}/>' for lx, ly, c in ((90, 180, "#ef6b2c"), (230, 150, "#ffb627"), (190, 320, "#d9443a"), (60, 360, "#ffb627"))))
    + monarch(400, 120, .5, 140) + monarch(500, 210, .45, 150) + globe(470, 380, 60, "down") + person(ZOE, 270, 590, .4, wave=True))

# p5 In the spring, they fly north. They fly back to me.  Spring meadow, butterflies flying in; the globe's arrow points up (north)
P["p5"] = svg("#d6f6ff", hills(430, "#9fdc6a", "#7fc35a") + "".join(flower(fx, fy, .45, c) for fx, fy, c in ((60, 560, "#ff5fa2"), (180, 590, YELLOW), (520, 580, "#ffffff")))
    + globe(110, 150, 60, "up") + monarch(380, 120, .55, -20) + monarch(500, 230, .5, -10) + monarch(300, 260, .4, 10, YELLOW) + person(ZOE, 360, 590, .42, wave=True))

# p6 They fly back to lay their eggs. They need the right plants for their eggs.  Close on big leaves with tiny eggs; a monarch rests on a leaf
P["p6"] = svg("#e6f8df", f'<rect width="600" height="600" fill="#e6f8df"/>' + milkweed(260, 640, 700, 1.9) + egg_dots([(150, 380), (170, 392), (420, 230), (440, 244), (110, 200)])
    + monarch(470, 450, .9, -30))

# p7 I plant seeds in my yard. I water the seeds.  Zoe waters a fresh soil bed; a seed packet lies beside it
P["p7"] = svg("#dff3ff", yard() + soilbed(420, 560, 300, 70) + f'<g transform="rotate(-10 270 560)"><rect x="240" y="510" width="70" height="90" rx="6" fill="#fff3a8" {O4}/><circle cx="275" cy="545" r="16" fill="#5bbf4a"/></g>'
    + person(ZOE, 140, 590, .45, over=f'<g transform="translate(92 -226)">{can(40, 40, 1.4, pour=False)}</g>')
    + part("drift", "".join(f'<path d="M{330 + k * 18} {420 + k * 10} l{10} {50}" stroke="#4fb3e8" stroke-width="7" stroke-linecap="round"/>' for k in range(4))))

# p8 I watch the seeds sprout.  Low close-up: little sprouts poke out of the soil, Zoe peeks over the edge
P["p8"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + cut_below(bust(ZOE, 300, 420, .8, expr="excited"), 470, "zoe8")
    + f'<rect y="450" width="600" height="150" fill="#8a5a33"/><path d="M0 450 Q150 430 300 450 T600 450" fill="none" stroke="{K}" stroke-width="6"/>'
    + sprouts(100, 470, 1.6) + sprouts(200, 500, 1.0) + sprouts(400, 500, 1.0) + sprouts(500, 470, 1.6))

# p9 I watch the plants grow.  The plants are now tall; Zoe jumps for joy beside them
P["p9"] = svg("#dff3ff", yard() + milkweed(380, 600, 300, .9) + milkweed(500, 600, 340, .9) + sprouts(260, 600, 1.4, True)
    + part("bob", person(ZOE, 120, 560, .42, wave=True)) + stars([(200, 160, .8), (60, 230, .6)]))

# p10 My yard has the right plants now. Welcome back, butterflies!  A tall patch of plants and butterflies everywhere; one lands right in front
P["p10"] = svg("#dff3ff", yard() + milkweed(200, 600, 380, 1.0) + milkweed(320, 600, 420, 1.0) + milkweed(460, 600, 360, 1.0)
    + person(ZOE, 70, 590, .34, wave=True) + monarch(260, 140, .5, -10) + monarch(450, 110, .55, 15) + monarch(140, 250, .4, 5, YELLOW) + monarch(400, 420, 1.0, -20))

save("welcome-back-butterflies", P)
