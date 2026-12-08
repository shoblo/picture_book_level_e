"""What I Want — new pictures for Picture books 4th.
Zoe tries her toys as pets: she hugs, feeds, plays with and teaches her teddy, dreams of a dog, reads to the teddy
and goes for a walk with Mom — what she really wants is a dog to love. The puppy at the end is b4lib.runpup/fluffy.
Moving parts: eyes blink, the thought bubble bobs, Zs drift, the puppy's tail wags."""
from b4lib import *

def zoe(x, y=590, s=.5, expr="happy", **k): return kid("zoe", x, y, s, expr, **k)
def zoeb(x, y, s=.55, expr="happy", **k): return bust("zoe", x, y, s, expr, **k)
def highchair(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 0 L-40 -180 M60 0 L40 -180" stroke="{K}" stroke-width="12"/>'
            f'<rect x="-80" y="-190" width="160" height="20" rx="6" fill="#ff8fb1" {O4}/><rect x="-50" y="-320" width="100" height="140" rx="16" fill="#ff8fb1" {O}/></g>')

P = {}
# cover: Zoe hugs her teddy and dreams of a puppy
P["cover"] = svg("#e8f0ff", room("#e8f0ff", "#c9a77a", 470) + zoeb(220, 360, .55, "lookup") + teddy(250, 490, .45) + thought(430, 170, 240, 170, fluffy(430, 240, .35), (300, 280)))

# p3 I want something to hug.
P["p3"] = svg("#e9f7ef", yard("#e9f7ef", 440) + zoeb(300, 340, .62, "happy", arms=arm("zoe", "M-120 200 Q-60 300 40 300", 46, 300)) + teddy(300, 450, .6))

# p4 I want something to feed.  Teddy in a high chair, a spoon of porridge
P["p4"] = svg("#fff4e0", room("#fff4e0", "#d9a066", 470, window=(400, 60)) + highchair(400, 590, 1.0) + teddy(400, 380, .4) + zoe(180, 590, .5, "smile", wave=True)
    + B3.spoon(300, 300, .8, 40))

# p5 I want something to play with.  A toy horse and blocks on the rug
horse_toy = f'<g transform="translate(430 520) scale(.5)">' + B3.horse(0, 0, 1) + '</g>'
P["p5"] = svg("#f2ecff", room("#f2ecff", "#c9a77a", 470) + rug(300, 540, 260, 46, "#ffb627") + horse_toy + zoeb(250, 330, .5, "lookdown") + block(70, 500, 60, "#2f9be1", "A") + block(140, 520, 50, "#ef4b3c", "B")
    + f'<rect y="560" width="600" height="40" fill="#c9a77a"/>')

# p6 I want something to teach.  Zoe at a little chalkboard, the teddy as her pupil
P["p6"] = svg("#e8f0ff", room("#e8f0ff", "#c9a77a", 470) + board(260, 90, 280, 180, "A B C") + zoe(170, 590, .5, "excited", wave=True) + teddy(470, 500, .45))

# p7 I want something to dream with.  Asleep with a dream of a puppy
P["p7"] = svg("#d9d4ff", room("#d9d4ff", "#b9864e", 500) + f'<rect x="60" y="300" width="480" height="200" rx="40" fill="#5a8fd8" {O}/><rect x="90" y="330" width="170" height="70" rx="30" fill="#fff" {O}/>'
    + zoeb(175, 360, .42, "sleepy") + f'<path d="M50 410 Q300 380 550 410 L560 600 H40 Z" fill="#ffb627" {O}/>' + thought(420, 160, 240, 170, runpup(410, 230, .32), (240, 300)))

# p8 I want something to read to.
P["p8"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 470) + sofa(300, 560, 460, "#3fbf7f", "#2f9f68") + cut_below(zoeb(220, 330, .48, "smile"), 470, "zr")
    + f'<rect x="80" y="440" width="440" height="70" rx="20" fill="#3fbf7f" {O}/>' + teddy(400, 420, .45) + bigbook(260, 420, .45, "#7c4dff"))

# p9 I want something to walk.  Out for a walk with Mom along the path
P["p9"] = svg("#e6f7e0", yard("#e6f7e0", 430) + f'<path d="M-10 520 Q300 480 610 520 V600 H-10 Z" fill="#f2d79a" {O4}/>' + kid("mom", 380, 590, .62, "smile") + zoe(240, 590, .45, "happy"))

# p10 I want something to love. I want a dog!  A puppy licks her cheek
P["p10"] = svg("#ffe9f0", yard("#ffe9f0", 430) + zoeb(230, 330, .6, "excited") + fluffy(430, 560, .75, "#c9a07a", "#ef4b3c") + heart(330, 130, 1.0) + heart(470, 200, .6, "#ff5fa2"))

save("what-i-want", P)
