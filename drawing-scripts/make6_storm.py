"""The Storm — new pictures for Picture books 6th.
One yellow house and its tree through a whole storm: Tim (Leo) and Pam (Nina) spot the clouds, race
inside, then the sky darkens page by page, lightning flashes, thunder booms, rain pours and the tree bends,
until the rain stops, puddles shine, the sun and a rainbow come out and the children run back outside.
Moving parts: eyes blink, clouds drift, lightning and stars twinkle, rain bobs, the tree sways (tilt)."""
from b6lib import *

TIM, PAM = "leo", "nina"

def sky(c):
    return f'<rect width="600" height="600" fill="{c}"/>'

def stormcloud(x, y, s=1, c="#6b7385", c2="#8a93a6"):
    return part("drift", f'<g transform="translate({x} {y}) scale({s})">' + blob([(-90, 0, 60), (-30, -30, 75), (50, -20, 70), (110, 10, 50), (0, 20, 60)], c) + f'<path d="M-60 0 q30 -20 60 0 t60 0" fill="none" stroke="{c2}" stroke-width="10"/></g>')

def bolt(x, y, s=1, rot=0):
    return part("twinkle", f'<path transform="translate({x} {y}) rotate({rot}) scale({s})" d="M0 0 L-40 90 H-6 L-30 180 L50 60 H14 L40 0 Z" fill="#ffe14a" stroke="{K}" stroke-width="5" stroke-linejoin="round"/>')

def ground(c="#7cc25a", y=470):
    return f'<path d="M-10 {y} Q300 {y - 20} 610 {y} V610 H-10 Z" fill="{c}" {O}/>'

def ourhouse(lit=False):
    g = house(260, 470, 280, 210, "#ffd27a", "#ef6f6c")
    if lit:
        g += part("twinkle", f'<rect x="296" y="290" width="86" height="36" fill="#fff3a0"/>')
    return g

def bendtree(x, y, s=1, bend=0):
    """a round tree; bend tilts it as if the wind pushes it"""
    return part("tilt", f'<g transform="translate({x} {y}) rotate({bend}) scale({s})"><rect x="-18" y="-180" width="36" height="180" fill="#8a5a33" {O}/><circle cx="0" cy="-220" r="90" fill="#4aaf4a" {O}/><circle cx="-60" cy="-180" r="50" fill="#4aaf4a" {O}/></g>', "50% 100%")

def windlines(pts):
    return part("drift", "".join(f'<path d="M{x} {y} q40 -20 80 0 t80 0" fill="none" stroke="#fff" stroke-width="7" opacity=".8"/>' for x, y in pts))

def heavyrain(n=40, seed=5, slant=-14):
    random.seed(seed)
    return part("bob", "".join(f'<path d="M{random.randint(0, 600)} {random.randint(0, 500)} l{slant} 34" stroke="#7cc7ff" stroke-width="6"/>' for _ in range(n)))

def windowfaces():
    """Tim and Pam peeking out of the front window of ourhouse()"""
    inner = f'<rect width="600" height="600" fill="#fff3a0"/>' + bust(TIM, 322, 326, .2, expr="scared") + bust(PAM, 358, 328, .2, expr="scared")
    return f'<clipPath id="peek"><rect x="296" y="290" width="86" height="36"/></clipPath><g clip-path="url(#peek)">{inner}</g>'

P = {}
# cover: lightning splits a dark sky over the yellow house; Tim and Pam peek out of the window
P["cover"] = svg("#4a5266", sky("#4a5266") + stormcloud(160, 110, 1.1) + stormcloud(450, 90, 1.0, "#5a6273") + bolt(300, 110, 1.0) + ground("#5f9a4a") + ourhouse(True) + bendtree(110, 480, .9, -8) + windowfaces())

# p3 dark clouds gather: Tim and Pam look up from the lawn as grey clouds roll in
P["p3"] = svg("#b8c4d6", sky("#b8c4d6") + stormcloud(170, 110, .9, "#8a93a6", "#a8b0c0") + stormcloud(450, 140, .8, "#7d8698") + ground() + ourhouse() + bendtree(80, 480, .8)
    + person(TIM, 330, 590, .55, expr="lookup") + person(PAM, 460, 590, .52, expr="scared"))

# p4 they run into the house as the wind starts, leaves flying
P["p4"] = svg("#a8b4c8", sky("#a8b4c8") + stormcloud(300, 90, 1.1, "#7d8698") + ground() + ourhouse() + windlines([(40, 230), (80, 300)])
    + runkid(TIM, 220, 590, .5) + runkid(PAM, 110, 590, .48) + bendtree(540, 480, .7, 8))

# p5 strong winds blow and the sky gets darker: swirling clouds, the tree leans hard
P["p5"] = svg("#8a95ab", sky("#8a95ab") + stormcloud(150, 120, 1.2, "#5a6273") + stormcloud(460, 100, 1.1, "#5a6273") + ground("#6aaa52") + ourhouse(True) + bendtree(110, 490, .9, 14)
    + windlines([(200, 220), (330, 180), (60, 330)]))

# p6 darker still; the black clouds slide right over the house
P["p6"] = svg("#5f6a80", sky("#5f6a80") + stormcloud(380, 190, 1.4, "#3f4658", "#545d70") + stormcloud(120, 120, 1.0, "#454c5e") + ground("#5f9a4a") + ourhouse(True) + bendtree(90, 490, .8, 10))

# p7 lightning flashes all around the house
P["p7"] = svg("#4a5266", sky("#4a5266") + stormcloud(300, 120, 1.5, "#3a4050", "#4f586a") + bolt(130, 150, .9, -10) + bolt(470, 140, 1.0, 10) + ground("#5a8f46") + ourhouse(True) + windowfaces())

# p8 thunder crashes: BOOM! BOOM! between the bolts
P["p8"] = svg("#3f4658", sky("#3f4658") + stormcloud(300, 200, 1.8, "#30364a", "#454c60") + bolt(280, 230, 1.3, 8) + soundword(130, 140, "BOOM!", 52, "#fff", -12, "#ffd23f") + soundword(470, 400, "BOOM!", 52, "#fff", 10, "#ffd23f"))

# p9 the rain begins to fall under the booming clouds
P["p9"] = svg("#454c5e", sky("#454c5e") + stormcloud(300, 140, 1.7, "#30364a", "#454c60") + heavyrain(40, 7, -6) + soundword(470, 80, "BOOM!", 40, "#fff", 8, "#ffd23f")
    + ground("#5a8f46", 520))

# p10 the rain falls and the winds blow wildly: slanting sheets of rain, the tree bent over
P["p10"] = svg("#5a6378", sky("#5a6378") + stormcloud(300, 90, 1.6, "#3f4658", "#545d70") + heavyrain(46) + ground("#5a8f46") + ourhouse(True) + bendtree(110, 490, .9, 20)
    + windlines([(260, 230), (380, 180)]))

# p11 the rain stops: the last grey clouds drift off, puddles shine and a broken twig lies on the path
P["p11"] = svg("#cfe0ee", sky("#cfe0ee") + stormcloud(470, 110, .8, "#9aa3b3", "#b0b8c6") + ground("#7cc25a") + ourhouse() + bendtree(100, 490, .85)
    + f'<ellipse cx="200" cy="550" rx="90" ry="20" fill="#7cc7ff" {O}/><ellipse cx="470" cy="560" rx="70" ry="16" fill="#7cc7ff" {O}/>'
    + f'<path d="M300 560 l60 -10 M330 555 l10 -20" stroke="{K}" stroke-width="10"/><path d="M300 560 l60 -10 M330 555 l10 -20" stroke="#8a5a33" stroke-width="5"/>')

# p12 the sun comes out: a rainbow, a bright blue sky, and Tim and Pam back outside waving
P["p12"] = svg("#bfe6ff", sky("#bfe6ff") + B3.rainbow(300, 470, 330, 26) + sun(510, 90, 46, True) + ground() + ourhouse() + bendtree(80, 480, .8)
    + person(TIM, 340, 590, .56, wave=True, expr="excited") + person(PAM, 480, 590, .54, wave=True, expr="excited") + f'<ellipse cx="400" cy="595" rx="90" ry="14" fill="#7cc7ff" {O}/>')

save("the-storm", P)
