"""City Places — new pictures for Picture books 6th.
A friendly city tour: a river city with a bridge, a playground park, a clothes store, the zoo, a glass
skyscraper at rush hour, a ball stadium, a parking garage, and a three-window "what do you do?" page.
Moving parts: eyes blink, the swing swings (tilt), flags and the ball bob, clouds drift, cars bob."""
from b6lib import *

def swingset(x, y, rider=""):
    return (f'<path d="M{x - 120} {y} L{x - 90} {y - 260} H{x + 90} L{x + 120} {y}" fill="none" stroke="{K}" stroke-width="16"/><path d="M{x - 120} {y} L{x - 90} {y - 260} H{x + 90} L{x + 120} {y}" fill="none" stroke="#ef4b3c" stroke-width="8"/>'
            + part("tilt", f'<path d="M{x - 20} {y - 260} V{y - 90} M{x + 40} {y - 260} V{y - 90}" stroke="{K}" stroke-width="4"/><rect x="{x - 34}" y="{y - 96}" width="88" height="16" rx="6" fill="#ffd23f" {O4}/>{rider}', "50% 0%"))

def slide(x, y):
    return (f'<path d="M{x} {y} V{y - 200} M{x + 50} {y} V{y - 200}" stroke="{K}" stroke-width="10"/>' + "".join(f'<path d="M{x} {y - k} h50" stroke="{K}" stroke-width="7"/>' for k in range(40, 200, 40))
            + f'<path d="M{x + 50} {y - 200} Q{x + 120} {y - 180} {x + 200} {y - 10}" fill="none" stroke="{K}" stroke-width="30"/><path d="M{x + 50} {y - 200} Q{x + 120} {y - 180} {x + 200} {y - 10}" fill="none" stroke="#2f9be1" stroke-width="20"/>')

def rack(x, y, cols):
    shirts = "".join(f'<g transform="translate({x + 20 + k * 50} {y + 10})"><path d="M-22 0 L-40 14 L-32 32 L-22 26 V80 H22 V26 L32 32 L40 14 L22 0 Q0 12 -22 0 Z" fill="{c}" {O4}/></g>' for k, c in enumerate(cols))
    return f'<path d="M{x - 10} {y} H{x + 10 + 50 * len(cols)} M{x} {y} V{y + 170} M{x + 50 * len(cols)} {y} V{y + 170}" stroke="{K}" stroke-width="8"/>{shirts}'

def tower(x, y, w=200, h=520, c="#7fc6e8"):
    stripes = "".join(f'<path d="M{x} {y - k} H{x + w}" stroke="#bfe6f7" stroke-width="5"/>' for k in range(40, h, 40))
    cols = "".join(f'<path d="M{x + k} {y} V{y - h}" stroke="#5aa8d0" stroke-width="4"/>' for k in range(40, w, 40))
    return f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{c}" {O}/>{stripes}{cols}<path d="M{x + 20} {y - h + 40} l60 -30" stroke="#fff" stroke-width="10" opacity=".7"/><rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="none" {O}/>'

def briefcase(hand=(92, -226), c="#8a5a33"):
    hx, hy = hand
    return f'<rect x="{hx - 34}" y="{hy + 6}" width="68" height="50" rx="6" fill="{c}" {O4}/><path d="M{hx - 12} {hy + 6} V{hy - 6} H{hx + 12} V{hy + 6}" fill="none" stroke="{K}" stroke-width="5"/>'

def stadium(y=360):
    seats = "".join(f'<path d="M-10 {y - 200 + k * 34} Q300 {y - 240 + k * 34} 610 {y - 200 + k * 34}" fill="none" stroke="{c}" stroke-width="28"/>' for k, c in enumerate(("#ef4b3c", "#2f9be1", "#ffd23f", "#3fbf7f", "#ff5fa2")))
    dots = "".join(f'<circle cx="{x}" cy="{y - 200 + (x * 7 % 5) * 34 - 6}" r="7" fill="{c}"/>' for x, c in zip(range(20, 600, 38), ("#fff", "#2b2118", "#ffd23f") * 20))
    return f'<rect width="600" height="{y}" fill="#3f6fb5"/>{seats}{dots}<rect y="{y - 30}" width="600" height="{630 - y}" fill="#5fb34a"/><path d="M0 {y - 30} H600" stroke="#fff" stroke-width="10"/>'

def garage_level(y, cars):
    return f'<rect x="-10" y="{y}" width="620" height="24" fill="#b8c0ca" {O4}/>' + "".join(f'<rect x="{x}" y="{y - 150}" width="30" height="150" fill="#d7dde3" {O4}/>' for x in (20, 290, 560)) + cars

P = {}
# cover: the skyline across the river with a park, a store awning and a stadium rim at the front
P["cover"] = svg("#cfe9ff", f'<rect width="600" height="600" fill="#cfe9ff"/>' + part("drift", cloud(140, 90, .8)) + skyline(380, seed=4)
    + tower(380, 380, 120, 330) + f'<rect y="380" width="600" height="220" fill="#9ad66a"/><path d="M-10 470 Q300 440 610 470 V520 Q300 490 -10 520 Z" fill="#5ab8e6" {O}/>'
    + f'<path d="M120 480 Q300 380 480 480" fill="none" stroke="{K}" stroke-width="22"/><path d="M120 480 Q300 380 480 480" fill="none" stroke="#ef6f6c" stroke-width="12"/>'
    + tree(70, 590, .45) + tree(540, 600, .5) + V.familycar(300, 590, .5, "#ffd23f"))

# p3 many places: a bird's-eye river city with a bridge, little buildings, a park and a stadium
blocks = "".join(building(x, y + h, w, h, c) for x, y, w, h, c in ((40, 60, 120, 90, "#ffd27a"), (200, 40, 90, 130, "#b9a0e8"), (330, 70, 110, 80, "#9bb7d4"), (470, 40, 100, 120, "#ff9f6b"), (60, 420, 140, 100, "#9bb7d4"), (420, 430, 130, 110, "#ffd27a")))
P["p3"] = svg("#d7dde3", f'<rect width="600" height="600" fill="#d7dde3"/><path d="M0 190 H600 M0 560 H600 M180 0 V600 M450 0 V600" stroke="#9aa3ad" stroke-width="26"/>' + blocks + f'<path d="M-10 230 Q300 280 610 220 V330 Q300 390 -10 340 Z" fill="#5ab8e6" {O}/>'
    + f'<rect x="270" y="190" width="60" height="200" fill="#c98a4b" {O}/>' + f'<ellipse cx="300" cy="490" rx="80" ry="60" fill="#9ad66a" {O}/>' + tree(280, 500, .25) + tree(330, 490, .22)
    + V.familycar(300, 300, .25, "#ef4b3c") + part("bob", A.bird(120, 300, .22, "#ffffff", "#ffffff", "#d7dde3")))

# p4 park: a slide and a swing in the sun; Mia swings, Leo whooshes down the slide
P["p4"] = svg("#dff3ff", yard("#dff3ff", 440) + sun(520, 80, 40, True) + tree(70, 470, .6)
    + swingset(190, 560, cut_below(kid("mia", 197, 500, .3), 470, "swingk")) + slide(330, 560) + kid("leo", 520, 520, .3, expr="excited") + kid("zoe", 420, 590, .32, wave=True))

# p5 store: racks of bright shirts; Mom holds one up to Sam; a SALE sign on the wall
P["p5"] = svg("#fff1f8", room("#fff1f8", "#d9a066", 480, None) + f'<rect x="360" y="60" width="180" height="70" rx="10" fill="#ef4b3c" {O}/>' + text(450, 112, "SALE", 46, "#fff")
    + rack(40, 180, ("#ef4b3c", "#ffd23f", "#2f9be1", "#3fbf7f")) + rack(330, 200, ("#ff5fa2", "#7c4dff", "#ff8a1f", "#7cc7ff", "#ffd23f"))
    + person("mom", 200, 590, .62, over=f'<g transform="translate(110 -280)"><path d="M-32 0 L-56 20 L-44 44 L-32 36 V110 H32 V36 L44 44 L56 20 L32 0 Q0 18 -32 0 Z" fill="#3fbf7f" {O4}/></g>') + person("sam", 420, 590, .5, expr="excited"))

# p6 zoo: a giraffe and an elephant behind the low fence; Dad lifts Zoe to see
P["p6"] = svg("#e6f7d8", f'<rect width="600" height="600" fill="#e6f7d8"/>' + f'<path d="M-10 420 Q300 400 610 420 V610 H-10 Z" fill="#d9c46a" {O}/>'
    + A.sitter(170, 440, .9, "giraffe") + A.sitter(430, 460, .9, "elephant") + "".join(f'<rect x="{x}" y="420" width="16" height="120" fill="#8a5a33" {O4}/>' for x in range(10, 600, 60))
    + f'<rect x="-10" y="440" width="620" height="16" fill="#8a5a33" {O4}/><rect x="-10" y="490" width="620" height="16" fill="#8a5a33" {O4}/>'
    + cut_below(person("dad", 300, 760, .62) + person("zoe", 300, 520, .42, wave=True), 600, "zoovisit"))

# p7 skyscraper: a giant glass tower; office workers with briefcases stream through its doors
P["p7"] = svg("#cfe9ff", f'<rect width="600" height="600" fill="#cfe9ff"/>' + part("drift", cloud(110, 120, .7)) + tower(180, 560, 240, 560)
    + f'<rect x="250" y="470" width="100" height="90" fill="#3d4b5c" {O4}/><rect y="560" width="600" height="40" fill="#d7dde3"/>'
    + person("uncle", 110, 590, .5, over=briefcase()) + person("aunt", 470, 590, .5, over=briefcase((92, -226), "#3d4b5c")) + person("ben", 540, 600, .44, over=briefcase()))

# p8 stadium: a packed stadium; a player kicks the ball across the green
P["p8"] = svg("#3f6fb5", stadium(330) + part("bob", f'<circle cx="370" cy="330" r="24" fill="#fff" {O4}/><path d="M358 320 l12 -8 l12 8 l-4 14 h-16 Z" fill="{K}"/>')
    + person("leo", 230, 590, .62, colors=dict(shirt="#ef4b3c", pants="#ffffff"), wave=True) + person("nina", 470, 580, .5, colors=dict(shirt="#2f9be1", pants="#ffffff"))
    + f'<rect x="510" y="390" width="100" height="80" fill="none" stroke="#fff" stroke-width="8"/>')

# p9 parking garage: two floors of cars and a car rolling up the ramp
P["p9"] = svg("#e8eef5", f'<rect width="600" height="600" fill="#e8eef5"/>'
    + garage_level(250, V.familycar(150, 240, .55, "#ef4b3c") + V.familycar(430, 240, .55, "#ffd23f"))
    + garage_level(500, V.familycar(150, 490, .55, "#3fbf7f") + V.familycar(440, 490, .55, "#7c4dff"))
    + f'<path d="M0 524 H600" stroke="#ffd23f" stroke-width="6" stroke-dasharray="30 20"/>' + text(540, 70, "P", 80, "#2f9be1", extra=f'stroke="{K}" stroke-width="3"'))

# p10 what do you do in the city?  Three round windows (park, store, tower) and Mia wondering
P["p10"] = svg("#fff4e0", f'<rect width="600" height="600" fill="#fff4e0"/>'
    + in_circle(yard("#dff3ff", 160) + swingset(110, 220), 110, 120, 90, "c1") + f'<circle cx="110" cy="120" r="90" fill="none" {O}/>'
    + in_circle(f'<rect width="600" height="600" fill="#fff1f8"/>' + rack(240, 70, ("#ef4b3c", "#ffd23f")), 300, 120, 90, "c2") + f'<circle cx="300" cy="120" r="90" fill="none" {O}/>'
    + in_circle(f'<rect width="600" height="600" fill="#cfe9ff"/>' + tower(440, 220, 80, 200), 490, 120, 90, "c3") + f'<circle cx="490" cy="120" r="90" fill="none" {O}/>'
    + person("mia", 300, 590, .6, expr="lookup") + text(470, 380, "?", 90, "#7c4dff", extra=f'stroke="{K}" stroke-width="3"'))

save("city-places", P)
