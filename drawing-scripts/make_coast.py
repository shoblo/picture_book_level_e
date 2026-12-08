"""The Coast — ocean, waves, beach, rocks, cliff, birds, lighthouse, coast."""
import math
from common import *
import make_summer as SU     # sea, sand, starfish

SEA, DEEP, SAND = "#5ec8ef", "#2f9be1", "#f3d38b"

def gull(x, y, s=1, flap=0, flip=False):
    f = -1 if flip else 1
    wy = -60 + flap
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})">'
            f'<path d="M-10 -10 Q-60 {wy} -110 {wy+20} Q-60 {wy+40} -20 6 Z" fill="#fff" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-110 {wy+20} Q-96 {wy+10} -86 {wy+16}" stroke="{K}" stroke-width="10"/>'
            f'<path d="M-70 10 Q-20 -24 40 -10 Q70 -4 70 12 Q60 30 20 30 Q-40 34 -70 10 Z" fill="#fff" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-70 10 L-96 0 L-90 22 Z" fill="#9aa3ad" stroke="{K}" stroke-width="5"/>'
            f'<circle cx="46" cy="-4" r="5" fill="{K}"/><path d="M66 4 L96 10 L66 18 Z" fill="#ffb627" stroke="{K}" stroke-width="4"/>'
            f'<path d="M10 -6 Q50 {wy-10} 90 {wy-6} Q60 {wy+30} 20 14 Z" fill="#fff" stroke="{K}" stroke-width="6"/>'
            f'<path d="M90 {wy-6} Q80 {wy-12} 70 {wy-6}" stroke="{K}" stroke-width="10"/></g>')

def mgull(x, y, s=1):
    return f'<path d="M{x-24*s} {y} q{12*s} {-14*s} {24*s} 0 q{12*s} {-14*s} {24*s} 0" fill="none" stroke="{K}" stroke-width="5"/>'

def rock(x, y, rx, ry, c="#a89f94"):
    return (f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" stroke="{K}" stroke-width="6"/>'
            f'<path d="M{x-rx*.5:.0f} {y-ry*.5:.0f} q{rx*.3:.0f} {-ry*.3:.0f} {rx*.6:.0f} {-ry*.2:.0f}" fill="none" stroke="#fff" stroke-width="6" opacity=".5"/>')

def cliff(x0, x1, top, base, grass="#6cc04a"):
    w = x1 - x0
    face = f'M{x0} {base} L{x0+w*.06:.0f} {top+40} Q{x0+w*.1:.0f} {top+10} {x0+w*.25:.0f} {top} H{x1} V{base} Z'
    cracks = "".join(f'<path d="M{x0+w*f:.0f} {top+30} q{-10} {(base-top)*.4:.0f} {6} {(base-top)*.8:.0f}" fill="none" stroke="#8d847a" stroke-width="5"/>' for f in (.25, .45, .65, .85))
    return (f'<path d="{face}" fill="#d8cfc4" stroke="{K}" stroke-width="6"/>' + cracks
            + f'<path d="M{x0+w*.04:.0f} {top+30} Q{x0+w*.1:.0f} {top-24} {x0+w*.3:.0f} {top-20} H{x1+10} V{top+26} Q{x0+w*.5:.0f} {top+40} {x0+w*.04:.0f} {top+30} Z" fill="{grass}" stroke="{K}" stroke-width="6"/>')

def lighthouse(x, base, s=1):
    h = 340
    stripes = "".join(f'<path d="M{-58+i*0} {-60-j*80} L{-50} {-100-j*80} H50 L58 {-60-j*80} Z" fill="#ef4b3c"/>' for j in range(3) for i in (0,))
    return (f'<g transform="translate({x} {base}) scale({s})">'
            f'<path d="M-70 0 L-42 -{h} H42 L70 0 Z" fill="#fff" stroke="{K}" stroke-width="6"/>'
            f'<defs><clipPath id="lh"><path d="M-70 0 L-42 -{h} H42 L70 0 Z"/></clipPath></defs>'
            f'<g clip-path="url(#lh)">' + "".join(f'<rect x="-80" y="{-40-j*100}" width="160" height="50" fill="#ef4b3c"/>' for j in range(4)) + '</g>'
            f'<path d="M-70 0 L-42 -{h} H42 L70 0 Z" fill="none" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-22 0 V-60 Q0 -80 22 -60 V0 Z" fill="#2f9be1" stroke="{K}" stroke-width="5"/>'
            f'<rect x="-66" y="-{h+14}" width="132" height="20" rx="6" fill="#3b4a5a" stroke="{K}" stroke-width="5"/>'
            f'<rect x="-40" y="-{h+84}" width="80" height="70" rx="8" fill="#fff3a0" stroke="{K}" stroke-width="5"/>'
            f'<circle cx="0" cy="-{h+50}" r="22" fill="#ffd23f" stroke="{K}" stroke-width="4"/>'
            f'<path d="M-50 -{h+84} Q0 -{h+150} 50 -{h+84} Z" fill="#ef4b3c" stroke="{K}" stroke-width="5"/><path d="M0 -{h+130} V-{h+160}" stroke="{K}" stroke-width="6"/></g>')

def beams(x, y):
    return (f'<path d="M{x} {y} L{x-260} {y-70} L{x-260} {y+30} Z" fill="#fff3a0" opacity=".7"/>'
            f'<path d="M{x} {y} L{x+260} {y-70} L{x+260} {y+30} Z" fill="#fff3a0" opacity=".7"/>')

def big_wave(x, y, s=1, c=SEA):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-200 60 Q-160 -20 -60 -80 Q40 -130 100 -80 Q130 -50 100 -30 Q70 -10 60 -40 Q40 -70 0 -40 Q-60 10 -40 60 Z" fill="{c}" stroke="{K}" stroke-width="6"/>'
            f'<path d="M100 -80 Q130 -50 100 -30 Q70 -10 60 -40" fill="#fff" stroke="{K}" stroke-width="5"/>'
            + "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{K}" stroke-width="3"/>' for cx, cy, r in ((120, -96, 10), (138, -70, 7), (84, -110, 8)))
            + '</g>')

def rowboat(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M-130 -40 H130 Q110 30 60 36 H-60 Q-110 30 -130 -40 Z" fill="#ef4b3c" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-124 -24 H124" stroke="#fff" stroke-width="8" opacity=".8"/>'
            f'<path d="M-30 -40 V-56 H30 V-40" fill="#a0683a" stroke="{K}" stroke-width="5"/>'
            f'<path d="M80 -40 L170 30" stroke="{K}" stroke-width="12"/><path d="M80 -40 L170 30" stroke="#d99a52" stroke-width="5"/></g>')

def shell(x, y, s=1, c="#ffb3c7", rot=0):
    ribs = "".join(f'<path d="M0 10 L{30*math.cos(math.radians(a)):.0f} {-30*math.sin(math.radians(a)):.0f}" stroke="{K}" stroke-width="3"/>' for a in (40, 70, 110, 140))
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-34 4 A34 34 0 0 1 34 4 L8 14 H-8 Z" fill="{c}" stroke="{K}" stroke-width="5"/>{ribs}'
            f'<path d="M-10 12 H10 L6 22 H-6 Z" fill="{c}" stroke="{K}" stroke-width="4"/></g>')

def crab(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            + "".join(f'<path d="M{sx*30} 0 L{sx*60} {16+i*10}" stroke="{K}" stroke-width="6"/>' for sx in (-1, 1) for i in range(3))
            + f'<path d="M-30 -20 Q-50 -50 -60 -60 M30 -20 Q50 -50 60 -60" stroke="{K}" stroke-width="6" fill="none"/>'
            f'<circle cx="-62" cy="-66" r="16" fill="#ef4b3c" stroke="{K}" stroke-width="5"/><circle cx="62" cy="-66" r="16" fill="#ef4b3c" stroke="{K}" stroke-width="5"/>'
            f'<ellipse cx="0" cy="0" rx="46" ry="30" fill="#ef4b3c" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-12 -26 V-44 M12 -26 V-44" stroke="{K}" stroke-width="5"/><circle cx="-12" cy="-48" r="8" fill="#fff" stroke="{K}" stroke-width="3"/><circle cx="12" cy="-48" r="8" fill="#fff" stroke="{K}" stroke-width="3"/>'
            f'<circle cx="-12" cy="-48" r="3.5" fill="{K}"/><circle cx="12" cy="-48" r="3.5" fill="{K}"/><path d="M-12 6 Q0 16 12 6" fill="none" stroke="{K}" stroke-width="4"/></g>')

def splash(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="#fff" stroke="{K}" stroke-width="4">'
            f'<path d="M-50 0 Q-40 -50 -20 -10 Q-10 -70 10 -10 Q30 -60 50 0 Z"/><circle cx="-36" cy="-60" r="8"/><circle cx="30" cy="-76" r="7"/><circle cx="0" cy="-90" r="6"/></g>')

def waves_band(y, h, c=SEA):
    return f'<rect x="0" y="{y}" width="600" height="{h}" fill="{c}"/>' + "".join(f'<path d="M{x} {y+20+r*34} q20 -14 40 0 q20 14 40 0" fill="none" stroke="#fff" stroke-width="5" opacity=".8"/>' for r in range(max(1, int(h // 40))) for x in range(10 + (r % 2)*70, 600, 150))

P = {}
P["cover"] = svg(SKY, sun(90, 80, 36) + cloud(300, 70, .8) + waves_band(300, 300) + cliff(300, 620, 220, 420)
  + lighthouse(470, 235, .32) + '<path d="M0 600 Q120 470 360 520 Q500 550 600 500 V600 Z" fill="#f3d38b"/>'
  + rock(380, 520, 60, 34) + rock(450, 540, 40, 24) + gull(190, 230, .55, 0) + mgull(400, 110, .8) + mgull(250, 150, .6))
# ocean: wide sea, a little red boat
P["p3"] = svg(SKY, sun(480, 80, 36) + cloud(140, 80) + waves_band(220, 380, SEA)
  + '<path d="M0 220 H600" stroke="#2f9be1" stroke-width="8"/>' + rowboat(300, 440, 1.05, -4) + mgull(160, 170) + mgull(220, 150, .7))
# waves: big curling waves rolling in
P["p4"] = svg(SKY, sun(500, 80, 34) + cloud(150, 70, .8) + f'<rect x="0" y="230" width="600" height="370" fill="{DEEP}"/>'
  + big_wave(200, 330, 1.1, SEA) + big_wave(480, 380, .9, SEA) + big_wave(280, 520, 1.2, "#8fdcf5")
  + '<path d="M0 560 Q300 600 600 560 V600 H0 Z" fill="#f3d38b"/>')
# beach: sand meets the sea, shells and a starfish
P["p5"] = svg(SKY, sun(500, 80, 36) + cloud(150, 80) + waves_band(220, 160) + SU.beach_sand(380)
  + shell(150, 500, 1.2) + shell(420, 540, 1, "#ffd27a", 20) + SU.starfish(300, 470, 1.3) + SU.starfish(520, 450, .9, "#ffb627", 30)
  + rock(80, 570, 50, 26))
# rocks: a pile of round rocks and a crab
P["p6"] = svg(SKY, cloud(130, 70) + cloud(460, 100, .8) + waves_band(220, 120) + SU.beach_sand(330)
  + rock(420, 330, 130, 90, "#b8afa4") + rock(250, 400, 110, 70) + rock(470, 450, 100, 60, "#9a9187")
  + rock(130, 500, 80, 46, "#b8afa4") + rock(330, 520, 90, 50, "#a89f94") + crab(150, 410, .7) + shell(520, 560, .8))
# cliff: tall white cliff over the water
P["p7"] = svg(SKY, sun(110, 90, 40) + cloud(140, 220, .8) + waves_band(470, 130) + cliff(200, 620, 120, 500)
  + splash(230, 490, 1) + gull(110, 330, .4, 10) + mgull(330, 70, .7))
# birds: seagulls flying near the cliff
P["p8"] = svg(SKY, sun(80, 80, 34) + cloud(330, 70, .8) + waves_band(500, 100) + cliff(380, 620, 150, 520)
  + gull(240, 380, 1, -10) + gull(130, 210, .55, 20, True) + gull(400, 110, .45, 0) + mgull(230, 140, .8))
# lighthouse with its light shining
P["p9"] = svg("#bfe6ff", cloud(110, 110, .9) + cloud(500, 170, .8) + beams(300, 105)
  + '<path d="M0 520 Q300 440 600 520 V600 H0 Z" fill="#6cc04a" stroke="#2b2118" stroke-width="6"/>'
  + lighthouse(300, 520, .92) + mgull(470, 300) + mgull(120, 330, .8))
# coast: cliff, lighthouse, beach, rocks, birds — all together
P["p10"] = svg(SKY, sun(520, 70, 32) + cloud(130, 70, .8) + waves_band(260, 340) + cliff(-20, 330, 210, 380)
  + lighthouse(110, 220, .3) + '<path d="M260 600 Q340 420 600 400 V600 Z" fill="#f3d38b"/>'
  + rock(420, 470, 54, 32) + rock(520, 520, 70, 40, "#b8afa4") + SU.starfish(380, 560, .8)
  + gull(200, 470, .5, 0) + mgull(420, 160) + mgull(480, 200, .7))
if __name__ == "__main__":
    save("the-coast", P)
