"""The Mitten — new pictures for Picture books 5th.
A Ukrainian folktale: a lost yellow mitten lies in the snow.  A bear, a fox, a rabbit, a blue jay and at last a
tiny ant squeeze in — the mitten swells bigger every page — until KABOOM, out they all tumble.
The mitten is drawn bigger (and wobblier) as each animal climbs in.
Moving parts: eyes blink, snowflakes and stars twinkle, the mitten wobbles (whole-page anim), tails wag."""
from b5lib import *

YEL, BAND = "#ffd84a", "#3f7fd0"

def mitten(x, y, s=1, rot=0, faces="", bulge=0):
    """a knitted yellow mitten with a blue zigzag band lying on its side, cuff on the left; faces = svg peeking from the cuff"""
    b = bulge
    body = (f'M-120 -70 Q-110 {-130 - b * .6:.0f} 0 {-132 - b * .6:.0f} Q{150 + b} {-136 - b * .6:.0f} {210 + b} {-30 - b * .1:.0f} '
            f'Q{226 + b} {40 + b * .3:.0f} {150 + b * .5:.0f} {74 + b * .4:.0f} Q40 {86 + b * .4:.0f} -120 30 Z')
    cid = f"mclip{x}{y}"
    band = (f'<clipPath id="{cid}"><path d="{body}"/></clipPath><g clip-path="url(#{cid})">'
            f'<rect x="-120" y="-400" width="70" height="800" fill="{BAND}"/>'
            f'<path d="M-120 -40 l23 -20 l23 20 l23 -20 l23 20 l23 -20 l23 20 M-120 20 l23 -20 l23 20 l23 -20 l23 20 l23 -20 l23 20" fill="none" stroke="#fff" stroke-width="6"/>'
            + "".join(f'<circle cx="{dx}" cy="{dy}" r="7" fill="#fff"/>' for dx, dy in ((20, -60), (80, -20), (40, 40), (130, 20), (150, -60))) + '</g>')
    thumb = f'<path d="M-10 {-120 - b * .5:.0f} Q-30 {-210 - b * .6:.0f} 30 {-214 - b * .6:.0f} Q70 {-200 - b * .6:.0f} 60 {-128 - b * .6:.0f} Z" fill="{YEL}" {O}/>'
    cuff = f'<ellipse cx="-124" cy="-20" rx="40" ry="66" fill="#ff8a3a" {O}/><ellipse cx="-118" cy="-20" rx="26" ry="48" fill="#3b2a20"/>' + "".join(f'<path d="M-150 {cy} h50" stroke="#e0702a" stroke-width="5"/>' for cy in range(-70, 40, 16))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{thumb}<path d="{body}" fill="{YEL}" {O}/>{band}<path d="{body}" fill="none" {O}/>{cuff}<g transform="translate(-118 -20)">{faces}</g></g>'

def snowfield(sky="#cfe6f7", gy=420):
    flakes_ = part("twinkle", "".join(f'<circle cx="{fx}" cy="{fy}" r="{r}" fill="#fff"/>' for fx, fy, r in ((60, 60, 6), (150, 140, 4), (260, 50, 5), (380, 120, 6), (480, 60, 4), (550, 180, 5), (90, 250, 4), (330, 230, 5))))
    trees = "".join(f'<path d="M{tx} {gy} V{gy - 140} M{tx} {gy - 80} L{tx - 40} {gy - 130} M{tx} {gy - 60} L{tx + 36} {gy - 110} M{tx} {gy - 110} L{tx + 20} {gy - 150}" stroke="#7a5a44" stroke-width="7"/>' for tx in (70, 540))
    return f'<rect width="600" height="600" fill="{sky}"/>' + trees + f'<path d="M-10 {gy} Q300 {gy - 40} 610 {gy} V610 H-10 Z" fill="#ffffff" {O}/>' + flakes_

def head_bear():
    return f'<circle r="34" fill="#8a5a33" {O4}/><circle cx="-24" cy="-26" r="12" fill="#8a5a33" {O4}/><circle cx="24" cy="-26" r="12" fill="#8a5a33" {O4}/><ellipse cx="0" cy="10" rx="16" ry="12" fill="#c48a5a"/><circle cx="0" cy="4" r="5" fill="{K}"/>' + part("blink", f'<circle cx="-12" cy="-8" r="4" fill="{K}"/><circle cx="12" cy="-8" r="4" fill="{K}"/>')

def head_fox():
    return f'<path d="M-26 -14 L-30 -50 L-8 -24 Z M26 -14 L30 -50 L8 -24 Z" fill="#e8742a" {O4}/><path d="M-30 0 Q-30 -30 0 -30 Q30 -30 30 0 L0 30 Z" fill="#e8742a" {O4}/><path d="M-20 4 L0 30 L20 4 Q0 14 -20 4 Z" fill="#fff8ee"/><circle cx="0" cy="26" r="5" fill="{K}"/>' + part("blink", f'<circle cx="-12" cy="-8" r="4" fill="{K}"/><circle cx="12" cy="-8" r="4" fill="{K}"/>')

def head_rabbit():
    return f'<ellipse cx="-12" cy="-50" rx="9" ry="28" fill="#c9c2bb" {O4}/><ellipse cx="12" cy="-50" rx="9" ry="28" fill="#c9c2bb" {O4}/><circle r="28" fill="#c9c2bb" {O4}/><circle cx="0" cy="8" r="5" fill="#ff8fa3"/>' + part("blink", f'<circle cx="-10" cy="-6" r="4" fill="{K}"/><circle cx="10" cy="-6" r="4" fill="{K}"/>')

def head_jay():
    return f'<path d="M-8 -26 L-20 -50 L6 -30 Z" fill="#2f6fd0" {O4}/><circle r="24" fill="#2f6fd0" {O4}/><path d="M16 0 L40 6 L16 12 Z" fill="{K}"/><path d="M-10 10 Q0 20 12 12" fill="none" stroke="#fff" stroke-width="4"/>' + part("blink", f'<circle cx="6" cy="-6" r="4" fill="#fff"/><circle cx="7" cy="-6" r="2" fill="{K}"/>')

def peek(heads):
    """heads arranged in the cuff opening: list of (head svg, dx, dy, scale)"""
    return "".join(f'<g transform="translate({dx} {dy}) scale({s})">{h}</g>' for h, dx, dy, s in heads)

def squish():
    return part("twinkle", f'<path d="M80 200 l-30 -20 M70 240 l-40 0 M520 200 l30 -20 M530 240 l40 0 M300 80 l0 -30 M260 90 l-14 -26 M340 90 l14 -26" stroke="{K}" stroke-width="7"/>')

P = {}
# cover: the striped mitten lies alone in the snowy wood
P["cover"] = svg("#cfe6f7", snowfield() + mitten(320, 470, 1.1))

# p3 The bear was cold. The bear got into the warm mitten.  The bear squeezes in head first
P["p3"] = svg("#d6ecfa", snowfield("#d6ecfa", 430) + mitten(370, 480, .95, faces=peek([(head_bear(), 0, 0, .9)])) + A.sitter(130, 560, .55, "bear"))

# p4 The fox was cold, too. He got into the mitten with the bear.  The fox dives in beside the bear
P["p4"] = svg("#cfe6f7", snowfield() + mitten(400, 480, .95, bulge=10, faces=peek([(head_bear(), 0, -20, .8)])) + fox(140, 560, .6))

# p5 Squish, squash, squeeze. Ah.  Two faces peek out of a bigger, wobbling mitten
P["p5"] = svg("#e2f0fb", snowfield("#e2f0fb", 450) + squish() + mitten(300, 470, 1.05, bulge=20, faces=peek([(head_bear(), 4, -26, .7), (head_fox(), 0, 26, .7)])))

# p6 The rabbit was cold. She got into the warm mitten, too.  The rabbit hops in
P["p6"] = svg("#d6ecfa", snowfield("#d6ecfa") + mitten(370, 480, .95, bulge=25, faces=peek([(head_fox(), 0, 0, .7)])) + A.rabbit(130, 560, .7, "#c9c2bb", "#f2eee8"))

# p7 Squish, squash, squeeze. Ah.  Three faces now, the mitten fatter still
P["p7"] = svg("#e2f0fb", snowfield("#e2f0fb", 450) + squish() + mitten(290, 480, 1.05, -6, bulge=35, faces=peek([(head_bear(), 4, -34, .6), (head_fox(), -6, 10, .6), (head_rabbit(), 6, 44, .5)])))

# p8 The blue jay was cold, too. He got into the mitten after rabbit.  A blue jay flutters to the cuff
P["p8"] = svg("#cfe6f7", snowfield() + mitten(370, 480, .9, bulge=40, faces=peek([(head_rabbit(), 0, 0, .6)])) + part("flap", birdie(140, 300, .8, "#2f6fd0", "#e8f0ff", fly=True)))

# p9 Squish, squash, squeeze. Ah.  Four faces, the stripes stretching
P["p9"] = svg("#e2f0fb", snowfield("#e2f0fb", 450) + squish() + mitten(290, 480, 1.0, 6, bulge=50, faces=peek([(head_bear(), 4, -36, .5), (head_fox(), -8, -2, .5), (head_rabbit(), 6, 30, .45), (head_jay(), -4, 58, .45)])))

# p10 The ant was cold. The ant got into the mitten.  A tiny ant walks up to the bulging cuff (close-up)
P["p10"] = svg("#d6ecfa", f'<rect width="600" height="600" fill="#d6ecfa"/><rect y="430" width="600" height="170" fill="#fff"/><path d="M0 430 H600" stroke="{K}" stroke-width="6"/>'
    + mitten(500, 400, 1.6, bulge=60) + ant(140, 500, 3) + part("twinkle", text(150, 400, "!", 70, "#ef4b3c")))

# p11 Squish, squash, squeeze.  The mitten is stretched as round as a ball, seams popping
P["p11"] = svg("#e2f0fb", snowfield("#e2f0fb", 470) + squish() + mitten(270, 450, 1.0, bulge=90, faces=peek([(head_bear(), 0, -20, .5), (head_jay(), 0, 30, .45)]))
    + part("twinkle", f'<path d="M400 260 l14 -14 l8 16 l14 -14 M440 400 l14 -10 l6 16" fill="none" stroke="{K}" stroke-width="5"/>'))

# p12 KABOOM!  The mitten bursts; bear, fox, rabbit, jay and ant tumble out among yellow scraps
scraps = "".join(f'<path d="M{sx} {sy} l30 -10 l10 26 l-30 10 Z" fill="{c}" {O4} transform="rotate({r} {sx} {sy})"/>' for sx, sy, r, c in ((80, 120, 20, YEL), (480, 90, -30, BAND), (540, 300, 40, YEL), (60, 380, -20, BAND), (300, 60, 10, YEL), (420, 420, 70, YEL)))
P["p12"] = svg("#ffe9a8", snowfield("#ffe9a8", 500) + soundword(300, 290, "KABOOM!", 70, "#fff", burst="#ef4b3c") + scraps
    + f'<g transform="rotate(-20 140 560)">{A.sitter(140, 560, .55, "bear")}</g>' + f'<g transform="rotate(30 470 560)">{fox(470, 560, .55)}</g>'
    + f'<g transform="rotate(-30 520 160)">{A.rabbit(520, 200, .45, "#c9c2bb", "#f2eee8")}</g>' + part("flap", birdie(110, 170, .6, "#2f6fd0", "#e8f0ff", fly=True)) + ant(320, 560, 1.6))

save("the-mitten", P)
