"""Hugs — new pictures for Picture books 6th.
Seven friends and their days: Maggie's missing hat, Jamal's lost book, Max's scraped knee, Yoshi's lost
game, Rollo's best friend driving away, Rosie's empty fish bowl, and Billy's birthday, which ends in one
big group hug.  Hugs are drawn as friends squeezed close with an arm around a shoulder and hearts above.
Moving parts: eyes blink, hearts and tears bob, balloons bob, confetti twinkles."""
from b6lib import *

def hugarm(who, x, y, s, tx, ty):
    """a sleeve from the person at x,y (scale s) reaching across to a point tx,ty (picture coordinates)"""
    p, skin, c = ROSTER[who]
    sx, sy = x + 62 * s, y - 360 * s
    mx, my = (sx + tx) / 2, min(sy, ty) - 30 * s
    w = 34 * s
    return (f'<path d="M{sx:.0f} {sy:.0f} Q{mx:.0f} {my:.0f} {tx:.0f} {ty:.0f}" fill="none" stroke="{K}" stroke-width="{w + 12 * s:.0f}"/>'
            f'<path d="M{sx:.0f} {sy:.0f} Q{mx:.0f} {my:.0f} {tx:.0f} {ty:.0f}" fill="none" stroke="{c["shirt"]}" stroke-width="{w:.0f}"/><circle cx="{tx:.0f}" cy="{ty:.0f}" r="{18 * s:.0f}" fill="{skin}" {O4}/>')

def tears(x, y, s=1):
    return part("bob", f'<path d="M{x - 40 * s} {y} q-6 14 0 20 q6 -6 0 -20 Z M{x + 40 * s} {y} q-6 14 0 20 q6 -6 0 -20 Z" fill="#7cc7ff" {O4}/>')

def hug(a, b, x, y, s=.6, gap=110, ea="smile", eb="smile"):
    """person a hugs person b (b on the right)"""
    return person(b, x + gap * s / .6, y, s, expr=eb) + person(a, x, y, s, expr=ea) + hugarm(a, x, y, s, x + gap * s / .6 + 70 * s, y - 330 * s)

def hearts3(x, y):
    return heart(x, y, .7) + heart(x - 70, y + 40, .45) + heart(x + 70, y + 30, .5)

P = {}
# cover: four friends squeeze into one big hug under a burst of hearts
P["cover"] = svg("#ffe9f2", f'<rect width="600" height="600" fill="#ffe9f2"/><circle cx="300" cy="330" r="230" fill="#ffd0e0"/>'
    + person("zoe", 150, 590, .62) + person("billy", 450, 590, .62) + person("leo", 240, 590, .64, expr="smile") + person("mia", 360, 590, .62, expr="smile")
    + hugarm("leo", 240, 590, .64, 410, 380) + hearts3(300, 110))

# p3 Maggie: her hat hook by the door is empty; she frowns with her hands on her head
P["p3"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 480, (400, 60)) + f'<rect x="80" y="110" width="140" height="20" rx="6" fill="#a0683a" {O4}/>'
    + "".join(f'<path d="M{x} 130 v24 q0 10 10 10" fill="none" stroke="{K}" stroke-width="6"/>' for x in (110, 150, 190)) + text(150, 220, "?", 60, "#7c4dff")
    + person("zoe", 330, 590, .7, expr="sad") + tears(330, 270, .7) + heart(520, 300, .5))

# p4 Jamal: on his knees he peers under his bed for his favourite book
P["p4"] = svg("#e8f0ff", room("#e8f0ff", "#a98a6a", 470, None) + B3.bed(330, 560, 1.1, "#2f9be1", "#ffd23f")
    + cut_below(person("leo", 140, 680, .62, expr="sad"), 600, "jamal") + text(500, 130, "?", 64, "#7c4dff") + f'<rect x="460" y="520" width="80" height="20" rx="4" fill="#ef4b3c" {O4}/>')

# p5 Max: he trips on the path; a red scrape on his knee and a fallen bike
P["p5"] = svg("#dff3ff", yard("#dff3ff", 440) + f'<path d="M-10 520 Q300 490 610 520 V610 H-10 Z" fill="#d9b47a"/>' + V.bike(450, 560, .6, "#ff8a1f")
    + person("jack", 220, 590, .68, expr="sad", colors=dict(pants="#ffd23f")) + f'<rect x="190" y="500" width="34" height="22" rx="8" fill="#fff" {O4}/><path d="M198 506 h18 M198 516 h18" stroke="#ef8fa3" stroke-width="4"/>'
    + tears(220, 290, .68))

# p6 Yoshi: on the soccer field she sits beside the ball; the scoreboard shows 0 to 3
P["p6"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/><rect y="350" width="600" height="250" fill="#7cc25a"/><path d="M0 350 H600" stroke="#fff" stroke-width="8"/>'
    + f'<rect x="380" y="70" width="180" height="100" rx="12" fill="#3d4b5c" {O}/>' + text(470, 140, "0 - 3", 50, "#ffd23f")
    + f'<rect x="40" y="200" width="200" height="140" fill="none" stroke="#fff" stroke-width="10"/>'
    + person("mia", 300, 590, .68, expr="sad", colors=dict(shirt="#ffd23f")) + f'<circle cx="460" cy="550" r="40" fill="#fff" {O4}/><path d="M446 536 l14 -10 l14 10 l-4 16 h-20 Z" fill="{K}"/>')

# p7 Rollo: he waves sadly from the porch as the moving van pulls away
van = (f'<g transform="translate(430 470)"><rect x="-140" y="-150" width="200" height="130" rx="8" fill="#fff" {O}/><path d="M60 -110 H110 L140 -70 V-20 H60 Z" fill="#ef6f6c" {O}/>'
       + text(-40, -80, "MOVING", 30, "#2f9be1") + "".join(f'<circle cx="{wx}" cy="-16" r="26" fill="#3d4b5c" {O}/><circle cx="{wx}" cy="-16" r="9" fill="#d7dde3"/>' for wx in (-90, 90)) + '</g>')
P["p7"] = svg("#e8f6ff", street("#e8f6ff", 470) + house(-20, 470, 200, 170, "#ffd27a", "#ef6f6c") + part("drift", van)
    + person("sam", 150, 590, .6, expr="sad", wave=True) + cut_below(bust("kai", 528, 396, .2, expr="sad"), 432, "friend"))

# p8 Rosie: she rests her chin by an empty fish bowl, a sad face and a hug on the way
P["p8"] = svg("#f3ecff", room("#f3ecff", "#c9a77a", 470, None) + table(380, 600, 300, 150, "#e8b468")
    + f'<circle cx="400" cy="340" r="70" fill="#dff3ff" {O}/><path d="M340 360 Q400 380 460 360 V400 Q400 420 340 400 Z" fill="#7cc7ff" opacity=".7"/>'
    + person("nina", 170, 590, .7, expr="sad") + tears(170, 268, .7) + heart(530, 160, .6) + heart(470, 120, .4))

# p9 Billy: a good day! Billy grins beside his birthday cake and balloons
P["p9"] = svg("#fff4c9", room("#fff4c9", "#c9a77a", 480, None) + balloons([(110, 140, "#ef4b3c"), (200, 100, "#2f9be1"), (500, 120, "#3fbf7f")], None)
    + table(400, 600, 300, 160, "#e8b468", "#ff9fc0") + cake(400, 410, .7) + person("billy", 180, 590, .7, expr="smile", hat=partyhat()) + confetti(12, 3, 40, 260))

# p10 everybody hugs Billy: the friends crowd around him, hearts floating up
P["p10"] = svg("#ffe9f2", f'<rect width="600" height="600" fill="#ffe9f2"/>' + balloons([(80, 130, "#ffd23f"), (520, 120, "#ff5fa2")], None)
    + person("zoe", 90, 590, .52) + person("jack", 190, 590, .54) + person("nina", 410, 590, .52) + person("sam", 510, 590, .54)
    + person("billy", 300, 600, .6, expr="smile", hat=partyhat()) + hugarm("jack", 190, 590, .54, 300, 400)
    + person("mia", 240, 600, .45, expr="smile") + person("leo", 360, 600, .45, expr="smile") + hearts3(300, 120))

save("hugs", P)
