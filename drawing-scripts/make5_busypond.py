"""The Busy Pond — new pictures for Picture books 5th.
Leo visits the pond and finds it busy: water ringed by land, tall cattails, round lily pads, frogs on the pads,
turtles on a log, a duck family, fish under the water — and the whole busy scene at the end.
Moving parts: eyes blink, cattails tilt, ripples drift, fish swim (drift), ducks bob, a dragonfly flaps."""
from b5lib import *

LEO = "leo"

def cattails(x, y, n=6, h=300, s=1):
    blades = "".join(f'<path d="M{x + i * 18} {y} Q{x + i * 18 + (i % 3 - 1) * 26} {y - h * .6} {x + i * 18 + (i % 3 - 1) * 50} {y - h - (i % 2) * 40}" fill="none" stroke="{K}" stroke-width="13"/>'
                     f'<path d="M{x + i * 18} {y} Q{x + i * 18 + (i % 3 - 1) * 26} {y - h * .6} {x + i * 18 + (i % 3 - 1) * 50} {y - h - (i % 2) * 40}" fill="none" stroke="#6cc04a" stroke-width="7"/>' for i in range(n))
    heads = "".join(f'<path d="M{x + 20 + k * 40} {y} V{y - h - 60}" stroke="#3f8f3a" stroke-width="6"/><rect x="{x + 11 + k * 40}" y="{y - h - 120}" width="18" height="70" rx="9" fill="#8a5a33" {O4}/>' for k in range(max(1, n // 3)))
    return part("tilt", blades + heads, "50% 100%")

def lilypad(x, y, rx=80, flower=False, c="#6cc04a"):
    """a round lily pad seen at a slant, with the usual wedge cut out on the right"""
    import math
    ry = rx * .38
    a = math.radians(14)
    x1, y1 = x + rx * math.cos(-a), y + ry * math.sin(-a)
    x2, y2 = x + rx * math.cos(a), y + ry * math.sin(a)
    g = (f'<path d="M{x} {y} L{x1:.0f} {y1:.0f} A{rx} {ry:.0f} 0 1 0 {x2:.0f} {y2:.0f} Z" fill="{c}" {O4}/>'
         f'<path d="M{x} {y} L{x - rx * .6:.0f} {y - ry * .5:.0f} M{x} {y} L{x - rx * .5:.0f} {y + ry * .55:.0f}" stroke="#3f9f3a" stroke-width="3"/>')
    if flower:
        g += "".join(f'<path d="M{x - 10} {y - 4} q{dx} -46 {dx * 2} -6 Z" fill="#ff9fd0" {O4}/>' for dx in (-16, 0, 16))
    return g

def pondview(water="#5ab8d6", wy=300):
    return (f'<rect width="600" height="{wy}" fill="#cfeaff"/>' + hills(wy, "#8bd46a", "#6cc04a")
            + f'<rect y="{wy}" width="600" height="{600 - wy}" fill="{water}"/><path d="M0 {wy} H600" stroke="{K}" stroke-width="6"/>'
            + part("drift", "".join(f'<path d="M{rx} {ry} q20 -8 40 0 t40 0" fill="none" stroke="#fff" stroke-width="4" opacity=".7"/>' for rx, ry in ((80, wy + 70), (380, wy + 120), (220, wy + 200)))))

def logpond(x, y, w=380):
    return f'<rect x="{x - w / 2}" y="{y - 60}" width="{w}" height="60" rx="30" fill="#8a5a33" {O}/><ellipse cx="{x + w / 2 - 20}" cy="{y - 30}" rx="20" ry="28" fill="#c98a4b" {O}/>'

P = {}
# cover: Leo kneels at the edge of the pond; frog on a pad, duck on the water
P["cover"] = svg("#cfeaff", pondview(wy=320) + tree(80, 330, .7) + cattails(470, 340, 5, 220) + lilypad(300, 420, 70) + frog(300, 420, .5)
    + duck(470, 470, .7) + cut_below(bust(LEO, 160, 400, .55), 600, "leocov") + f'<path d="M0 520 Q150 480 280 600 H0 Z" fill="#8bd46a" {O}/>')

# p3 I see water when I go to the pond. I can see land all around the water.  From the hill: a round pond with green banks all round
P["p3"] = svg("#cfeaff", smallcloud(470, 70) + f'<rect y="160" width="600" height="440" fill="#8bd46a"/><path d="M0 160 H600" stroke="{K}" stroke-width="6"/>'
    + f'<ellipse cx="300" cy="380" rx="250" ry="140" fill="#5ab8d6" {O}/>' + part("drift", f'<path d="M200 360 q20 -8 40 0 t40 0 M330 420 q20 -8 40 0 t40 0" fill="none" stroke="#fff" stroke-width="5"/>')
    + tree(60, 240, .6) + tree(540, 260, .55) + person(LEO, 520, 590, .36, wave=True))

# p4 I see cattails when I go to the pond. They are very tall.  Tall cattails tower over little Leo
P["p4"] = svg("#dff3ff", pondview("#7fcfe0", 420) + f'<path d="M-10 540 Q300 500 610 540 V610 H-10 Z" fill="#8bd46a" {O}/>' + cattails(20, 560, 7, 400, 1) + cattails(330, 560, 7, 360, 1) + person(LEO, 270, 580, .42, wave=True))

# p5 I see lily pads when I go to the pond. They are very round.  Big round lily pads and a pink water lily
P["p5"] = svg("#bfe6f0", f'<rect width="600" height="600" fill="#6fc4d6"/>' + part("drift", "".join(f'<path d="M{x} {y} q20 -8 40 0 t40 0" fill="none" stroke="#fff" stroke-width="4" opacity=".7"/>' for x, y in ((60, 80), (380, 500), (450, 120))))
    + lilypad(170, 200, 130) + lilypad(420, 340, 150, True) + lilypad(160, 480, 110))

# p6 I see frogs when I go to the pond. They sit on the lily pads.  Two frogs on two pads, one about to hop
P["p6"] = svg("#a9dcf0", f'<rect width="600" height="600" fill="#5ab8d6"/>' + lilypad(180, 260, 150) + frog(180, 260, .75) + lilypad(430, 470, 140) + frog(430, 470, .7, "wave")
    + dragonfly(470, 140, .4))

# p7 I see turtles when I go to the pond. They sit on a log.  Two turtles sunbathing on a log over the water
P["p7"] = svg("#cfeaff", pondview("#5ab8d6", 360) + logpond(300, 430, 460) + tortoise(220, 372, .8) + tortoise(430, 372, .6, True) + sun(510, 80, 38))

# p8 I see ducks when I go to the pond. They swim on the water.  A mother duck leads her ducklings across the pond
P["p8"] = svg("#dff3ff", pondview("#6fc4d6", 330) + duck(420, 430, 1.1, True) + part("bob", duck(250, 470, .55, True, baby=True) + duck(150, 490, .5, True, baby=True) + duck(60, 510, .45, True, baby=True)))

# p9 I see fish when I go to the pond. They swim in the water.  Under the surface: fish weave between the weeds
P["p9"] = svg("#4fa8c8", f'<rect width="600" height="80" fill="#cfeaff"/><path d="M0 80 H600" stroke="{K}" stroke-width="6"/>' + seabed(530, "#b9a07e")
    + part("tilt", "".join(f'<path d="M{wx} 600 Q{wx - 20} 500 {wx + 10} 400 T{wx} 260" fill="none" stroke="#3f9f3a" stroke-width="10"/>' for wx in (60, 100, 500, 540)), "50% 100%")
    + part("drift", fish(260, 220, 1.0, "#9fd06a", "#6cc04a") + fish(380, 380, 1.1, "#ff9f43", "#ffd23f", True) + fish(200, 460, .8, "#9fd06a", "#6cc04a")))

# p10 I see many things when I go to the pond. The pond is a busy place.  Everything together: Leo waves from the bank
P["p10"] = svg("#cfeaff", pondview("#5ab8d6", 300) + cattails(500, 330, 5, 200) + logpond(170, 380, 260) + tortoise(150, 322, .5) + lilypad(380, 420, 70) + frog(380, 420, .45)
    + duck(470, 500, .6, True) + duck(540, 520, .35, True, baby=True) + part("drift", fish(230, 520, .6, "#ff9f43", "#ffd23f")) + dragonfly(300, 140, .35)
    + f'<path d="M-10 600 Q40 480 160 520 Q200 560 220 610 Z" fill="#8bd46a" {O}/>' + cut_below(kid(LEO, 90, 680, .5, wave=True), 600, "leo10"))

save("the-busy-pond", P)
