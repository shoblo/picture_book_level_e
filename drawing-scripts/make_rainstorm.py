"""The Rainstorm — new pictures for Picture books 2nd.
We watch the weather through a big round-topped window, with a grey kitten on the sill:
sun, blue sky, clouds, rain on the glass, lightning, a puddle, a rainbow, and the sun again.
Moving parts: the kitten blinks and its tail wags, birds flap, rain falls, lightning twinkles, clouds drift."""
import common, math
from pb2 import K, svg, save, part, stars, cloud, sun
from animals import critter, KITTENS, bird

O = f'stroke="{K}" stroke-width="6"'
WIN = "M120 470 V200 Q120 60 300 60 Q480 60 480 200 V470 Z"

def room(view, wall="#ffe9c9"):
    paper = "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#ffd3a0"/>' for x in range(30, 600, 70) for y in range(30, 600, 70))
    return (f'<rect width="600" height="600" fill="{wall}"/>' + paper
            + f'<clipPath id="w"><path d="{WIN}"/></clipPath><g clip-path="url(#w)">{view}</g>'
            f'<path d="{WIN}" fill="none" stroke="#fff" stroke-width="30"/><path d="{WIN}" fill="none" {O}/><path d="M300 60 V470 M120 260 H480" stroke="#fff" stroke-width="14"/>'
            f'<path d="M300 60 V470 M120 260 H480" stroke="{K}" stroke-width="3" opacity=".4"/>'
            f'<rect x="80" y="470" width="440" height="40" rx="10" fill="#c98a4b" {O}/><rect x="-10" y="510" width="620" height="100" fill="#a0683a"/>'
            + critter(430, 480, .45, "cat", KITTENS[1]))

def outside(sky, ground="#8bd46a"):
    return f'<rect width="600" height="600" fill="{sky}"/><path d="M-10 380 Q300 330 610 380 V610 H-10 Z" fill="{ground}" {O}/><path d="M160 380 V300" stroke="#8a5a33" stroke-width="20"/><circle cx="160" cy="280" r="50" fill="#5bbf4a" {O}/>'

rain = part("bob", "".join(f'<path d="M{x} {y} l-10 28" stroke="#2f7de1" stroke-width="6" stroke-linecap="round"/>' for x in range(130, 480, 36) for y in (100 + (x * 7) % 50, 220 + (x * 11) % 50, 330 + (x * 3) % 40)))
drops = part("twinkle", "".join(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="10" fill="#dff1ff" stroke="#2f7de1" stroke-width="2"/>' for x, y in ((180, 160), (360, 200), (250, 320), (420, 380), (200, 420))))

def rainbow(cx, cy, r, w=20):
    cs = ["#ef4b3c", "#ff9f1c", "#ffd23f", "#3fbf7f", "#2f9be1", "#7c4dff"]
    return "".join(f'<path d="M{cx-r+i*w} {cy} A{r-i*w} {r-i*w} 0 0 1 {cx+r-i*w} {cy}" fill="none" stroke="{c}" stroke-width="{w}"/>' for i, c in enumerate(cs))

def greycloud(x, y, s=1, c="#9aa3ad"):
    return f'<g transform="translate({x} {y}) scale({s})" fill="{c}" {O}><circle cx="-60" cy="0" r="46"/><circle cx="0" cy="-26" r="60"/><circle cx="66" cy="0" r="44"/><rect x="-100" y="0" width="200" height="40" rx="20" stroke="none"/></g>'

pages = {}
umb = (f'<path d="M100 330 Q100 140 300 140 Q500 140 500 330 Q450 300 400 330 Q350 300 300 330 Q250 300 200 330 Q150 300 100 330 Z" fill="#ffd23f" {O}/>'
       f'<path d="M300 140 Q250 230 200 330 M300 140 Q350 230 400 330" fill="none" stroke="{K}" stroke-width="4"/><path d="M300 330 V500 Q300 540 260 530" fill="none" stroke="{K}" stroke-width="10"/>')
pages["cover"] = svg("#9fb8cc", '<rect width="600" height="600" fill="#9fb8cc"/>' + greycloud(150, 70, .9) + greycloud(450, 60, 1) + part("bob", "".join(f'<path d="M{x} {y} l-10 28" stroke="#2f7de1" stroke-width="6" stroke-linecap="round"/>' for x in range(30, 600, 45) for y in (150 + (x * 7) % 60, 400 + (x * 5) % 60)))
    + umb + critter(300, 560, .4, "cat", KITTENS[1]))
pages["p3"] = svg("#ffe9c9", room(outside("#bfe6ff") + sun(300, 170, 70, face=True)))
pages["p4"] = svg("#ffe9c9", room(outside("#7cc7ff") + bird(230, 170, .35, "#2f7de1", "#bfe3ff", "#1a4fa8", flapping=True) + bird(380, 130, .3, "#ef4b3c", "#ffb0a8", "#c02e22", flapping=True, flip=True)))
pages["p5"] = svg("#ffe9c9", room(outside("#c9d6e2", "#7fbf6a") + part("drift", greycloud(220, 150, 1.0, "#b9c3cf") + greycloud(400, 220, .9))))
pages["p6"] = svg("#ffe9c9", room(outside("#9fb8cc", "#6aa84f") + greycloud(300, 90, 1.3) + rain) + drops)
pages["p7"] = svg("#e8d9c2", room(outside("#4a5068", "#4f7a4a") + greycloud(300, 90, 1.3, "#6f7891")
    + part("twinkle", f'<path d="M300 130 L250 260 H300 L260 380 L380 220 H320 L360 130 Z" fill="#ffe14d" {O}/>'), "#e8d9c2"))
puddle = (f'<ellipse cx="300" cy="420" rx="170" ry="50" fill="#7cc7ff" {O}/><ellipse cx="260" cy="410" rx="50" ry="14" fill="#fff" opacity=".7"/>'
          + part("drift", '<path d="M220 430 q20 -10 40 0 t40 0" fill="none" stroke="#fff" stroke-width="5"/>'))
pages["p8"] = svg("#ffe9c9", room(outside("#bfd6e6", "#7cbf5a") + puddle))
pages["p9"] = svg("#ffe9c9", room(outside("#bfe6ff") + rainbow(300, 380, 200) + greycloud(150, 120, .6, "#fff")))
pages["p10"] = svg("#fff3c9", room(outside("#bfe6ff") + sun(300, 170, 70, face=True) + part("drift", cloud(430, 220, .8)) + puddle.replace('rx="170" ry="50"', 'rx="90" ry="24"'), "#fff3c9"))

save("the-rainstorm", pages)
