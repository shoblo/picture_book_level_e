"""Allie and Ollie — new pictures for Picture books 4th.
Allie (pink bow, red collar) and Ollie (blue collar, darker ears) are two white fluffy dogs (b4lib.fluffy,
recoloured animals.critter dog). They act like people at home and in the park, then chase a ginger cat.
Moving parts: tails wag, eyes blink, bows and hearts bob, the cat's tail wags, Zs drift."""
from b4lib import *

def allie(x, y, s=1, **k): return fluffy(x, y, s, ear="#e2b47a", collar="#ef4b3c", bow="#ff5fa2", **k)
def ollie(x, y, s=1, **k): return fluffy(x, y, s, ear="#b98a5e", collar="#2f9be1", flip=True, **k)
def allie_run(x, y, s=1): return runpup(x, y, s, ear="#e2b47a")
def ollie_run(x, y, s=1): return runpup(x, y, s, ear="#b98a5e")

def bunting(y=40):
    cols = ("#ef4b3c", "#ffd23f", "#2f9be1", "#3fbf7f", "#ff5fa2")
    return (f'<path d="M-10 {y} Q300 {y+60} 610 {y}" fill="none" stroke="{K}" stroke-width="4"/>'
            + "".join(f'<path d="M{x} {y+30*(1-((x-300)/310)**2):.0f} l24 0 l-12 34 Z" fill="{cols[i % 5]}" {O4}/>' for i, x in enumerate(range(20, 600, 56))))

def bone(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-50" y="-12" width="100" height="24" rx="10" fill="#fff8e6" {O4}/>'
            + "".join(f'<circle cx="{bx}" cy="{by}" r="16" fill="#fff8e6" {O4}/>' for bx in (-54, 54) for by in (-12, 12))
            + f'<rect x="-48" y="-10" width="96" height="20" fill="#fff8e6"/></g>')

def doghouse(x, y, s=1, c="#ef6f6c", roof="#3d5a80"):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-110" y="-180" width="220" height="180" fill="{c}" {O}/>'
            f'<path d="M-140 -170 L0 -290 L140 -170 Z" fill="{roof}" {O}/><path d="M-50 0 V-80 Q0 -140 50 -80 V0 Z" fill="#3d2a1e" {O}/>'
            f'<path d="M-110 -120 H110 M-110 -60 H110" stroke="{K}" stroke-width="3" opacity=".3"/></g>')

P = {}
# cover: the two sisters side by side on a big cushion, a bone between them
P["cover"] = svg("#fff3d6", bunting() + f'<ellipse cx="300" cy="520" rx="260" ry="60" fill="#7c4dff" {O}/><ellipse cx="300" cy="510" rx="200" ry="34" fill="#9b78ff"/>'
    + allie(185, 520, .95) + ollie(415, 520, .95) + bone(300, 540, .7, -10) + heart(300, 170, 1.1))

# p3 Allie and Ollie are dogs: in the yard by their doghouse, each with a food bowl
P["p3"] = svg("#dff3ff", yard() + doghouse(300, 430, .95) + allie(130, 540, .8) + ollie(470, 540, .8)
    + bowlfood(230, 560, .7, "#ff5fa2") + bowlfood(370, 560, .7, "#2f9be1"))

# p4 Allie and Ollie are sisters: a cuddle on a heart rug, hearts floating up
heartrug = f'<path transform="translate(300 530) scale(5 1.8)" d="M0 30 C-60 -10 -40 -60 0 -30 C40 -60 60 -10 0 30 Z" fill="#ff8fb1" {O4}/>'
P["p4"] = svg("#ffe9f0", room("#ffe9f0", "#f2c48a", 430) + heartrug + allie(225, 540, 1.0) + ollie(375, 540, 1.0)
    + heart(150, 150, .8) + heart(300, 100, 1.0, "#ef4b3c") + heart(450, 160, .7, "#ff5fa2"))

# p5 Allie and Ollie think they are people: glasses and a bow tie, dreaming of being two kids
bowtie = f'<g transform="translate(410 486)"><path d="M0 0 L-30 -16 V16 Z M0 0 L30 -16 V16 Z" fill="#ffd23f" {O4}/><circle r="8" fill="#ffd23f" {O4}/></g>'
dream = kid("mia", 225, 250, .3) + kid("sam", 375, 250, .3)
P["p5"] = svg("#e8f0ff", room("#e8f0ff", "#c9a77a", 470) + thought(300, 160, 330, 190, dream, (300, 300))
    + allie(190, 580, .85, specs="#7c4dff") + ollie(410, 580, .85) + bowtie)

# p6 Allie and Ollie sit like people: side by side on the sofa, with a lamp and a picture on the wall
lamp = (f'<rect x="530" y="250" width="12" height="230" fill="#8a5a33" {O4}/><path d="M490 260 L582 260 L560 190 L512 190 Z" fill="#ffd23f" {O}/>'
        f'<ellipse cx="536" cy="484" rx="40" ry="12" fill="#8a5a33" {O4}/>')
frame = f'<rect x="230" y="60" width="140" height="100" rx="8" fill="#fff" {O}/><path d="M244 146 L280 100 L310 130 L330 110 L356 146 Z" fill="#8bd46a"/>' + sun(330, 90, 12)
P["p6"] = svg("#fff1d6", room("#fff1d6", "#d9a066", 480) + frame + lamp + sofa(280, 540, 430, "#3fbf7f", "#2f9f68")
    + allie(200, 440, .75) + ollie(360, 440, .75) + f'<rect x="80" y="420" width="400" height="70" rx="20" fill="#3fbf7f" {O}/>')

# p7 Allie and Ollie eat like people: at the table with plates, cups and spoons
cup = lambda x: f'<path d="M{x-18} 330 h36 l-4 44 h-28 Z" fill="#ffd23f" {O4}/><path d="M{x+18} 340 q16 4 0 22" fill="none" stroke="{K}" stroke-width="4"/>'
spoon = lambda x: f'<g transform="translate({x} 360) rotate(20)"><rect x="-5" y="-50" width="10" height="60" rx="5" fill="#c9d1d9" {O4}/><ellipse cx="0" cy="-56" rx="12" ry="16" fill="#c9d1d9" {O4}/></g>'
P["p7"] = svg("#fff3e0", room("#fff3e0", "#d9a066", 470, window=(400, 50))
    + chair(160, 470, .8, "#ff9f1c") + chair(440, 470, .8, "#2f9be1")
    + allie(180, 450, .8) + ollie(420, 450, .8)
    + table(300, 590, 520, 170, cloth="#ffffff") + plate(190, 384, 70, f'<ellipse cx="190" cy="378" rx="34" ry="10" fill="#ff8f3a"/>')
    + plate(410, 384, 70, f'<ellipse cx="410" cy="378" rx="34" ry="10" fill="#8bd46a"/>') + cup(300) + spoon(250) + spoon(470))

# p8 Allie and Ollie run like people: jogging in the park beside Zoe
path_ = f'<path d="M-10 480 Q300 440 610 480 V560 Q300 520 -10 560 Z" fill="#f2d79a" {O4}/>'
speed = part("drift", f'<path d="M40 330 h60 M20 360 h70 M60 520 h50" stroke="{K}" stroke-width="6"/>')
P["p8"] = svg("#dff3ff", yard("#dff3ff", 400) + tree(520, 420, .7) + path_ + speed + runkid("zoe", 270, 470, .5)
    + allie_run(450, 530, .62) + ollie_run(95, 575, .5))

# p9 Allie and Ollie sleep like people: tucked into a bed with pillows, under a starry window
night = f'<rect x="200" y="40" width="200" height="150" rx="12" fill="#2b3a67" {O}/><path d="M300 40 V190 M200 115 H400" stroke="{K}" stroke-width="6"/>' + f'<circle cx="350" cy="80" r="22" fill="#fff3b0" {O4}/>' + stars([(240, 80, .5), (260, 160, .4), (360, 160, .5)])
headboard = f'<rect x="60" y="230" width="480" height="230" rx="40" fill="#a0683a" {O}/><rect x="90" y="260" width="420" height="80" rx="20" fill="#c98a4b"/>'
pillows = f'<rect x="100" y="330" width="180" height="70" rx="30" fill="#fff" {O}/><rect x="320" y="330" width="180" height="70" rx="30" fill="#fff" {O}/>'
blanket = (f'<path d="M50 420 Q300 395 550 420 L560 590 H40 Z" fill="#7c4dff" {O}/>'
           + "".join(f'<circle cx="{x}" cy="{y}" r="12" fill="#ffd23f"/>' for x, y in ((120, 480), (220, 540), (330, 470), (430, 530), (500, 470), (160, 560))))
P["p9"] = svg("#d9d4ff", room("#d9d4ff", "#b9864e", 500) + night + headboard + pillows
    + allie(190, 465, .62, sleepy=True) + ollie(410, 465, .62, sleepy=True) + blanket + zzz(450, 250, .8))

# p10 But Allie and Ollie chase cats just like dogs: a ginger cat dashes for the tree, the dogs race after it
P["p10"] = svg("#e6f7e0", yard("#e6f7e0", 420) + tree(545, 450, .8) + runcat(445, 480, .52)
    + allie_run(205, 540, .58) + ollie_run(60, 578, .48) + part("drift", f'<path d="M300 400 h40 M290 430 h50" stroke="{K}" stroke-width="6"/>'))

save("allie-and-ollie", P)
