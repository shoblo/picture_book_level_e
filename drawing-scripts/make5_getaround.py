"""Getting Around the City — new pictures for Picture books 5th.
One family, many ways to travel: Sam's skateboard, Mia's bike, Mom's car, Dad's subway train, Grandpa's taxi
to the airport, Auntie's city bus, Uncle's ferry boat, and everyone walking to the park together.
Moving parts: wheels spin, eyes blink, the plane drifts, the ferry and waves bob, the bus-stop sign tilts,
flags and leaves sway."""
from b5lib import *

def face(who, scale):
    p, skin, _ = ROSTER[who]
    return (p, skin, scale)

def rider(who):
    p, skin, c = ROSTER[who]
    return (p, skin, c["shirt"])

def taxi(x, y, s=1, who="grandpa"):
    car = V.familycar(0, 0, 1, "#ffd23f", faces=[face(who, .3)])
    return (f'<g transform="translate({x} {y}) scale({s})">' + car
            + f'<rect x="-40" y="-262" width="110" height="44" rx="10" fill="#fff" {O}/>' + text(15, -230, "TAXI", 30)
            + "".join(f'<rect x="{cx}" y="-90" width="26" height="26" fill="{K}"/>' for cx in range(-220, 240, 52)) + '</g>')

def citybus(x, y, s=1, faces=(), c="#2f9be1", c2="#ffffff"):
    """a long city bus facing right, wheels on y; faces: (p, skin) pairs shown in the windows"""
    win = "".join(f'<rect x="{wx}" y="-160" width="58" height="56" rx="8" fill="#cfeaff" {O}/>' for wx in (-200, -130, -60, 10))
    fc = "".join(V.head(p, sk, -171 + i * 70, -128, .18) for i, (p, sk) in enumerate(faces))
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-230 -186 H150 Q190 -186 196 -150 L206 -40 V-20 H-230 Z" fill="{c}" {O}/>' + win + fc
            + f'<rect x="90" y="-170" width="56" height="140" rx="6" fill="#cfeaff" {O}/><path d="M118 -170 V-30" stroke="{K}" stroke-width="4"/>'
            f'<path d="M-230 -84 H206" stroke="{c2}" stroke-width="12"/><rect x="160" y="-170" width="34" height="50" rx="6" fill="#cfeaff" {O4}/>'
            f'<rect x="186" y="-60" width="18" height="16" rx="4" fill="#ffd23f" {O4}/>'
            + V.wheel(-150, -20, 34) + V.wheel(130, -20, 34) + '</g>')

def busstop(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-6" y="-260" width="12" height="260" fill="#9aa3ad" {O4}/>'
            + part("tilt", f'<rect x="-50" y="-300" width="100" height="70" rx="10" fill="#ef4b3c" {O}/>' + text(0, -258, "BUS", 30, "#fff"), "50% 100%") + '</g>')

def subwaytrain(x, y, s=1, faces=()):
    return V.train(x, y, s, "#2f9be1", 2, faces)

def platform():
    tiles = "".join(f'<rect x="{tx}" y="{ty}" width="58" height="28" fill="#f2f5f8" stroke="#c9d1d9" stroke-width="3"/>' for tx in range(0, 600, 60) for ty in range(0, 300, 30))
    return (f'<rect width="600" height="600" fill="#e3e8ee"/>' + tiles + f'<rect y="300" width="600" height="20" fill="#3d4b5c"/>'
            f'<rect x="200" y="40" width="200" height="60" rx="10" fill="#2f9be1" {O}/>' + text(300, 82, "SUBWAY", 34, "#fff"))

def briefcase(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-40" y="-60" width="80" height="60" rx="8" fill="#a0683a" {O}/><path d="M-16 -60 v-14 h32 v14" fill="none" stroke="{K}" stroke-width="6"/></g>'

def tower(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-20 0 L-12 -220 H12 L20 0 Z" fill="#d7dde3" {O}/>'
            f'<path d="M-50 -220 H50 L40 -280 H-40 Z" fill="#7fc7ff" {O}/><rect x="-46" y="-300" width="92" height="22" fill="#3d4b5c" {O4}/></g>')

def parksign(x, y):
    return f'<rect x="{x - 6}" y="{y - 160}" width="12" height="160" fill="#a0683a" {O4}/><rect x="{x - 70}" y="{y - 200}" width="140" height="60" rx="10" fill="#3fae49" {O}/>' + text(x, y - 158, "PARK", 34, "#fff")

def lamp(x, y):
    return f'<rect x="{x - 5}" y="{y - 220}" width="10" height="220" fill="#3d4b5c" {O4}/>' + part("twinkle", f'<circle cx="{x}" cy="{y - 230}" r="22" fill="#fff6b0" {O}/>')

P = {}
# cover: on a busy city street a blue bus, a yellow taxi and Mia on her bike
P["cover"] = svg("#dff3ff", building(0, 400, 140, 280, "#f2a07b") + building(140, 400, 120, 200, "#c9a2e8") + building(420, 400, 180, 300, "#9bb7d4")
    + sidewalk(400, 40) + road(440, "#6d7682", "#fff", 160) + citybus(250, 510, .7) + taxi(450, 570, .5) + V.bike(120, 560, .55, "#ef4b3c", rider("mia")))

# p3 I go to my friend's house. I go on my skateboard.  Sam rolls up the sidewalk; Leo waves from his front door
P["p3"] = svg("#dff3ff", smallcloud(100, 80) + house(330, 440, 220, 190, "#ffd27a", "#3fae49", "#ef4b3c") + kid("leo", 498, 440, .4, wave=True)
    + f'<rect y="440" width="600" height="160" fill="#8bd46a"/>' + sidewalk(500, 50) + V.skateboard(200, 560, .8) + kid("sam", 200, 524, .6, hat=bikehelmet("#ef4b3c")))

# p4 My sister goes to school. She goes on a bike.  Mia pedals past the school with its flag
P["p4"] = svg("#e8f0ff", building(280, 420, 300, 170, "#e0734f", rows=2) + f'<rect x="350" y="180" width="160" height="56" rx="10" fill="#fff" {O}/>' + text(430, 220, "SCHOOL", 32)
    + f'<path d="M540 220 V100" stroke="{K}" stroke-width="6"/>' + part("wag", f'<path d="M540 100 H600 V140 H540 Z" fill="#ffd23f" {O4}/>', "0% 50%")
    + f'<rect y="420" width="600" height="180" fill="#8bd46a"/>' + sidewalk(480, 50) + V.bike(220, 535, .8, "#7c4dff", rider("mia")))

# p5 My mom goes to work. She goes in a car.  Mom waves from the red car on a road lined with houses
P["p5"] = svg("#fff4e0", house(20, 380, 140, 110, "#cfeaff", "#7c4dff") + house(220, 380, 130, 100, "#ffb3c1", "#3d4b5c") + house(420, 380, 150, 120, "#c8f0b8", "#ef6f6c")
    + f'<rect y="380" width="600" height="60" fill="#8bd46a"/>' + road(440, "#6d7682", "#ffd23f", 160) + V.familycar(300, 545, .9, "#ef4b3c", faces=[face("mom", .32)]))

# p6 My dad goes to work. He goes on the subway.  Dad with his briefcase on the platform as the blue train pulls in
P["p6"] = svg("#e3e8ee", platform() + subwaytrain(400, 470, .85) + f'<rect y="470" width="600" height="130" fill="#b9c3cf"/><path d="M0 490 H600" stroke="#ffd23f" stroke-width="12"/>'
    + person("dad", 140, 590, .72, colors=dict(shirt="#3d4b5c", pants="#3d4b5c")) + briefcase(220, 590, .9))

# p7 My grandpa goes to the airport. He goes in a taxi.  Grandpa rides in a yellow taxi; a plane takes off over the control tower
P["p7"] = svg("#cfeaff", part("drift", V.plane(380, 110, .55)) + tower(100, 420, .8) + f'<rect y="420" width="600" height="40" fill="#8bd46a"/>'
    + road(460, "#6d7682", "#fff", 140) + taxi(320, 556, .85))

# p8 My aunt goes to the store. She goes on a bus.  Auntie waves from the window of the blue city bus at the stop
P["p8"] = svg("#fff1d6", shop(330, 420, 260, 270, "#ffd27a", "#3fae49", "STORE") + building(0, 420, 120, 260, "#a9c1dd")
    + sidewalk(420, 40) + road(460, "#6d7682", "#fff", 140) + busstop(565, 470, .75) + citybus(250, 552, .95, faces=[ROSTER["aunt"][:2]]))

# p9 My uncle goes to his office. He goes on a ferry boat.  Uncle waves from the green ferry crossing the harbour
P["p9"] = svg("#bfe6ff", skyline(330) + f'<rect y="330" width="600" height="270" fill="#3f9be0"/><path d="M0 330 H600" stroke="{K}" stroke-width="6"/>'
    + part("bob", V.ferry(300, 520, .95, faces=[ROSTER["uncle"][:2]])) + waves(540, "#5ab8f0", "#8fd0ff") + smallcloud(500, 80, .8))

# p10 We all go to the park. We walk.  The whole family walks past the PARK sign under the trees
P["p10"] = svg("#e9f7ef", tree(80, 430, .8) + tree(520, 420, .9) + f'<path d="M-10 420 Q300 400 610 420 V610 H-10 Z" fill="#8bd46a" {O}/>'
    + f'<path d="M-10 520 Q300 500 610 520 V600 H-10 Z" fill="#d9b47a"/>' + parksign(300, 430) + lamp(560, 470)
    + person("grandpa", 90, 590, .5) + person("dad", 190, 590, .52) + kid("mia", 280, 590, .4) + person("mom", 370, 590, .52) + kid("sam", 450, 590, .38)
    + person("aunt", 530, 590, .48, wave=True))

save("getting-around-the-city", P)
