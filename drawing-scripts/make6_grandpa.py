"""A Week with Grandpa — new pictures for Picture books 6th.
Sam spends a week with Grandpa: fishing off a little dock, a catch at the ball game, a long-neck dinosaur
at the museum, three hippos at the zoo, splashing at the beach, popcorn at the movies, a lazy Saturday, and
Dad's car at the gate.  Roster people from b5lib, a borrowed hippo (make_zoo4.py), a new dinosaur.
Moving parts: eyes blink, the fish and ball bob, waves drift, the dinosaur's tail wags, popcorn twinkles."""
from b6lib import *

hippo = borrow6("make_zoo4.py", ["hippo"])["hippo"]

def rod(hx, hy, tx, ty, line_to=None):
    """a fishing rod held at hx,hy with its tip at tx,ty, and a line hanging to line_to"""
    g = f'<path d="M{hx} {hy} L{tx} {ty}" stroke="{K}" stroke-width="12"/><path d="M{hx} {hy} L{tx} {ty}" stroke="#a0683a" stroke-width="6"/><circle cx="{hx + (tx - hx) * .12:.0f}" cy="{hy + (ty - hy) * .12:.0f}" r="9" fill="#3d4b5c" {O4}/>'
    if line_to:
        lx, ly = line_to
        g += f'<path d="M{tx} {ty} Q{(tx + lx) / 2} {ty} {lx} {ly}" fill="none" stroke="{K}" stroke-width="3"/>'
    return g

def pond_scene(bg="#cdeeff"):
    return (f'<rect width="600" height="600" fill="{bg}"/>' + hills(330, "#9ad66a", "#7cc25a")
            + f'<path d="M-10 380 Q300 350 610 380 V610 H-10 Z" fill="#5ab8e6" {O}/>'
            + part("drift", '<path d="M60 450 q20 -10 40 0 M380 520 q20 -10 40 0 M230 560 q20 -10 40 0" fill="none" stroke="#fff" stroke-width="6"/>'))

def dock(x, y, w=300):
    posts = "".join(f'<rect x="{x + k}" y="{y}" width="20" height="120" fill="#8a5a33" {O4}/>' for k in (20, w - 40))
    return posts + f'<rect x="{x}" y="{y - 24}" width="{w}" height="30" rx="6" fill="#c98a4b" {O}/>' + "".join(f'<path d="M{x + k} {y - 24} V{y + 6}" stroke="{K}" stroke-width="3" opacity=".4"/>' for k in range(50, w, 50))

def dino(x, y, s=1, c="#7fcf6a", c2="#bfe8a4"):
    """a friendly long-neck dinosaur statue, feet at x,y, facing left"""
    g = (part("wag", f'<path d="M120 -150 Q260 -150 330 -60" fill="none" stroke="{K}" stroke-width="56"/><path d="M120 -150 Q260 -150 330 -60" fill="none" stroke="{c}" stroke-width="42"/>', "0% 20%")
         + "".join(f'<rect x="{lx}" y="-120" width="50" height="120" rx="16" fill="{c}" {O}/>' for lx in (-110, -40, 50, 110))
         + f'<ellipse cx="0" cy="-160" rx="170" ry="90" fill="{c}" {O}/><ellipse cx="-10" cy="-120" rx="110" ry="40" fill="{c2}"/>'
         + f'<path d="M-120 -200 Q-200 -300 -190 -420" fill="none" stroke="{K}" stroke-width="66"/><path d="M-120 -200 Q-200 -300 -190 -420" fill="none" stroke="{c}" stroke-width="52"/>'
         + f'<ellipse cx="-210" cy="-440" rx="62" ry="40" fill="{c}" {O}/>' + part("blink", f'<circle cx="-224" cy="-452" r="9" fill="{K}"/>')
         + f'<path d="M-260 -428 Q-240 -416 -220 -424" fill="none" stroke="{K}" stroke-width="5"/>'
         + "".join(f'<circle cx="{dx}" cy="{dy}" r="14" fill="{c2}" {O4}/>' for dx, dy in ((-60, -210), (0, -230), (60, -215), (110, -190))))
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'

def fence(y, c="#c98a4b", h=90):
    return (f'<rect x="-10" y="{y - h}" width="620" height="18" fill="{c}" {O4}/><rect x="-10" y="{y - h / 2}" width="620" height="18" fill="{c}" {O4}/>'
            + "".join(f'<rect x="{x}" y="{y - h - 20}" width="24" height="{h + 20}" rx="6" fill="{c}" {O4}/>' for x in range(10, 600, 90)))

def bleachers(top=150, rows=4, cols=("#ef4b3c", "#2f9be1", "#ffd23f", "#3fbf7f")):
    return "".join(f'<rect x="-10" y="{top + k * 70}" width="620" height="40" fill="{cols[k % len(cols)]}" {O4}/><rect x="-10" y="{top + k * 70 + 40}" width="620" height="30" fill="#d7dde3" {O4}/>' for k in range(rows))

def mitt(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-40 30 Q-60 -30 -30 -60 Q0 -80 30 -60 Q60 -30 40 30 Z" fill="#c9783a" {O}/>'
            f'<path d="M-20 -50 V0 M0 -58 V0 M20 -50 V0" stroke="{K}" stroke-width="4" opacity=".5"/></g>')

def baseball(x, y, r=22):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" {O4}/><path d="M{x - r * .6} {y - r * .7} q{r * .4} {r * .7} 0 {r * 1.4} M{x + r * .6} {y - r * .7} q{-r * .4} {r * .7} 0 {r * 1.4}" fill="none" stroke="#ef4b3c" stroke-width="3"/>'

def popcorn(x, y, s=1):
    kern = "".join(f'<circle cx="{cx}" cy="{cy}" r="16" fill="#fff8dc" {O4}/>' for cx, cy in ((-30, -96), (0, -106), (28, -96), (-14, -120), (16, -122)))
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("twinkle", kern) + f'<path d="M-44 -90 L-34 0 H34 L44 -90 Z" fill="#fff" {O}/>'
            + "".join(f'<path d="M{a} -90 L{a * .78:.0f} 0" stroke="#ef3b2c" stroke-width="12"/>' for a in (-24, 0, 24)) + f'<path d="M-44 -90 L-34 0 H34 L44 -90 Z" fill="none" {O}/></g>')

P = {}
# cover: Grandpa and Sam stride along hand in hand under a row of seven little day-flags
flags = "".join(f'<path d="M{50 + k * 78} 70 l30 50 l30 -50 Z" fill="{c}" {O4}/>' for k, c in enumerate(("#ef4b3c", "#ff8a1f", "#ffd23f", "#3fbf7f", "#2f9be1", "#7c4dff", "#ff5fa2")))
P["cover"] = svg("#dff3ff", yard("#dff3ff", 440) + f'<path d="M20 74 Q300 100 580 74" fill="none" stroke="{K}" stroke-width="4"/>' + flags
    + person("grandpa", 220, 580, .78, wave=True) + person("sam", 380, 580, .6) + sun(520, 190, 34, True))

# p3 Sunday fishing: Sam stands on the dock and hauls up a flapping orange fish; Grandpa sits with his own rod
P["p3"] = svg("#cdeeff", pond_scene() + dock(160, 410, 380)
    + person("grandpa", 490, 400, .55, over=rod(92, -226, 230, -330, (220, 140)))
    + person("sam", 220, 400, .58, expr="excited", over=rod(92, -226, 250, -470))
    + f'<path d="M365 128 Q380 170 372 222" fill="none" stroke="{K}" stroke-width="3"/>' + part("bob", fish(372, 250, .55, "#ff7a1a", "#ffd23f")))

# p4 Monday ball game: a fly ball drops into Sam's mitt in front of the stands; Grandpa claps
P["p4"] = svg("#bfe6ff", bleachers(150) + f'<rect y="430" width="600" height="170" fill="#7cc25a"/><path d="M0 430 H600" stroke="{K}" stroke-width="6"/>'
    + person("grandpa", 160, 590, .72, expr="excited") + person("sam", 420, 590, .72, wave=True, expr="excited")
    + mitt(512, 236, .9, 10) + f'<path d="M80 80 Q300 -20 500 200" fill="none" stroke="#fff" stroke-width="7" stroke-dasharray="14 14"/>' + part("bob", baseball(505, 210)))

# p5 Tuesday museum: a long-neck dinosaur on a plinth; Sam points up, Grandpa holds the map
P["p5"] = svg("#f1e7ff", f'<rect width="600" height="600" fill="#f1e7ff"/><rect y="470" width="600" height="130" fill="#d7c9ee"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>'
    + "".join(f'<rect x="{x}" y="60" width="40" height="410" fill="#e4d8f7" {O4}/>' for x in (20, 540))
    + f'<rect x="150" y="420" width="420" height="60" rx="8" fill="#b8b0a6" {O}/>' + dino(380, 420, .78)
    + person("sam", 80, 590, .6, wave=True) + person("grandpa", 230, 590, .62))

# p6 Wednesday zoo: three hippos wallow in their pool behind the fence
P["p6"] = svg("#e6f7d8", f'<rect width="600" height="600" fill="#e6f7d8"/><path d="M-10 250 Q300 210 610 250 V430 H-10 Z" fill="#7ccbe8" {O}/>'
    + part("drift", '<path d="M80 300 q20 -10 40 0 M420 280 q20 -10 40 0" fill="none" stroke="#fff" stroke-width="6"/>')
    + hippo(130, 385, .7) + hippo(320, 360, .6) + hippo(480, 395, .75) + f'<path d="M-10 350 Q300 330 610 350 V430 H-10 Z" fill="#7ccbe8"/>'
    + fence(480) + f'<rect y="480" width="600" height="120" fill="#e3c38a"/><path d="M0 480 H600" stroke="{K}" stroke-width="5"/>'
    + cut_below(person("sam", 220, 760, .62, wave=True) + person("grandpa", 400, 780, .66), 600, "zoofront"))

# p7 Thursday beach: Sam and Grandpa jump a wave together, splashes flying
P["p7"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + sun(90, 90, 44, True)
    + person("grandpa", 380, 520, .66, expr="excited", wave=True) + person("sam", 210, 500, .56, expr="excited", wave=True)
    + waves(470) + splash(150, 470, .9) + splash(450, 480, .8) + f'<rect y="560" width="600" height="40" fill="#f2d79a"/>')

# p8 Friday movies: in the dark theatre they share a giant striped popcorn tub; the screen glows
seats = "".join(f'<rect x="{x}" y="470" width="130" height="140" rx="30" fill="#b8322a" {O}/>' for x in (20, 170, 320, 470))
P["p8"] = svg("#3a2a5a", f'<rect x="60" y="30" width="480" height="170" rx="14" fill="#fff6c8" {O}/>' + part("twinkle", stars([(150, 90, 1), (300, 120, 1.2), (450, 80, .9)], "#ffd23f"))
    + bust("grandpa", 190, 370, .62, expr="happy") + bust("sam", 400, 390, .52, expr="excited") + seats
    + popcorn(300, 480, 1.1))

# p9 Saturday: Sam sleeps in late (the clock says 10 o'clock); Grandpa dozes in his armchair
P["p9"] = svg("#fff1d6", room("#fff1d6", "#d9a066", 470, None) + clockface(300, 120, 56, 10, 0)
    + B3.bed(170, 580, 1.0, "#2f9be1", "#ffd23f") + cut_below(bust("sam", 110, 420, .4, expr="sleepy"), 452, "late") + f'<path d="M50 446 Q180 430 320 444 V540 H50 Z" fill="#ffd23f" {O}/>'
    + zzz(190, 300, .8) + armchair(470, 590, 1.0, "#3fbf7f", "#2f9f6a") + cut_below(bust("grandpa", 470, 380, .5, expr="sleepy"), 470, "doze")
    + f'<rect x="390" y="460" width="160" height="40" rx="14" fill="#3fbf7f" {O}/>' + zzz(540, 260, .7))

# p10 after dinner: Dad's car at the gate under an evening sky; Sam waves goodbye to Grandpa
P["p10"] = svg("#ffcf9e", f'<rect width="600" height="600" fill="#ffcf9e"/>' + moon(520, 80, 34) + house(330, 430, 240, 190, "#ffd27a", "#ef6f6c")
    + f'<rect y="430" width="600" height="170" fill="#9ad66a"/><rect y="500" width="600" height="100" fill="#7d8794"/><path d="M0 430 H600" stroke="{K}" stroke-width="5"/>'
    + V.familycar(150, 580, .9, "#2f9be1", ((ROSTER["dad"][0], ROSTER["dad"][1], .6),))
    + person("sam", 320, 560, .5, wave=True) + person("grandpa", 470, 560, .62, wave=True))

save("a-week-with-grandpa", P)
