"""You Can Go — new pictures for Picture books 3rd.
A bouncy white puppy with brown patches shows all the ways to go: leaping over a stream, wriggling
under a fallen log, running around a rose bush, splashing through a puddle, dashing forward past a
squirrel, stepping backward away from an ant hill, trotting across a little bridge, and at the end
running along with his boy.
Moving parts: the puppy hops and wags, water ripples, arrows pulse, leaves drift, the frog bobs."""
import common, math, re
from b3lib import *
import kids as KD

old = borrow("make_pond.py", ["frog"])

def pup(x, y, s=1, rot=0, flip=False, head_dy=0, air=False):
    g = sniffer(0, 0, s, flip, c="#ffffff", patch="#8a6a4a", head_dy=head_dy)
    if air:   # leaping: no shadow under the feet
        g = re.sub(r'<ellipse [^>]*opacity="\.15"/>', "", g, count=1)
    return f'<g transform="translate({x} {y}) rotate({rot})">{g}</g>'

def arrow(x, y, s=1, rot=0, c="#3fbf7f"):
    return part("pulse", f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-80 -20 H20 V-50 L80 0 L20 50 V20 H-80 Z" fill="{c}" {O}/></g>', "50% 50%")

def yard(bg="#dff3ff", gy=440, g="#5bbf4a"):
    return (f'<rect width="600" height="600" fill="{bg}"/>' + cloud(110, 70, .7)
            + f'<path d="M-10 {gy} Q300 {gy-30} 610 {gy} V610 H-10 Z" fill="{g}" {O}/>'
            + part("sway", "".join(f'<path d="M{gx} 600 l-8 -34 M{gx} 600 l0 -40 M{gx} 600 l8 -34" stroke="#2f8f2a" stroke-width="6" stroke-linecap="round"/>' for gx in (30, 570))))

def leaves(pts):
    return part("drift", "".join(f'<ellipse cx="{lx}" cy="{ly}" rx="16" ry="9" transform="rotate({r} {lx} {ly})" fill="{c}" {O4}/>' for lx, ly, r, c in pts))

def squirrel(x, y, s=1):
    c = "#c9702a"
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("wag", f'<path d="M-30 -20 Q-110 -40 -90 -140 Q-60 -170 -40 -130 Q-60 -80 -10 -50 Z" fill="{c}" {O}/>', "100% 100%")
            + f'<ellipse cx="0" cy="-40" rx="40" ry="44" fill="{c}" {O}/><ellipse cx="10" cy="-30" rx="22" ry="28" fill="#f6d7b0"/>'
            + f'<circle cx="20" cy="-100" r="32" fill="{c}" {O}/><path d="M6 -128 l-6 -22 l18 12 Z" fill="{c}" {O4}/><circle cx="48" cy="-96" r="6" fill="{K}"/>'
            + part("blink", f'<circle cx="28" cy="-108" r="6" fill="{K}"/>') + f'<circle cx="34" cy="-56" r="12" fill="#8a5a33" {O4}/></g>')

P = {}
# cover: the puppy bounds along a path between signposts with arrows
P["cover"] = svg("#dff3ff", yard() + sun(510, 80, 34) + f'<path d="M180 610 Q260 520 300 430 Q340 520 420 610 Z" fill="#f2d29b"/>'
    + f'<rect x="80" y="260" width="16" height="200" fill="#8a5a33" {O4}/>' + arrow(88, 270, .6, 0, "#ffd23f") + arrow(88, 350, .6, 180, "#ff5fa2")
    + part("hop", pup(320, 560, .95, -6)) + leaves(((480, 220, 20, "#7bd36a"), (420, 160, -30, "#ff9f1c"))))

# p3 you can go over: leaping over the stream
P["p3"] = svg("#dff3ff", yard(gy=430) + f'<path d="M-10 470 Q300 440 610 500 V560 Q300 500 -10 540 Z" fill="#5ac8f5" {O}/>'
    + rock(160, 520, .6, "#e8b77a") + rock(470, 540, .5, "#e8b77a") + part("twinkle", f'<path d="M100 500 q16 -8 32 0 M380 512 q16 -8 32 0" fill="none" stroke="#fff" stroke-width="5"/>')
    + part("hop", pup(300, 360, .9, -14, air=True)) + f'<ellipse cx="300" cy="505" rx="120" ry="14" fill="{K}" opacity=".12"/>' + lines(160, 360, 3, 200, 40, K) + leaves(((90, 140, 20, "#7bd36a"), (520, 200, -30, "#7bd36a"))))

# p4 you can go under: wriggling under a fallen log
P["p4"] = svg("#dff3ff", yard(gy=470)
    + f'<rect x="40" y="250" width="520" height="110" rx="55" fill="#8a5a33" {O}/><ellipse cx="540" cy="305" rx="30" ry="55" fill="#e6c28a" {O}/><path d="M120 280 q60 10 120 0 M300 320 q60 10 120 0" fill="none" stroke="#6b4a2e" stroke-width="6"/>'
    + f'<path d="M140 250 L100 150 M110 175 L70 160" stroke="{K}" stroke-width="16" stroke-linecap="round"/><path d="M140 250 L100 150 M110 175 L70 160" stroke="#8a5a33" stroke-width="8" stroke-linecap="round"/>'
    + f'<rect x="80" y="360" width="22" height="140" fill="#6b4a2e" {O4}/><rect x="480" y="360" width="22" height="140" fill="#6b4a2e" {O4}/>'
    + part("crawl", f'<g transform="translate(300 520) scale(1 .82) translate(-300 -520)">' + pup(290, 520, .85, 0, False, 30) + '</g>') + leaves(((300, 180, 20, "#7bd36a"),)) + birdie(440, 160, .4, "#ffd23f", "#fff3b0", fly=True))

# p5 you can go around: running round the rose bush
P["p5"] = svg("#dff3ff", yard(gy=400) + rosebush(300, 420, 1.1)
    + f'<path d="M140 480 A170 70 0 1 0 470 470" fill="none" stroke="#fff" stroke-width="10" stroke-dasharray="20 16"/>'
    + part("spin", f'<path d="M455 450 L490 470 L455 494 Z" fill="#fff" {O4}/>', "50% 50%")
    + part("hop", pup(260, 570, .8, -4)) + leaves(((80, 160, 20, "#7bd36a"), (520, 200, -30, "#ef4b3c"))))

# p6 you can go through: splashing through the puddle by the fence
P["p6"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + f'<rect x="-10" y="80" width="620" height="360" fill="#8a5a33" {O}/>'
    + "".join(f'<path d="M{fx} 80 V440" stroke="#6b4a2e" stroke-width="6"/>' for fx in range(60, 600, 90))
    + f'<path d="M-10 430 H610 V610 H-10 Z" fill="#5bbf4a" {O}/>' + puddle(320, 530, 220, 50)
    + f'<path d="M-10 560 Q60 540 110 560" fill="none" stroke="{K}" stroke-width="22"/><path d="M-10 560 Q60 540 110 560" fill="none" stroke="#ef4b3c" stroke-width="12"/>'
    + pup(320, 540, .85) + part("twinkle", "".join(f'<path d="M{dx} {dy} q-6 12 0 16 q6 -4 0 -16 Z" fill="#8fd0f5" {O4}/>' for dx, dy in ((170, 460), (200, 420), (470, 430), (500, 470), (430, 400))))
    + f'<g transform="translate(470 70)">' + squirrel(0, 0, .5) + '</g>')

# p7 you can go forward: dashing ahead past a squirrel
P["p7"] = svg("#dff3ff", yard(gy=420) + tree(520, 420, .5) + squirrel(150, 560, .8) + part("drive", pup(330, 470, .75, -6))
    + arrow(330, 160, 1.2) + leaves(((80, 160, 20, "#ff9f1c"), (200, 120, -30, "#ff9f1c"), (450, 260, 40, "#ffd23f"))))

# p8 you can go backward: backing away from the busy ant hill
ant = lambda x, y: part("march", f'<circle cx="{x}" cy="{y}" r="5" fill="{K}"/><circle cx="{x+10}" cy="{y}" r="6" fill="{K}"/><circle cx="{x+20}" cy="{y-2}" r="5" fill="{K}"/>')
P["p8"] = svg("#dff3ff", yard(gy=440) + f'<path d="M400 560 Q470 340 560 560 Z" fill="#e6c28a" {O}/>'
    + "".join(ant(ax, ay) for ax, ay in ((450, 480), (480, 420), (500, 500), (420, 580), (300, 590)))
    + pup(230, 560, .8, 4) + arrow(250, 250, 1.1, 180, "#ff9f1c") + birdie(480, 160, .45, "#ffd23f", "#fff3b0"))

# p9 you can go across: trotting over the little stone bridge
P["p9"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + cloud(470, 70, .7)
    + f'<rect x="-10" y="380" width="620" height="230" fill="#5bbf4a" {O}/><path d="M-10 470 Q300 430 610 470 V610 H-10 Z" fill="#5ac8f5" {O}/>'
    + f'<path d="M20 470 Q300 220 580 470 L520 470 Q300 330 80 470 Z" fill="#c9ced6" {O}/>' + "".join(f'<path d="M{bx} {by} l30 -6" stroke="#9aa3ad" stroke-width="6"/>' for bx, by in ((110, 420), (200, 360), (330, 350), (440, 390)))
    + part("march", pup(300, 340, .75)) + f'<ellipse cx="110" cy="550" rx="60" ry="18" fill="#3fae49" {O4}/>' + old["frog"](110, 540, .4)
    + flower(520, 590, .5, "#ffd23f", 0))

# p10 I can go with you: the puppy runs along with his boy
boy = KD.runner(0, 0, 1, KD.P(style="messy", hair="#2b2118"), "#a8673f", "#ef4b3c", "#2f6fd6", "NOBAG", "#ffd23f")
boy = re.sub(r'<rect [^>]*fill="NOBAG"[^>]*/><path [^>]*/>', "", boy)
boy = re.sub(r'<path d="M-30 -418[^>]*/><path d="M-30 -418[^>]*NOBAG[^>]*/>', "", boy)
P["p10"] = svg("#dff3ff", yard(gy=420) + sun(520, 80, 34) + flower(110, 590, .5, "#ffd23f", 0) + flower(560, 590, .5, "#ffd23f", 0)
    + part("march", f'<g transform="translate(440 570) scale(.6)">{boy}</g>') + part("hop", pup(190, 570, .72, -4)) + lines(40, 470, 3, 180, 30, K))

save("you-can-go", P)
