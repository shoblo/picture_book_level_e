"""Water — water (sprinkler), ocean, lake, river, rain, snow, ice, water (a drink)."""
import math
from common import *
import make_letters as L     # kid
import make_summer as SU     # tree
import make_spring as SP     # tulip, daisy
import make_coast as CO      # big wave, rock, splash, waves band
import make_plant as PL      # rain drops

def pine(x, base, h=200, c="#2f8f4a", snow=False):
    w = h * .42
    layers = "".join(f'<path d="M{x-w*(1-i*.22):.0f} {base-h*.18-i*h*.26:.0f} L{x} {base-h*.48-i*h*.26:.0f} L{x+w*(1-i*.22):.0f} {base-h*.18-i*h*.26:.0f} Z" fill="{c}" stroke="{K}" stroke-width="5"/>' for i in range(3))
    sn = "".join(f'<path d="M{x-w*(1-i*.22)*.6:.0f} {base-h*.3-i*h*.26:.0f} Q{x} {base-h*.42-i*h*.26:.0f} {x+w*(1-i*.22)*.6:.0f} {base-h*.3-i*h*.26:.0f}" fill="none" stroke="#fff" stroke-width="12"/>' for i in range(3)) if snow else ""
    return f'<rect x="{x-12}" y="{base-h*.2:.0f}" width="24" height="{h*.2:.0f}" fill="#8a5a36" stroke="{K}" stroke-width="5"/>' + layers + sn

def mountains(y, snow=True):
    return (f'<path d="M-20 {y} L120 {y-200} L230 {y-90} L340 {y-260} L470 {y-110} L560 {y-190} L640 {y} Z" fill="#8d9bb8" stroke="{K}" stroke-width="6"/>'
            + (f'<path d="M95 {y-160} L120 {y-200} L150 {y-155} L130 {y-165} Z M310 {y-210} L340 {y-260} L375 {y-205} L345 {y-220} Z M540 {y-160} L560 {y-190} L585 {y-155} Z" fill="#fff" stroke="{K}" stroke-width="4"/>' if snow else ""))

def flakes(n=40, seed=3, y0=0, y1=600, r=5):
    return "".join(f'<circle cx="{(i*137+seed*41) % 600}" cy="{y0 + (i*89+seed*17) % (y1-y0)}" r="{r + (i % 3)}" fill="#fff" stroke="#9cc8f0" stroke-width="2"/>' for i in range(n))

def glass(x, y, s=1, level=.7):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 -150 L-40 0 H40 L50 -150 Z" fill="#e8f6ff" fill-opacity=".8" stroke="{K}" stroke-width="6"/>'
            f'<path d="M{-50+10*(1-level)*0:.0f} {-150*level:.0f} L-40 0 H40 L50 {-150*level:.0f} Z" fill="#5ec8ef" opacity=".8"/>'
            f'<path d="M-50 -150 L-40 0 H40 L50 -150 Z" fill="none" stroke="{K}" stroke-width="6"/><path d="M-32 -130 L-26 -20" stroke="#fff" stroke-width="8" opacity=".7"/></g>')

def jug_pour(x, y, s=1):
    return (f'<g transform="translate({x} {y}) rotate(-35) scale({s})">'
            f'<path d="M50 -110 Q110 -100 100 -50 Q96 -20 54 -20" fill="none" stroke="{K}" stroke-width="18"/><path d="M50 -110 Q110 -100 100 -50 Q96 -20 54 -20" fill="none" stroke="#e8f6ff" stroke-width="8"/>'
            f'<path d="M-50 -150 H40 L56 -130 V0 Q0 14 -56 0 V-120 L-76 -150 Z" fill="#e8f6ff" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-54 -90 H54 V0 Q0 14 -54 0 Z" fill="#5ec8ef" opacity=".8"/><path d="M-56 -150 H40 L56 -130 V0 Q0 14 -56 0 V-120 L-76 -150 Z" fill="none" stroke="{K}" stroke-width="6"/></g>')

def waterfall():
    rock = f'<path d="M0 0 H200 Q230 120 210 330 H0 Z M400 0 H600 V330 H390 Q370 120 400 0 Z" fill="#8d847a" stroke="{K}" stroke-width="6"/>'
    fall = f'<path d="M200 0 H400 Q370 120 390 330 H210 Q230 120 200 0 Z" fill="#9fdcf5"/>' + "".join(f'<path d="M{x} 0 Q{x-6} 160 {x+4} 330" fill="none" stroke="#fff" stroke-width="8" opacity=".8"/>' for x in (230, 270, 310, 350, 380))
    pool = f'<path d="M0 330 H600 V600 H0 Z" fill="#2fa6d9"/>' + "".join(f'<path d="M{x} {y} q30 -16 60 0" fill="none" stroke="#fff" stroke-width="6" opacity=".7"/>' for x, y in ((60, 420), (420, 450), (200, 520), (380, 560)))
    foam = "".join(f'<circle cx="{x}" cy="{335 + (x*7) % 20}" r="{22 + (x % 3)*6}" fill="#fff" stroke="{K}" stroke-width="4"/>' for x in range(210, 400, 34))
    leaves = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#4fbf4a" stroke="{K}" stroke-width="5"/>' for x, y, r in ((40, 60, 70), (130, 20, 60), (560, 70, 70), (470, 20, 56), (20, 250, 50), (580, 260, 50)))
    return rock + fall + pool + foam + leaves

def sprinkler_scene():
    jets = "".join(f'<path d="M300 470 Q{300+dx} {200} {300+dx*2} 470" fill="none" stroke="#5ec8ef" stroke-width="10" opacity=".85"/>' for dx in (-160, -80, 80, 160))
    drops = "".join(f'<path d="M{x} {y} q8 13 0 21 q-8 -8 0 -21 Z" fill="#5ec8ef" stroke="{K}" stroke-width="3"/>' for x, y in ((140, 260), (460, 260), (220, 230), (380, 230), (100, 380), (500, 380)))
    spr = f'<path d="M270 480 H330 L316 460 H284 Z" fill="#ffd23f" stroke="{K}" stroke-width="5"/><circle cx="300" cy="458" r="10" fill="#2f9be1" stroke="{K}" stroke-width="4"/>'
    return jets + drops + spr

P = {}
P["cover"] = svg("#2fa6d9", waterfall())
# Water. — a child running through a sprinkler
P["p3"] = svg(SKY, sun(520, 80, 34) + cloud(130, 80) + grass(440) + sprinkler_scene()
  + L.kid(150, 590, .72, shirt="#ffd23f", pants="#2f9be1", hair="#2b2118", pose="up") + L.kid(470, 590, .7, shirt="#ff5fa2", pants="#9b6bff", hair="#7a4a1e", hairstyle="long", pose="up"))
# the ocean: big waves
P["p4"] = svg(SKY, sun(500, 80, 34) + cloud(140, 90) + f'<rect x="0" y="220" width="600" height="380" fill="#2f9be1"/>'
  + CO.big_wave(170, 340, 1.1) + CO.big_wave(450, 420, 1.0, "#8fdcf5") + '<path d="M0 540 Q300 590 600 540 V600 H0 Z" fill="#f3d38b"/>')
# the lake: still water between mountains and pine trees
P["p5"] = svg(SKY, cloud(450, 70, .8) + mountains(330) + '<path d="M0 330 H600 V470 H0 Z" fill="#3fc1c9" stroke="#2b2118" stroke-width="5"/>'
  + "".join(f'<path d="M{x} {y} H{x+60}" stroke="#fff" stroke-width="6" opacity=".7"/>' for x, y in ((100, 380), (330, 410), (200, 440), (450, 370)))
  + '<path d="M0 470 H600 V600 H0 Z" fill="#7ed957"/>' + pine(70, 560, 300) + pine(530, 560, 330) + pine(150, 520, 180) + pine(460, 520, 160))
# the river: winding through green fields
P["p6"] = svg(SKY, cloud(130, 70) + cloud(450, 100, .8) + '<path d="M0 200 H600 V600 H0 Z" fill="#8bd46a"/>'
  + f'<path d="M260 200 Q360 260 280 330 Q170 420 260 500 Q330 560 300 600 H120 Q160 560 120 500 Q40 410 200 320 Q300 260 230 200 Z" fill="#2f9be1" stroke="{K}" stroke-width="6"/>'
  + "".join(f'<path d="M{x} {y} q14 -8 28 0" fill="none" stroke="#fff" stroke-width="5"/>' for x, y in ((250, 240), (230, 320), (170, 420), (200, 520)))
  + SU.tree(470, 330, .5) + SU.tree(90, 300, .4) + CO.rock(360, 520, 30, 18) + SP.daisy(470, 520, .8) + SP.daisy(520, 560, .7, "#ff9fd0"))
# the rain: falling on flowers
P["p7"] = svg("#c9d6e3", cloud(160, 70, 2.0, "#9aa3ad") + cloud(460, 60, 2.2, "#b8c2cc") + grass(470, "#7cc35b")
  + PL.rain(20, 580, 170, 420, 7, 4) + SP.tulip(160, 600, 200, "#ef4b3c") + SP.tulip(300, 600, 240, "#ff5fa2") + SP.tulip(440, 600, 190, "#ffd23f"))
# the snow: snow falling on pine trees
P["p8"] = svg("#bcd6ee", flakes(50) + '<path d="M0 450 Q300 400 600 450 V600 H0 Z" fill="#fff" stroke="#2b2118" stroke-width="5"/>'
  + pine(130, 500, 300, snow=True) + pine(450, 490, 340, snow=True) + pine(300, 520, 200, snow=True) + flakes(20, 7, 0, 450, 7))
# the ice: a frozen pond with an icicle roof edge
icicles = "".join(f'<path d="M{x} 0 L{x+20} {60 + (x*13) % 70} L{x+40} 0 Z" fill="#dff4ff" stroke="{K}" stroke-width="4"/>' for x in range(0, 600, 50))
P["p9"] = svg("#e8f6ff", '<rect y="0" width="600" height="22" fill="#9aa3ad" stroke="#2b2118" stroke-width="5"/>' + icicles
  + '<path d="M0 320 H600 V600 H0 Z" fill="#fff"/>'
  + f'<ellipse cx="300" cy="450" rx="270" ry="110" fill="#bfe6ff" stroke="{K}" stroke-width="6"/>'
  + f'<path d="M180 400 L240 450 L210 500 M240 450 L330 440 L380 490 M330 440 L360 380" fill="none" stroke="#fff" stroke-width="6"/>'
  + f'<path d="M100 420 q40 -10 80 0 M380 410 q40 -10 80 0" stroke="#fff" stroke-width="8" opacity=".8"/>'
  + "".join(f'<path d="M{x-40} {y} L{x-10} {y-50} L{x+30} {y-20} L{x+40} {y} Z" fill="#dff4ff" stroke="{K}" stroke-width="4"/>' for x, y in ((90, 340), (520, 350))))
# Water. — pouring a glass of water to drink
P["p10"] = svg("#e3f7e0", '<path d="M0 470 H600 V600 H0 Z" fill="#e8b468" stroke="#2b2118" stroke-width="6"/>'
  + L.kid(450, 620, .95, shirt="#ef4b3c", pants="#3b4a8f", hair="#a0522d", hairstyle="long", pose="hold", flip=True)
  + glass(260, 480, 1.1, .55) + jug_pour(200, 260, .9) + f'<path d="M238 268 Q250 330 262 400" fill="none" stroke="#5ec8ef" stroke-width="12"/>')
if __name__ == "__main__":
    save("water", P)
