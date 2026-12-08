"""The Ocean — water, sand, coral, seaweed, fish, crab, starfish, ocean."""
import math
from common import *
import make_summer as SU     # sandcastle, starfish, bucket
import make_coast as CO      # crab, shell, rock
import make_pets as PT       # goldfish, turtle

UNDER = "#2fa6d9"

def under_bg(c=UNDER):
    rays = "".join(f'<path d="M{x} 0 L{x+60} 0 L{x+160} 600 L{x+80} 600 Z" fill="#fff" opacity=".08"/>' for x in (40, 220, 400))
    return f'<rect width="600" height="600" fill="{c}"/>' + rays

def floor(y=520, c="#f3d38b"):
    return f'<path d="M0 {y} Q150 {y-30} 300 {y} Q450 {y+24} 600 {y-10} V600 H0 Z" fill="{c}" stroke="{K}" stroke-width="5"/>'

def bubbles(pts):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" fill-opacity=".35" stroke="#fff" stroke-width="3"/>' for x, y, r in pts)

def fish(x, y, s=1, body="#ffd23f", stripe="#2f9be1", flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})">'
            f'<path d="M-60 0 L-120 -46 Q-104 0 -120 46 Z" fill="{stripe}" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-10 -52 Q20 -96 60 -50 Z" fill="{stripe}" stroke="{K}" stroke-width="6"/>'
            f'<defs><clipPath id="fb{x}{y}"><ellipse cx="0" cy="0" rx="86" ry="56"/></clipPath></defs>'
            f'<ellipse cx="0" cy="0" rx="86" ry="56" fill="{body}"/>'
            f'<g clip-path="url(#fb{x}{y})"><rect x="-30" y="-60" width="22" height="120" fill="{stripe}"/><rect x="14" y="-60" width="14" height="120" fill="{stripe}"/></g>'
            f'<ellipse cx="0" cy="0" rx="86" ry="56" fill="none" stroke="{K}" stroke-width="6"/>'
            f'<circle cx="50" cy="-12" r="13" fill="#fff" stroke="{K}" stroke-width="4"/><circle cx="53" cy="-12" r="6" fill="{K}"/>'
            f'<path d="M64 18 Q74 24 82 16" fill="none" stroke="{K}" stroke-width="4"/>'
            f'<path d="M-10 20 Q10 40 0 54" fill="none" stroke="{K}" stroke-width="4"/></g>')

def coral(x, base, s=1, c="#ff6f61"):
    br = lambda d: f'<path d="{d}" fill="none" stroke="{K}" stroke-width="{30}"/><path d="{d}" fill="none" stroke="{c}" stroke-width="18"/>'
    g = (br("M0 0 V-160") + br("M0 -60 Q-60 -80 -70 -180") + br("M0 -90 Q60 -110 80 -200") + br("M-40 -110 Q-90 -130 -110 -150")
         + br("M50 -140 Q90 -150 110 -130") + br("M0 -160 Q-20 -200 -10 -240"))
    tips = "".join(f'<circle cx="{tx}" cy="{ty}" r="15" fill="{c}" stroke="{K}" stroke-width="5"/>' for tx, ty in ((-70, -180), (80, -200), (-110, -150), (110, -130), (-10, -240)))
    dots = "".join(f'<circle cx="{dx}" cy="{dy}" r="4" fill="#fff" opacity=".6"/>' for dx, dy in ((0, -40), (-40, -120), (50, -150), (-60, -160), (0, -130)))
    return f'<g transform="translate({x} {base}) scale({s})">{g}{tips}{dots}</g>'

def brain_coral(x, y, rx, ry, c="#9be37a"):
    swirls = "".join(f'<path d="M{x-rx*.8+i*rx*.32:.0f} {y+ry*.2:.0f} q{rx*.08:.0f} {-ry*.6:.0f} {rx*.16:.0f} 0 t{rx*.16:.0f} 0" fill="none" stroke="#4f9e3a" stroke-width="5"/>' for i in range(5))
    return (f'<path d="M{x-rx} {y+ry*.4:.0f} A{rx} {ry} 0 0 1 {x+rx} {y+ry*.4:.0f} Z" fill="{c}" stroke="{K}" stroke-width="6"/>' + swirls)

def kelp(x, base, h=380, c="#5cc24a", sway=1):
    d = f"M{x} {base} C{x-50*sway} {base-h*.3:.0f} {x+60*sway} {base-h*.6:.0f} {x} {base-h}"
    blades = "".join(f'<path d="M{x+off} {base-h*f:.0f} q{side*60} -20 {side*70} -70 q{-side*30} 30 {-side*70} 70 z" fill="{c}" stroke="{K}" stroke-width="5"/>' for f, side, off in ((.25, -1, -10), (.42, 1, 14), (.6, -1, 0), (.78, 1, 6), (.95, -1, 0)))
    return f'<path d="{d}" fill="none" stroke="{K}" stroke-width="18"/><path d="{d}" fill="none" stroke="#3a9a38" stroke-width="9"/>' + blades

def jelly(x, y, s=1, c="#ff9fd0"):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            + "".join(f'<path d="M{tx} 0 q10 30 0 60 q-10 30 0 60" fill="none" stroke="{c}" stroke-width="7"/>' for tx in (-30, -10, 10, 30))
            + f'<path d="M-50 0 Q-50 -60 0 -60 Q50 -60 50 0 Q38 10 26 0 Q13 10 0 0 Q-13 10 -26 0 Q-38 10 -50 0 Z" fill="{c}" stroke="{K}" stroke-width="5"/>'
            f'<circle cx="-14" cy="-26" r="4" fill="{K}"/><circle cx="14" cy="-26" r="4" fill="{K}"/><path d="M-8 -14 q8 8 16 0" fill="none" stroke="{K}" stroke-width="3"/></g>')

def big_star(x, y, R=230, r=95, c="#ff7a3a", rot=8):
    pts = []
    for i in range(10):
        a = math.radians(i * 36 - 90 + rot)
        rr = R if i % 2 == 0 else r
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    d = "M" + " ".join(f"{px:.0f} {py:.0f}" for px, py in pts) + " Z"
    dots = "".join(f'<circle cx="{x + f*R*math.cos(math.radians(i*72-90+rot)):.0f}" cy="{y + f*R*math.sin(math.radians(i*72-90+rot)):.0f}" r="{9 if f < .6 else 7}" fill="#ffd27a"/>' for i in range(5) for f in (.35, .55, .75))
    return (f'<path d="{d}" fill="{c}" stroke="{K}" stroke-width="9" stroke-linejoin="round"/>' + dots
            + f'<circle cx="{x-30}" cy="{y-10}" r="12" fill="{K}"/><circle cx="{x+30}" cy="{y-10}" r="12" fill="{K}"/>'
            + f'<circle cx="{x-26}" cy="{y-14}" r="4" fill="#fff"/><circle cx="{x+34}" cy="{y-14}" r="4" fill="#fff"/>'
            + f'<path d="M{x-24} {y+22} Q{x} {y+44} {x+24} {y+22}" fill="none" stroke="{K}" stroke-width="7"/>')

def footprints(pts):
    return "".join(f'<g transform="translate({x} {y}) rotate({r})"><ellipse rx="16" ry="26" fill="#d9b468"/>'
                   + "".join(f'<circle cx="{tx}" cy="-36" r="5" fill="#d9b468"/>' for tx in (-12, -4, 4, 12)) + '</g>' for x, y, r in pts)

def big_crab(x, y, s=1):
    return CO.crab(x, y, s)

def sea_turtle(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-40 30 Q-100 70 -120 40 Q-90 20 -50 20 Z" fill="#8fd16a" stroke="{K}" stroke-width="5"/>'
            f'<path d="M30 30 Q90 80 110 50 Q80 20 40 20 Z" fill="#8fd16a" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-30 -30 Q-90 -90 -120 -60 Q-90 -30 -40 -10 Z" fill="#8fd16a" stroke="{K}" stroke-width="5"/>'
            f'<path d="M40 -30 Q100 -100 130 -70 Q100 -30 50 -10 Z" fill="#8fd16a" stroke="{K}" stroke-width="5"/>'
            f'<ellipse cx="0" cy="0" rx="90" ry="60" fill="#c98a4a" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-40 -40 L0 -10 L40 -40 M0 -10 V40 M-70 0 L-30 20 M70 0 L30 20" fill="none" stroke="#8a5a2a" stroke-width="5"/>'
            f'<ellipse cx="118" cy="-4" rx="34" ry="26" fill="#8fd16a" stroke="{K}" stroke-width="5"/><circle cx="128" cy="-10" r="5" fill="{K}"/>'
            f'<path d="M128 6 q8 4 14 -2" fill="none" stroke="{K}" stroke-width="3"/></g>')

P = {}
P["cover"] = svg(UNDER, under_bg() + floor(500) + coral(110, 520, .8) + kelp(520, 520, 300, sway=-1)
  + fish(300, 270, 1.3) + bubbles(((420, 120, 14), (440, 80, 9), (400, 60, 6))) + SU.starfish(250, 540, .9) + CO.shell(400, 545, .9))
# water: the sea meeting the sand, gentle ripples
P["p3"] = svg("#2fb4e0", '<path d="M0 0 H600 V420 Q450 470 300 450 Q150 430 0 470 Z" fill="#5ec8ef"/>'
  + "".join(f'<path d="M{x} {y} q40 -24 80 0 q40 24 80 0" fill="none" stroke="#fff" stroke-width="6" opacity=".8"/>' for x, y in ((40, 90), (300, 140), (100, 220), (360, 280), (60, 340)))
  + f'<ellipse cx="420" cy="190" rx="60" ry="18" fill="none" stroke="#fff" stroke-width="5" opacity=".7"/><ellipse cx="420" cy="190" rx="100" ry="30" fill="none" stroke="#fff" stroke-width="4" opacity=".5"/>'
  + '<path d="M0 470 Q150 430 300 450 Q450 470 600 420 V600 H0 Z" fill="#f3d38b" stroke="#2b2118" stroke-width="5"/>'
  + '<path d="M0 470 Q150 430 300 450 Q450 470 600 420" fill="none" stroke="#fff" stroke-width="14" opacity=".9"/>'
  + CO.splash(460, 440, .9))
# sand: a sandy beach with a sandcastle and shells
P["p4"] = svg(SKY, cloud(140, 80) + sun(500, 80, 34) + '<rect x="0" y="180" width="600" height="420" fill="#f3d38b"/>'
  + "".join(f'<circle cx="{(i*97) % 600}" cy="{220 + (i*53) % 360}" r="3" fill="#d9b468"/>' for i in range(40))
  + footprints(((120, 300, 20), (170, 340, 30), (200, 400, 20), (250, 440, 30))) + f'<path d="M300 440 Q420 250 540 440 Z" fill="#e8b960" stroke="{K}" stroke-width="6"/><path d="M380 380 q20 -10 40 0 M440 340 q14 -8 28 0" fill="none" stroke="#c99a4a" stroke-width="5"/>'
  + f'<path d="M430 320 L470 200" stroke="{K}" stroke-width="16"/><path d="M430 320 L470 200" stroke="#ef4b3c" stroke-width="8"/><path d="M400 330 Q420 400 450 350 Q460 330 440 316 Z" fill="#9aa3ad" stroke="{K}" stroke-width="5"/>' + SU.bucket(110, 560, .8) + CO.shell(470, 520, 1.2, "#b39bff") + CO.shell(240, 560, .8))
# coral: branching coral and round coral with little fish
P["p5"] = svg(UNDER, under_bg() + floor(520) + coral(220, 520, 1.3, "#ef4b3c") + brain_coral(450, 520, 140, 120)
  + fish(450, 170, .35, "#ffd23f", "#ff9f1c") + fish(500, 230, .3, "#ffd23f", "#ff9f1c") + bubbles(((120, 120, 10), (140, 80, 7))))
# seaweed: tall swaying seaweed
P["p6"] = svg(UNDER, under_bg() + floor(530) + kelp(200, 540, 460, "#7ed957") + kelp(330, 540, 400, "#5cc24a", -1) + kelp(450, 540, 330, "#9be37a")
  + CO.rock(330, 545, 70, 26) + bubbles(((520, 160, 12), (540, 110, 8), (510, 70, 6))))
# fish: a big striped fish with a little friend
P["p7"] = svg(UNDER, under_bg() + floor(530) + kelp(80, 540, 240) + fish(310, 290, 1.6, "#b07cff", "#ffd23f")
  + fish(480, 470, .45, "#ffd23f", "#2f9be1", True) + bubbles(((470, 200, 14), (500, 150, 9), (480, 110, 6))))
# crab: a red crab on the sand by the water
P["p8"] = svg("#f3d38b", '<path d="M0 0 H600 V120 Q450 180 300 150 Q150 120 0 170 Z" fill="#5ec8ef" stroke="#2b2118" stroke-width="5"/>'
  + "".join(f'<circle cx="{(i*97) % 600}" cy="{220 + (i*53) % 360}" r="3" fill="#d9b468"/>' for i in range(30))
  + CO.rock(480, 250, 70, 40) + shadow(300, 460, 130) + CO.crab(300, 400, 2.1) + CO.shell(100, 520, .9))
# starfish: a big orange starfish on wet sand
P["p9"] = svg("#f3d38b", "".join(f'<circle cx="{(i*97) % 600}" cy="{30 + (i*53) % 560}" r="3" fill="#d9b468"/>' for i in range(40))
  + '<path d="M0 470 Q140 430 260 500 Q330 560 300 600 H0 Z" fill="#5ec8ef" stroke="#2b2118" stroke-width="5"/>'
  + big_star(320, 270) + CO.shell(510, 520, .9))
# ocean: everything together under the sea
P["p10"] = svg("#1f8fcf", under_bg("#1f8fcf") + floor(520) + coral(90, 530, .7) + kelp(420, 540, 240, sway=-1) + brain_coral(250, 530, 70, 60)
  + sea_turtle(300, 150, .9) + jelly(490, 260, .8) + fish(170, 330, .5) + fish(400, 400, .4, "#b07cff", "#ffd23f", True)
  + SU.starfish(540, 560, .7) + CO.crab(340, 545, .5))
if __name__ == "__main__":
    save("the-ocean", P)
