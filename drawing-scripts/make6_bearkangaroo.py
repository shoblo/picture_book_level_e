"""Bear and Kangaroo — new pictures for Picture books 6th.
Two show-offs (our own b6lib bipeds) try to top each other: trophies on a stage, mean faces, fish from the
river, berries from the bushes, a rock and a tall tree, juggling balls, little goats, and finally a happy
high hop together.  Moving parts: eyes blink, Kangaroo's tail wags, balls and fish bob, stars twinkle."""
from b6lib import *

goat = borrow6("make_farm3.py", ["goat"])["goat"]

def roo(x, y, s=1, hands=((-80, -100), (80, -100)), expr="happy", held="", flip=False, tilt=0):
    return biped(x, y, s, "kangaroo", hands, expr, held=held, flip=flip, tilt=tilt)

def bear(x, y, s=1, hands=((-80, -100), (80, -100)), expr="happy", held="", flip=False, tilt=0):
    return biped(x, y, s, "bear", hands, expr, held=held, flip=flip, tilt=tilt)

def trophy(x, y, s=1, c="#ffd23f"):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-40" y="-30" width="80" height="30" rx="6" fill="#a0683a" {O4}/><rect x="-10" y="-70" width="20" height="40" fill="{c}" {O4}/>'
            f'<path d="M-60 -170 H60 Q60 -70 0 -66 Q-60 -70 -60 -170 Z" fill="{c}" {O}/><path d="M-60 -150 Q-100 -150 -90 -110 Q-80 -90 -54 -100 M60 -150 Q100 -150 90 -110 Q80 -90 54 -100" fill="none" stroke="{K}" stroke-width="8"/>'
            f'<path d="M-30 -150 V-100" stroke="#fff" stroke-width="10" opacity=".6"/></g>')

def stage(bg="#7c4dff"):
    beams = "".join(f'<path d="M{x} -10 L{x - 120} 600 H{x + 120} Z" fill="#fff6c8" opacity=".35"/>' for x in (160, 440))
    return f'<rect width="600" height="600" fill="{bg}"/>{beams}<rect y="470" width="600" height="130" fill="#c98a4b" {O}/><path d="M0 500 H600" stroke="{K}" stroke-width="4" opacity=".4"/>'

def ball(x, y, r=26, c="#ef4b3c", c2="#ffd23f"):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {O4}/><path d="M{x - r} {y} Q{x} {y - r * .6} {x + r} {y}" fill="none" stroke="{c2}" stroke-width="7"/>'

def berrybush(x, y, s=1):
    b = "".join(f'<circle cx="{bx}" cy="{by}" r="11" fill="#5a3fd0" stroke="{K}" stroke-width="3"/>' for bx, by in ((-60, -60), (-20, -90), (30, -70), (60, -40), (-40, -30), (10, -40), (0, -120)))
    return f'<g transform="translate({x} {y}) scale({s})">' + bush(0, 0, 1.2, "#5fb34a") + b + '</g>'

def berrybowl(x, y, s=1, c="#ff5fa2"):
    b = "".join(f'<circle cx="{bx}" cy="{by}" r="12" fill="#5a3fd0" stroke="{K}" stroke-width="3"/>' for bx, by in ((-30, -40), (-6, -48), (18, -42), (36, -36), (-16, -30), (8, -30)))
    return f'<g transform="translate({x} {y}) scale({s})">{b}<path d="M-56 -34 Q-52 6 0 6 Q52 6 56 -34 Z" fill="{c}" {O}/></g>'

def river(top=430):
    return (f'<path d="M-10 {top} Q300 {top - 30} 610 {top} V610 H-10 Z" fill="#5ab8e6" {O}/>'
            + part("drift", f'<path d="M60 {top + 60} q20 -10 40 0 M380 {top + 110} q20 -10 40 0 M220 {top + 140} q20 -10 40 0" fill="none" stroke="#fff" stroke-width="6"/>'))

def outdoors(sky="#dff3ff", gy=470, gc="#9ad66a"):
    return f'<rect width="600" height="600" fill="{sky}"/>' + cloud(110, 90, .7) + cloud(470, 70, .6) + f'<path d="M-10 {gy} Q300 {gy - 26} 610 {gy} V610 H-10 Z" fill="{gc}" {O}/>'

def fishy(x, y, s=.5, flip=False, c="#ff7a1a"):
    return fish(x, y, s, c, "#ffd23f", flip=flip)

P = {}
# cover: Kangaroo bounces in, Bear puffs out his chest; a star between them
P["cover"] = svg("#ffe6a8", outdoors("#ffe6a8", 480, "#b8d65a") + roo(190, 560, 1.15, ((-130, -260), (130, -260)), "proud", tilt=-6)
    + bear(430, 570, 1.15, ((-50, -150), (50, -150)), "proud", tilt=6) + part("twinkle", stars([(310, 120, 1.4)], "#fff36b")))

# p3 best and better: on a stage under spotlights, Kangaroo lifts a trophy; Bear lifts a bigger one
P["p3"] = svg("#7c4dff", stage() + roo(170, 560, .95, ((-66, -400), (66, -400)), "proud", held=trophy(0, -392, .6))
    + bear(430, 560, .95, ((-80, -400), (80, -400)), "proud", held=trophy(0, -392, .9, "#ff8a1f")) + part("twinkle", stars([(300, 100, 1), (60, 160, .7), (540, 160, .7)], "#fff36b")))

# p4 mean faces: nose to nose, two scowls and a crackle of zigzags
P["p4"] = svg("#ffe0e0", f'<rect width="600" height="600" fill="#ffe0e0"/>' + roo(170, 680, 1.5, ((-130, -110), (110, -110)), "mean", tilt=8)
    + bear(440, 690, 1.5, ((-110, -110), (130, -110)), "mean", tilt=-8)
    + part("twinkle", f'<path d="M300 120 l-20 40 l30 0 l-20 40" fill="none" stroke="#ef3b2c" stroke-width="10"/><path d="M250 90 l-14 -20 M350 90 l14 -20" stroke="#ef3b2c" stroke-width="8"/>'))

# p5 fish: on the riverbank Kangaroo holds up one fish; Bear hugs an armful of fish
P["p5"] = svg("#dff3ff", outdoors("#dff3ff", 440) + river(470) + f'<path d="M-10 450 Q300 430 610 450 V490 Q300 470 -10 490 Z" fill="#b8925a" {O}/>'
    + roo(160, 490, .9, ((-60, -340), (80, -120)), "happy", held=part("bob", fishy(-60, -380, .5)))
    + bear(440, 490, .95, ((-60, -150), (60, -150)), "proud", held=fishy(-30, -200, .45) + fishy(30, -170, .45, True, "#2f9be1") + fishy(-10, -130, .45, False, "#ff5fa2") + fishy(30, -230, .4, True, "#3fbf7f")))

# p6 berries: between two berry bushes, Kangaroo eats from a small bowl; Bear tips back a big tub
P["p6"] = svg("#f0e6ff", outdoors("#f0e6ff", 480, "#a8d86a") + berrybush(70, 470, .9) + berrybush(540, 460, 1.0)
    + roo(180, 570, .95, ((-40, -150), (40, -150)), "chew", held=berrybowl(0, -130, .9))
    + bear(420, 570, 1.0, ((-74, -150), (74, -150)), "chew", held=berrybowl(0, -120, 1.4, "#2f9be1"), tilt=-6))

# p7 climb: Kangaroo stands on a big rock; Bear waves from the top of a tall tree
P["p7"] = svg("#dff3ff", outdoors("#dff3ff", 520) + rock(170, 560, 2.4) + roo(170, 410, .72, ((-120, -280), (120, -280)), "proud")
    + f'<rect x="430" y="250" width="50" height="320" fill="#a0683a" {O}/>' + f'<path d="M455 330 L520 280" stroke="{K}" stroke-width="22"/><path d="M455 330 L520 280" stroke="#a0683a" stroke-width="12"/>'
    + f'<circle cx="455" cy="200" r="110" fill="#5bbf4a" {O}/><circle cx="400" cy="260" r="60" fill="#5bbf4a" {O}/>' + bear(455, 220, .55, ((-120, -300), (90, -120)), "proud"))

# p8 juggling: Kangaroo keeps three balls up; Bear keeps six in a wide rainbow arc
cols = ("#ef4b3c", "#2f9be1", "#ffd23f", "#3fbf7f", "#ff5fa2", "#7c4dff")
P["p8"] = svg("#fff1f8", outdoors("#fff1f8", 500, "#b8e48a")
    + roo(150, 580, .85, ((-90, -300), (90, -300)), "look") + part("bob", "".join(ball(150 + dx, y, 22, c) for dx, y, c in ((-60, 220, cols[0]), (0, 160, cols[1]), (60, 220, cols[2]))))
    + bear(420, 580, .9, ((-110, -300), (110, -300)), "look") + part("bob", "".join(ball(420 + int(130 * math.cos(a)), 250 - int(130 * math.sin(a)), 24, c) for a, c in zip([math.pi * k / 5 for k in range(6)], cols))))

# p9 goats: Kangaroo lifts one little goat; Bear balances a plank with six goats on it
gstack = "".join(goat(gx, -420, .22) for gx in (-150, -90, -30, 30, 90, 150))
P["p9"] = svg("#e6f7d8", outdoors("#e6f7d8", 500) + roo(140, 580, .85, ((-70, -430), (70, -430)), "proud", held=goat(0, -420, .3))
    + bear(420, 580, .9, ((-110, -430), (110, -430)), "proud", held=f'<rect x="-190" y="-430" width="380" height="20" rx="8" fill="#c98a4b" {O4}/>' + gstack))

# p10 hop high: both spring into the air, big smiles, hop arcs below
arcs = "".join(f'<path d="M{x0} 560 Q{x0 + 70} {440} {x0 + 140} 560" fill="none" stroke="#fff" stroke-width="7" stroke-dasharray="14 12"/>' for x0 in (20, 330))
P["p10"] = svg("#cfe9ff", outdoors("#cfe9ff", 540) + arcs + roo(190, 430, .9, ((-130, -290), (130, -290)), "proud", tilt=-8)
    + bear(430, 410, .9, ((-130, -290), (130, -290)), "happy", tilt=8) + part("twinkle", stars([(300, 120, 1), (80, 200, .6), (540, 180, .6)], "#fff36b")))

save("bear-and-kangaroo", P)
