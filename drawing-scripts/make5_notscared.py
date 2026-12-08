"""Nothing Scares Me! — new pictures for Picture books 5th.
On Halloween night Sam opens his door to a parade of friendly trick-or-treaters — a vampire, a pirate, a
gorilla suit, a mummy, a skeleton, a monster and a sheet ghost — and he is not scared.  Then Mom appears
with broccoli for dinner... now he's scared!  Every costume is a smiling neighbour, nothing gory.
Moving parts: eyes blink, the door lights and pumpkin faces twinkle, capes wag, the ghost drifts."""
from b5lib import *

SAM = "sam"

def doorway(inner, bg="#3b2f6b"):
    """the open front door at night, a visitor in it, fairy lights round the frame and a pumpkin on the step"""
    lights = part("twinkle", "".join(f'<circle cx="{lx}" cy="{ly}" r="8" fill="{c}" {O4}/>' for k, (lx, ly) in enumerate([(120, y) for y in range(110, 560, 50)] + [(x, 70) for x in range(140, 470, 50)] + [(480, y) for y in range(110, 560, 50)]) for c in [("#ffd23f", "#ff8a1f", "#ef4b3c")[k % 3]]))
    return (f'<rect width="600" height="600" fill="#e8d4b0"/><rect x="120" y="70" width="360" height="530" fill="{bg}" {O}/>' + stars([(200, 140, .8), (400, 120, 1)])
            + f'<rect y="560" width="600" height="40" fill="#9aa3ad" {O4}/>' + inner
            + f'<path d="M480 70 L560 50 V600 H480 Z" fill="#c98a4b" {O}/><circle cx="540" cy="330" r="9" fill="#ffd23f" {O4}/>' + lights + jackolantern(520, 600, .5))

def cape(c="#b8322a", lining="#3d2a52"):
    return (f'<path d="M-80 -390 Q-180 -200 -150 0 H150 Q180 -200 80 -390 Z" fill="{c}" {O}/><path d="M-60 -380 Q-120 -200 -100 -10 H100 Q120 -200 60 -380 Z" fill="{lining}"/>'
            f'<path d="M-70 -400 L-120 -470 L-20 -410 Z M70 -400 L120 -470 L20 -410 Z" fill="{c}" {O4}/>')

def tricorn():
    return f'<path d="M-140 -60 Q0 -40 140 -60 Q120 -150 0 -150 Q-120 -150 -140 -60 Z" fill="#2b2118" {O}/><path d="M-30 -120 l30 -20 l30 20 l-30 20 Z" fill="#fff" {O4}/>'

def eyepatch():
    return f'<path d="M-96 -40 L96 -10" stroke="{K}" stroke-width="5"/><ellipse cx="38" cy="-4" rx="26" ry="22" fill="{K}"/>'

def bandages_head():
    return "".join(f'<path d="M-100 {y} Q0 {y + 14} 100 {y + 6}" fill="none" stroke="#f2ecdf" stroke-width="22"/><path d="M-100 {y} Q0 {y + 14} 100 {y + 6}" fill="none" stroke="#c9c0b0" stroke-width="3"/>' for y in (-80, -48, 60))

def bandages_body():
    return "".join(f'<path d="M-70 {y} L70 {y + 18}" stroke="#f2ecdf" stroke-width="22"/><path d="M-70 {y} L70 {y + 18}" stroke="#c9c0b0" stroke-width="3"/>' for y in range(-380, -20, 34))

def skull():
    return (f'<path d="M-96 0 Q-100 -104 0 -106 Q100 -104 96 0 Q90 70 40 80 H-40 Q-90 70 -96 0 Z" fill="#ffffff" {O}/>'
            f'<ellipse cx="-36" cy="-10" rx="22" ry="26" fill="{K}"/><ellipse cx="36" cy="-10" rx="22" ry="26" fill="{K}"/><path d="M-8 30 L0 16 L8 30 Z" fill="{K}"/>'
            f'<path d="M-40 56 H40 M-20 48 V64 M0 48 V64 M20 48 V64" stroke="{K}" stroke-width="4"/>')

def bones():
    ribs = "".join(f'<path d="M-50 {y} Q0 {y + 14} 50 {y}" fill="none" stroke="#fff" stroke-width="8"/>' for y in (-350, -320, -290))
    legs = "".join(f'<path d="M{sx * 32} -240 V-40" stroke="#fff" stroke-width="10"/>' for sx in (-1, 1))
    arms = "".join(f'<path d="M{sx * 62} -360 Q{sx * 96} -300 {sx * 92} -232" fill="none" stroke="#fff" stroke-width="8"/>' for sx in (-1, 1))
    return ribs + f'<path d="M0 -372 V-250" stroke="#fff" stroke-width="8"/>' + legs + arms

def broccoli(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="40" rx="90" ry="22" fill="#fff" {O4}/><path d="M-10 40 V-10 M10 40 V-10" stroke="#7fd06a" stroke-width="18"/>'
            + blob([(-40, -30, 32), (0, -50, 38), (40, -30, 32), (-20, -10, 26), (24, -12, 26)], "#3f9f3a", w=5) + '</g>')

BLACK = dict(shirt="#2b2118", pants="#2b2118", shoes="#2b2118")

P = {}
# cover: Sam grins, arms folded-confident, with a ghost and a skeleton behind him at the door
P["cover"] = svg("#3b2f6b", nightsky() + moon(500, 90, 46) + ghost(140, 220, .9) + person("dad", 460, 600, .5, hat=skull(), over=bones(), colors=BLACK)
    + f'<rect y="540" width="600" height="60" fill="#5a4a7a"/>' + cut_below(bust(SAM, 300, 330, .7, expr="smile"), 600, "samcov") + jackolantern(90, 600, .45))

# p3 A vampire stands outside my door?  A caped vampire neighbour waves from the doorstep
P["p3"] = svg("#e8d4b0", doorway(person("uncle", 300, 560, .66, under=cape(), wave=True, colors=dict(shirt="#2b2118", pants="#2b2118", shoes="#2b2118"))))

# p4 I'm not scared.  Close-up: Sam's calm, cheeky grin
P["p4"] = svg("#9ccf5a", f'<circle cx="300" cy="300" r="250" fill="#b8e07a"/>' + cut_below(bust(SAM, 300, 300, 1.1, expr="smile"), 600, "sam4"))

# p5 A pirate laughs outside my door? I'm not scared.  A laughing pirate in a red coat and tricorn hat
P["p5"] = svg("#e8d4b0", doorway(person("dad", 300, 560, .66, hat=tricorn() + eyepatch(), wave=True, colors=dict(shirt="#d9443a", pants="#2b2118", shoes="#2b2118")), "#2f3a6b"))

# p6 A gorilla stomps outside my door? I'm not scared.  Someone in a big gorilla suit stomps on the step
P["p6"] = svg("#e8d4b0", doorway(gorilla(300, 560, .9, arms="wide"), "#4a3a7a"))

# p7 A mummy moans outside my door? I'm not scared.  A mummy wrapped in bandages, arms out
P["p7"] = svg("#e8d4b0", doorway(person("zoe", 300, 560, .66, hat=bandages_head(), over=bandages_body(), wave="both", colors=dict(shirt="#f2ecdf", pants="#f2ecdf", shoes="#c9c0b0")), "#2f3a6b"))

# p8 A skeleton scratches outside my door? I'm not scared.  A skeleton suit scratching at the doorframe
P["p8"] = svg("#e8d4b0", doorway(person("dad", 300, 560, .66, hat=skull(), over=bones(), wave=True, colors=BLACK)))

# p9 A monster stares outside my door? I'm not scared.  A tall green monster mask holding a pumpkin bucket
P["p9"] = svg("#e8d4b0", doorway(person("dad", 300, 560, .68, hat=monster_mask(), colors=dict(shirt="#8a6a4a", pants="#5a5a5a", shoes="#2b2118")), "#4a3a7a"))

# p10 A ghost whispers outside my door? I'm not scared.  A little sheet ghost floats on the doorstep
P["p10"] = svg("#e8d4b0", doorway(ghost(300, 380, 1.8), "#2f3a6b"))

# p11 Broccoli for dinner waits outside my door?  Mom stands in the kitchen doorway with a plate of broccoli
P["p11"] = svg("#ffe9c9", room("#ffe9c9", "#c9a77a", 480) + f'<rect x="150" y="80" width="300" height="400" fill="#fff4e0" {O}/>'
    + person("mom", 300, 590, .76, over=broccoli(0, -230, 1.1), wave=False))

# p12 Now I'm scared!  Close-up: Sam's wide-eyed, scared face
P["p12"] = svg("#ffd9a8", "".join(f'<path d="M300 300 L{300 + 420 * math.cos(math.radians(a)):.0f} {300 + 420 * math.sin(math.radians(a)):.0f} L{300 + 420 * math.cos(math.radians(a + 12)):.0f} {300 + 420 * math.sin(math.radians(a + 12)):.0f} Z" fill="#ffc07a"/>' for a in range(0, 360, 24))
    + cut_below(bust(SAM, 300, 300, 1.1, expr="scared"), 600, "sam12") + part("twinkle", f'<path d="M150 140 l-20 -30 M140 170 l-34 -10 M450 140 l20 -30 M460 170 l34 -10" stroke="{K}" stroke-width="7"/>'))

save("nothing-scares-me", P)
