"""Maddy Loves to March — new pictures for Picture books 6th.
Maddy (Mia from our roster) in a red band jacket and a tall plumed hat marches with her baton through the
bedroom, the living room, down the stairs and hall, out the door and down the street, rests under a tree
with her cat, then hears a real marching band and ends up leading the parade.
Moving parts: eyes blink, the plume and baton twirl (tilt / spin), notes twinkle, the cat's tail wags."""
from b6lib import *

W = borrow6("make_woodsyband.py", ["drum", "horn"])

def shako(c="#2b2b3b", plume="#ffd23f"):
    return (f'<rect x="-70" y="-230" width="140" height="150" rx="10" fill="{c}" {O}/><rect x="-76" y="-100" width="152" height="26" rx="6" fill="#ffd23f" {O4}/>'
            f'<path d="M-30 -170 L0 -140 L30 -170" fill="none" stroke="#ffd23f" stroke-width="10"/>'
            + part("tilt", f'<path d="M0 -230 Q-40 -300 10 -330 Q20 -290 0 -230 Z" fill="{plume}" {O4}/>', "50% 100%"))

def bandjacket(c="#d0222f"):
    buttons = "".join(f'<circle cx="{sx}" cy="{y}" r="7" fill="#ffd23f" stroke="{K}" stroke-width="2"/>' for sx in (-22, 22) for y in (-360, -320, -280))
    return f'<path d="M-66 -384 H66 L70 -246 H-70 Z" fill="{c}" {O}/>{buttons}<path d="M-60 -380 L60 -260" stroke="#fff" stroke-width="14"/><path d="M-70 -246 H70" stroke="#ffd23f" stroke-width="8"/>'

def baton(hx=128, hy=-478):
    return part("tilt", f'<path d="M{hx} {hy} L{hx + 20} {hy - 150}" stroke="{K}" stroke-width="12"/><path d="M{hx} {hy} L{hx + 20} {hy - 150}" stroke="#fff" stroke-width="6"/><circle cx="{hx + 22}" cy="{hy - 158}" r="18" fill="#ffd23f" {O4}/>', "0% 100%")

def maddy(x, y, s=.62, expr="excited", wave=True, extra=""):
    return person("mia", x, y, s, expr=expr, wave=wave, hat=shako(), over=bandjacket() + (baton() if wave else "") + extra, colors=dict(pants="#2b2b3b", shoes="#2b2b3b"))

def bandsman(x, y, s=.55, inst="drum", who="ben"):
    over = bandjacket("#2f6fd0")
    if inst == "horn":
        over += f'<g transform="translate(40 -360) scale(.6)">{W["horn"](0, 0, 1)}</g>'
    g = person(who, x, y, s, hat=shako("#fff", "#ef4b3c"), over=over, colors=dict(pants="#fff", shoes="#2b2b3b"))
    if inst == "drum":
        g += f'<g transform="translate({x} {y - 230 * s}) scale({s * 1.4})">{W["drum"](0, 0, 1)}</g>'
    return g

def stepdots(x0, y0, n=4, dx=60):
    return "".join(f'<ellipse cx="{x0 + k * dx}" cy="{y0 + (k % 2) * 14}" rx="16" ry="8" fill="#fff" opacity=".7"/>' for k in range(n))

def count(x, y):
    return part("twinkle", text(x, y, "1, 2, 3, 4!", 40, "#ef3b2c", extra=f'stroke="{K}" stroke-width="2"'))

P = {}
# cover: Maddy high-steps with her baton up, her cat trotting behind, notes in the air
P["cover"] = svg("#ffe9c9", f'<rect width="600" height="600" fill="#ffe9c9"/><rect y="480" width="600" height="120" fill="#e0a87a"/>' + maddy(300, 590, .74)
    + sidecat(120, 590, .6) + notes([(470, 160, 1), (530, 260, .8), (90, 180, .9)]))

# p3 Maddy loves bands: in her bedroom, a drum and a band poster; she marches round her bed
poster = f'<rect x="60" y="70" width="140" height="170" rx="8" fill="#fff" {O}/>' + f'<g transform="translate(130 220) scale(.32)">{person("ben", 0, 0, 1, hat=shako("#fff", "#ef4b3c"), over=bandjacket("#2f6fd0"))}</g>'
P["p3"] = svg("#ffe9f2", room("#ffe9f2", "#c9a77a", 480, None) + poster + B3.bed(470, 590, .8, "#7c4dff", "#ffd23f") + W["drum"](140, 560, 1.1)
    + maddy(310, 590, .66) + sitcat(560, 590, .35))

# p4 through the house: past the sofa and the lamp, knees high
P["p4"] = svg("#e8f6ff", room("#e8f6ff", "#c9a77a", 480, (420, 70)) + sofa(150, 560, 280, "#3fbf7f", "#2f9f6a")
    + maddy(400, 590, .66) + stepdots(260, 570) + count(150, 110))

# p5 down the stairs: a staircase steps down from left to right; Maddy marches down, the cat watches from the top
stairs = "".join(f'<rect x="{k * 75 - 10}" y="{160 + k * 60}" width="90" height="{600 - 160 - k * 60}" fill="#c98a4b" stroke="{K}" stroke-width="5"/>' for k in range(8))
rail = f'<path d="M0 80 L600 500" stroke="#a0683a" stroke-width="16"/>' + "".join(f'<path d="M{k * 75 + 30} {101 + k * 52} V{160 + k * 60}" stroke="#a0683a" stroke-width="8"/>' for k in range(8))
P["p5"] = svg("#fff4e0", f'<rect width="600" height="600" fill="#fff4e0"/>' + stairs + sitcat(60, 160, .3) + rail + maddy(255, 340, .5) + count(450, 110))

# p6 down the hall: a long hallway of framed pictures; the cat pounces after her
frames = "".join(f'<rect x="{x}" y="120" width="90" height="70" rx="6" fill="#fff" stroke="#c98a4b" stroke-width="8"/>' for x in (60, 230, 400))
P["p6"] = svg("#e9e4ff", room("#e9e4ff", "#a87a5a", 470, None) + frames + rug(300, 540, 260, 40, "#ff8fb1") + maddy(370, 590, .62) + runcat(140, 580, .5, "#9aa3ad", "#eef2f6", "#7d8794"))

# p7 out the door: through the open front door and down the porch steps
P["p7"] = svg("#dff3ff", yard("#dff3ff", 470) + f'<rect x="0" y="80" width="300" height="400" fill="#ffd27a" {O}/>'
    + f'<rect x="90" y="190" width="160" height="290" fill="#3d2a24" {O}/><path d="M90 190 L40 210 V500 L90 480 Z" fill="#2f9be1" {O}/>'
    + "".join(f'<rect x="{60 - k * 10}" y="{480 + k * 30}" width="{230 + k * 20}" height="30" fill="#d7dde3" {O4}/>' for k in range(3))
    + maddy(380, 590, .64) + sitcat(170, 480, .32) + count(450, 110))

# p8 down the street: past the houses and a parked car, waving her baton at a neighbour
P["p8"] = svg("#dff3ff", street("#dff3ff", 470) + house(-20, 470, 200, 160, "#ff9f6b", "#ef6f6c") + house(380, 470, 220, 170, "#9ad6c8", "#3f6fb5")
    + V.familycar(480, 560, .45, "#ffd23f") + maddy(260, 590, .62) + person("grandpa", 120, 560, .45, wave=True) + count(300, 110))

# p9 resting: tired, Maddy sits under a shady tree, hat beside her, the cat curled up in her lap
P["p9"] = svg("#e9f7e0", yard("#e9f7e0", 430) + tree(300, 470, 1.3) + cut_below(bust("mia", 300, 400, .55, expr="sleepy"), 520, "rest")
    + f'<ellipse cx="300" cy="540" rx="120" ry="34" fill="#2b2b3b" {O}/>' + curlcat(300, 520, .45, "#9aa3ad", "#eef2f6", "#7d8794")
    + f'<g transform="translate(450 560) scale(.5)">{shako()}</g>' + zzz(400, 260, .7))

# p10 she hears a band: Maddy jumps up; booms and notes come round the corner
P["p10"] = svg("#e9f7e0", yard("#e9f7e0", 430) + tree(120, 470, 1.0) + f'<g transform="translate(0 -40)">{maddy(300, 600, .62, "excited")}</g>'
    + soundword(480, 160, "BOOM!", 50, "#fff", 8, "#ef4b3c") + notes([(520, 300, 1), (440, 260, .8), (560, 380, .7)]) + f'<path d="M250 590 q20 -20 40 0 M320 590 q20 -20 40 0" fill="none" stroke="{K}" stroke-width="4"/>')

# p11 the parade: a drummer and a horn player in blue march past with a flag; Maddy watches from the curb
flag = f'<path d="M150 380 V100" stroke="{K}" stroke-width="10"/><path d="M150 100 h110 l-20 30 l20 30 h-110 Z" fill="#ffd23f" {O4}/>'
P["p11"] = svg("#dff3ff", street("#dff3ff", 470) + skyline(470, seed=6) + flag + bandsman(160, 590, .55, "horn", "uncle") + bandsman(320, 590, .55, "drum", "ben")
    + bandsman(470, 590, .55, "horn", "dad") + soundword(300, 90, "BOOM!", 40, "#fff", -6, "#2f9be1") + notes([(500, 160, .9)]))

# p12 Maddy leads the parade: in front with her baton high, the band behind her
P["p12"] = svg("#dff3ff", street("#dff3ff", 470) + skyline(470, seed=6) + bandsman(330, 560, .45, "drum", "ben") + bandsman(470, 560, .45, "horn", "dad")
    + maddy(160, 600, .66) + confetti(16, 6, 30, 260) + count(330, 110))

save("maddy-loves-to-march", P)
