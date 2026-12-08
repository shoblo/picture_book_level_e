"""Why Can't I? — new pictures for Picture books 5th.
Jose (Sam from the roster) keeps asking why he can't jump on the bed, paint on the floor, dance on the table,
climb the shelves or slide in the kitchen, and Mom says "Because I said so."  Then she explains fun needs to be safe —
so Jose asks to wash the dog, and Mom says "You can!"  The dog (white with tan patches) joins in everywhere.
Moving parts: eyes blink, the dog's tail wags, Jose bobs when he jumps or dances, bubbles drift, paint drips."""
from b5lib import *
from b3lib import bed as colorbed      # the bed with sheet colours (b5lib.bed is a plain one)

JOSE = "sam"

def spots(pts):
    return "".join(f'<circle cx="{px}" cy="{py}" r="{r}" fill="{c}" {O4}/>' for px, py, r, c in pts)

def paintpot(x, y, c, tipped=False):
    g = f'<g transform="translate({x} {y}) rotate({80 if tipped else 0})"><rect x="-30" y="-50" width="60" height="50" rx="6" fill="#dfe6ee" {O}/><rect x="-30" y="-50" width="60" height="18" fill="{c}"/></g>'
    if tipped:
        g += f'<ellipse cx="{x + 60}" cy="{y + 6}" rx="60" ry="14" fill="{c}" {O4}/>'
    return g

def brush(x, y, s=1, rot=30, c="#2f9be1"):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-6" y="-100" width="12" height="80" rx="5" fill="#c98a4b" {O4}/><path d="M-12 -24 H12 L8 6 H-8 Z" fill="{c}" {O4}/></g>'

def shelfwall(x=40, y=80, w=260, h=400):
    cols = ("#ef4b3c", "#2f9be1", "#ffd23f", "#3fbf7f", "#7c4dff")
    g = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#e8b468" {O}/>'
    for r in range(3):
        sy = y + 20 + r * (h - 20) / 3
        g += "".join(f'<rect x="{x + 16 + k * 34}" y="{sy + 30}" width="28" height="{(h - 20) / 3 - 34:.0f}" rx="3" fill="{cols[(k + r) % 5]}" {O4}/>' for k in range(int((w - 30) / 34)))
        g += f'<rect x="{x}" y="{sy + (h - 20) / 3 - 4:.0f}" width="{w}" height="14" fill="#c98a4b" {O4}/>'
    return g

def tub(x, y, s=1, inner=""):
    return (f'<g transform="translate({x} {y}) scale({s})">{inner}<path d="M-180 -110 H180 Q180 0 120 10 H-120 Q-180 0 -180 -110 Z" fill="#ffffff" {O}/>'
            f'<rect x="-196" y="-124" width="392" height="24" rx="12" fill="#ffffff" {O}/><rect x="-130" y="10" width="20" height="26" fill="#c9ced6" {O4}/><rect x="110" y="10" width="20" height="26" fill="#c9ced6" {O4}/></g>')

def soap(pts):
    return part("drift", "".join(f'<circle cx="{bx}" cy="{by}" r="{r}" fill="#e6f8ff" stroke="#9fc8e8" stroke-width="4"/><circle cx="{bx - r * .35:.0f}" cy="{by - r * .35:.0f}" r="{r * .2:.0f}" fill="#fff"/>' for bx, by, r in pts))


P = {}
# cover: Jose bounces on the bed while Mom watches from the door, the dog barks
P["cover"] = svg("#fff4c9", roomwall("#fff4c9", "#c9a77a", 470, False, True) + colorbed(300, 540, 1.1, "#7c4dff", "#ef4b3c")
    + part("bob", person(JOSE, 300, 380, .38, expr="excited", wave=True)) + person("mom", 520, 590, .42) + standdog(110, 590, .5) + part("bob", text(390, 120, "?", 90, "#2f9be1")))

# p3 "Why can't I jump on the bed?" asked Jose.  Jose high above the bed, pillow and teddy flying
P["p3"] = svg("#e9f4ff", roomwall("#e9f4ff", "#c9a77a", 480) + colorbed(300, 560, 1.3, "#2f9be1", "#ffd23f")
    + part("bob", person(JOSE, 300, 360, .4, expr="excited", wave=True) + f'<g transform="rotate(-20 470 300)"><ellipse cx="470" cy="300" rx="50" ry="26" fill="#fff" {O}/></g>' + teddy(120, 330, .35)))

# p4 "Because I said so," said Mom.  Mom in the doorway, arms folded; Jose stops on the bed
P["p4"] = svg("#e9f4ff", roomwall("#e9f4ff", "#c9a77a", 480, True, False) + colorbed(170, 560, 1.0, "#2f9be1", "#ffd23f") + person(JOSE, 170, 450, .34, expr="sorry")
    + f'<rect x="360" y="120" width="200" height="360" fill="#a8743f" {O}/>' + person("mom", 460, 590, .58, expr="mad"))

# p5 "Why can't I paint on the floor?" ... "Because I said so," said Mom.  Paint pots, splashes and painted pawprints; Jose holds a brush
P["p5"] = svg("#f5f0ff", roomwall("#f5f0ff", "#e6dccf", 430, False, False) + paintpot(380, 530, "#ef4b3c", True) + paintpot(500, 500, "#ffd23f") + paintpot(80, 560, "#3fbf7f")
    + spots([(200, 480, 22, "#2f9be1"), (260, 540, 16, "#ffd23f"), (440, 450, 18, "#3fbf7f"), (300, 580, 14, "#ef4b3c")])
    + "".join(f'<g transform="translate({px} {py})"><ellipse rx="12" ry="14" fill="#2f9be1"/>' + "".join(f'<circle cx="{tx}" cy="-18" r="5" fill="#2f9be1"/>' for tx in (-10, 0, 10)) + '</g>' for px, py in ((430, 580), (480, 550), (530, 580)))
    + person(JOSE, 200, 590, .42, over=f'<g transform="translate(92 -226)">{brush(0, 0, 1.6, 40)}</g>') + standdog(470, 470, .4, True) + spots([(450, 400, 9, "#2f9be1"), (490, 420, 8, "#ffd23f")]))

# p6 "Why can't I dance on the table?" ... "Because I said so," said Mom.  Jose dances on the table; a vase wobbles; the dog watches
P["p6"] = svg("#fff0e0", roomwall("#fff0e0", "#d9a066", 480, True, False) + table(300, 560, 360, 170, "#e8b468", "#ffb3c9")
    + f'<g transform="rotate(20 440 360)"><path d="M420 360 Q400 330 420 300 H460 Q480 330 460 360 Z" fill="#2f9be1" {O4}/>' + flower(440, 300, .5) + '</g>'
    + part("bob", person(JOSE, 280, 364, .38, expr="excited", wave=True)) + standdog(90, 590, .45))

# p7 "Why can't I climb on the shelves?" ... "Because I said so," said Mom.  Jose clings halfway up a tall bookshelf; books tumble
P["p7"] = svg("#eef6ff", roomwall("#eef6ff", "#c9a77a", 500, False, False) + shelfwall(60, 60, 280, 440)
    + person(JOSE, 220, 420, .36, expr="excited", wave=True)
    + "".join(f'<rect x="{bx}" y="{by}" width="40" height="56" rx="4" fill="{c}" {O4} transform="rotate({r} {bx} {by})"/>' for bx, by, r, c in ((380, 460, 30, "#ef4b3c"), (430, 520, -20, "#3fbf7f"), (360, 540, 60, "#ffd23f")))
    + standdog(500, 590, .45, True))

# p8 "Why can't I slide in the kitchen?" ... "Because I said so," said Mom.  Jose slides across a slippery kitchen floor past spilled cereal
P["p8"] = svg("#e8fbf0", f'<rect width="600" height="600" fill="#e8fbf0"/><rect y="70" width="600" height="160" fill="#ffffff" {O}/>' + "".join(f'<rect x="{cx}" y="90" width="110" height="120" rx="8" fill="#bfe8ff" {O4}/>' for cx in (30, 170, 310, 450))
    + f'<rect y="440" width="600" height="160" fill="#f3f3f3"/>' + "".join(f'<path d="M{tx} 440 V600" stroke="#d6d6d6" stroke-width="4"/>' for tx in range(60, 600, 120)) + f'<path d="M0 440 H600" stroke="{K}" stroke-width="5"/>'
    + bowl(470, 560, .6) + spots([(380, 560, 7, "#ffd23f"), (410, 580, 6, "#ffd23f"), (350, 590, 6, "#ffd23f"), (420, 540, 5, "#ffd23f")])
    + f'<g transform="rotate(-12 230 580)">{runkid(JOSE, 230, 580, .5)}</g>' + part("drift", "".join(f'<path d="M{60 + i * 6} {470 + i * 30} h{60 + i * 14}" stroke="{K}" stroke-width="6" stroke-linecap="round"/>' for i in range(3))))

# p9 "Why can't I have any fun?" asked Jose.  Jose sits on the rug, arms folded and cross; the dog rests its head beside him
P["p9"] = svg("#f0ecff", roomwall("#f0ecff", "#c9a77a", 470, True, True) + rug(300, 540, 240, 50, "#c9a7ff", "#ffffff")
    + cut_below(bust(JOSE, 250, 420, .7, expr="mad"), 560, "jose9") + standdog(450, 580, .5, True))

# p10 "Your fun needs to be safe," said Mom.  Mom kneels to talk to Jose, face to face
P["p10"] = svg("#fff7e0", roomwall("#fff7e0", "#d9a066", 480, True, True) + cut_below(bust("mom", 400, 440, .85, expr="smile"), 600, "mom10")
    + cut_below(bust(JOSE, 170, 470, .75, expr="sorry"), 600, "jose10"))

# p11 "Can I wash the dog?" asked Jose.  Jose holds up a sponge; the dog looks hopeful beside an empty tub
P["p11"] = svg("#e6f8ff", f'<rect width="600" height="600" fill="#e6f8ff"/>' + "".join(f'<path d="M0 {ty} H600" stroke="#c9e6f2" stroke-width="4"/>' for ty in range(60, 480, 60))
    + f'<rect y="480" width="600" height="120" fill="#bcdff0"/>' + tub(420, 470, .8) + standdog(250, 590, .55)
    + person(JOSE, 100, 590, .45, wave=True, over=f'<rect x="100" y="-520" width="70" height="50" rx="12" fill="#ffd23f" {O4}/>') + part("bob", text(170, 120, "?", 80, "#2f9be1")))

# p12 "You can!" said Mom.  The dog in a tub of bubbles, Jose scrubbing, Mom laughing at the door
P["p12"] = svg("#e6f8ff", f'<rect width="600" height="600" fill="#e6f8ff"/>' + "".join(f'<path d="M0 {ty} H600" stroke="#c9e6f2" stroke-width="4"/>' for ty in range(60, 480, 60))
    + f'<rect y="480" width="600" height="120" fill="#bcdff0"/>' + person("mom", 520, 590, .45, wave=True)
    + tub(300, 560, .9, standdog(0, -100, .55)) + soap([(170, 430, 24), (220, 412, 18), (400, 420, 22), (440, 440, 16), (150, 330, 14), (460, 320, 16), (300, 250, 12)])
    + person(JOSE, 70, 590, .4, expr="excited"))

save("why-cant-i", P)
