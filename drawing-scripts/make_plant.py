"""The Plant — dirt, shovel, hole, seed, rain, sunshine, baby plant, plant."""
import math
from common import *
import make_letters as L     # kid
import make_garden as G      # ground, leaf, stem
import make_backyard as BY   # bee

SOIL = "#8a5a36"

def pebbles(y0=440):
    return "".join(f'<ellipse cx="{(i*131) % 600}" cy="{y0 + (i*47) % (600-y0)}" rx="{10 + i % 3*4}" ry="7" fill="#b9a48a" stroke="{K}" stroke-width="3"/>' for i in range(9))

def bushes():
    return (f'<path d="M500 330 Q510 260 560 270 Q600 250 620 300 V340 Z" fill="#4fbf4a" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-20 330 Q0 280 50 290 Q90 290 90 336 Z" fill="#6cc04a" stroke="{K}" stroke-width="5"/>')

def scene(y=330):
    return bushes() + G.ground(y) + pebbles(y + 40)

def mound(x, y, w=150):
    return f'<path d="M{x-w} {y} Q{x-w*.6} {y-60} {x} {y-62} Q{x+w*.6} {y-60} {x+w} {y} Z" fill="#9b6a40" stroke="{K}" stroke-width="5"/>'

def hole(x, y, w=110):
    return (mound(x - w * 1.1, y + 10, w * .7) + mound(x + w * 1.1, y + 10, w * .7)
            + f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w*.32:.0f}" fill="#3b2414" stroke="{K}" stroke-width="6"/>'
            f'<path d="M{x-w*.7:.0f} {y-6} Q{x} {y-w*.3:.0f} {x+w*.7:.0f} {y-6}" fill="none" stroke="#5a3a22" stroke-width="6"/>')

def shovel(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M0 -40 V-230" stroke="{K}" stroke-width="22"/><path d="M0 -40 V-230" stroke="#c98a4a" stroke-width="12"/>'
            f'<rect x="-40" y="-276" width="80" height="44" rx="20" fill="#2f9be1" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-60 -50 H60 V30 Q60 90 0 120 Q-60 90 -60 30 Z" fill="#c9ced6" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-30 -30 V50" stroke="#fff" stroke-width="8" opacity=".6"/></g>')

def seed(x, y, s=1, rot=20):
    return f'<ellipse cx="{x}" cy="{y}" rx="{14*s}" ry="{9*s}" transform="rotate({rot} {x} {y})" fill="#c98a4a" stroke="{K}" stroke-width="4"/>'

def rain(x0=0, x1=600, y0=60, y1=500, nx=7, ny=5):
    out = ""
    for j in range(ny):
        for i in range(nx):
            x = x0 + (i + .5 + (.35 if j % 2 else -.1)) * (x1 - x0) / nx
            y = y0 + (j + .5) * (y1 - y0) / ny + (i * 23) % 30
            out += (f'<path d="M{x+8:.0f} {y-40:.0f} L{x:.0f} {y-6:.0f}" stroke="#5ec8ef" stroke-width="4" opacity=".7"/>'
                    f'<path d="M{x:.0f} {y:.0f} q11 18 0 30 q-11 -12 0 -30 Z" fill="#5ec8ef" stroke="{K}" stroke-width="3"/>')
    return out

def sprout(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + G.stem("M0 0 Q-6 -60 0 -120", 9)
            + f'<path d="M0 -110 Q-70 -160 -100 -110 Q-50 -80 0 -110 Z" fill="#7ed957" stroke="{K}" stroke-width="5"/>'
            f'<path d="M0 -116 Q60 -180 100 -130 Q50 -96 0 -116 Z" fill="#7ed957" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-6 -110 Q-50 -116 -84 -114 M6 -118 Q50 -134 86 -132" fill="none" stroke="#3a9a38" stroke-width="3"/></g>')

def big_plant(x, y, s=1):
    g = G.stem("M0 0 Q-10 -150 0 -330", 16) + G.stem("M0 -150 Q70 -190 110 -250", 9) + G.stem("M0 -200 Q-70 -230 -110 -300", 9)
    g += "".join(G.leaf(lx, ly, 1.2, r) for lx, ly, r in ((0, -330, -70), (0, -330, -120), (110, -250, -40), (110, -250, 30), (-110, -300, 200), (-110, -300, 150),
                                                         (0, -100, -20), (0, -100, 200), (50, -180, -60), (-50, -220, 220), (0, -270, -10), (0, -270, 190)))
    flowers = "".join(f'<g transform="translate({fx} {fy})">' + "".join(f'<circle cx="{14*math.cos(a):.0f}" cy="{14*math.sin(a):.0f}" r="11" fill="#ffd23f" stroke="{K}" stroke-width="3"/>' for a in [i*math.pi/2.5 for i in range(5)]) + f'<circle r="9" fill="#ff9f1c" stroke="{K}" stroke-width="3"/></g>' for fx, fy in ((0, -345), (125, -262), (-125, -312)))
    return f'<g transform="translate({x} {y}) scale({s})">{g}{flowers}</g>'

P = {}
P["cover"] = svg(SKY, cloud(150, 90) + sun(500, 80, 36, face=True) + scene(340) + mound(300, 420, 140) + sprout(300, 392, 1.3))
# dirt: an empty patch of soil
P["p3"] = svg(SKY, cloud(300, 90, 1.1) + bushes() + G.ground(250) + pebbles(290)
  + "".join(f'<path d="M{x} {y} q30 -12 60 0" fill="none" stroke="#6e4426" stroke-width="6"/>' for x, y in ((100, 360), (300, 330), (420, 420), (180, 480), (380, 540)))
  + f'<path d="M80 300 l8 -26 l8 26 l8 -20 l8 20" fill="#5ab33a" stroke="{K}" stroke-width="3"/>')
# shovel: a little garden shovel in the dirt
P["p4"] = svg(SKY, cloud(160, 90) + scene(300) + shadow(330, 500, 120) + shovel(330, 400, 1.1, 30))
# hole: a child digs a hole
P["p5"] = svg(SKY, cloud(470, 80, .8) + scene(330) + hole(220, 470, 110)
  + L.kid(450, 560, .82, shirt="#3fae49", pants="#3b4a8f", hair="#2b2118", pose="reach", flip=True)
  + shovel(270, 490, .55, 50))
# seed: dropping a seed into the hole
P["p6"] = svg(SKY, cloud(140, 80) + scene(330) + hole(240, 470, 110)
  + L.kid(440, 560, .82, shirt="#ff5fa2", pants="#2f9be1", hair="#7a4a1e", hairstyle="long", pose="reach", flip=True)
  + seed(330, 445, 1.3) + seed(290, 462, 1.3, -30) + f'<path d="M320 420 q-6 6 -4 12 M290 436 q-4 6 -2 10" fill="none" stroke="{K}" stroke-width="4"/>')
# rain: rain falling on the planted spot
P["p7"] = svg("#c9d6e3", cloud(160, 80, 2.2, "#9aa3ad") + cloud(450, 70, 2.4, "#b8c2cc") + scene(360) + mound(300, 450, 150)
  + rain(20, 580, 160, 520) + f'<ellipse cx="150" cy="520" rx="60" ry="14" fill="#5ec8ef" opacity=".7"/>')
# sunshine: a big smiling sun shining on the soil
P["p8"] = svg("#fff3b0", sun(300, 170, 110, face=True) + scene(380) + mound(300, 470, 150))
# baby plant: a little sprout pops up
P["p9"] = svg(SKY, cloud(140, 90) + cloud(450, 70, .8) + scene(360) + mound(300, 460, 150) + sprout(300, 430, 1.6))
# plant: the grown plant with flowers
P["p10"] = svg(SKY, cloud(470, 70, .8) + sun(90, 80, 34) + scene(400) + mound(300, 500, 150) + big_plant(300, 480, 1.15)
  + BY.bee(470, 230, .8))
if __name__ == "__main__":
    save("the-plant", P)
