"""What's for Dinner? — new pictures for Picture books 6th.
Gus the giraffe (red scarf) is tired of leaves. He copies other animals: bending down for grass beside a
deer (ouch, his neck!), licking an ant hill beside an anteater (the ants bite), dipping into honey beside a
bear (the bees sting his nose), fishing beside an otter (splash, he falls in), snapping at bugs beside a frog
(too slow), pecking seeds beside a bird (his lips are too big) — and at last he munches the green leaves
hanging from his tree. Delicious!
Moving parts: eyes blink, Gus's head nods (tilt), bees buzz, ants and flies drift, splashes and stars bob."""
import math
from b6lib import *

T = borrow6("make5_tongues.py", ["eye", "tongue", "anteater"])
anteater, eye, tongue = T["anteater"], T["eye"], T["tongue"]
OT = borrow6("make6_places.py", ["otter"])["otter"]
GC, SPOT, SCARF = "#ffd166", "#c9782a", "#ef3b2c"

def giraffe(x, y, s=1, ang=-70, length=230, expr="happy", tongue_out=False, flip=False, wet=False, nose=False, head_rot=0):
    """Gus, side view facing right, feet at x,y. ang: neck angle in degrees (-90 straight up, 0 forward, +60 down to
    the ground). expr: happy | sad | yuck | ouch | munch."""
    f = -1 if flip else 1
    nx, ny = 80, -250                                    # neck base (shoulder)
    a = math.radians(ang)
    hx, hy = nx + length * math.cos(a), ny + length * math.sin(a)
    g = [f'<ellipse cx="0" cy="8" rx="130" ry="12" fill="#000" opacity=".12"/>']
    leg = lambda lx: f'<rect x="{lx - 13}" y="-210" width="26" height="210" rx="10" fill="{GC}" {O}/><rect x="{lx - 15}" y="-18" width="30" height="18" rx="5" fill="#6b4a2a" {O4}/>'
    g.append(leg(-80) + leg(70))
    g.append(part("wag", f'<path d="M-118 -250 Q-150 -200 -140 -150" fill="none" stroke="{K}" stroke-width="10"/><ellipse cx="-140" cy="-146" rx="10" ry="16" fill="#6b4a2a" {O4}/>', "100% 0%"))
    g.append(f'<ellipse cx="0" cy="-250" rx="128" ry="66" fill="{GC}" {O}/>'
             + "".join(f'<path d="M{px} {py} l16 -8 l14 10 l-4 16 l-18 4 l-10 -12 Z" fill="{SPOT}"/>' for px, py in ((-90, -270), (-50, -290), (-10, -262), (30, -292), (-60, -236), (20, -232), (60, -262))))
    g.append(leg(-50) + leg(100))
    neck = f"M{nx - 20} {ny + 10} L{hx} {hy}"
    g.append(f'<path d="{neck}" stroke="{K}" stroke-width="70" stroke-linecap="round"/><path d="{neck}" stroke="{GC}" stroke-width="56" stroke-linecap="round"/>')
    for k in (.3, .55, .8):
        sx, sy = nx - 20 + (hx - nx + 20) * k, ny + 10 + (hy - ny - 10) * k
        g.append(f'<circle cx="{sx:.0f}" cy="{sy:.0f}" r="10" fill="{SPOT}"/>')
    g.append(f'<path d="M{nx - 50} {ny - 6} Q{nx} {ny + 30} {nx + 46} {ny - 14}" fill="none" stroke="{K}" stroke-width="34" stroke-linecap="round"/>'
             f'<path d="M{nx - 50} {ny - 6} Q{nx} {ny + 30} {nx + 46} {ny - 14}" fill="none" stroke="{SCARF}" stroke-width="22" stroke-linecap="round"/>'
             f'<path d="M{nx - 40} {ny + 6} l-14 44 l26 -6 Z" fill="{SCARF}" {O4}/>')
    # head (drawn level, facing right, at the end of the neck)
    eyes = {"happy": eye(-6, -22, 11), "munch": eye(-6, -22, 11), "sad": eye(-6, -20, 11) + f'<path d="M-24 -40 l26 8" stroke="{K}" stroke-width="5"/>',
            "yuck": f'<path d="M-18 -26 l20 -6 M-18 -18 l20 6" stroke="{K}" stroke-width="5"/>', "ouch": f'<path d="M-20 -32 l18 10 l-18 10" fill="none" stroke="{K}" stroke-width="5"/>'}[expr]
    mouth = {"happy": f'<path d="M44 24 q16 10 30 -2" fill="none" stroke="{K}" stroke-width="5"/>', "munch": f'<path d="M40 22 q20 18 38 0" fill="#a8434f" {O4}/>',
             "sad": f'<path d="M44 30 q16 -10 30 2" fill="none" stroke="{K}" stroke-width="5"/>', "yuck": f'<path d="M42 26 q10 -6 18 0 q10 6 18 0" fill="none" stroke="{K}" stroke-width="5"/>',
             "ouch": f'<ellipse cx="58" cy="26" rx="12" ry="9" fill="#a8434f" {O4}/>'}[expr]
    head = (f'<path d="M-28 -50 L-36 -94 M8 -54 L10 -98" stroke="{K}" stroke-width="12"/><circle cx="-36" cy="-98" r="11" fill="#6b4a2a" {O4}/><circle cx="10" cy="-102" r="11" fill="#6b4a2a" {O4}/>'
            f'<ellipse cx="-48" cy="-40" rx="26" ry="12" transform="rotate(-30 -48 -40)" fill="{GC}" {O4}/>'
            f'<path d="M-50 -10 Q-50 -64 0 -60 Q60 -56 92 -10 Q100 30 60 40 Q10 44 -30 30 Q-52 20 -50 -10 Z" fill="{GC}" {O}/>'
            f'<path d="M30 -10 Q76 -20 92 4 Q96 34 60 40 Q34 40 30 -10 Z" fill="{"#ff6b6b" if nose else "#f4c38a"}" {O4}/>'
            f'<circle cx="68" cy="2" r="4" fill="{K}"/><circle cx="84" cy="8" r="4" fill="{K}"/>' + part("blink", eyes) + mouth)
    if tongue_out:
        head += tongue("M60 34 q20 30 50 30", "#8e6bbf", 14)
    if wet:
        head += part("bob", "".join(f'<path d="M{dx} {dy} q-7 12 0 18 q7 -6 0 -18 Z" fill="#5ab8e6" {O4}/>' for dx, dy in ((-30, 40), (20, 50), (70, 54))))
    g.append(part("tilt", f'<g transform="translate({hx:.0f} {hy:.0f}) rotate({head_rot})">{head}</g>', "0% 50%"))
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">' + "".join(g) + '</g>'

def savanna(sky="#dff3ff", gy=440, gc="#a8d86a"):
    return yard(sky, gy, gc) + f'<path d="M0 {gy} Q150 {gy - 30} 300 {gy} T600 {gy}" fill="none" stroke="#86c04a" stroke-width="10"/>'

def acacia(x, y, s=1, low=False):
    top = (f'<ellipse cx="0" cy="-300" rx="170" ry="46" fill="#4fa64a" {O}/><ellipse cx="-90" cy="-330" rx="90" ry="34" fill="#5bbf4a" {O}/>'
           f'<ellipse cx="90" cy="-332" rx="96" ry="34" fill="#5bbf4a" {O}/>')
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-14 0 L-8 -200 L-80 -290 M-8 -200 L60 -290 M-10 -150 L-50 -200" stroke="{K}" stroke-width="30" stroke-linecap="round"/>'
            f'<path d="M-14 0 L-8 -200 L-80 -290 M-8 -200 L60 -290 M-10 -150 L-50 -200" stroke="#8a5a33" stroke-width="18" stroke-linecap="round"/>' + part("sway", top, "50% 100%") + '</g>')

def leaves(pts, cls="sway"):
    return part(cls, "".join(f'<ellipse cx="{x}" cy="{y}" rx="18" ry="9" transform="rotate({r} {x} {y})" fill="#4fbf5a" {O4}/>' for x, y, r in pts))

def anthill(x, y, s=1):
    return f'<path d="M{x - 90 * s} {y} Q{x} {y - 140 * s} {x + 90 * s} {y} Z" fill="#c9884a" {O}/>' + part("drift", "".join(ant(x + dx * s, y + dy * s, .5 * s) for dx, dy in ((-30, -40), (10, -70), (40, -20))))

def honeypot(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-46 -90 H46 Q70 -40 50 0 H-50 Q-70 -40 -46 -90 Z" fill="#ff9f1c" {O}/>'
            f'<rect x="-52" y="-104" width="104" height="20" rx="8" fill="#e07a1f" {O4}/><path d="M-30 -96 q6 30 0 40 q-6 -10 0 -40" fill="#ffd23f" {O4}/>' + text(0, -34, "HONEY", 22, "#fff") + '</g>')

def seeds(x, y, n=10):
    return "".join(f'<ellipse cx="{x + (k * 37) % 150 - 75}" cy="{y + (k * 23) % 30}" rx="6" ry="4" fill="#5a3a24"/>' for k in range(n))

P = {}
# cover: Gus looks down at a plate with a knife and fork, a question mark above him
P["cover"] = svg("#dff3ff", savanna() + acacia(500, 470, .8) + giraffe(230, 580, .95, -60, 210, "sad")
    + f'<ellipse cx="470" cy="540" rx="80" ry="22" fill="#fff" {O}/>' + text(110, 150, "?", 90, "#7c4dff"))

# p3 Giraffe was very hungry: his tummy rumbles — GRRR
P["p3"] = svg("#dff3ff", savanna() + acacia(110, 470, .8) + giraffe(320, 580, 1.0, -75, 230, "sad") + soundword(140, 150, "GRRR!", 40, "#fff", 8, "#ff8a1f"))

# p4 "I don't want to eat leaves," he said: he turns his nose up at a leafy branch
P["p4"] = svg("#e6f7d8", savanna("#e6f7d8") + acacia(470, 470, .95) + giraffe(220, 580, 1.0, -95, 220, "yuck", flip=True, head_rot=-15))

# p5 he tried eating grass just like a deer, but bending down hurt his neck
P["p5"] = svg("#dff3ff", savanna() + deer(530, 560, .5, True, True) + giraffe(150, 580, .9, 35, 180, "ouch")
    + part("twinkle", f'<path d="M210 300 l10 -24 l10 24 l24 -6 l-18 18 l18 18 l-24 -6 l-10 24 l-10 -24 l-24 6 l18 -18 l-18 -18 Z" fill="#ff5b5b" {O4}/>'))

# p6 he tried to eat ants just like an anteater, but the ants bit his tongue
P["p6"] = svg("#ffe9c2", savanna("#ffe9c2", gc="#e0c27a") + anteater(505, 560, .6) + anthill(260, 560, 1.0) + giraffe(110, 580, .8, 40, 210, "ouch", tongue_out=True)
    + stars([(330, 360, .9), (370, 320, .7)], "#ff5b5b"))

# p7 he tried eating honey just like a bear, but the bees stung his nose
P["p7"] = svg("#e6f7d8", savanna("#e6f7d8") + biped(480, 580, .8, "bear", ((-34, -160), (34, -160)), "happy", held=honeypot(0, -130, .7)) + hive(300, 160, .8)
    + giraffe(170, 590, .9, -40, 200, "ouch", nose=True) + "".join(bee(x, y, .5) for x, y in ((330, 270), (380, 230), (300, 330))))

# p8 he tried to eat fish just like an otter, but he fell in the water and got very wet
P["p8"] = svg("#bfe6ff", f'<rect width="600" height="600" fill="#bfe6ff"/><rect y="260" width="600" height="340" fill="#5ab8e6"/>' + waves(260)
    + OT(470, 330, .8, True) + fish(380, 470, .6) + cut_below(giraffe(250, 760, 1.0, -70, 210, "sad", wet=True), 420, "pond") + splash(180, 430, 1.4))

# p9 he tried eating bugs just like a frog, but his tongue was not fast enough
P["p9"] = svg("#dff3ff", savanna() + frog(470, 540, .9) + giraffe(200, 590, .9, -55, 210, "happy", tongue_out=True)
    + part("drift", fly(380, 140, .7) + fly(470, 210, .6, 30)) + f'<path d="M360 180 q-30 30 -60 20" fill="none" stroke="{K}" stroke-width="4" stroke-dasharray="8 8"/>')

# p10 he tried to eat seeds just like a bird, but his lips were too big to pick up the seeds
P["p10"] = svg("#ffe9c2", savanna("#ffe9c2", gc="#e0c27a") + seeds(420, 560, 14)
    + A.bird(545, 560, .5, "#2f9be1", "#bfe6ff", "#1f6fb5", flip=True) + giraffe(150, 590, .9, 45, 240, "sad"))

# p11 Giraffe was still hungry: he bit into the green leaves hanging from the tree
P["p11"] = svg("#dff3ff", savanna() + acacia(380, 520, 1.25) + giraffe(200, 590, .9, -60, 250, "munch")
    + leaves([(330, 150, 20), (350, 180, -20), (310, 200, 40)]))

# p12 "Delicious," he said. "Leaves are the best food." A close-up with a mouthful of leaves and hearts
P["p12"] = svg("#e6f7d8", savanna("#e6f7d8") + acacia(470, 520, 1.1) + giraffe(210, 600, 1.05, -72, 200, "munch")
    + leaves([(330, 170, 10), (360, 190, -30)]) + heart(120, 200, .8) + heart(520, 120, .6))

save("whats-for-dinner", P)
