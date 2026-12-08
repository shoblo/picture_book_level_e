"""I Like My Hair — new pictures for Picture books 5th.
Kids from the roster and a few new faces show off their hair: big curls at the barber's chair, long straight
hair on a dog walk, black hair with daisies, red hair with freckles, braids flying over a skipping rope,
spikes painted in colours, short hair under water and long hair hanging from the monkey bars.
Hair the roster styles can't draw (curls, spikes, flowers) is added on top of the head in head space.
Moving parts: eyes blink, braids and hair swing (wag), bubbles bob, flowers and paint drops twinkle."""
from b5lib import *

def curls(c="#3b2414", n=11):
    """a cloud of curls round the top of the head (head space)"""
    pts = [(110 * math.cos(math.pi + math.pi * i / (n - 1)), 20 + 100 * math.sin(math.pi + math.pi * i / (n - 1))) for i in range(n)]
    pts += [(-60, -70), (0, -90), (60, -70), (-30, -50), (30, -50)]
    return blob([(x, y, 38) for x, y in pts], c, w=5)

def spikes(cols=("#ef4b3c", "#ffd23f", "#3fbf7f", "#2f9be1", "#7c4dff", "#ff5fa2", "#ff8a1f")):
    g = ""
    for i in range(7):
        a = math.pi + math.pi * (i + .5) / 7
        bx, by = 92 * math.cos(a), 92 * math.sin(a) - 4
        tx, ty = 170 * math.cos(a), 170 * math.sin(a) - 10
        nx, ny = -math.sin(a) * 26, math.cos(a) * 26
        g += f'<path d="M{bx + nx:.0f} {by + ny:.0f} L{tx:.0f} {ty:.0f} L{bx - nx:.0f} {by - ny:.0f} Z" fill="{cols[i % len(cols)]}" {O4}/>'
    return g + f'<path d="M-96 -10 Q-96 -100 0 -102 Q96 -100 96 -10 Q60 -50 0 -52 Q-60 -50 -96 -10 Z" fill="#2b2118" {O4}/>'

def daisies(pts, c="#ffffff"):
    return part("twinkle", "".join(f'<g transform="translate({x} {y})">' + "".join(f'<ellipse cx="0" cy="-16" rx="8" ry="14" fill="{c}" {O4} transform="rotate({a})"/>' for a in range(0, 360, 45)) + f'<circle r="9" fill="#ffd23f" {O4}/></g>' for x, y in pts))

def freckles():
    return "".join(f'<circle cx="{sx * fx}" cy="{fy}" r="4" fill="#c9783a"/>' for sx in (-1, 1) for fx, fy in ((50, 22), (62, 34), (40, 36), (56, 10)))

def sunglasses():
    return (f'<g><ellipse cx="-38" cy="-4" rx="34" ry="26" fill="#3d2a52" {O4}/><ellipse cx="38" cy="-4" rx="34" ry="26" fill="#3d2a52" {O4}/>'
            f'<path d="M-6 -8 Q0 -14 6 -8 M-72 -10 L-98 -18 M72 -10 L98 -18" fill="none" stroke="{K}" stroke-width="6"/><path d="M-54 -14 l12 -6 M22 -14 l12 -6" stroke="#fff" stroke-width="4"/></g>')

def goggles():
    return (f'<path d="M-100 -10 H100" stroke="#ef4b3c" stroke-width="10"/><g fill="#9fe0ff" fill-opacity=".7" stroke="{K}" stroke-width="6"><ellipse cx="-38" cy="-6" rx="30" ry="24"/><ellipse cx="38" cy="-6" rx="30" ry="24"/></g>')

def headkid(style, hair, skin, shirt, x, y, s=1, expr="happy", hat="", over="", bow="#ffd23f"):
    """a head-and-shoulders kid with any roster hair style (bow: hair-tie colour for braids); hat/over in head space"""
    return KD.kid(KD.P(style=style, hair=hair, shirt=shirt, bow=bow), skin, expr, x, y, s, hat=hat, over=over)

def wholekid(style, hair, skin, colors, x, y, s=1, hat="", wave=False, wear=("shirt", "pants", "shoes"), back=""):
    """a whole standing kid with any roster hair style; hat in head space; back drawn behind (body space)"""
    p = KD.P(style=style, hair=hair, shirt=colors["shirt"], bow="#ffd23f")
    g = KD.fullkid(0, 0, 1, p, skin, wear=wear, wave=wave, colors=colors)
    h = f'<g transform="translate(0 -470) scale(.62)">{hat}</g>' if hat else ""
    return f'<g transform="translate({x} {y}) scale({s})">{back}{g}{h}</g>'

def scissors(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 0 L70 -10 M0 0 L70 10" stroke="#9aa3ad" stroke-width="9"/>'
            f'<circle cx="-14" cy="-14" r="13" fill="none" stroke="#ef4b3c" stroke-width="7"/><circle cx="-14" cy="14" r="13" fill="none" stroke="#ef4b3c" stroke-width="7"/></g>')

def cape(x, y, w=300, c="#7cc7ff"):
    return f'<path d="M{x - w / 2} {y + 280} Q{x - w / 2 + 20} {y} {x} {y - 10} Q{x + w / 2 - 20} {y} {x + w / 2} {y + 280} Z" fill="{c}" {O}/><path d="M{x - 30} {y - 4} Q{x} {y + 14} {x + 30} {y - 4}" fill="none" stroke="#fff" stroke-width="8"/>'

def paintpot(x, y, c):
    return f'<path d="M{x - 30} {y - 50} H{x + 30} L{x + 26} {y} H{x - 26} Z" fill="#c9d1d9" {O4}/><ellipse cx="{x}" cy="{y - 50}" rx="30" ry="9" fill="{c}" {O4}/>'

def brush(x, y, rot=-30, c="#ef4b3c"):
    return f'<g transform="translate({x} {y}) rotate({rot})"><rect x="-6" y="0" width="12" height="90" rx="5" fill="#a0683a" {O4}/><path d="M-10 0 Q0 -40 10 0 Z" fill="{c}" {O4}/></g>'

def monkeybars(y=120):
    return (f'<path d="M60 600 V{y} M540 600 V{y} M60 {y} H540" fill="none" stroke="{K}" stroke-width="20"/><path d="M60 600 V{y} M540 600 V{y} M60 {y} H540" fill="none" stroke="#2f9be1" stroke-width="10"/>')

SK = SKINS
P = {}
# cover: three friends side by side: big curls, red braids with bows, colour spikes
P["cover"] = svg("#ffe9f0", "".join(f'<rect x="{i * 120}" y="0" width="60" height="600" fill="#ffd6e4"/>' for i in range(5))
    + headkid("short", "#3b2414", SK["brown"], "#3fbf7f", 120, 330, .62, hat=curls("#3b2414"))
    + headkid("braids", "#c0601e", SK["light"], "#ff5fa2", 300, 300, .66)
    + headkid("short", "#2b2118", SK["tan"], "#2f9be1", 480, 330, .62, hat=spikes())
    + f'<rect y="470" width="600" height="130" fill="#ff9fc0"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>')

# p3 Hair is fun. We can wear our hair in lots of different ways.  Nina in sunglasses beside a mirror and a shelf of clips and brushes
P["p3"] = svg("#e8f0ff", f'<ellipse cx="440" cy="250" rx="130" ry="170" fill="#cfeaff" stroke="#c98a4b" stroke-width="18"/>'
    + in_circle(headkid("bun", "#c0601e", SK["light"], "#ff5fa2", 440, 260, .55), 440, 250, 120, "mirror")
    + f'<rect x="30" y="150" width="200" height="16" fill="#a0683a" {O4}/>' + brush(80, 120, 90, "#ff5fa2") + f'<circle cx="170" cy="130" r="18" fill="none" stroke="#ffd23f" stroke-width="9"/>'
    + cut_below(headkid("long", "#f0c64a", SK["light"], "#7cc7ff", 200, 360, .7, over=sunglasses()), 600, "nina3"))

# p4 My hair is curly. I like to let it grow. My mom likes it cut.  A curly-haired boy under a cape while Mom holds the scissors
P["p4"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 470, (420, 70)) + headkid("short", "#3b2414", SK["brown"], "#3fbf7f", 230, 290, .62, hat=curls("#3b2414"), expr="smile")
    + cape(230, 350, 320) + person("mom", 450, 590, .72, over=scissors(-40, -226, 1, -150)))

# p5 My hair is straight. I like it to swing when I walk my dog.  Zoe walks her pup along the park path
P["p5"] = svg("#dff7e8", yard("#dff7e8", 430, "#8bd46a") + tree(90, 440, .8) + f'<path d="M-10 560 Q300 500 610 560 V610 H-10 Z" fill="#d9b47a"/>'
    + wholekid("long", "#5a2f1b", SK["light"], dict(shirt="#ff8fb1", pants="#3f6fb5", shoes="#7c4dff"), 250, 590, .7)
    + f'<path d="M314 434 Q380 480 418 512" fill="none" stroke="#ef4b3c" stroke-width="5"/>' + runpup(450, 580, .42))

# p6 My hair is black. I like to put flowers in my hair.  A girl with a black bun crowned with daisies, in a flower bed
P["p6"] = svg("#fff7d6", "".join(flower(fx, 600, .9, c, 160) for fx, c in ((60, "#ff5fa2"), (540, "#7c4dff"), (500, "#ffd23f"), (100, "#ef4b3c")))
    + headkid("bun", "#1a1410", SK["tan"], "#2f9be1", 300, 300, .8, hat=daisies([(-60, -96), (0, -128), (60, -96), (-100, -40)]))
    + f'<rect y="560" width="600" height="40" fill="#8bd46a"/>')

# p7 My hair is red. I like it to match my freckles.  A red-haired boy in glasses with freckles, in front of a sunny wall
P["p7"] = svg("#ffd9b8", f'<circle cx="300" cy="280" r="230" fill="#ffe9c9"/>' + stars([(80, 80, 1.3), (520, 90, 1.1)])
    + headkid("messy", "#d8561e", SK["light"], "#ef4b3c", 300, 300, .85, over=freckles() + f'<g fill="none" stroke="#2f7de1" stroke-width="7"><circle cx="-38" cy="-6" r="28"/><circle cx="38" cy="-6" r="28"/></g>'))

# p8 My hair has braids. I like to swing them when I play.  Mia skips with a rope, her braids flying
rope = f'<path d="M168 384 Q300 600 432 384" fill="none" stroke="{K}" stroke-width="12"/><path d="M168 384 Q300 600 432 384" fill="none" stroke="#ff5fa2" stroke-width="6"/>'
P["p8"] = svg("#e9fbe0", yard("#e9fbe0", 470, "#8bd46a") + part("wag", rope, "50% 0%") + part("bob", kid("mia", 300, 540, .72, wave="both")) + f'<ellipse cx="300" cy="580" rx="80" ry="12" fill="{K}" opacity=".15"/>')

# p9 My hair has spikes. I like to paint them in colors.  A boy with rainbow spikes, paint pots and a brush
P["p9"] = svg("#e8f0ff", headkid("short", "#2b2118", SK["tan"], "#ff8a1f", 300, 320, .78, hat=spikes())
    + f'<rect y="500" width="600" height="100" fill="#c9a77a"/>' + paintpot(90, 560, "#ef4b3c") + paintpot(170, 570, "#3fbf7f") + paintpot(430, 570, "#2f9be1") + paintpot(510, 560, "#7c4dff")
    + brush(520, 360, -20, "#ffd23f") + part("twinkle", "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{c}" {O4}/>' for x, y, c in ((100, 140, "#ef4b3c"), (490, 160, "#3fbf7f"), (80, 300, "#7c4dff")))))

# p10 My hair is short. I like it to stay out of my eyes.  A boy with short hair swims under water in goggles
P["p10"] = svg("#4fb3e8", f'<rect width="600" height="90" fill="#9fdcff"/>' + waves(90, "#7fcff0", "#9fe0f8") + bubbles([(150, 220, 14), (180, 170, 10), (420, 260, 16), (450, 200, 10), (470, 150, 8)])
    + part("bob", headkid("short", "#a0683a", SK["light"], "#ffd23f", 300, 330, .72, over=goggles())) + f'<rect y="520" width="600" height="80" fill="#2f86d0"/>'
    + littlefish(500, 480, 1, "#ffd23f", True) + littlefish(110, 450, .8, "#ff8a1f"))

# p11 My hair is long. I like it to hang upside down.  Zoe hangs from the monkey bars by her knees, hair hanging down
hang = f'<g transform="rotate(180 300 145)">' + wholekid("short", "#c0601e", SK["light"], dict(shirt="#3fbf7f", pants="#ffb627", shoes="#7c4dff"), 300, 140, .62) + '</g>'
strands = "".join(f'<path d="M{hx} 470 q{(-1) ** i * 14} 40 0 70 t0 50" fill="none" stroke="{K}" stroke-width="30"/>' for i, hx in enumerate(range(250, 354, 13)))
strands += "".join(f'<path d="M{hx} 470 q{(-1) ** i * 14} 40 0 70 t0 50" fill="none" stroke="#c0601e" stroke-width="20"/>' for i, hx in enumerate(range(250, 354, 13)))
hairdown = part("wag", strands, "50% 0%")
P["p11"] = svg("#cfeaff", smallcloud(470, 80, .8) + f'<rect y="560" width="600" height="40" fill="#8bd46a"/>' + monkeybars(140) + hairdown + hang)

# p12 What is your hair like? What do you like best about your hair?  Four friends with different hair wave in the meadow
P["p12"] = svg("#e9f7ef", yard("#e9f7ef", 430, "#9ccf5a")
    + wholekid("short", "#3b2414", SK["brown"], dict(shirt="#ffd23f", pants="#3f6fb5", shoes="#ef4b3c"), 90, 590, .5, hat=curls("#3b2414"), wave=True)
    + kid("mia", 230, 590, .5) + wholekid("long", "#f0c64a", SK["light"], dict(shirt="#7cc7ff", pants="#ff5fa2", shoes="#3fbf7f"), 370, 590, .5)
    + wholekid("short", "#2b2118", SK["tan"], dict(shirt="#ff8a1f", pants="#3d4b5c", shoes="#2f9be1"), 510, 590, .5, hat=spikes(), wave=True)
    + text(300, 120, "?", 110, "#7c4dff", extra=f'stroke="{K}" stroke-width="4"'))

save("i-like-my-hair", P)
