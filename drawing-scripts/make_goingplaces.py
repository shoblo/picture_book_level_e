"""Going Places — new pictures for Picture books 2nd.
Vehicles from vehicles.py with kids (kids.py) waving from the windows; the horse is the foal
from animals.py, grown up a little. Moving parts: wheels turn, eyes blink, clouds drift."""
import common
from pb2 import K, svg, save, part, stars, cloud, sun, grass, hills
from kids import P, kid, arm, fullkid
from vehicles import plane, train, ferry, schoolbus, familycar, bike, skateboard, wheel
from animals import baby
from make_water import mountains

A = (P(style="messy", hair="#1f1a17", shirt="#2fb5a8"), "#c68a5c")
B = (P(style="braids", hair="#3b2414", shirt="#ff8fb1", bow="#ffd23f"), "#e0ac7e")
C = (P(style="cap", hair="#e0b25a", shirt="#ffd23f", cap="#ef4b3c"), "#f6d5b8")
D = (P(style="long", hair="#c0601e", shirt="#7c4dff"), "#f3cfa8")
E = (P(style="short", hair="#2b2118", shirt="#3fbf7f"), "#8d5a3b")

def road(y=500):
    return (f'<rect x="-10" y="{y}" width="620" height="120" fill="#7d8792" stroke="{K}" stroke-width="5"/>'
            + "".join(f'<rect x="{dx}" y="{y+50}" width="50" height="10" rx="4" fill="#fff"/>' for dx in range(10, 600, 100)))

pages = {}
pages["cover"] = svg("#dff3ff", part("drift", cloud(140, 90) + cloud(470, 150, .8)) + part("bob", plane(330, 160, .55, faces=[A, B, C]))
    + grass(400, "#9edc76") + road(470) + familycar(300, 560, .62, "#ef4b3c", [(*A, .37), (*B, .32), (*D, .37)]))

# p3 plane
pages["p3"] = svg("#cfeaff", part("drift", cloud(120, 470, 1.3) + cloud(480, 120, 1) + cloud(300, 540, 1.1)) + plane(310, 300, .95, faces=[A, B, C, D, E, A]))

# p4 train on a bridge
bridge = (f'<rect x="-10" y="430" width="620" height="24" fill="#a0683a" stroke="{K}" stroke-width="5"/>'
          + "".join(f'<path d="M{x} 454 V600" stroke="{K}" stroke-width="20"/><path d="M{x} 454 V600" stroke="#a0683a" stroke-width="10"/>' for x in range(40, 600, 130)))
pages["p4"] = svg("#e6f4ff", mountains(470, True) + '<rect x="-10" y="470" width="620" height="140" fill="#7cc7ff"/>' + bridge
    + train(370, 430, .85, "#ef4b3c", 2, faces=[A, B, C, E, D, A]))

# p5 ferry boat on the waves
waves = part("drift", "".join(f'<path d="M{x} 520 q25 -18 50 0 t50 0" fill="none" stroke="#fff" stroke-width="6" opacity=".8"/>' for x in range(-40, 640, 140)))
pages["p5"] = svg("#dff3ff", sun(500, 90, 36) + cloud(120, 100) + '<rect x="-10" y="430" width="620" height="180" fill="#2f9be1"/>'
    + part("bob", ferry(300, 470, .9, faces=[B, C, A, E])) + waves)

# p6 car
pages["p6"] = svg("#fff3d6", sun(90, 90, 36) + hills(400, "#9edc76", "#7cc95a") + road(470)
    + familycar(300, 560, .95, "#ffd23f", [(*C, .37), (*B, .32), (*E, .37)]))

# p7 bus
pages["p7"] = svg("#e8f7ff", cloud(450, 100) + '<rect x="-10" y="380" width="620" height="100" fill="#8bd46a"/>' + road(470)
    + schoolbus(290, 540, .95, faces=[A, B, D, C]))

# p8 bike, riding along a hill path
pages["p8"] = svg("#e6f2ff", cloud(470, 100) + '<path d="M-10 430 Q300 380 610 440 V610 H-10 Z" fill="#8bd46a" stroke="#2b2118" stroke-width="5"/>'
    + '<path d="M-10 520 Q300 470 610 530" fill="none" stroke="#e6c79a" stroke-width="40"/>' + bike(300, 470, .95, "#2f9be1", (A[0], A[1], "#ffd23f")))

# p9 skateboard in the park
skater = fullkid(300, 480, .78, C[0], C[1], ("shirt", "pants", "shoes"), colors={"shirt": "#ffd23f", "shoes": "#2f9be1"}, wave=True)
pages["p9"] = svg("#e9f8e6", cloud(110, 90) + '<rect x="-10" y="440" width="620" height="170" fill="#c9d1d9" stroke="#2b2118" stroke-width="5"/>'
    + '<path d="M-10 440 Q100 400 200 440" fill="#8bd46a"/>' + part("drift", skater + skateboard(300, 510, .9)))

# p10 horse with a rider
horse = baby(250, 565, 1.1, "foal")
saddle = f'<path d="M150 318 Q210 296 270 318 L262 350 H158 Z" fill="#ef4b3c" stroke="{K}" stroke-width="6"/>'
sh = D[0]["shirt"]
rider = (f'<path d="M200 320 L196 430" stroke="{K}" stroke-width="40"/><path d="M200 320 L196 430" stroke="#3f6fb5" stroke-width="28"/>'
         f'<ellipse cx="206" cy="436" rx="26" ry="14" fill="#8a5a33" stroke="{K}" stroke-width="5"/>'
         f'<path d="M170 320 Q160 260 190 236 H226 Q250 260 236 320 Z" fill="{sh}" stroke="{K}" stroke-width="6"/>'
         + arm("M226 250 Q270 270 300 262", sh, 304, 262, D[1]) + kid(D[0], D[1], "happy", 206, 190, .5, body=False))
reins = f'<path d="M304 262 Q340 300 372 314" fill="none" stroke="#8a5a33" stroke-width="5"/>'
pages["p10"] = svg("#fff0dd", sun(500, 90, 40) + '<path d="M-10 450 Q300 420 610 450 V610 H-10 Z" fill="#9edc76"/>'
    + horse + saddle + rider + reins)

save("going-places", pages)
