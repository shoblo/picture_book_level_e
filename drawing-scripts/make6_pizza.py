"""Making Pizza — new pictures for Picture books 6th.
Nina makes pizza with Mom in a bright kitchen: rolling the dough flat and round, tossing it up, a "Plop!"
when it lands on her head, trying again on a split loaf of bread, sauce, cheese and pepperoni, the oven,
and a big happy bite.  Moving parts: eyes blink, the dough and steam bob, cheese and stars twinkle."""
from b6lib import *

GIRL = "nina"

def kitchen(bg="#fff1d6"):
    tiles = "".join(f'<rect x="{x}" y="{y}" width="56" height="56" fill="none" stroke="#f2d6a8" stroke-width="3"/>' for x in range(0, 600, 60) for y in range(200, 420, 60))
    return f'<rect width="600" height="600" fill="{bg}"/>{tiles}' + "".join(f'<rect x="{x}" y="30" width="120" height="140" rx="10" fill="#c98a4b" {O4}/><circle cx="{x + 100}" cy="100" r="7" fill="#ffd23f"/>' for x in (20, 160, 440))

def counter(y=430):
    return f'<rect y="{y}" width="600" height="{600 - y}" fill="#9aa3ad" {O}/><rect y="{y}" width="600" height="24" fill="#c7cfd8" {O4}/>'

def dough(x, y, rx=110, ry=30, c="#f6e6c0"):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" {O}/>'

def rollingpin(x, y, s=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-80" y="-18" width="160" height="36" rx="18" fill="#e0a85a" {O}/><rect x="-120" y="-8" width="44" height="16" rx="8" fill="#c98a4b" {O4}/><rect x="76" y="-8" width="44" height="16" rx="8" fill="#c98a4b" {O4}/></g>'

def bread(x, y, s=1, top=""):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-150 0 Q-160 -50 -100 -56 H100 Q160 -50 150 0 Z" fill="#e0a85a" {O}/><path d="M-140 -30 Q0 -50 140 -30" fill="none" stroke="#f6e6c0" stroke-width="22"/>{top}</g>'

def sauce_top():
    return '<path d="M-130 -36 Q0 -58 130 -36" fill="none" stroke="#d93a2a" stroke-width="24"/>'

def cheese_top():
    return sauce_top() + part("twinkle", "".join(f'<path d="M{x} -46 l14 -6" stroke="#fff6b0" stroke-width="7"/>' for x in range(-120, 130, 22)))

def pepperoni_top():
    return cheese_top() + "".join(f'<circle cx="{x}" cy="-44" r="14" fill="#c0302a" stroke="#2b2118" stroke-width="3"/>' for x in (-100, -50, 0, 50, 100))

def bowl(x, y, c="#fff", fill="#d93a2a"):
    return f'<path d="M{x - 50} {y - 40} Q{x - 46} {y} {x} {y} Q{x + 46} {y} {x + 50} {y - 40} Z" fill="{c}" {O4}/><ellipse cx="{x}" cy="{y - 40}" rx="50" ry="10" fill="{fill}" {O4}/>'

def oven(x, y, open_=False, inside=""):
    g = f'<rect x="{x - 150}" y="{y - 300}" width="300" height="300" rx="14" fill="#d7dde3" {O}/>' + "".join(f'<circle cx="{x - 90 + k * 60}" cy="{y - 270}" r="12" fill="#3d4b5c" {O4}/>' for k in range(4))
    if open_:
        g += f'<rect x="{x - 120}" y="{y - 230}" width="240" height="160" rx="10" fill="#ff9f43" {O4}/>{inside}<path d="M{x - 130} {y - 60} L{x - 150} {y + 10} H{x + 150} L{x + 130} {y - 60} Z" fill="#9aa3ad" {O}/>'
    else:
        g += f'<rect x="{x - 120}" y="{y - 230}" width="240" height="160" rx="10" fill="#3d4b5c" {O4}/>{inside}'
    return g

def nina(x, y, s=.62, expr="happy", wave=False, over="", hat=""):
    return person(GIRL, x, y, s, expr=expr, wave=wave, over=over + apronbib(), hat=hat)

def apronbib():
    return f'<path d="M-46 -380 H46 L54 -240 H-54 Z" fill="#fff" {O4}/><rect x="-24" y="-320" width="48" height="30" rx="6" fill="none" stroke="#ff5fa2" stroke-width="4"/>'

def steam(x, y, s=1):
    return part("bob", f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="#fff" stroke-width="7" opacity=".9"><path d="M-24 0 q-14 -20 0 -40 q14 -20 0 -40"/><path d="M0 -6 q-14 -20 0 -40 q14 -20 0 -40"/><path d="M24 0 q-14 -20 0 -40 q14 -20 0 -40"/></g>')

P = {}
# cover: Nina proudly holds up a finished pepperoni pizza bread, still steaming
P["cover"] = svg("#fff1d6", kitchen() + counter(470) + nina(300, 590, .72, expr="excited", over=f'<g transform="translate(0 -230)">{bread(0, 0, .85, pepperoni_top())}</g>') + steam(470, 330, .8))

# p3 I am making pizza: Mom and Nina at the counter with the dough ball, sauce, cheese and pepperoni
P["p3"] = svg("#fff1d6", kitchen() + cut_below(person("mom", 420, 640, .7) + nina(200, 650, .6, wave=True), 470, "start") + counter(470)
    + dough(300, 470, 60, 40) + bowl(110, 560) + bowl(480, 560, "#fff", "#fff6b0") + bowl(560, 590, "#7cc7ff", "#c0302a"))

# p4 flat and round: Nina rolls the dough into a big circle with a rolling pin
P["p4"] = svg("#fff1d6", kitchen() + cut_below(nina(300, 660, .66, expr="smile"), 470, "roll") + counter(470) + dough(300, 530, 170, 46) + rollingpin(300, 500, 1, -8))

# p5 toss: Nina throws the dough up high — careful!
P["p5"] = svg("#fff1d6", kitchen() + cut_below(nina(300, 680, .7, expr="excited", wave=True), 470, "toss") + counter(470) + rollingpin(470, 520, .7, 10)
    + part("bob", f'<g transform="rotate(-12 380 130)">{dough(380, 130, 110, 34)}</g>') + f'<path d="M380 200 v60 M350 210 l-10 40 M410 210 l10 40" stroke="#fff" stroke-width="8" stroke-dasharray="10 10"/>')

# p6 Plop! The dough lands right on top of Nina's head and drapes over her hair
P["p6"] = svg("#ffe9e9", kitchen("#ffe9e9") + cut_below(nina(300, 680, .7, expr="scared", hat=f'<path d="M-150 -40 Q-140 -150 0 -150 Q140 -150 150 -40 Q120 -10 90 -50 Q60 0 20 -40 Q-20 0 -60 -40 Q-100 0 -150 -40 Z" fill="#f6e6c0" {O}/>'), 470, "plop")
    + counter(470) + soundword(470, 130, "PLOP!", 54, "#fff", 8, "#ff8a1f"))

# p7 try again: Mom slices a long loaf in half; Nina watches with a grin
P["p7"] = svg("#fff1d6", kitchen() + cut_below(person("mom", 400, 640, .72) + nina(150, 650, .6, expr="smile"), 470, "again") + counter(470)
    + bread(330, 540, .8) + f'<g transform="translate(330 430) rotate(10)"><rect x="-8" y="-10" width="16" height="50" rx="6" fill="{K}"/><path d="M-8 -10 L-6 -110 Q12 -90 8 -10 Z" fill="#d7dde3" {O4}/></g>')

# p8 sauce: Nina spoons red sauce over the bread — not too much!
P["p8"] = svg("#fff1d6", kitchen() + cut_below(nina(300, 660, .66, expr="smile"), 470, "sauce") + counter(470) + bread(300, 560, 1.0, sauce_top()) + bowl(520, 560)
    + f'<path d="M380 470 L430 400" stroke="{K}" stroke-width="12"/><path d="M380 470 L430 400" stroke="#c9ced6" stroke-width="6"/><ellipse cx="376" cy="478" rx="16" ry="10" fill="#d93a2a" {O4}/>')

# p9 cheese: a snowfall of grated cheese sprinkles from Nina's fingers
P["p9"] = svg("#fff1d6", kitchen() + cut_below(nina(300, 660, .66, expr="excited"), 470, "cheese") + counter(470) + bread(300, 560, 1.0, cheese_top())
    + part("bob", "".join(f'<path d="M{x} {y} l12 -5" stroke="#f2d75a" stroke-width="7"/>' for x, y in ((280, 430), (300, 450), (320, 425), (340, 455), (260, 455)))) + bowl(520, 560, "#fff", "#fff6b0"))

# p10 pepperoni: round red slices go on top in a neat row
P["p10"] = svg("#fff1d6", kitchen() + cut_below(nina(300, 660, .66, expr="smile"), 470, "pep") + counter(470) + bread(300, 560, 1.0, pepperoni_top()) + bowl(90, 560, "#7cc7ff", "#c0302a")
    + f'<circle cx="390" cy="440" r="16" fill="#c0302a" stroke="{K}" stroke-width="3"/>')

# p11 the oven: Mom slides the pizza in; it bakes; Mom lifts it out with oven mitts
P["p11"] = svg("#fff1d6", kitchen() + f'<rect y="470" width="600" height="130" fill="#e0a87a"/>' + oven(220, 590, True, bread(220, 450, .55, pepperoni_top())) + steam(220, 330, .8)
    + person("mom", 470, 590, .66, over=f'<rect x="-120" y="-250" width="44" height="50" rx="18" fill="#ef4b3c" {O4}/>') + nina(560, 600, .45, expr="excited"))

# p12 I made pizza! Nina takes a giant happy bite at the table
P["p12"] = svg("#fff4c9", kitchen("#fff4c9") + cut_below(nina(300, 660, .78, expr="smile", over=f'<g transform="translate(0 -360) rotate(-8)">{bread(0, 0, .55, pepperoni_top())}</g>'), 480, "bite")
    + table(300, 600, 500, 120, "#e8b468", "#ff9fc0") + part("twinkle", stars([(110, 230, .8), (500, 240, .8)], "#ffd23f")))

save("making-pizza", P)
