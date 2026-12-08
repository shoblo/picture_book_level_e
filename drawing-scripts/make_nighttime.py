"""When Is Nighttime? — new pictures for Picture books 4th.
Mia watches from her window with her cat (b4lib.sitcat): the sun sets, the moon rises, stars shine, fireflies blink
and bats fly. Then Dad reads to her, the lamp goes out and she falls asleep.
Moving parts: stars and fireflies twinkle, bats flap and drift, eyes blink, the cat's tail wags, Zs drift."""
import random
from b4lib import *

TUX = [("#ff9f43", "#3d3d3d"), ("#ffe0bd", "#ffffff"), ("#d9782a", "#2b2b2b")]
def cat(x, y, s=.4, **k): return sitcat(x, y, s, TUX, "#ef4b3c", **k)

def window_view(sky, inner=""):
    """the big bedroom window with curtains; inner is the night (or evening) outside"""
    cid = "win"
    return (f'<rect width="600" height="600" fill="#ffe9c9"/><clipPath id="{cid}"><rect x="90" y="60" width="420" height="330"/></clipPath>'
            f'<g clip-path="url(#{cid})"><rect x="90" y="60" width="420" height="330" fill="{sky}"/>{inner}</g>'
            f'<rect x="90" y="60" width="420" height="330" fill="none" {O}/><path d="M300 60 V390" stroke="{K}" stroke-width="8"/>'
            f'<path d="M60 40 Q120 200 80 410 L40 410 V40 Z M540 40 Q480 200 520 410 L560 410 V40 Z" fill="#7cc7ff" {O}/>'
            f'<rect x="60" y="390" width="480" height="30" rx="8" fill="#fff" {O}/><rect y="420" width="600" height="180" fill="#c9a77a"/>')

def hills_dark(c="#2f4a3a"):
    return f'<path d="M90 330 Q200 290 300 320 T510 310 V390 H90 Z" fill="{c}"/>'

def bat(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("flap", f'<path d="M-10 0 Q-40 -30 -70 -10 Q-56 0 -60 14 Q-40 4 -10 10 Z" fill="#3d3550" {O4}/>', "100% 50%")
            + part("flapR", f'<path d="M10 0 Q40 -30 70 -10 Q56 0 60 14 Q40 4 10 10 Z" fill="#3d3550" {O4}/>', "0% 50%")
            + f'<ellipse rx="16" ry="20" fill="#3d3550" {O4}/><path d="M-10 -16 L-14 -30 L-2 -20 Z M10 -16 L14 -30 L2 -20 Z" fill="#3d3550"/><circle cx="-5" cy="-6" r="3" fill="#ffd23f"/><circle cx="5" cy="-6" r="3" fill="#ffd23f"/></g>')

def fireflies(n=12, seed=4):
    r = random.Random(seed)
    return part("twinkle", "".join(f'<circle cx="{r.randint(110, 490)}" cy="{r.randint(150, 360)}" r="8" fill="#fff36b" stroke="#ffb627" stroke-width="3"/>' for _ in range(n)))

def mia_sill(expr="lookup"):
    return cut_below(bust("mia", 210, 380, .42, expr), 405, "ms")

STARS = [(150, 110, .6), (240, 160, .5), (380, 100, .7), (450, 180, .5), (330, 220, .4), (170, 240, .4)]

P = {}
# cover: Mia leans on the sill under a starry sky, the cat beside her
P["cover"] = svg("#ffe9c9", window_view("#2b3a67", stars(STARS) + f'<circle cx="420" cy="140" r="40" fill="#fff3b0" {O4}/>') + mia_sill("happy") + cat(390, 405, .35))

# p3 Nighttime is when the sun sets.
P["p3"] = svg("#ffe9c9", window_view("#ffb37a", f'<circle cx="300" cy="330" r="80" fill="#ff7a3a" {O}/>' + hills_dark("#7a5a3a")) + cat(400, 405, .4))

# p4 Nighttime is when the moon rises.
P["p4"] = svg("#ffe9c9", window_view("#3d4b8a", hills_dark() + moon(380, 200, 50)) + cat(400, 405, .4))

# p5 When the stars shine, it is nighttime.
P["p5"] = svg("#ffe9c9", window_view("#232b5a", stars(STARS) + hills_dark()) + cat(400, 405, .4, flip=True))

# p6 Nighttime is when the fireflies blink.
P["p6"] = svg("#ffe9c9", window_view("#232b5a", hills_dark() + fireflies()) + cat(400, 405, .4))

# p7 It is nighttime when the bats fly.
P["p7"] = svg("#ffe9c9", window_view("#2b2f5a", moon(420, 130, 40) + part("drift", bat(200, 170, .9) + bat(330, 250, .7) + bat(440, 300, .6)) + hills_dark()) + cat(400, 405, .4))

# p8 Nighttime is when Dad reads to me.
P["p8"] = svg("#ffe9c9", room("#ffe9c9", "#c9a77a", 470) + sofa(300, 560, 470, "#7c4dff", "#6239d6") + cut_below(bust("dad", 210, 300, .5, "smile") + bust("mia", 380, 340, .42, "smile"), 470, "rd")
    + f'<rect x="80" y="440" width="440" height="70" rx="20" fill="#7c4dff" {O}/>' + bigbook(300, 410, .45, "#2f9be1") + cat(520, 440, .3))

# p9 The lights go out when it is bedtime.  A hand on the lamp switch, the room going dark
lamp = f'<path d="M470 300 L560 300 L540 230 L490 230 Z" fill="#8a90a8" {O}/><rect x="508" y="300" width="14" height="120" fill="#a0683a" {O4}/><rect x="470" y="420" width="90" height="20" rx="6" fill="#a0683a" {O4}/>'
P["p9"] = svg("#3a4466", f'<rect width="600" height="600" fill="#3a4466"/>' + f'<rect x="40" y="300" width="400" height="200" rx="40" fill="#5a8fd8" {O}/><rect x="70" y="330" width="170" height="70" rx="30" fill="#fff" {O}/>'
    + bust("mia", 160, 360, .4, "smile") + f'<path d="M30 410 Q240 380 450 410 L460 600 H20 Z" fill="#ff8fb1" {O}/>' + lamp + stars([(100, 100, .6), (300, 80, .5)]))

# p10 Nighttime is when I go to sleep.
P["p10"] = svg("#2b3a67", f'<rect width="600" height="600" fill="#2b3a67"/>' + f'<rect x="60" y="300" width="480" height="200" rx="40" fill="#5a8fd8" {O}/><rect x="90" y="330" width="170" height="70" rx="30" fill="#fff" {O}/>'
    + bust("mia", 180, 360, .42, "sleepy") + f'<path d="M50 410 Q300 380 550 410 L560 600 H40 Z" fill="#ff8fb1" {O}/>' + teddy(330, 410, .35) + curlcat(460, 430, .4)
    + zzz(260, 260, .7) + stars([(100, 100, .7), (480, 80, .6), (350, 150, .5)]))

save("when-is-nighttime", P)
