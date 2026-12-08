"""I Can Be — new pictures for Picture books 4th.
Mia pretends to be animals, each animal beside her: a lion (animals.sitter), a snake (b3lib.snake), a peacock,
a mouse (make_opposites.py), a cheetah (b3lib.bigcat) and a slug, and in the end she is just herself.
Moving parts: eyes blink, tails wag, the peacock's fan tilts, speed lines and stars twinkle, the slug's eye stalks wag."""
from b4lib import *

def mia(x, y=580, s=.5, expr="happy", **k): return kid("mia", x, y, s, expr, **k)
def miab(x, y, s=.6, expr="happy", **k): return bust("mia", x, y, s, expr, **k)

def mane(c="#e8902a"):
    """a paper lion mane worn round the head (head centre 0,0 radius 98)"""
    return "".join(f'<path transform="rotate({a})" d="M-30 -96 Q0 -170 30 -96 Z" fill="{c}" {O4}/>' for a in range(-150, 151, 30))

P = {}
# cover: Mia runs fast beside the cheetah, ears from the mouse page on her head
P["cover"] = svg("#ffefc2", yard("#ffefc2", 450, "#d9c46a") + bigcat(400, 560, .7, "cheetah") + runkid("mia", 170, 460, .48)
    + part("twinkle", f'<path d="M30 400 h40 M20 430 h50" stroke="{K}" stroke-width="6"/>'))

# p3 I can be like many things: she thinks of a lion, a snake and a mouse
inner = A.sitter(215, 225, .34, "lion") + snake(335, 190, .42) + mouse(440, 215, .42)
P["p3"] = svg("#e9f7ef", room("#e9f7ef", "#c9a77a", 470) + thought(330, 150, 380, 200, inner, (240, 300)) + miab(200, 400, .58, "lookup"))

# p4 I can be as loud as a lion: Mia in a paper mane roars, the lion roars too
P["p4"] = svg("#ffe2a8", f'<rect width="600" height="600" fill="#ffe2a8"/><rect y="470" width="600" height="130" fill="#d9a85a"/>'
    + miab(200, 330, .62, "excited", over=mane()) + A.sitter(470, 580, .55, "lion") + text(180, 110, "ROAR!", 64, "#ef4b3c", extra=f'stroke="{K}" stroke-width="3"')
    + lines(330, 300, 3, 0, 40))

# p5 I can be as silent as a snake: a finger to her lips, a snake slides past quietly
shh = arm("mia", "M-60 190 Q-40 120 -10 60", -6, 52)
P["p5"] = svg("#d9f0e0", room("#d9f0e0", "#a8c98a", 470) + miab(220, 330, .62, "smile", arms=shh) + snake(450, 520, .9) + text(420, 140, "shh", 56, "#3f8f3a"))

# p6 I can be as proud as a peacock: chin up, a star on her paper, the peacock shows its fan
paper = (f'<g transform="translate(266 268) rotate(8) scale(.7)"><rect x="-60" y="-80" width="120" height="160" rx="6" fill="#fff" {O}/>'
         + "".join(f'<path d="M-40 {yy} H40" stroke="#9cc8f0" stroke-width="4"/>' for yy in range(-20, 70, 22)) + '</g>'
         + stars([(266, 225, .9)]))
P["p6"] = svg("#e8e0ff", f'<rect width="600" height="600" fill="#e8e0ff"/><rect y="490" width="600" height="110" fill="#b8a0e0"/>'
    + peacock(450, 560, .95) + mia(150, 590, .5, "smile", wave=True) + paper)

# p7 I can be as meek as a mouse: shy, in little mouse ears, beside a tiny mouse
ears = f'<circle cx="-80" cy="-90" r="40" fill="#b9b3bd" {O4}/><circle cx="80" cy="-90" r="40" fill="#b9b3bd" {O4}/><circle cx="-80" cy="-90" r="22" fill="#ffc2d4"/><circle cx="80" cy="-90" r="22" fill="#ffc2d4"/>'
P["p7"] = svg("#fff0f6", room("#fff0f6", "#c9a77a", 470) + miab(230, 340, .6, "shy", hat=ears) + f'<rect y="470" width="600" height="130" fill="#c9a77a"/>' + part("bob", mouse(460, 560, .7)))

# p8 I can be as fast as a cheetah: a race across the grass
P["p8"] = svg("#ffefc2", yard("#ffefc2", 430, "#d9c46a") + bigcat(420, 470, .65, "cheetah") + runkid("mia", 180, 470, .48)
    + part("twinkle", f'<path d="M20 330 h50 M10 360 h60 M290 300 h40" stroke="{K}" stroke-width="6"/>'))

# p9 I can be as slow as a slug: she creeps along the ground next to a slug
P["p9"] = svg("#e3f4d6", yard("#e3f4d6", 400, "#9fd47a") + miab(190, 430, .55, "sleepy") + f'<path d="M-10 500 Q300 480 610 500 V610 H-10 Z" fill="#9fd47a" {O}/>'
    + slug(430, 560, .85) + flower(70, 470, .6, "#ff5fa2", 60))

# p10 I can also be just me! Arms up, a big starburst behind her
burst = "".join(f'<path d="M300 300 L{300+420*math.cos(math.radians(a)):.0f} {300+420*math.sin(math.radians(a)):.0f} L{300+420*math.cos(math.radians(a+10)):.0f} {300+420*math.sin(math.radians(a+10)):.0f} Z" fill="#ffe066"/>' for a in range(0, 360, 20))
P["p10"] = svg("#ffb627", f'<rect width="600" height="600" fill="#ffb627"/>' + burst
    + miab(300, 340, .62, "excited", arms=arm("mia", "M-120 190 Q-210 130 -220 10", -222, 0) + arm("mia", "M120 190 Q210 130 220 10", 222, 0))
    + text(300, 560, "ME", 80, "#fff", extra=f'stroke="{K}" stroke-width="4"'))

save("i-can-be", P)
