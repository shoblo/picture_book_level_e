"""The Backyard — fence, dog, swing, ball, flowers, tree, hose, backyard."""
import math
from common import *
import make_pets as PT       # my dog and bird
import make_spring as SP     # tulip, daisy, butterfly
import make_summer as SU     # tree

WOOD, WOOD2 = "#d9a86c", "#b98450"

def fence(y=420, top=150, x0=-20, x1=620, w=64):
    s = ""
    for x in range(x0, x1, w):
        s += (f'<path d="M{x} {y} V{top+16} Q{x+w/2} {top-8} {x+w} {top+16} V{y} Z" fill="{WOOD}" stroke="{K}" stroke-width="5"/>'
              f'<path d="M{x+14} {top+40} V{y-20}" stroke="{WOOD2}" stroke-width="4"/>'
              f'<circle cx="{x+w/2}" cy="{top+40}" r="4" fill="{WOOD2}"/>')
    return s

def bee(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="-8" cy="-22" rx="16" ry="12" fill="#fff" fill-opacity=".85" stroke="{K}" stroke-width="3"/>'
            f'<ellipse cx="10" cy="-22" rx="16" ry="12" fill="#fff" fill-opacity=".85" stroke="{K}" stroke-width="3"/>'
            f'<ellipse cx="0" cy="0" rx="26" ry="18" fill="#ffd23f" stroke="{K}" stroke-width="4"/>'
            f'<path d="M-6 -16 V16 M8 -16 V16" stroke="{K}" stroke-width="6"/><circle cx="18" cy="-4" r="3.5" fill="{K}"/></g>')

def ball(x, y, r, c="#ef4b3c"):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{K}" stroke-width="6"/>'
            f'<path d="M{x-r*.55:.0f} {y-r*.35:.0f} q{r*.15:.0f} {-r*.35:.0f} {r*.5:.0f} {-r*.42:.0f}" fill="none" stroke="#fff" stroke-width="{r/9:.0f}" opacity=".7"/>')

def swingset(x, y, s=1):
    leg = lambda d: f'<path d="{d}" stroke="{K}" stroke-width="22"/><path d="{d}" stroke="#9b6bff" stroke-width="12"/>'
    seat = lambda sx, c: (f'<path d="M{sx-34} -300 V-90 M{sx+34} -300 V-90" stroke="{K}" stroke-width="5"/>'
                          f'<rect x="{sx-50}" y="-96" width="100" height="22" rx="10" fill="{c}" stroke="{K}" stroke-width="5"/>')
    return (f'<g transform="translate({x} {y}) scale({s})">' + leg("M-230 0 L-190 -310") + leg("M-150 0 L-190 -310")
            + leg("M230 0 L190 -310") + leg("M150 0 L190 -310") + leg("M-200 -306 H200")
            + seat(-90, "#ffd23f") + seat(80, "#ef4b3c") + '</g>')

def tulips_bed(y=540, x0=20, x1=580):
    m = (x0 + x1) / 2
    soil = f'<path d="M{x0} {y} Q{m} {y-80} {x1} {y} Q{x1+10} {y+50} {x1-20} {y+60} H{x0+20} Q{x0-10} {y+50} {x0} {y} Z" fill="#8a5a36" stroke="{K}" stroke-width="5"/>'
    return soil

def hose_scene():
    coil = "M80 560 Q40 470 150 460 Q300 450 260 520 Q220 580 120 520 Q60 470 200 420 Q330 380 360 440"
    return (f'<path d="{coil}" fill="none" stroke="{K}" stroke-width="30"/><path d="{coil}" fill="none" stroke="#2fa37a" stroke-width="18"/>'
            f'<path d="{coil}" fill="none" stroke="#8fe0bd" stroke-width="5" stroke-dasharray="2 40" opacity=".7"/>'
            f'<g transform="translate(366 446) rotate(-30)"><rect x="-6" y="-14" width="44" height="28" rx="6" fill="#ffb627" stroke="{K}" stroke-width="5"/>'
            f'<rect x="34" y="-10" width="22" height="20" rx="4" fill="#e5a91a" stroke="{K}" stroke-width="5"/></g>'
            f'<path d="M410 410 Q480 300 560 380" fill="none" stroke="#5ec8ef" stroke-width="16" opacity=".75"/>'
            + "".join(f'<path d="M{x} {y} q7 12 0 19 q-7 -7 0 -19 Z" fill="#5ec8ef" stroke="{K}" stroke-width="3"/>' for x, y in ((480, 330), (530, 350), (510, 310), (555, 400), (575, 430), (540, 440))))

def scene_bg():
    return cloud(130, 80) + cloud(450, 110, .8) + fence(400, 170) + grass(410, "#7ed957")

P = {}
P["cover"] = svg(SKY, cloud(450, 80, .8) + fence(380, 200) + grass(390, "#7ed957") + SU.tree(110, 470, .8)
  + swingset(410, 400, .55) + tulips_bed(520, 20, 240) + SP.tulip(110, 560, 90, "#ffd23f") + SP.tulip(180, 560, 100, "#ff5fa2")
  + shadow(470, 545, 50) + ball(470, 505, 40) + PT.critter(340, 570, .62, "dog"))
# fence: tall wooden fence, little bird on top
P["p3"] = svg(SKY, cloud(130, 70) + cloud(460, 80, .9) + fence(480, 150) + grass(470, "#7ed957")
  + PT.bird(400, 130, .38) + SP.daisy(90, 540) + SP.daisy(500, 550, .9, "#ff9fd0")
  + "".join(f'<path d="M{x} 500 l8 -26 l8 26 l8 -20 l8 20" fill="#5ab33a" stroke="{K}" stroke-width="3"/>' for x in (180, 330, 420)))
# dog: happy dog on the grass, wagging
P["p4"] = svg(SKY, scene_bg() + PT.critter(300, 540, 1.15, "dog")
  + f'<g fill="none" stroke="{K}" stroke-width="6"><path d="M470 270 q16 -10 14 -30"/><path d="M490 290 q22 -14 20 -42"/></g>')
# swing: a purple swing set
P["p5"] = svg(SKY, cloud(300, 70) + fence(380, 170) + grass(390, "#7ed957") + shadow(210, 520, 50) + shadow(380, 520, 50)
  + swingset(300, 560, 1.05) + SP.daisy(60, 560, .8) + SP.daisy(550, 560, .8, "#ff9fd0"))
# ball: big red ball in front of the fence
P["p6"] = svg(SKY, scene_bg() + shadow(300, 540, 150) + ball(300, 410, 140)
  + PT.bird(110, 160, .35))
# flowers: flower bed with tulips, daisies and a bee
P["p7"] = svg(SKY, cloud(450, 70, .8) + fence(330, 140) + grass(340, "#7ed957") + tulips_bed(480)
  + SP.tulip(110, 520, 200, "#ffd23f", -6) + SP.tulip(250, 500, 240, "#ffd23f") + SP.tulip(470, 520, 210, "#ff5fa2", 8)
  + SP.daisy(170, 480, 1.3, "#9b6bff") + SP.daisy(370, 460, 1.4, "#ff9fd0") + SP.daisy(540, 470, 1.1, "#5ec8ef") + bee(410, 160, 1.2))
# tree: big leafy tree by the fence
P["p8"] = svg(SKY, cloud(480, 70, .8) + fence(420, 230) + grass(430, "#7ed957") + SU.tree(300, 560, 1.2)
  + PT.bird(440, 330, .3) + SP.daisy(90, 560, .8) + SP.daisy(520, 560, .9, "#ff9fd0"))
# hose: green garden hose spraying water
P["p9"] = svg(SKY, fence(330, 140) + grass(330, "#7ed957") + hose_scene()
  + f'<ellipse cx="520" cy="520" rx="70" ry="20" fill="#5ec8ef" opacity=".7"/>' + SP.tulip(540, 560, 100, "#ef4b3c"))
# backyard: everything together
P["p10"] = svg(SKY, cloud(470, 60, .7) + fence(330, 160) + grass(340, "#7ed957") + SU.tree(90, 430, .7)
  + swingset(420, 380, .5) + tulips_bed(540, 10, 220) + SP.tulip(70, 580, 80, "#ffd23f") + SP.tulip(140, 580, 90, "#ff5fa2")
  + SP.daisy(560, 560, .7, "#9b6bff") + shadow(300, 498, 36) + ball(300, 470, 30) + PT.critter(420, 570, .6, "dog")
  + bee(250, 300, .7) + PT.bird(500, 150, .25))
if __name__ == "__main__":
    save("the-backyard", P)
