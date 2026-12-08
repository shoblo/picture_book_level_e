"""Shapes in Tide Pools — new pictures for Picture books 6th.
A rocky shore at low tide.  Each "Can you name this animal?" page shows a dark shadow shape with a big
question mark and the shape outlined in white (star, oval, triangle, ovals); the next page reveals the
animal in bright colour: a starfish, a crab, a cone-shelled snail and a cluster of mussels.
Moving parts: eyes blink, water ripples drift, bubbles bob, the question marks and sparkles twinkle."""
from b6lib import *

B = borrow6("make_summer.py", ["starfish"])
B.update(borrow6("make_coast.py", ["crab"]))
starfish, crab = B["starfish"], B["crab"]

def shore(bg="#cfe9ff"):
    rocks = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" {O}/>' for x, y, rx, ry, c in ((80, 330, 140, 70, "#8a8f99"), (520, 320, 150, 80, "#7d828c"), (300, 300, 120, 50, "#9aa0aa")))
    return (f'<rect width="600" height="600" fill="{bg}"/><rect y="200" width="600" height="120" fill="#5ab8e6"/>' + rocks
            + f'<path d="M-10 360 Q300 330 610 360 V610 H-10 Z" fill="#9aa0aa" {O}/><ellipse cx="300" cy="480" rx="250" ry="100" fill="#7fd0f0" {O}/>'
            + part("drift", '<path d="M150 470 q20 -10 40 0 M380 510 q20 -10 40 0" fill="none" stroke="#fff" stroke-width="6"/>'))

def pool(bg="#7fd0f0"):
    """a close-up of the pool bottom: pebbles, weed and sand"""
    random.seed(5)
    peb = "".join(f'<ellipse cx="{random.randint(0, 600)}" cy="{random.randint(0, 600)}" rx="{random.randint(14, 34)}" ry="{random.randint(10, 22)}" fill="{random.choice(("#9aa0aa", "#b8b0a6", "#8a8f99"))}" opacity=".7"/>' for _ in range(30))
    return f'<rect width="600" height="600" fill="{bg}"/>{peb}' + part("tilt", "".join(f'<path d="M{x} 600 q-20 -60 0 -120 q20 -50 0 -100" fill="none" stroke="#3f9f4a" stroke-width="12"/>' for x in (50, 560)), "50% 100%")

def shadow(shape):
    return f'<g opacity=".88">{shape}</g>'

def ask(x=500, y=130):
    return part("twinkle", text(x, y, "?", 90, "#ffd23f", extra=f'stroke="{K}" stroke-width="4"'))

def starshape(cx, cy, R=170, r=70, fill="#2b3340", stroke="#fff"):
    pts = " ".join(f"{cx + (R if i % 2 == 0 else r) * math.sin(math.pi * i / 5):.0f},{cy - (R if i % 2 == 0 else r) * math.cos(math.pi * i / 5):.0f}" for i in range(10))
    return f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="8" stroke-linejoin="round"/>'

def snailshell(x, y, s=1):
    bands = "".join(f'<path d="M{-80 + k * 10} {-k * 34} H{80 - k * 10}" stroke="#ff8a1f" stroke-width="10"/>' for k in range(1, 6))
    dots = ""
    for r in range(5):
        yy = -r * 34 - 17
        half = 100 * (1 - (-yy) / 200) - 16
        n = 5 - r
        dots += "".join(f'<circle cx="{-half + 2 * half * (k + .5) / n:.0f}" cy="{yy}" r="5" fill="#7c4dff"/>' for k in range(n))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-100 0 L0 -200 L100 0 Z" fill="#ffd23f" {O}/>{bands}{dots}'
            f'<path d="M-130 10 Q-140 -20 -100 -10 H120 Q150 0 140 20 Z" fill="#d97a8a" {O}/>' + part("blink", f'<path d="M120 -6 L150 -40 M130 0 L170 -24" stroke="{K}" stroke-width="5"/><circle cx="150" cy="-40" r="7" fill="{K}"/><circle cx="170" cy="-24" r="7" fill="{K}"/>') + '</g>')

def mussel(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><ellipse cx="0" cy="0" rx="40" ry="90" fill="#2f3f7a" {O}/>'
            f'<path d="M-20 -60 Q-34 0 -20 60 M0 -80 V80 M20 -60 Q34 0 20 60" fill="none" stroke="#5a7ad0" stroke-width="5"/><path d="M-10 -86 Q0 -96 10 -86" fill="none" stroke="#9ad6c8" stroke-width="6"/></g>')

def kid_at_pool(who, x, y, s=.55, expr="excited"):
    return person(who, x, y, s, expr=expr)

P = {}
# cover: two kids crouch over a tide pool full of starfish, a crab and shells
P["cover"] = svg("#cfe9ff", shore() + starfish(220, 480, 1.3, "#ff8f6b") + crab(380, 500, .5) + snailshell(300, 450, .25) + mussel(460, 470, .3, 20)
    + cut_below(person("mia", 130, 560, .55, expr="excited") + person("leo", 490, 560, .55, wave=True), 420, "kidspool"))

# p3 pools of water on rocky shores: a wave breaks over the rocks; a calm pool is left behind
P["p3"] = svg("#cfe9ff", shore() + part("bob", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" {O4}/>' for x, y, r in ((480, 220, 26), (520, 190, 20), (450, 190, 16), (550, 230, 14))))
    + sun(90, 90, 40, True) + A.bird(200, 110, .3, "#ffffff", "#ffffff", "#d7dde3", flapping=True))

# p4 many animals live in tide pools: a busy pool bottom
P["p4"] = svg("#7fd0f0", pool() + starfish(130, 200, 1.8, "#ff8f6b") + starfish(460, 470, 1.6, "#ff5fa2", 20) + crab(300, 300, .6) + snailshell(160, 520, .35)
    + "".join(mussel(x, 140, .45, r) for x, r in ((420, -10), (470, 10), (520, 0))) + urchin(300, 560, .5) + bubbles([(250, 120, .8), (350, 80, .6)]))

# p5 five arms, shaped like a star: a dark star-shaped shadow with a white outline
P["p5"] = svg("#7fd0f0", pool() + shadow(starshape(300, 330)) + ask())

# p6 it is a starfish!
P["p6"] = svg("#7fd0f0", pool() + starfish(300, 330, 4.2, "#ff8f6b") + part("twinkle", stars([(110, 110, .8), (500, 520, .8)], "#fff36b")))

# p7 eight legs, two claws, an oval body: a shadow crab with a white oval on its back
crabshadow = A.recolor(crab(300, 360, 1.5), [("#ef4b3c", "#2b3340"), ("#ff6b5b", "#2b3340"), ("#e0453a", "#2b3340"), ("#ffffff", "#2b3340")])
P["p7"] = svg("#7fd0f0", pool() + shadow(crabshadow) + f'<ellipse cx="300" cy="330" rx="110" ry="70" fill="none" stroke="#fff" stroke-width="8"/>' + ask(500, 120))

# p8 it is a crab!
P["p8"] = svg("#7fd0f0", pool() + crab(300, 360, 1.5) + part("twinkle", stars([(100, 120, .8), (510, 520, .8)], "#fff36b")))

# p9 one foot, a triangle shell: a dark triangle shadow over a foot
P["p9"] = svg("#7fd0f0", pool() + shadow(f'<path d="M180 470 L300 220 L420 470 Z" fill="#2b3340" stroke="#fff" stroke-width="8"/><path d="M150 480 Q140 450 190 460 H440 Q470 470 460 490 Z" fill="#2b3340"/>') + ask())

# p10 it is a snail!
P["p10"] = svg("#7fd0f0", pool() + snailshell(290, 480, 1.25) + part("twinkle", stars([(100, 120, .8), (520, 140, .8)], "#fff36b")))

# p11 lives in a group, an oval shell: three dark ovals huddled together
P["p11"] = svg("#7fd0f0", pool() + shadow("".join(f'<ellipse cx="{x}" cy="{y}" rx="60" ry="130" fill="#2b3340" stroke="#fff" stroke-width="8" transform="rotate({r} {x} {y})"/>' for x, y, r in ((220, 360, -15), (310, 340, 0), (400, 360, 15)))) + ask())

# p12 it is a mussel!  A cluster of blue-black mussels on the rock
P["p12"] = svg("#7fd0f0", pool() + rock(300, 560, 2.6) + "".join(mussel(x, y, 1.0, r) for x, y, r in ((210, 380, -18), (300, 350, 0), (390, 380, 18), (260, 440, -8), (350, 440, 8)))
    + part("twinkle", stars([(100, 120, .8), (520, 140, .8)], "#fff36b")))

save("shapes-in-tide-pools", P)
