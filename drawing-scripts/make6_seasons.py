"""The Four Seasons — new pictures for Picture books 6th.
One park through the year: a four-colour season wheel, puddle-jumping under an umbrella in spring rain,
the long-day summer sun, a sandcastle at the beach, the first cool breeze on the swings, carving pumpkin
faces, a windy bike ride through falling leaves, a snowman day, melting snow with new flowers, and one
picture with a corner for every season.  Moving parts: eyes blink, rain and leaves fall (bob / drift),
snow and sun twinkle, flowers and the swing sway (tilt)."""
from b6lib import *

B = borrow6("make_rain.py", ["raincoat_kid"])
B.update(borrow6("make_fall.py", ["leaf", "pumpkin"]))
B.update(borrow6("make_summer.py", ["sandcastle", "bucket"]))
B.update(borrow6("make_winter.py", ["snowman"]))
raincoat_kid, fleaf, pumpkin, sandcastle, bucket, snowman = B["raincoat_kid"], B["leaf"], B["pumpkin"], B["sandcastle"], B["bucket"], B["snowman"]

SPRING, SUMMER, FALL, WINTER = "#c8f0b0", "#fff0a0", "#ffd0a0", "#dcecff"

def falling_leaves(pts, cls="drift"):
    cols = ("#ef4b3c", "#ff8a1f", "#ffd23f", "#c9783a")
    return part(cls, "".join(fleaf(x, y, .8, r, cols[i % 4]) for i, (x, y, r) in enumerate(pts)))

def snowflakes(pts):
    return part("twinkle", "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="#fff" stroke="{K}" stroke-width="2"/>' for x, y in pts))

def bare_tree(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-20 0 L-14 -200 M14 -200 L20 0" stroke="none"/><rect x="-22" y="-220" width="44" height="220" fill="#8a5a33" {O}/>'
            f'<path d="M0 -200 L-90 -300 M0 -200 L90 -310 M0 -220 V-330 M-60 -260 L-100 -250 M60 -270 L110 -260" stroke="{K}" stroke-width="22" fill="none"/>'
            f'<path d="M0 -200 L-90 -300 M0 -200 L90 -310 M0 -220 V-330 M-60 -260 L-100 -250 M60 -270 L110 -260" stroke="#8a5a33" stroke-width="12" fill="none"/></g>')

def puddle(x, y, rx=120):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx / 4:.0f}" fill="#7cc7ff" {O}/>' + part("drift", f'<ellipse cx="{x}" cy="{y}" rx="{rx * .5:.0f}" ry="{rx / 9:.0f}" fill="none" stroke="#fff" stroke-width="5"/>')

def swingset(x, y, rider=""):
    return (f'<path d="M{x - 120} {y} L{x - 90} {y - 260} H{x + 90} L{x + 120} {y}" fill="none" stroke="{K}" stroke-width="16"/><path d="M{x - 120} {y} L{x - 90} {y - 260} H{x + 90} L{x + 120} {y}" fill="none" stroke="#2f9be1" stroke-width="8"/>'
            + part("tilt", f'<path d="M{x - 20} {y - 260} V{y - 90} M{x + 40} {y - 260} V{y - 90}" stroke="{K}" stroke-width="4"/><rect x="{x - 34}" y="{y - 96}" width="88" height="16" rx="6" fill="#ffd23f" {O4}/>{rider}', "50% 0%"))

def quarter(x, y, bg, inner, cid):
    return (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="285" height="285" rx="22"/></clipPath><g clip-path="url(#{cid})"><rect x="{x}" y="{y}" width="285" height="285" fill="{bg}"/>{inner}</g>'
            f'<rect x="{x}" y="{y}" width="285" height="285" rx="22" fill="none" {O}/>')

P = {}
# cover: one tree split into four quarters — blossom, full green, orange and bare with snow
wheel = "".join(f'<path d="M300 320 L{300 + 250 * math.cos(math.radians(a)):.0f} {320 + 250 * math.sin(math.radians(a)):.0f} A250 250 0 0 1 {300 + 250 * math.cos(math.radians(a + 90)):.0f} {320 + 250 * math.sin(math.radians(a + 90)):.0f} Z" fill="{c}" {O}/>'
                for a, c in ((180, SPRING), (270, SUMMER), (0, FALL), (90, WINTER)))
P["cover"] = svg("#ffffff", f'<rect width="600" height="600" fill="#fff6e8"/>' + wheel + tree(300, 470, .9, fruit="#ff9fc0") + sun(470, 170, 30, True) + snowflakes([(160, 460), (200, 520), (110, 400)])
    + falling_leaves([(460, 450, 10), (500, 400, 40)]))

# p3 there are four seasons: four quarters — a flower, a sun, a leaf and a snowflake, each with a kid
P["p3"] = svg("#ffffff", quarter(10, 10, SPRING, flower(152, 230, 1.0, "#ff5fa2", 120), "s1") + quarter(305, 10, SUMMER, sun(447, 150, 70, True), "s2")
    + quarter(10, 305, FALL, fleaf(152, 447, 3.0, 20, "#ff8a1f"), "s3") + quarter(305, 305, WINTER, snowman(447, 575, .5), "s4"))

# p4 spring rain: a girl in a yellow raincoat splashes in a puddle under her umbrella
P["p4"] = svg("#dcecf5", f'<rect width="600" height="600" fill="#dcecf5"/>' + f'<rect y="420" width="600" height="180" fill="#9ad66a"/>' + B3.rain(26, "#5aa9e6", 0, 420, 2)
    + puddle(300, 560, 200) + raincoat_kid(300, 560, .8, "#ffd23f", "#ef4b3c", umb=("#ff5fa2", "#ffffff"), expr="excited") + flower(80, 520, .6, "#ff5fa2", 60) + flower(530, 520, .6, "#7c4dff", 60))

# p5 longer days: a big sun high over the park in the long evening, kids still playing
P["p5"] = svg("#fff3c0", f'<rect width="600" height="600" fill="#fff3c0"/>' + sun(300, 130, 80, True) + hills(420, "#b8e48a", "#9ad66a") + f'<rect y="470" width="600" height="130" fill="#8bd46a"/>'
    + person("leo", 160, 590, .5, wave=True) + person("zoe", 420, 590, .5, wave=True) + clockface(520, 330, 40, 8, 0))

# p6 summer at the beach: a sandcastle with a flag, a bucket and spade, two kids building
P["p6"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + sun(510, 90, 44, True) + f'<rect y="230" width="600" height="120" fill="#5ab8e6"/>'
    + part("drift", '<path d="M60 280 q30 -16 60 0 t60 0 M340 300 q30 -16 60 0 t60 0" fill="none" stroke="#fff" stroke-width="7"/>') + f'<path d="M-10 340 Q300 310 610 340 V610 H-10 Z" fill="#f2d79a" {O}/>'
    + sandcastle(300, 560, 1.1) + bucket(480, 560, .9) + person("sam", 120, 590, .5, hat=strawhat(), expr="excited") + person("mia", 520, 600, .45))

# p7 it starts to cool off: on the swings in jackets as the first leaves fall
P["p7"] = svg("#ffe6c4", yard("#ffe6c4", 460) + tree(510, 490, .8, fruit=None) + swingset(240, 560, cut_below(kid("nina", 257, 500, .3, expr="excited"), 470, "fallswing"))
    + falling_leaves([(120, 120, 20), (380, 90, -30), (460, 220, 50), (90, 300, 10)]))

# p8 faces on pumpkins: two kids at a table carving smiling pumpkins
P["p8"] = svg("#ffd9b0", room("#ffd9b0", "#c98a4b", 480, None) + cut_below(person("leo", 140, 585, .6) + person("mia", 460, 585, .6, expr="excited"), 430, "carve")
    + table(300, 600, 520, 170, "#e8b468") + jackolantern(250, 420, .5) + pumpkin(360, 420, .5) + falling_leaves([(80, 100, 10), (520, 120, 40)]))

# p9 the winds get colder: a boy in a woolly hat rides his bike as the wind whips the leaves off the trees
P["p9"] = svg("#ffe0c0", yard("#ffe0c0", 440) + bare_tree(90, 470, .8) + V.bike(320, 560, .8, "#7c4dff", (ROSTER["jack"][0], ROSTER["jack"][1], "#3fbf7f"))
    + "".join(f'<path d="M{x} {y} q40 -20 80 0 t80 0" fill="none" stroke="#fff" stroke-width="7"/>' for x, y in ((360, 150), (300, 230))) + falling_leaves([(470, 120, 40), (540, 300, -20), (420, 300, 60), (200, 200, 30)], "bob"))

# p10 winter: shorter days, a pink-orange sky; two kids roll a big snowman
P["p10"] = svg("#ffd9c4", f'<rect width="600" height="600" fill="#ffd9c4"/>' + sun(560, 300, 26) + f'<path d="M-10 380 Q300 350 610 380 V610 H-10 Z" fill="#ffffff" {O}/>'
    + snowman(310, 570, .7) + person("zoe", 130, 590, .5, wave=True, hat=f'<path d="M-104 -30 Q-108 -150 0 -152 Q108 -150 104 -30 Z" fill="#ef4b3c" {O}/><circle cx="0" cy="-160" r="24" fill="#fff" {O4}/>')
    + person("kai", 500, 590, .5, hat=f'<path d="M-104 -30 Q-108 -150 0 -152 Q108 -150 104 -30 Z" fill="#2f9be1" {O}/><circle cx="0" cy="-160" r="24" fill="#fff" {O4}/>') + snowflakes([(80, 80), (240, 140), (420, 60)]))

# p11 snow melts, spring again: patches of snow shrink, a stream runs and crocuses pop up
P["p11"] = svg("#dff3ff", yard("#dff3ff", 440) + f'<ellipse cx="140" cy="500" rx="110" ry="26" fill="#fff" {O}/><ellipse cx="470" cy="540" rx="90" ry="20" fill="#fff" {O}/>'
    + f'<path d="M260 610 Q300 520 380 470" fill="none" stroke="#5ab8e6" stroke-width="30"/>' + part("tilt", "".join(flower(x, y, .5, c, 50) for x, y, c in ((90, 590, "#7c4dff"), (200, 560, "#ffd23f"), (420, 600, "#ff5fa2"), (540, 590, "#7c4dff"))), "50% 100%")
    + sun(470, 110, 46, True) + tree(300, 450, .6, fruit="#ff9fc0"))

# p12 fun in all seasons: four quarters with a kid enjoying each season
P["p12"] = svg("#ffffff", quarter(10, 10, SPRING, raincoat_kid(152, 280, .45, "#ffd23f", "#ef4b3c", umb=("#ff5fa2", "#ffffff"), expr="excited"), "f1")
    + quarter(305, 10, SUMMER, person("sam", 447, 290, .42, hat=strawhat(), expr="excited") + sun(540, 70, 26), "f2")
    + quarter(10, 305, FALL, jackolantern(90, 560, .45) + person("mia", 200, 590, .42, expr="excited") + falling_leaves([(60, 360, 20)]), "f3")
    + quarter(305, 305, WINTER, snowman(400, 580, .45) + person("kai", 520, 590, .42, wave=True, expr="excited"), "f4"))

save("the-four-seasons", P)
