"""No, Lily, Don't! — new pictures for Picture books 5th.
Lily the grey cat (yellow collar, shared with Lily the Cat) is bored in the garden and pounces at everything —
red flowers, a green bug, a yellow butterfly, a grey bird, a brown lizard, a blue pot — while Jack calls
"No, Lily, don't!".  At last he dangles an orange ball for her: "Yes, Lily, play!"
Each page sets the pounce against a different part of the garden and a different colour.
Moving parts: eyes blink, tails wag, the butterfly and bird flap, the ball swings, flowers tilt."""
from b5lib import *

JACK = "jack"

def pounce(x, y, s=.6, up=25, flip=False):
    """Lily mid-leap: the running cat tipped up by `up` degrees"""
    a = -up if not flip else up
    return f'<g transform="rotate({a} {x} {y})">{lily_leap(x, y, s, flip)}</g>'

def garden(bg="#dff7e8", gy=440, gc="#8bd46a"):
    return f'<rect width="600" height="600" fill="{bg}"/><path d="M-10 {gy} Q300 {gy - 24} 610 {gy} V610 H-10 Z" fill="{gc}" {O}/>'

def picket(y, x0=0, x1=600):
    return "".join(f'<path d="M{fx} {y} V{y - 110} L{fx + 18} {y - 130} L{fx + 36} {y - 110} V{y} Z" fill="#fff" {O4}/>' for fx in range(x0, x1, 46)) + f'<path d="M{x0} {y - 70} H{x1}" stroke="{K}" stroke-width="4"/>'

def butterfly(x, y, s=1, c="#ffd23f"):
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("flap", f'<path d="M0 0 Q-50 -60 -40 10 Q-30 40 0 10 Z" fill="{c}" {O4}/>', "100% 50%")
            + part("flapR", f'<path d="M0 0 Q50 -60 40 10 Q30 40 0 10 Z" fill="{c}" {O4}/>', "0% 50%") + f'<path d="M0 -14 V24" stroke="{K}" stroke-width="7"/></g>')

def bug(x, y, s=1, c="#5bbf4a"):
    return beetle(x, y, s, c)

def lizard(x, y, s=1, c="#a0683a"):
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("wag", f'<path d="M-60 0 Q-120 10 -150 -20" fill="none" stroke="{K}" stroke-width="16"/><path d="M-60 0 Q-120 10 -150 -20" fill="none" stroke="{c}" stroke-width="8"/>', "100% 50%")
            + f'<ellipse cx="0" cy="0" rx="70" ry="18" fill="{c}" {O4}/><ellipse cx="74" cy="-4" rx="26" ry="16" fill="{c}" {O4}/>'
            + "".join(f'<path d="M{lx} 10 l-10 20 M{lx} -10 l-10 -20" stroke="{K}" stroke-width="6"/>' for lx in (-30, 34)) + part("blink", f'<circle cx="84" cy="-8" r="4" fill="{K}"/>') + '</g>')

def flowerpot(x, y, s=1, c="#2f9be1", rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-60 -100 H60 L48 0 H-48 Z" fill="{c}" {O}/><rect x="-68" y="-118" width="136" height="24" rx="6" fill="{c}" {O}/>'
            + blob([(-40, -140, 34), (0, -160, 40), (40, -140, 34)], "#5bbf4a", w=5) + '</g>')

def jack(x, y, s=.62, expr="scared", wave="both"):
    return kid(JACK, x, y, s, expr=expr, wave=wave)

P = {}
# cover: Lily leaps at a butterfly while Jack throws up his hands
P["cover"] = svg("#cfeaff", garden("#cfeaff", 460) + butterfly(420, 120, 1.1) + pounce(380, 330, .7, 30) + jack(150, 590, .58))

# p3 Lily the cat was bored.  Lily slumps on the fence post, a plant pot beside her, nothing to do
P["p3"] = svg("#fff4cc", garden("#fff4cc", 470, "#9ccf5a") + picket(520) + lily_curl(300, 410, .7, sleep=False) + flowerpot(500, 410, .55, "#ef6f6c")
    + part("drift", text(380, 200, "...", 80, "#7c4dff")))

# p4 Lily jumped at the red flowers. No, Lily, don't!  Lily pounces into a bed of red flowers
P["p4"] = svg("#e9fbe0", garden("#e9fbe0", 420) + "".join(part("tilt", flower(fx, 500, .9, "#ef3b2c", 120), "50% 100%") for fx in (250, 320, 390, 460, 530))
    + pounce(300, 360, .62, 30) + jack(110, 590, .5))

# p5 Lily jumped at the green bug. No, Lily, don't!  On the stepping stones Lily crouches at a green beetle
P["p5"] = svg("#f2ecdf", garden("#dff3ff", 300, "#9ccf5a") + "".join(f'<ellipse cx="{sx}" cy="{sy}" rx="70" ry="30" fill="#c9d1d9" {O4}/>' for sx, sy in ((100, 480), (260, 540), (430, 500), (540, 570), (180, 380)))
    + lily_side(230, 480, .62, "crouch") + bug(400, 470, .5) + jack(520, 590, .46))

# p6 Lily jumped at the yellow butterfly. No, Lily, don't!  Up on her back legs, paws reaching for the butterfly
P["p6"] = svg("#dff3ff", garden("#dff3ff", 470) + bush(520, 480, 1.0) + pounce(350, 420, .7, 55) + butterfly(440, 110, 1.0) + jack(90, 590, .5))

# p7 Lily jumped at the gray bird. No, Lily, don't!  A grey bird flutters out of reach above the hedge
P["p7"] = svg("#e3f0ff", garden("#e3f0ff", 450, "#8bd46a") + f'<rect x="0" y="300" width="600" height="160" rx="40" fill="#3f9f3a" {O}/>'
    + part("flap", birdie(420, 170, .6, "#9aa3ad", "#e3e8ee", fly=True)) + pounce(260, 330, .68, 40) + jack(520, 590, .5))

# p8 Lily jumped at the brown lizard. No, Lily, don't!  By the path the lizard darts off as Lily lands
P["p8"] = svg("#e9f7ef", garden("#e9f7ef", 400, "#3fbf7f") + f'<path d="M-10 520 Q300 480 610 540 V610 H-10 Z" fill="#c9d1d9" {O}/>'
    + lizard(420, 560, .9) + pounce(220, 470, .62, 10) + jack(140, 380, .36))

# p9 Lily jumped at the blue pot. No, Lily, don't!  The pot tips over as Lily lands on it
P["p9"] = svg("#fde3cf", f'<rect width="600" height="600" fill="#e8c4a0"/><rect y="460" width="600" height="140" fill="#c9a27a"/>'
    + flowerpot(380, 580, .9, "#2f9be1", 20) + pounce(260, 330, .66, -20) + jack(110, 590, .5))

# p10 Lily jumped at the orange ball. Yes, Lily, play!  Jack dangles a ball on a string and Lily bats it, both smiling
ball = part("wag", f'<path d="M392 246 V330" stroke="{K}" stroke-width="4"/><circle cx="392" cy="354" r="26" fill="#ff8a1f" {O}/><path d="M368 350 h48" stroke="#fff" stroke-width="4"/>', "50% 0%")
P["p10"] = svg("#fff7d6", garden("#fff7d6", 470, "#9ccf5a") + person(JACK, 300, 590, .72, wave=True, expr="happy") + ball + lily_sit(390, 590, .62))

save("no-lily-dont", P)
