"""What I Like — new pictures for Picture books 2nd.
Instead of a girl dreaming at a window with her teddy, a boy and his puppy spend a day in the park:
smelling flowers, under a big tree, watching birds, meeting a bee, on the swing, down the slide,
digging in the sandpit, and running outside with a ball.
Moving parts: the swing swings, birds flap, the bee's wings flap, the puppy's tail wags, the boy blinks."""
import common, math
from pb2 import K, svg, save, part, stars, cloud, sun, grass, grab
from kids import P, kid, fullkid, arm
from animals import baby, bird

O = f'stroke="{K}" stroke-width="6"'
o4 = f'stroke="{K}" stroke-width="4"'
grab("make_forest.py", ["oak"], globals())
grab("make_upanddown.py", ["bee"], globals())
grab("make_mydog.py", ["ball"], globals())
LEO = P(style="messy", hair="#1a1a1a", shirt="#ff9f1c"); SK = "#8d5a3b"
WEAR = ("shirt", "pants", "shoes"); COL = {"shirt": "#ff9f1c", "pants": "#2f5fa8", "shoes": "#ef4b3c"}

def park(sky="#cfeeff", gy=470):
    return f'<rect width="600" height="600" fill="{sky}"/>' + cloud(470, 90, .8) + grass(gy, "#8bd46a")

def flower(x, y, c="#ff8fb1", s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-90" stroke="#3f8f3a" stroke-width="8"/><ellipse cx="16" cy="-40" rx="16" ry="8" fill="#5bbf4a" {o4}/>'
            + "".join(f'<circle cx="{math.cos(a)*20:.0f}" cy="{-90+math.sin(a)*20:.0f}" r="16" fill="{c}" {o4}/>' for a in [i*math.pi*2/5 for i in range(5)])
            + f'<circle cx="0" cy="-90" r="12" fill="#ffd23f" {o4}/></g>')

def pup(x, y, s=.7, flip=False):
    return baby(x, y, s, "pup", flip)

pages = {}
pages["cover"] = svg("#cfeeff", park() + oak(110, 480, .75) + sun(510, 80, 40) + fullkid(330, 560, .78, LEO, SK, WEAR, wave=True, colors=COL)
    + pup(480, 560, .7, flip=True) + flower(200, 560, "#ff8fb1", .8) + flower(560, 590, "#7cc7ff", .7))
sniff = arm("M-150 240 Q-120 330 -40 330", LEO["shirt"], -36, 330, SK)
pages["p3"] = svg("#e8fbe9", park("#e8fbe9", 430) + kid(LEO, SK, "happy", 260, 250, .95, arms=sniff)
    + flower(240, 600, "#ff8fb1", 1.4) + flower(420, 600, "#ffd23f", 1.2) + flower(530, 600, "#7cc7ff", 1.0) + flower(80, 600, "#ef4b3c", 1.1))
pages["p4"] = svg("#dff3ff", park("#dff3ff", 500) + oak(300, 520, 1.15) + fullkid(150, 580, .6, LEO, SK, WEAR, wave="both", colors=COL) + pup(440, 580, .6, flip=True))
pages["p5"] = svg("#cfeeff", park() + fullkid(220, 570, .8, LEO, SK, WEAR, wave=True, colors=COL) + pup(450, 570, .65, flip=True)
    + bird(380, 150, .32, "#2f7de1", "#bfe3ff", "#1a4fa8", flapping=True, flip=True) + bird(500, 230, .28, "#ef4b3c", "#ffb0a8", "#c02e22", flapping=True, flip=True)
    + bird(120, 120, .26, "#ffd23f", "#fff3b0", "#e0a020", flapping=True))
pages["p6"] = svg("#e8fbe9", park("#e8fbe9", 440) + kid(LEO, SK, "excited", 220, 300, .9)
    + flower(470, 600, "#ff8fb1", 1.6) + flower(560, 600, "#ffd23f", 1.1) + part("drift", bee(440, 220, .9, flip=True))
    + '<path d="M480 260 q-60 30 -40 80 q20 40 -40 50" fill="none" stroke="#000" stroke-width="3" stroke-dasharray="8 10" opacity=".4"/>')
frame = f'<path d="M80 600 L150 70 L450 70 L520 600" fill="none" stroke="{K}" stroke-width="26" stroke-linejoin="round"/><path d="M80 600 L150 70 L450 70 L520 600" fill="none" stroke="#ef4b3c" stroke-width="14" stroke-linejoin="round"/>'
hold = arm("M-150 240 Q-170 160 -120 60", LEO["shirt"], -120, 56, SK) + arm("M150 240 Q170 160 120 60", LEO["shirt"], 120, 56, SK)
swing = part("wag", f'<g><path d="M200 74 V430 M400 74 V430" stroke="{K}" stroke-width="6"/>'
             + f'<path d="M250 420 L230 530 M350 420 L370 530" stroke="{K}" stroke-width="44" stroke-linecap="round"/><path d="M250 420 L230 530 M350 420 L370 530" stroke="#2f5fa8" stroke-width="32" stroke-linecap="round"/>'
             + f'<ellipse cx="226" cy="546" rx="30" ry="18" fill="#ef4b3c" {o4}/><ellipse cx="374" cy="546" rx="30" ry="18" fill="#ef4b3c" {o4}/>'
             + '<clipPath id="sc"><rect x="0" y="0" width="600" height="430"/></clipPath><g clip-path="url(#sc)">' + kid(LEO, SK, "happy", 300, 230, .8, arms=hold) + '</g>' + f'<rect x="180" y="420" width="240" height="26" rx="8" fill="#ffd23f" {O}/></g>', "50% 0%")
pages["p7"] = svg("#dff3ff", park("#dff3ff", 560) + frame + swing)
slide = (f'<path d="M420 140 V560 M500 140 V560" stroke="{K}" stroke-width="10"/>' + "".join(f'<path d="M420 {y} H500" stroke="{K}" stroke-width="8"/>' for y in range(190, 560, 70))
         + f'<path d="M420 140 L70 520 Q50 560 100 560 L130 560 L440 200 Z" fill="#2f9be1" {O}/><rect x="400" y="120" width="120" height="30" rx="8" fill="#ffd23f" {O}/>')
up = arm("M-150 240 Q-220 160 -210 50", LEO["shirt"], -210, 44, SK) + arm("M150 240 Q220 160 210 50", LEO["shirt"], 210, 44, SK)
slide = (f'<path d="M360 600 V250 M540 600 V250" stroke="{K}" stroke-width="12"/>' + "".join(f'<path d="M360 {y} H540" stroke="{K}" stroke-width="8"/>' for y in range(330, 600, 60))
         + f'<path d="M370 300 L60 560 Q40 590 90 590 L130 590 L400 360 Z" fill="#2f9be1" {O}/>'
         + kid(LEO, SK, "excited", 450, 160, .55, arms=up)
         + f'<rect x="360" y="270" width="180" height="340" fill="#ef4b3c" {O}/><circle cx="450" cy="420" r="40" fill="#ffd3a0" {O}/><rect x="340" y="250" width="220" height="50" rx="12" fill="#ffd23f" {O}/>')
pages["p8"] = svg("#fff3d6", park("#fff3d6", 540) + slide + pup(150, 590, .55))
sand = f'<rect x="30" y="400" width="540" height="190" rx="14" fill="#c98a4b" {O}/><rect x="60" y="420" width="480" height="150" rx="10" fill="#f6dd9a" {o4}/>'
spade = ('<g transform="translate(300 220) scale(.85)">' + arm("M150 240 Q170 300 150 340", LEO["shirt"], 150, 344, SK)
         + arm("M-150 240 Q-170 300 -160 300", LEO["shirt"], -160, 300, SK) + '</g>')
pages["p9"] = svg("#e8f4ff", park("#e8f4ff", 420) + sun(90, 80, 40) + kid(LEO, SK, "happy", 300, 220, .85) + sand
    + part("wag", f'<g><path d="M426 500 L452 552" stroke="{K}" stroke-width="18" stroke-linecap="round"/><path d="M426 500 L452 552" stroke="#8a5a33" stroke-width="9" stroke-linecap="round"/><path d="M434 548 Q450 590 474 560 L466 540 Z" fill="#9aa3ad" {o4}/></g>', "50% 0%") + spade
    + f'<path d="M140 440 L130 520 H210 L200 440 Z" fill="#ef4b3c" {o4}/><path d="M140 440 Q170 410 200 440" fill="none" stroke="{K}" stroke-width="4"/>'
    + f'<path d="M260 500 q40 -40 80 0 Z" fill="#e0c070" {o4}/>' + part("bob", f'<circle cx="370" cy="470" r="6" fill="#e0c070"/><circle cx="390" cy="450" r="5" fill="#e0c070"/>'))
pages["p10"] = svg("#cfeeff", park() + sun(510, 80, 40) + oak(90, 480, .6) + part("bob", fullkid(270, 570, .82, LEO, SK, WEAR, wave="both", colors=COL))
    + pup(460, 570, .7, flip=True) + ball(420, 330) + flower(560, 600, "#ff8fb1", .8) + flower(170, 600, "#ffd23f", .7))

save("what-i-like", pages)
