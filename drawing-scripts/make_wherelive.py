"""What Lives Here? — new pictures for Picture books 2nd.
Each page shows a home and who lives in it: a big valley with a lake, a bear at a rocky cave,
a deer in a birch wood, a fish in a coral sea, a frog on a lily pad, a worm in its tunnels,
a bee at a round hive, and a child at the window of a little house.
Moving parts: tails wag, eyes blink, fish bob, the bee's wings flap, water ripples drift."""
import common, math
from pb2 import K, svg, save, part, stars, cloud, sun, grass, grab
from kids import P, kid, fullkid, arm
from animals import sitter, bird, rabbit

O = f'stroke="{K}" stroke-width="6"'
o4 = f'stroke="{K}" stroke-width="4"'
grab("make_forest.py", ["deer"], globals())
grab("make_pond.py", ["fish", "worm"], globals())
grab("make_upanddown.py", ["bee", "frog"], globals())
KID = P(style="bun", hair="#3a2a1a", shirt="#3fbf7f"); SK = "#c68a5c"

def pine(x, y, s=1, c="#2f8f4a"):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-12" y="-40" width="24" height="40" fill="#8a5a33" {o4}/>'
            f'<path d="M0 -220 L70 -110 H40 L90 -40 H-90 L-40 -110 H-70 Z" fill="{c}" {O}/></g>')

def birch(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-14" y="-260" width="28" height="260" fill="#fff" {o4}/>'
            + "".join(f'<path d="M-14 {yy} h12" stroke="{K}" stroke-width="5"/>' for yy in (-220, -160, -90, -40))
            + f'<ellipse cx="0" cy="-280" rx="70" ry="80" fill="#8bd46a" {O}/></g>')

def cave():
    return (f'<path d="M80 470 Q100 200 300 170 Q520 160 560 470 Z" fill="#9aa3ad" {O}/><path d="M180 470 Q200 300 310 290 Q420 300 430 470 Z" fill="#3a3340" {O}/>'
            f'<path d="M140 300 q40 -20 70 0 M420 240 q30 -14 60 0" fill="none" stroke="#6f7891" stroke-width="5"/>')

pages = {}
pages["cover"] = svg("#cfeeff", f'<rect width="600" height="600" fill="#cfeeff"/>' + cloud(110, 80, .8)
    + f'<path d="M-10 330 L150 140 L280 300 L400 160 L610 380 V610 H-10 Z" fill="#9fb8cc" {O}/><path d="M150 140 L120 175 L150 165 L180 180 Z M400 160 L370 195 L400 185 L430 198 Z" fill="#fff"/>'
    + grass(380, "#8bd46a") + f'<path d="M-10 520 Q200 470 300 500 T610 480 V610 H-10 Z" fill="#4fa8e0" {O}/>'
    + pine(80, 420, .6) + pine(540, 420, .7) + deer(400, 470, .45) + frog(140, 520, .45) + part("drift", fish(320, 560, .7, "#ff9f1c")) + bee(220, 260, .5))
pages["p3"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + sun(510, 80, 40)
    + f'<path d="M-10 300 L120 150 L260 280 L380 130 L610 330 V610 H-10 Z" fill="#9fb8cc" {O}/>' + grass(330, "#8bd46a")
    + f'<path d="M260 330 Q200 420 300 470 Q420 520 360 610 H460 Q520 500 400 450 Q330 420 360 330 Z" fill="#4fa8e0" {O}/>'
    + pine(60, 380, .55) + pine(560, 400, .6) + pine(110, 410, .45)
    + sitter(160, 470, .32, "bear") + deer(520, 520, .4) + rabbit(80, 575, .35, pose="sit") + part("drift", fish(410, 560, .5, "#ff7a1a"))
    + bird(300, 120, .22, "#ef4b3c", "#ffb0a8", "#c02e22", flapping=True))
pages["p4"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + pine(60, 380, .9) + pine(540, 360, .8) + grass(460, "#9edc76") + cave()
    + sitter(320, 560, .62, "bear"))
pages["p5"] = svg("#eaf8e0", f'<rect width="600" height="600" fill="#eaf8e0"/>' + birch(80, 420, .9) + birch(520, 400, .8) + birch(200, 360, .6) + birch(420, 350, .55)
    + grass(470, "#8bd46a") + deer(260, 560, .9) + bird(300, 110, .22, "#ffd23f", "#fff3b0", "#e0a020", flapping=True))
coral = (f'<path d="M80 600 V480 M80 520 L40 470 M80 500 L120 450" stroke="{K}" stroke-width="26" stroke-linecap="round"/><path d="M80 600 V480 M80 520 L40 470 M80 500 L120 450" stroke="#ff7a8a" stroke-width="14" stroke-linecap="round"/>'
         f'<path d="M500 600 V460 M500 520 L540 480 M500 490 L460 440" stroke="{K}" stroke-width="26" stroke-linecap="round"/><path d="M500 600 V460 M500 520 L540 480 M500 490 L460 440" stroke="#ff9f1c" stroke-width="14" stroke-linecap="round"/>'
         + part("tilt", f'<path d="M300 600 q-30 -60 0 -120 q30 -60 0 -120" fill="none" stroke="{K}" stroke-width="20"/><path d="M300 600 q-30 -60 0 -120 q30 -60 0 -120" fill="none" stroke="#3fbf7f" stroke-width="10"/>', "50% 100%"))
pages["p6"] = svg("#4fb0e8", f'<rect width="600" height="600" fill="#4fb0e8"/><path d="M0 40 q50 -20 100 0 t100 0 t100 0 t100 0 t100 0 t100 0" fill="none" stroke="#fff" stroke-width="8"/>'
    + f'<path d="M-10 560 Q300 520 610 560 V610 H-10 Z" fill="#f6dd9a" {O}/>' + coral
    + fish(300, 220, 2.0, "#ffd23f") + fish(130, 330, .8, "#ff7a1a", 0) + part("bob", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#dff1ff" stroke="#fff" stroke-width="3"/>' for x, y, r in ((420, 150, 10), (440, 110, 7), (450, 80, 5)))))
pages["p7"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + "".join(f'<path d="M{x} 400 Q{x+10} 250 {x+30} 120" fill="none" stroke="#3f8f3a" stroke-width="10"/>' for x in (30, 70, 520, 560))
    + f'<path d="M-10 360 Q300 330 610 360 V610 H-10 Z" fill="#4fa8e0" {O}/>' + part("drift", '<path d="M60 430 q20 -8 40 0 M460 520 q20 -8 40 0" fill="none" stroke="#fff" stroke-width="5"/>')
    + f'<path d="M300 480 m-160 0 a160 50 0 1 0 320 0 a160 50 0 1 0 -320 0" fill="#3fbf7f" {O}/><path d="M300 480 L400 445" stroke="#2c8f5a" stroke-width="6"/>'
    + "".join(f'<ellipse cx="{480+math.cos(a)*16:.0f}" cy="{400+math.sin(a)*10:.0f}" rx="14" ry="26" transform="rotate({a*57:.0f} {480+math.cos(a)*16:.0f} {400+math.sin(a)*10:.0f})" fill="#ffb3d1" {o4}/>' for a in (0, 1.2, 2.4, 3.6, 4.8))
    + f'<circle cx="480" cy="400" r="10" fill="#ffd23f" {o4}/>' + frog(280, 430, 1.1))
soil = (f'<rect width="600" height="600" fill="#bfe6ff"/>' + sun(520, 60, 34) + "".join(f'<path d="M{x} 170 l-10 -60 M{x} 170 l12 -50" stroke="#3f8f3a" stroke-width="6"/>' for x in range(30, 600, 60))
        + f'<rect x="-10" y="170" width="620" height="440" fill="#8a5a33" {O}/>'
        + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#6f4426"/>' for x, y, r in ((60, 240, 8), (520, 260, 10), (100, 520, 12), (480, 540, 9), (300, 580, 7), (420, 330, 6)))
        + f'<path d="M300 170 Q260 260 320 330 Q400 410 300 470 Q220 520 260 600" fill="none" stroke="#5a3418" stroke-width="56" stroke-linecap="round"/>'
        + f'<path d="M320 330 Q420 340 520 420" fill="none" stroke="#5a3418" stroke-width="44" stroke-linecap="round"/><ellipse cx="160" cy="400" rx="40" ry="26" fill="#9aa3ad" {o4}/>')
pages["p8"] = svg("#bfe6ff", soil + worm(300, 360, 2.2) + worm(470, 400, 1.0))
hive = (f'<path d="M80 0 H600 M520 0 V600" stroke="none"/><path d="M-10 90 Q300 60 610 110" fill="none" stroke="{K}" stroke-width="40"/><path d="M-10 90 Q300 60 610 110" fill="none" stroke="#8a5a33" stroke-width="28"/>'
        f'<path d="M300 92 V130" stroke="{K}" stroke-width="8"/>'
        + "".join(f'<ellipse cx="300" cy="{170+i*60}" rx="{120-abs(i-2)*20}" ry="40" fill="#ffd23f" {O}/>' for i in range(5))
        + f'<ellipse cx="300" cy="390" rx="34" ry="24" fill="#3a2a1a" {O}/>'
        + "".join(f'<ellipse cx="{x}" cy="{y}" rx="40" ry="20" fill="#5bbf4a" {o4} transform="rotate({r} {x} {y})"/>' for x, y, r in ((90, 120, 20), (470, 120, -20), (560, 150, 30))))
pages["p9"] = svg("#e8fbe9", f'<rect width="600" height="600" fill="#e8fbe9"/>' + grass(520, "#9edc76") + hive + part("drift", bee(470, 380, .8, flip=True)) + bee(130, 470, .55))
house = (f'<rect x="80" y="230" width="440" height="330" fill="#ffd3a0" {O}/><path d="M40 250 L300 70 L560 250 Z" fill="#ef4b3c" {O}/>'
         f'<rect x="120" y="380" width="100" height="180" rx="8" fill="#7c4dff" {O}/><circle cx="200" cy="470" r="8" fill="#ffd23f" {o4}/>'
         f'<rect x="270" y="290" width="220" height="190" rx="10" fill="#bfe6ff" {O}/>'
         f'<rect x="250" y="470" width="260" height="30" rx="8" fill="#fff" {O}/>')
wave = arm("M150 240 Q200 160 160 80", KID["shirt"], 160, 74, SK)
pages["p10"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + cloud(470, 70, .8) + grass(540, "#8bd46a") + house
    + '<clipPath id="win"><rect x="273" y="293" width="214" height="184"/></clipPath><g clip-path="url(#win)">' + kid(KID, SK, "happy", 365, 390, .58, arms=wave) + '</g>'
    + f'<path d="M380 290 V480 M270 385 H490" stroke="#fff" stroke-width="0"/>'
    + "".join(f'<circle cx="{x}" cy="{y}" r="12" fill="#ff8fb1" {o4}/>' for x, y in ((290, 462), (330, 458), (450, 460))))

save("what-lives-here", pages)
