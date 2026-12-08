"""Spring Weather — new pictures for Picture books 2nd.
The same little hill with a red-roofed house on every page, and the weather changes:
fog, clouds, storm, rain, wind (a windmill), sun, tulips, then everything together with a rainbow.
Moving parts: fog and clouds drift, lightning twinkles, rain falls (bob), the windmill spins, birds flap."""
import common, math
from pb2 import K, svg, save, part, stars, cloud, sun
from animals import bird

O = f'stroke="{K}" stroke-width="5"'

def land(sky, hill1="#8bd46a", hill2="#6cc04a", house=True):
    h = (f'<rect x="390" y="300" width="110" height="90" fill="#fff4e0" {O}/><path d="M380 306 L445 250 L510 306 Z" fill="#ef4b3c" {O}/>'
         f'<rect x="430" y="340" width="30" height="50" fill="#a0683a" {O}/><rect x="400" y="320" width="22" height="22" fill="#cfeaff" {O}/>') if house else ""
    return (f'<rect width="600" height="600" fill="{sky}"/>'
            f'<path d="M-10 390 Q150 300 320 370 T610 340 V610 H-10 Z" fill="{hill2}" {O}/>' + h
            + f'<path d="M-10 460 Q200 400 400 450 T610 440 V610 H-10 Z" fill="{hill1}" {O}/>')

def rainbow(cx, cy, r, w=22):
    cs = ["#ef4b3c", "#ff9f1c", "#ffd23f", "#3fbf7f", "#2f9be1", "#7c4dff"]
    return "".join(f'<path d="M{cx-r+i*w} {cy} A{r-i*w} {r-i*w} 0 0 1 {cx+r-i*w} {cy}" fill="none" stroke="{c}" stroke-width="{w}"/>' for i, c in enumerate(cs))

def raincloud(x, y, s=1, c="#9aa3ad"):
    return f'<g transform="translate({x} {y}) scale({s})" fill="{c}" {O}><circle cx="-60" cy="0" r="46"/><circle cx="0" cy="-26" r="60"/><circle cx="66" cy="0" r="44"/><rect x="-100" y="0" width="200" height="40" rx="20" stroke="none"/></g>'

def tulip(x, y, c, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-90" stroke="#3f8f3a" stroke-width="8"/><path d="M0 -30 q-30 -10 -34 -40 q26 4 34 30 Z" fill="#5bbf4a" stroke="{K}" stroke-width="3"/>'
            f'<path d="M-22 -90 Q-26 -130 -14 -134 L-6 -116 L0 -136 L6 -116 L14 -134 Q26 -130 22 -90 Q0 -78 -22 -90 Z" fill="{c}" stroke="{K}" stroke-width="4"/></g>')

def windmill(x, y, s=1):
    blades = "".join(f'<g transform="rotate({a})"><path d="M0 0 L16 -150 H-16 Z" fill="#fff" {O}/><path d="M-12 -140 H12 M-10 -110 H10 M-8 -80 H8" stroke="{K}" stroke-width="3"/></g>' for a in (0, 90, 180, 270))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 260 L-30 0 H30 L50 260 Z" fill="#c98a4b" {O}/><rect x="-14" y="200" width="28" height="60" fill="#7a4a2e" {O}/>'
            + part("spin", f'<g>{blades}<circle r="16" fill="#ef4b3c" {O}/></g>', "50% 50%") + '</g>')

fog = part("drift", "".join(f'<path d="M-60 {y} Q150 {y-30} 300 {y} T660 {y} V{y+40} H-60 Z" fill="#ffffff" opacity=".75"/>' for y in (230, 330, 430, 520)))
rain = part("bob", "".join(f'<path d="M{x} {y} l-10 26" stroke="#2f7de1" stroke-width="6" stroke-linecap="round"/>' for x in range(30, 600, 50) for y in (180 + (x * 7) % 60, 300 + (x * 13) % 60, 430 + (x * 5) % 60)))
puddles = f'<ellipse cx="160" cy="540" rx="90" ry="20" fill="#7cc7ff" {O}/><ellipse cx="450" cy="560" rx="70" ry="16" fill="#7cc7ff" {O}/>'
leaves = part("drift", "".join(f'<path transform="translate({x} {y}) rotate({r})" d="M0 0 Q14 -20 34 -14 Q22 6 0 0 Z" fill="{c}" stroke="{K}" stroke-width="3"/>' for x, y, r, c in ((100, 200, 20, "#6cc04a"), (220, 150, -30, "#8bd46a"), (300, 250, 60, "#3fbf7f"), (180, 300, 10, "#6cc04a"))))

pages = {}
pages["cover"] = svg("#dff3ff", land("#dff3ff") + rainbow(200, 400, 180, 20) + sun(90, 90, 44, face=True) + raincloud(470, 120, .8, "#fff"))
pages["p3"] = svg("#d7dee6", land("#d7dee6", "#a9c29a", "#93ad86") + fog)
pages["p4"] = svg("#bfe3ff", land("#bfe3ff") + part("drift", cloud(140, 110, 1.6) + cloud(430, 170, 1.3) + cloud(300, 60, 1.0)))
pages["p5"] = svg("#4a5068", land("#4a5068", "#5f8a5a", "#4f7a4a") + raincloud(170, 110, 1.1, "#6f7891") + raincloud(420, 90, 1.2, "#5f6880")
    + part("twinkle", f'<path d="M300 130 L250 260 H300 L260 380 L380 220 H320 L360 130 Z" fill="#ffe14d" {O}/>'))
pages["p6"] = svg("#9fb8cc", land("#9fb8cc", "#7cbf5a", "#6aa84f") + raincloud(160, 90, 1.1) + raincloud(430, 100, 1.2) + rain + puddles)
pages["p7"] = svg("#dff3ff", land("#dff3ff", house=False) + windmill(420, 240, .9) + leaves + part("drift", cloud(130, 90, .9)))
pages["p8"] = svg("#fff3c9", land("#fff3c9", "#9edc76", "#7cc95a") + sun(300, 160, 90, face=True))
tul = "".join(tulip(x, y, c, .9 + (i % 3) * .1) for i, (x, y, c) in enumerate(((60, 560, "#ef4b3c"), (130, 580, "#ffd23f"), (200, 560, "#ff8fb1"), (270, 585, "#7c4dff"), (340, 560, "#ef4b3c"), (410, 580, "#ff9f1c"), (480, 560, "#ff8fb1"), (550, 580, "#ffd23f"), (100, 500, "#ff9f1c"), (240, 500, "#ef4b3c"), (380, 500, "#ffd23f"), (520, 500, "#7c4dff"))))
pages["p9"] = svg("#dff3ff", land("#dff3ff") + sun(90, 90, 40) + part("tilt", tul, "50% 100%"))
pages["p10"] = svg("#e6f4ff", land("#e6f4ff") + rainbow(200, 410, 180, 20) + sun(520, 90, 40, face=True) + cloud(110, 100)
    + bird(150, 210, .35, "#2f7de1", "#bfe3ff", "#1a4fa8", flapping=True) + bird(250, 160, .3, "#ef4b3c", "#ffb0a8", "#c02e22", flapping=True)
    + "".join(tulip(x, 590, c, .8) for x, c in ((60, "#ef4b3c"), (140, "#ffd23f"), (460, "#ff8fb1"), (540, "#7c4dff"))))

save("spring-weather", pages)
