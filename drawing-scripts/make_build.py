"""We Build — draw, saw, sand, hammer, drill, paint, glue, hang (a birdhouse with Grandpa)."""
import math
from common import *
import make_letters as L     # kid
import make_family as F      # grandpa
import make_summer as SU     # tree
import make_pets as PT       # bird

BENCH = '<path d="M0 450 H600 V600 H0 Z" fill="#3fae49" stroke="#2b2118" stroke-width="6"/>' + "".join(f'<path d="M0 {y} H600" stroke="#2f8f3a" stroke-width="5"/>' for y in (490, 530, 570))
WOOD, WOOD2 = "#e8b468", "#c98a4a"
GIRL = dict(shirt="#ffd23f", pants="#2f9be1", hair="#1f1a17", hairstyle="buns")

def plank(x, y, w, h, rot=0):
    grain = "".join(f'<path d="M{x+10} {y+h*(i+1)/4:.0f} q{w*.3:.0f} -6 {w-20} 0" fill="none" stroke="{WOOD2}" stroke-width="3"/>' for i in range(3))
    return f'<g transform="rotate({rot} {x+w/2} {y+h/2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{WOOD}" stroke="{K}" stroke-width="6"/>{grain}</g>'

def birdhouse(x, y, s=1, body=WOOD, roof="#c9503a", hole=True, perch=True):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-90 0 V-150 L0 -230 L90 -150 V0 Z" fill="{body}" stroke="{K}" stroke-width="6"/>'
            + (f'<circle cx="0" cy="-120" r="30" fill="#3b2414" stroke="{K}" stroke-width="5"/>' if hole else "")
            + (f'<path d="M0 -60 H40" stroke="{K}" stroke-width="12"/><path d="M0 -60 H40" stroke="{WOOD2}" stroke-width="5"/>' if perch else "")
            + f'<path d="M-120 -130 L0 -250 L120 -130 L100 -112 L0 -212 L-100 -112 Z" fill="{roof}" stroke="{K}" stroke-width="6"/></g>')

def plan(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-200 -110 L200 -130 L210 110 L-190 120 Z" fill="#fff" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-120 60 V-20 L-60 -70 L0 -20 V60 Z" fill="none" stroke="#2f9be1" stroke-width="6"/><circle cx="-60" cy="0" r="14" fill="none" stroke="#2f9be1" stroke-width="5"/>'
            f'<path d="M60 -50 H160 M60 -10 H140 M60 30 H160" stroke="#2f9be1" stroke-width="5" stroke-dasharray="10 8"/></g>')

def pencil(x, y, rot=0, s=1):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-14" y="-150" width="28" height="140" fill="#ffd23f" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-14 -10 L0 30 L14 -10 Z" fill="#f6d28a" stroke="{K}" stroke-width="5"/><path d="M-5 17 L0 30 L5 17 Z" fill="{K}"/>'
            f'<rect x="-14" y="-172" width="28" height="22" fill="#ff8fa8" stroke="{K}" stroke-width="5"/></g>')

def saw(x, y, rot=0, s=1):
    teeth = "".join(f'<path d="M{-180+i*20} 40 l10 16 l10 -16" fill="#c9ced6" stroke="{K}" stroke-width="3"/>' for i in range(14))
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-180 -20 L100 -40 L100 40 L-180 40 Z" fill="#c9ced6" stroke="{K}" stroke-width="6"/>{teeth}'
            f'<path d="M90 -60 H190 Q220 -60 220 -20 V30 Q220 60 190 60 H90 Z" fill="#ef4b3c" stroke="{K}" stroke-width="6"/><rect x="120" y="-30" width="60" height="50" rx="16" fill="#3fae49" stroke="{K}" stroke-width="5"/></g>')

def sawhorse(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 0 L-40 -110 M70 0 L40 -110 M-50 0 L-30 -110 M50 0 L30 -110" stroke="{K}" stroke-width="16"/>'
            f'<path d="M-70 0 L-40 -110 M70 0 L40 -110" stroke="{WOOD2}" stroke-width="8"/><rect x="-80" y="-130" width="160" height="26" rx="6" fill="{WOOD2}" stroke="{K}" stroke-width="5"/></g>')

def sandpaper(x, y, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><rect x="-70" y="-40" width="140" height="80" rx="10" fill="#d99a52" stroke="{K}" stroke-width="6"/>'
            + "".join(f'<circle cx="{-55+(i*29) % 110}" cy="{-28+(i*17) % 56}" r="3" fill="#a0683a"/>' for i in range(20)) + '</g>')

def hammer(x, y, rot=0, s=1):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-12" y="-10" width="24" height="200" rx="10" fill="{WOOD2}" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-70 -50 H50 Q80 -50 80 -30 Q80 -10 50 -10 H-70 Q-90 -30 -70 -50 Z" fill="#9aa3ad" stroke="{K}" stroke-width="6"/></g>')

def nail(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-3 0 V60 L0 70 L3 60 V0" fill="#c9ced6" stroke="{K}" stroke-width="3"/><rect x="-14" y="-6" width="28" height="8" rx="3" fill="#9aa3ad" stroke="{K}" stroke-width="3"/></g>'

def drill(x, y, rot=0, s=1, flip=False):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({-s if flip else s} {s})">'
            f'<path d="M-20 0 L-40 140 H30 L40 0 Z" fill="#3fae49" stroke="{K}" stroke-width="6"/><rect x="-46" y="130" width="84" height="40" rx="10" fill="#2b3a4a" stroke="{K}" stroke-width="5"/>'
            f'<rect x="-80" y="-50" width="200" height="90" rx="30" fill="#3fae49" stroke="{K}" stroke-width="6"/><rect x="118" y="-26" width="40" height="40" rx="6" fill="#2b3a4a" stroke="{K}" stroke-width="5"/>'
            f'<path d="M158 -6 H230" stroke="{K}" stroke-width="12"/><path d="M158 -6 H230" stroke="#c9ced6" stroke-width="6"/><path d="M170 -12 l8 12 l8 -12 l8 12 l8 -12 l8 12" fill="none" stroke="{K}" stroke-width="3"/>'
            f'<rect x="10" y="40" width="20" height="30" rx="4" fill="#ef4b3c" stroke="{K}" stroke-width="4"/></g>')

def brush(x, y, rot=0, s=1, paint="#ffd23f"):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-10" y="0" width="20" height="150" rx="8" fill="#c9503a" stroke="{K}" stroke-width="5"/>'
            f'<rect x="-22" y="-30" width="44" height="34" fill="#c9ced6" stroke="{K}" stroke-width="5"/><path d="M-22 -30 Q-24 -80 0 -90 Q24 -80 22 -30 Z" fill="{paint}" stroke="{K}" stroke-width="5"/></g>')

def paintcan(x, y, c="#ffd23f"):
    return (f'<path d="M{x-50} {y-90} V{y} Q{x} {y+16} {x+50} {y} V{y-90}" fill="#c9ced6" stroke="{K}" stroke-width="6"/>'
            f'<ellipse cx="{x}" cy="{y-90}" rx="50" ry="14" fill="{c}" stroke="{K}" stroke-width="6"/><path d="M{x-50} {y-60} Q{x-30} {y-40} {x-20} {y-70}" fill="{c}" stroke="{K}" stroke-width="4"/>')

def gluebottle(x, y, rot=0, s=1):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-40" y="-120" width="80" height="140" rx="16" fill="#fff" stroke="{K}" stroke-width="6"/>'
            f'<rect x="-40" y="-80" width="80" height="50" fill="#2f9be1"/><text x="0" y="-46" text-anchor="middle" font-family="{L.FONT}" font-weight="700" font-size="26" fill="#fff">GLUE</text>'
            f'<rect x="-40" y="-120" width="80" height="140" rx="16" fill="none" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-16 -120 L-6 -170 H6 L16 -120 Z" fill="#ef4b3c" stroke="{K}" stroke-width="5"/></g>')

def sun_rays(x, y):
    return sun(x, y, 40)

P = {}
P["cover"] = svg(SKY, sun(520, 70, 34) + F.bust("gpa", 400, 300, .62) + L.kid(170, 560, .85, pose="wave", **GIRL) + BENCH
  + birdhouse(320, 560, .8, "#ffd23f", "#ef4b3c"))
# draw: drawing the plan
P["p3"] = svg(SKY, sun(80, 80, 34) + F.bust("gpa", 430, 330, .55) + L.kid(170, 600, .9, pose="reach", **GIRL) + BENCH
  + plan(300, 540, .85) + pencil(330, 520, 30, .8))
# saw: cutting a board on the sawhorse
P["p4"] = svg(SKY, '<path d="M0 500 H600 V600 H0 Z" fill="#8bd46a"/>' + sawhorse(200, 520, 1.1) + sawhorse(440, 520, 1.1)
  + plank(80, 340, 460, 50) + saw(330, 280, 30, .9) + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="{WOOD}"/>' for x, y in ((300, 420), (320, 450), (290, 470), (330, 490))))
# sand: rubbing the wood smooth
P["p5"] = svg(SKY, BENCH + plank(80, 330, 440, 110) + sandpaper(330, 320, -8)
  + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f6d28a"/>' for x, y, r in ((420, 300, 8), (440, 270, 6), (400, 260, 5), (460, 300, 4), (430, 240, 4)))
  + f'<g fill="none" stroke="{K}" stroke-width="6"><path d="M220 300 h-50"/><path d="M220 330 h-60"/></g>')
# hammer: hitting a nail
P["p6"] = svg(SKY, BENCH + plank(90, 360, 420, 90) + nail(300, 300, 1.2) + hammer(380, 300, -60, 1.1)
  + f'<g fill="none" stroke="{K}" stroke-width="6"><path d="M250 260 l-30 -30"/><path d="M300 240 v-40"/><path d="M350 260 l30 -30"/></g>')
# drill: making the hole in the front of the birdhouse
P["p7"] = svg(SKY, BENCH + birdhouse(220, 520, 1.1, WOOD, "#c98a4a", hole=False, perch=False)
  + f'<circle cx="220" cy="388" r="30" fill="#3b2414" stroke="{K}" stroke-width="5"/>' + drill(475, 394, 0, 1.0, True))
# paint: painting the birdhouse yellow
P["p8"] = svg(SKY, BENCH + birdhouse(250, 520, 1.15, "#ffd23f", "#c98a4a") + brush(330, 450, -135, 1.0) + paintcan(480, 560, "#ffd23f"))
# glue: gluing on the red roof
P["p9"] = svg(SKY, BENCH + birdhouse(250, 520, 1.15, "#ffd23f", "#ef4b3c") + gluebottle(440, 300, 40, 1.1)
  + f'<path d="M370 250 Q350 240 340 260" fill="none" stroke="#fff" stroke-width="10"/><circle cx="338" cy="266" r="8" fill="#fff" stroke="{K}" stroke-width="3"/>')
# hang: the birdhouse hanging in the tree, a bird visiting
P["p10"] = svg(SKY, cloud(120, 70) + grass(500) + f'<path d="M600 140 Q400 120 80 170" stroke="{K}" stroke-width="40"/><path d="M600 140 Q400 120 80 170" stroke="#a0683a" stroke-width="28"/>'
  + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#4fbf4a" stroke="{K}" stroke-width="5"/>' for x, y, r in ((560, 90, 70), (470, 80, 50), (130, 140, 40)))
  + f'<path d="M300 145 V230" stroke="{K}" stroke-width="5"/>' + birdhouse(300, 470, .9, "#ffd23f", "#ef4b3c") + PT.bird(355, 400, .3)
  + L.kid(120, 600, .75, pose="up", **GIRL) + F.bust("gpa", 500, 470, .45))
if __name__ == "__main__":
    save("we-build", P)
