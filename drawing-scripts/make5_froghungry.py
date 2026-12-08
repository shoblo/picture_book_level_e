"""Frog Is Hungry — new pictures for Picture books 5th.
Jack keeps the round green frog (borrowed from make_on.py) in a tank, takes him out to the garden, and
Frog tries a flower and a stick before snapping up a fly.  Pages move between the bedroom, the garden path,
the flower bed, a log, the pond edge and Jack's hands.
Moving parts: eyes blink, Frog's mouth chews (talk), food flakes and the fly bob, petals drift, sound words twinkle."""
from b5lib import *

G, BELLY = "#6cc04a", "#dff3a8"

def mouth(x, y, s, inner):
    """draw inner at Frog's mouth (frog(x, y, s) puts the mouth at 0,-118 in its own space)"""
    return f'<g transform="translate({x} {y}) scale({s}) translate(0 -118)">{inner}</g>'

def newmouth(kind):
    """cover the frog's smile with green and draw another mouth (mouth space)"""
    patch = f'<ellipse cx="0" cy="-2" rx="50" ry="22" fill="{G}"/>'
    m = {"chew": part("talk", f'<ellipse cx="0" cy="0" rx="26" ry="16" fill="#8a2a3a" {O4}/>', "50% 0%"),
         "yuck": f'<path d="M-30 6 Q0 -16 30 6" fill="none" stroke="{K}" stroke-width="6"/><path d="M-6 4 Q0 36 14 30 Q20 18 10 2 Z" fill="#ff7aa2" {O4}/>',
         "o": f'<ellipse cx="0" cy="0" rx="16" ry="20" fill="#8a2a3a" {O4}/>'}[kind]
    return patch + m

def tank(x, y, w=300, h=200, inner=""):
    """a glass tank with water, a rock and a plant, bottom-left x,y; inner drawn inside"""
    return (f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" rx="10" fill="#d8f2ff" {O}/>'
            f'<rect x="{x + 6}" y="{y - 60}" width="{w - 12}" height="54" fill="#7ccbe8"/><path d="M{x + 6} {y - 60} H{x + w - 6}" stroke="#4fa8d0" stroke-width="5"/>'
            f'<path d="M{x + 30} {y - 50} q-6 -60 10 -100 M{x + 50} {y - 50} q10 -50 -4 -80" fill="none" stroke="#3f9f4a" stroke-width="9"/>'
            f'<path d="M{x + w - 120} {y - 50} Q{x + w - 110} {y - 110} {x + w - 60} {y - 112} Q{x + w - 20} {y - 100} {x + w - 20} {y - 50} Z" fill="#b8b0a6" {O4}/>'
            + inner + f'<path d="M{x + 20} {y - h + 20} L{x + 60} {y - h + 60}" stroke="#fff" stroke-width="10" opacity=".7"/>'
            f'<rect x="{x - 8}" y="{y - h - 14}" width="{w + 16}" height="18" rx="6" fill="#3d4b5c" {O4}/>')

def foodbox(x, y, s=1, rot=-30):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-34" y="-50" width="68" height="100" rx="6" fill="#ffb627" {O4}/>'
            f'<circle cx="0" cy="0" r="18" fill="{G}" {O4}/></g>')

def flakes(x, y):
    return part("bob", "".join(f'<rect x="{x + dx}" y="{y + dy}" width="10" height="8" rx="2" fill="#c9783a" stroke="{K}" stroke-width="2"/>' for dx, dy in ((0, 0), (20, 30), (-14, 52), (10, 80), (30, 64))))

def bowlflakes(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 -20 Q-46 14 0 14 Q46 14 50 -20 Z" fill="#ffd23f" {O4}/>' + "".join(f'<rect x="{dx}" y="-30" width="12" height="10" rx="2" fill="#c9783a" stroke="{K}" stroke-width="2"/>' for dx in (-34, -14, 6, 24)) + '</g>'

def hops(x0, y0, n=3, dx=130, h=90):
    """dashed hop arcs on the ground"""
    return "".join(f'<path d="M{x0 + i * dx} {y0} Q{x0 + i * dx + dx / 2} {y0 - h} {x0 + (i + 1) * dx} {y0}" fill="none" stroke="#fff" stroke-width="6" stroke-dasharray="14 12"/>' for i in range(n))

def daisy(x, y, s=1, c="#ff9fd0", stem=120):
    petals = "".join(f'<ellipse cx="0" cy="-26" rx="12" ry="24" fill="{c}" {O4} transform="rotate({a})"/>' for a in range(0, 360, 40))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V{stem}" stroke="#3f9f4a" stroke-width="8"/>'
            + part("tilt", petals + f'<circle r="16" fill="#ffd23f" {O4}/>') + '</g>')

def stick(x, y, w=220, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><path d="M{-w / 2} 0 H{w / 2} M{w * .2:.0f} 0 l30 -26" fill="none" stroke="{K}" stroke-width="26"/>'
            f'<path d="M{-w / 2} 0 H{w / 2} M{w * .2:.0f} 0 l30 -26" fill="none" stroke="#a0683a" stroke-width="16"/></g>')

def log(x, y, w=320):
    return (f'<rect x="{x - w / 2}" y="{y - 70}" width="{w}" height="70" rx="35" fill="#a0683a" {O}/><ellipse cx="{x + w / 2 - 20}" cy="{y - 35}" rx="24" ry="33" fill="#d9a86a" {O}/>'
            f'<ellipse cx="{x + w / 2 - 20}" cy="{y - 35}" rx="10" ry="16" fill="none" stroke="#a0683a" stroke-width="4"/>')

def garden(bg="#bfe6ff", gy=440, gc="#8bd46a"):
    return f'<rect width="600" height="600" fill="{bg}"/><path d="M-10 {gy} Q300 {gy - 26} 610 {gy} V610 H-10 Z" fill="{gc}" {O}/>'

def grassblades(pts, c="#5fb34a"):
    return "".join(f'<path d="M{x - 14} {y} l-6 -34 M{x} {y} v-44 M{x + 14} {y} l8 -32" stroke="{c}" stroke-width="7"/>' for x, y in pts)

P = {}
# cover: Frog leaps across the grass with a fly just out of reach
P["cover"] = svg("#cdeeff", garden("#cdeeff", 470) + sun(520, 80, 36) + hops(40, 520, 2, 120, 70)
    + f'<g transform="rotate(-12 330 420)">{frog(330, 450, 1.25, "up")}</g>' + fly(500, 230, 1.1, -10) + grassblades([(90, 560), (500, 580), (560, 520)]))

# p3 Frog lives in a tank. A boy feeds him frog food.  In Jack's bedroom the boy shakes flakes into the tank
P["p3"] = svg("#ffe9f0", room("#ffe9f0", "#c9a77a", 470, (400, 40)) + table(390, 590, 380, 120, "#e8b468")
    + tank(230, 440, 330, 220, frog(450, 388, .5) + bowlflakes(340, 384, .7)) + person("jack", 110, 590, .7, wave=True)
    + foodbox(222, 226, .8, 120) + flakes(270, 236))

# p4 "I love frog food!" says Frog.  Close-up: Frog hugs his bowl of food with hearts floating up
P["p4"] = svg("#d8f2ff", f'<rect y="430" width="600" height="170" fill="#7ccbe8"/><path d="M0 430 H600" stroke="#4fa8d0" stroke-width="8"/>'
    + rock(300, 520, 1.7) + frog(300, 400, 1.4, "sit") + mouth(300, 400, 1.4, newmouth("chew")) + bowlflakes(300, 380, 1.4)
    + heart(140, 150, .8) + heart(470, 120, .6) + heart(500, 260, .5))

# p5 The boy takes Frog outside.  Jack carries Frog in both hands down the garden path
P["p5"] = svg("#dff7e8", garden("#dff7e8", 430) + tree(500, 460, .8) + f'<path d="M240 600 Q260 520 300 430 H340 Q330 520 380 600 Z" fill="#d9b47a"/>'
    + house(20, 430, 150, 120, "#ffd27a", "#ef6f6c") + person("jack", 300, 590, .82) + frog(300, 432, .46) + bush(100, 560, .9))

# p6 Frog hops away. Hop. Hop. Hop.  Three hop arcs over the lawn; Jack's sneakers at the top edge
P["p6"] = svg("#a8dd7a", f'<rect width="600" height="600" fill="#a8dd7a"/>' + grassblades([(x, y) for x, y in ((60, 200), (200, 120), (520, 160), (100, 520), (480, 560), (330, 300))])
    + f'<rect x="0" y="0" width="600" height="70" fill="#d9b47a"/>' + "".join(f'<g transform="translate({sx} 20)"><path d="M-40 0 Q-40 50 0 50 Q40 50 40 0 Z" fill="#ef4b3c" {O}/><path d="M-36 40 H36" stroke="#fff" stroke-width="8"/></g>' for sx in (240, 360))
    + hops(40, 460, 3, 160, 110) + f'<g transform="rotate(-15 470 420)">{frog(480, 460, .9, "up")}</g>')

# p7 "I am hungry," says Frog.  Frog sits in the long grass dreaming of food
P["p7"] = svg("#e9f7ef", garden("#e9f7ef", 470, "#8bd46a") + grassblades([(x, 520 + (x % 3) * 20) for x in range(30, 600, 60)])
    + frog(220, 560, 1.4, "sit") + mouth(220, 560, 1.4, newmouth("o"))
    + thought(430, 170, 220, 150, bowlflakes(430, 190, 1.2), (290, 300)))

# p8 Frog eats a flower. Munch. Munch. Munch.  In the flower bed Frog chews a pink petal
P["p8"] = svg("#fff1f8", garden("#fff1f8", 460, "#8bd46a") + daisy(80, 300, 1.2, "#ff9fd0", 200) + daisy(520, 260, 1.4, "#c9a2e8", 220) + daisy(440, 380, 1.0, "#ff9fd0", 120)
    + frog(260, 560, 1.3, "sit") + mouth(260, 560, 1.3, newmouth("chew") + f'<ellipse cx="30" cy="6" rx="14" ry="24" fill="#ff9fd0" {O4} transform="rotate(50 30 6)"/>')
    + soundword(450, 120, "MUNCH", 44, "#fff", burst="#ff5fa2"))

# p9 Frog eats a stick. Crunch. Crunch. Crunch.  On a log, Frog bites a stick sideways
P["p9"] = svg("#fff4e0", garden("#fff4e0", 470, "#9ccf5a") + log(300, 560, 420) + frog(300, 494, 1.25, "hold") + mouth(300, 494, 1.25, newmouth("chew"))
    + f'<g transform="translate(300 494) scale(1.25) translate(0 -118)">{stick(0, 0, 150, 4)}</g>' + soundword(130, 120, "CRUNCH", 40, "#fff", burst="#ff9f43"))

# p10 "Flowers are not frog food." "Sticks are not frog food."  Frog spits out bits of petal and stick
P["p10"] = svg("#e8f0ff", garden("#e8f0ff", 470, "#8bd46a") + frog(300, 560, 1.4, "sit") + mouth(300, 560, 1.4, newmouth("yuck"))
    + part("drift", "".join(f'<ellipse cx="{px}" cy="{py}" rx="10" ry="18" fill="#ff9fd0" {O4} transform="rotate({r} {px} {py})"/>' for px, py, r in ((130, 260, 30), (90, 330, -20), (170, 200, 60)))
               + stick(470, 250, 90, 30) + stick(500, 330, 70, -20))
    + text(300, 120, "Yuck!", 70, "#7c4dff", extra=f'stroke="{K}" stroke-width="3"'))

# p11 Buzz. Buzz. Buzz. Frog eats a fly!  At the pond's edge Frog's tongue zips up to a fly
P["p11"] = svg("#cdeeff", f'<rect y="440" width="600" height="160" fill="#5ab8e6"/><path d="M0 440 H600" stroke="{K}" stroke-width="6"/>'
    + f'<path d="M-10 500 Q200 470 360 520 V610 H-10 Z" fill="#8bd46a" {O}/>' + frog(200, 560, 1.2, "sit")
    + part("bob", f'<path d="M200 418 Q300 300 420 220" fill="none" stroke="{K}" stroke-width="24"/><path d="M200 418 Q300 300 420 220" fill="none" stroke="#ff7aa2" stroke-width="14"/><circle cx="424" cy="216" r="18" fill="#ff7aa2" {O4}/>')
    + fly(450, 200, 1.1, -20) + soundword(470, 360, "BUZZ", 50, "#fff", burst="#7cc7ff"))

# p12 "Now that is a very good lunch!" says Frog.  Jack crouches and holds a smiling, round-bellied Frog
P["p12"] = svg("#ffe9c9", garden("#ffe9c9", 470, "#8bd46a") + sun(500, 90, 40, True)
    + cut_below(bust("jack", 300, 250, .8), 470, "jackbust") + bush(100, 520, 1.2) + bush(500, 520, 1.1)
    + frog(300, 470, .8, "wave") + mouth(300, 470, .8, newmouth("chew")))

save("frog-is-hungry", P)
