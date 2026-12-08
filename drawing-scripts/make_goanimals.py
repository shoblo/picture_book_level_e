"""Go Animals Go — new pictures for Picture books 3rd.
Farm animals on the move: a cow driving a blue car past the hills, a pig cycling up a hill, a goat
rowing a little boat on the lake, a dog driving a steam train over a bridge, a bird on roller skates
in the park, a duck flying a plane above the clouds, a cat riding a galloping horse, and everyone
together on the road.
Moving parts: wheels spin, oars and legs swing, propellers spin, eyes blink, clouds drift."""
import common, math
from b3lib import *
import animals as A, kids as KD, vehicles as V

def road_scene(bg="#dff3ff", gy=380):
    return (f'<rect width="600" height="600" fill="{bg}"/>' + cloud(110, 80, .8) + cloud(480, 60, .7) + hills(gy)
            + f'<path d="M-10 500 Q300 470 610 500 V610 H-10 Z" fill="#9aa3ad" {O}/>'
            + "".join(f'<rect x="{x}" y="535" width="50" height="10" rx="5" fill="#fff"/>' for x in range(20, 600, 110)))

def puffs(x, y):
    return part("drift", "".join(f'<circle cx="{x-i*36}" cy="{y-i*8}" r="{20-i*4}" fill="#fff" {O4}/>' for i in range(3)))

def rowboat(x, y, s=1, c="#ef4b3c"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-170 -40 H170 Q150 30 100 40 H-100 Q-150 30 -170 -40 Z" fill="{c}" {O}/>'
            f'<path d="M-160 -20 H160" stroke="#fff" stroke-width="8"/></g>')

def skates(x, y, s=1, c="#ef4b3c"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 -30 H20 Q40 -30 40 -10 V0 H-30 Z" fill="{c}" {O4}/>'
            + V.wheel(-18, 10, 10, "#ffd23f") + V.wheel(24, 10, 10, "#ffd23f") + '</g>')

P = {}
# cover: the animals wave from a train of three trucks
truck = lambda x, c: f'<rect x="{x-80}" y="400" width="160" height="90" rx="14" fill="{c}" {O}/>' + V.wheel(x - 40, 495, 22) + V.wheel(x + 40, 495, 22)
P["cover"] = svg("#dff3ff", road_scene() + truck(110, "#ffd23f") + truck(290, "#2f9be1") + truck(470, "#ef4b3c")
    + ahead("cow", 90, 380, .55) + ahead("pig", 150, 395, .45) + ahead("goat", 270, 380, .5) + ahead("dog", 320, 395, .45)
    + ahead("cat", 450, 390, .45) + ahead("duck", 505, 395, .42)
    + f'<path d="M190 450 H210 M370 450 H390" stroke="{K}" stroke-width="10"/>' + notes(((300, 230, .8), (380, 190, .7)), "#ef4b3c"))

# p3 the cow is in a car
P["p3"] = svg("#e8f7ff", road_scene("#e8f7ff") + V.familycar(300, 530, .95, "#2f9be1") + ahead("cow", 255, 395, .62)
    + puffs(40, 500) + lines(510, 440, 3, 0, 30))

# p4 the pig is on a bike, pedalling up a hill
P["p4"] = svg("#fff4e0", f'<rect width="600" height="600" fill="#fff4e0"/>' + sun(500, 90, 40, face=True)
    + f'<path d="M-10 560 L610 360 V610 H-10 Z" fill="#8bd46a" {O}/>'
    + f'<g transform="rotate(-18 300 470)">' + V.bike(300, 470, 1.0, "#7c4dff", (KD.P(style="bald", hair="#ffb3c1"), "#ffb3c1", "#ffb3c1")) + ahead("pig", 244, 200, .72) + '</g>'
    + flower(80, 560, .6, "#ff5fa2", 0) + flower(520, 390, .6, "#ffd23f", 0))

# p5 the goat is in a boat, rowing across the lake
oar = lambda sx: part("wag", f'<path d="M{300+sx*60} 380 L{300+sx*190} 470" stroke="{K}" stroke-width="14"/><path d="M{300+sx*60} 380 L{300+sx*190} 470" stroke="#c98a4b" stroke-width="7"/><ellipse cx="{300+sx*196}" cy="474" rx="30" ry="12" transform="rotate({sx*30} {300+sx*196} 474)" fill="#c98a4b" {O4}/>', "50% 0%")
P["p5"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + cloud(470, 80, .8)
    + f'<path d="M-10 300 L120 170 L240 300 Z" fill="#9bb7d4" {O}/><path d="M160 300 L330 120 L500 300 Z" fill="#7fa7c9" {O}/><path d="M290 160 L330 120 L370 160 Z" fill="#fff"/>'
    + f'<rect x="-10" y="300" width="620" height="310" fill="#5ac8f5" {O}/>'
    + f'<rect x="230" y="320" width="140" height="80" rx="30" fill="#ffd23f" {O}/>' + ahead("goat", 300, 300, .7)
    + oar(-1) + oar(1) + part("bob", rowboat(300, 440, 1.05), "50% 100%")
    + part("drift", "".join(f'<path d="M{x} {y} q20 -12 40 0 t40 0" fill="none" stroke="#fff" stroke-width="6"/>' for x, y in ((40, 530), (420, 560), (200, 580)))))

# p6 the dog is on a train, crossing a bridge
P["p6"] = svg("#e9f6ff", f'<rect width="600" height="600" fill="#e9f6ff"/>' + cloud(110, 80, .8)
    + f'<rect x="-10" y="470" width="620" height="140" fill="#5ac8f5" {O}/>'
    + "".join(f'<path d="M{x} 600 V440 Q{x+60} 400 {x+120} 440 V600" fill="#c98a4b" {O}/>' for x in (-40, 140, 320, 500))
    + f'<rect x="-10" y="410" width="620" height="34" fill="#b97a3e" {O}/>'
    + V.train(330, 410, .8, "#ef4b3c", 2) + ahead("dog", 302, 300, .45)
    + part("drift", "".join(f'<circle cx="{460+i*30}" cy="{220-i*40}" r="{24+i*8}" fill="#fff" {O4}/>' for i in range(3))))

# p7 the bird is on skates, zooming along the park path
P["p7"] = svg("#f0fbe6", f'<rect width="600" height="600" fill="#f0fbe6"/>' + cloud(470, 80, .8) + tree(90, 420, .6)
    + f'<path d="M-10 420 Q300 380 610 420 V610 H-10 Z" fill="#8bd46a" {O}/><path d="M-10 520 Q300 480 610 520 V570 Q300 530 -10 570 Z" fill="#f6d68a" {O}/>'
    + part("bob", A.bird(320, 380, 1.0, "#2f9be1", "#cfeaff", "#1d6fb0", flapping=True)
           + skates(306, 480, 1.0) + skates(346, 480, 1.0, "#ffd23f"), "50% 100%")
    + lines(170, 400, 3, 180, 40) + flower(520, 470, .6, "#ff5fa2", 0))

# p8 the duck is in a plane, high above the clouds
prop = part("spin", f'<ellipse cx="0" cy="-60" rx="10" ry="60" fill="#9aa3ad" {O4}/><ellipse cx="0" cy="60" rx="10" ry="60" fill="#9aa3ad" {O4}/>', "50% 50%")
P["p8"] = svg("#cfeaff", f'<rect width="600" height="600" fill="#cfeaff"/>' + sun(500, 90, 40)
    + part("drift", cloud(120, 480, 1.4) + cloud(460, 520, 1.2) + cloud(300, 560, 1.0))
    + ahead("duck", 300, 230, .6) + V.plane(280, 310, .95, "#ff9f1c", "#ef4b3c")
    + f'<g transform="translate(540 296)">{prop}</g>' + lines(40, 280, 3, 180, 40))

# p9 the cat is on a horse, galloping over the meadow
P["p9"] = svg("#fff6dc", f'<rect width="600" height="600" fill="#fff6dc"/>' + cloud(110, 80, .8) + sun(500, 80, 36)
    + f'<path d="M-10 420 Q300 380 610 420 V610 H-10 Z" fill="#9ccf5a" {O}/>'
    + f'<rect x="200" y="365" width="110" height="40" rx="14" fill="#ef4b3c" {O}/>'
    + horse(280, 560, .95) + A.critter(265, 395, .55, "cat", A.KITTENS[0])
    + lines(70, 400, 3, 180, 40))

# p10 go animals go: everyone together on the road
P["p10"] = svg("#dff3ff", road_scene() + flower(560, 470, .5, "#ff5fa2", 0)
    + V.familycar(125, 540, .5, "#2f9be1") + ahead("cow", 102, 467, .32)
    + V.bike(300, 560, .45, "#7c4dff", (KD.P(style="bald", hair="#ffb3c1"), "#ffb3c1", "#ffb3c1")) + ahead("pig", 275, 438, .32)
    + horse(455, 590, .5) + A.critter(447, 498, .3, "cat", A.KITTENS[0])
    + ahead("duck", 160, 160, .3) + V.plane(150, 200, .4, "#ff9f1c", "#ef4b3c")
    + part("bob", A.bird(430, 200, .45, "#2f9be1", "#cfeaff", "#1d6fb0", flapping=True) + skates(424, 245, .45) + skates(442, 245, .45, "#ffd23f")))

save("go-animals-go", P)
