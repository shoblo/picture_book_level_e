"""What Do I Wear? — new pictures for Picture books 4th.
Mia and Mom dress up together: a shoe on a foot, a shirt, a belt, a ring, a watch, a sun hat, a big smile —
and a hug full of love. Close-ups of a foot, a hand and a wrist are drawn new; Mia and Mom are site-4 kids.
Moving parts: eyes blink, sparkles and hearts twinkle and bob, the watch hand spins."""
from b4lib import *

def sunhat(c="#ff8fb1", band="#7c4dff"):
    """a wide sun hat on a head (head centre 0,0, radius 98)"""
    return (f'<ellipse cx="0" cy="-70" rx="160" ry="34" fill="{c}" {O}/><path d="M-80 -74 Q-80 -170 0 -170 Q80 -170 80 -74 Z" fill="{c}" {O}/>'
            f'<path d="M-80 -90 Q0 -110 80 -90 V-74 Q0 -94 -80 -74 Z" fill="{band}" {O4}/>' + part("twinkle", f'<circle cx="60" cy="-96" r="14" fill="#ffd23f" {O4}/>'))

def glow(x, y, r=80):
    return part("twinkle", f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff6b0" opacity=".6"/>') + sparkle([(x - r, y - r * .6, .7), (x + r, y - r * .4, .6), (x + r * .6, y + r * .8, .5)])

def bighand(x, y, s=1, skin=SKINS["dark"], extra=""):
    fingers = "".join(f'<rect x="{fx}" y="{-150-l}" width="40" height="{l+60}" rx="20" fill="{skin}" {O}/>' for fx, l in ((-80, 40), (-36, 70), (8, 60), (52, 30)))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-70" y="-10" width="130" height="200" fill="{skin}" {O}/>' + fingers
            + f'<path d="M-90 -40 Q-150 -90 -130 -130 Q-100 -120 -70 -70 Z" fill="{skin}" {O}/><rect x="-90" y="-110" width="170" height="130" rx="40" fill="{skin}" {O}/>' + extra + '</g>')

P = {}
# cover: Mia and Mom in matching sun hats
P["cover"] = svg("#ffe9f0", f'<rect width="600" height="600" fill="#ffe9f0"/>' + bust("mom", 380, 290, .62, "happy", hat=sunhat("#ff8fb1")) + bust("mia", 200, 360, .52, "excited", hat=sunhat("#7cc7ff", "#ffd23f")) + heart(300, 90, .8))

# p3 A foot wears a shoe.
P["p3"] = svg("#fff4e0", f'<rect width="600" height="600" fill="#fff4e0"/><rect y="470" width="600" height="130" fill="#c9a77a"/>' + glow(300, 470, 110)
    + f'<g transform="translate(300 520)">' + f'<rect x="-40" y="-400" width="80" height="300" fill="{SKINS["dark"]}" {O}/><rect x="-46" y="-130" width="92" height="70" fill="#fff" {O}/>' + sneaker(0, 0, 1.6, "#ef4b3c") + '</g>')

# p4 A chest wears a shirt.  Mia shows off her new shirt with a star
star_ = part("twinkle", f'<path transform="translate(300 520) scale(2.4)" d="M0 -16 L4 -5 L16 -5 L6 2 L10 14 L0 7 L-10 14 L-6 2 L-16 -5 L-4 -5 Z" fill="#ffd23f" stroke="{K}" stroke-width="2"/>')
P["p4"] = svg("#e8f0ff", f'<rect width="600" height="600" fill="#e8f0ff"/>' + bust("mia", 300, 280, .7, "excited") + star_)

# p5 A waist wears a belt.
P["p5"] = svg("#fff0f6", room("#fff0f6", "#c9a77a", 480) + glow(300, 590 - 262 * .7, 70) + kid("mia", 300, 590, .7, "smile", wear=("shirt", "pants", "shoes", "belt"), colors=dict(shirt="#fff", pants="#ff5fa2"))
    + f'<rect x="{300-70*.7:.0f}" y="{590-268*.7:.0f}" width="{140*.7:.0f}" height="{22*.7:.0f}" rx="4" fill="#8a5a33" {O4}/><rect x="{300-14*.7:.0f}" y="{590-272*.7:.0f}" width="{28*.7:.0f}" height="{30*.7:.0f}" rx="4" fill="#ffd23f" {O4}/>')

# p6 A finger wears a ring.
ring = f'<ellipse cx="-16" cy="-120" rx="26" ry="10" fill="none" stroke="#ffd23f" stroke-width="10"/><circle cx="-16" cy="-134" r="12" fill="#ff5fa2" {O4}/>'
P["p6"] = svg("#ffe9f0", f'<rect width="600" height="600" fill="#ffe9f0"/>' + glow(290, 300, 90) + bighand(300, 450, 1.3, extra=ring))

# p7 A wrist wears a watch.
watch = (f'<rect x="-76" y="40" width="142" height="40" fill="#a0683a" {O}/><circle cx="-5" cy="60" r="38" fill="#fff" {O}/>'
         + part("spin", f'<path d="M-5 60 V34" stroke="{K}" stroke-width="5"/>', "50% 100%") + f'<path d="M-5 60 H14" stroke="{K}" stroke-width="5"/>')
P["p7"] = svg("#e9f7ef", f'<rect width="600" height="600" fill="#e9f7ef"/>' + bighand(300, 400, 1.3, extra=watch))

# p8 A head wears a hat.
P["p8"] = svg("#fff4d6", f'<rect width="600" height="600" fill="#fff4d6"/>' + bust("mom", 400, 290, .6, "happy", hat=sunhat("#ff8fb1")) + bust("mia", 190, 350, .55, "smile", hat=sunhat("#7cc7ff", "#ffd23f")))

# p9 A face wears a smile.
P["p9"] = svg("#ffe066", f'<rect width="600" height="600" fill="#ffe066"/>' + bust("mia", 300, 300, .95, "happy") + sparkle([(90, 120, 1.2), (510, 140, 1), (100, 450, .8), (500, 470, .9)]))

# p10 A heart wears love!  Mom hugs Mia, hearts float up
hug = arm("mom", "M120 200 Q60 300 -120 300", -130, 300)
P["p10"] = svg("#ffd6e4", f'<rect width="600" height="600" fill="#ffd6e4"/>' + bust("mom", 360, 280, .62, "happy") + bust("mia", 220, 360, .52, "happy") + f'<g transform="translate(360 280) scale(.62)">{hug}</g>'
    + heart(300, 90, 1.1) + heart(150, 150, .6, "#ff5fa2") + heart(470, 120, .7, "#ef4b3c"))

save("what-do-i-wear", P)
