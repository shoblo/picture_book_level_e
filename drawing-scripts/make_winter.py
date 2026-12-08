"""Winter — snow, ice skates, sled, snowman, mittens, coat, fire, winter."""
import math
from common import *
import make_letters as L     # kid
import make_water as WA      # pine, flakes

ICE = "#d8ecfb"

def flake(x, y, r=120, c="#fff"):
    k = max(.35, r / 170)
    arms = ""
    for i in range(6):
        a = math.radians(i * 60)
        ex, ey = x + r * math.cos(a), y + r * math.sin(a)
        arms += f'<path d="M{x} {y} L{ex:.0f} {ey:.0f}" stroke="{K}" stroke-width="{18*k:.1f}"/><path d="M{x} {y} L{ex:.0f} {ey:.0f}" stroke="{c}" stroke-width="{9*k:.1f}"/>'
        for f in (.45, .72):
            bx, by = x + r * f * math.cos(a), y + r * f * math.sin(a)
            for d in (-1, 1):
                b = a + d * math.radians(50)
                l = r * (.3 if f < .6 else .22)
                arms += f'<path d="M{bx:.0f} {by:.0f} l{l*math.cos(b):.0f} {l*math.sin(b):.0f}" stroke="{K}" stroke-width="{14*k:.1f}"/><path d="M{bx:.0f} {by:.0f} l{l*math.cos(b):.0f} {l*math.sin(b):.0f}" stroke="{c}" stroke-width="{6*k:.1f}"/>'
    return arms + f'<circle cx="{x}" cy="{y}" r="{r*.14:.0f}" fill="#9cc8f0" stroke="{K}" stroke-width="{5*k:.1f}"/>'

def skate(x, y, s=1, c="#2f9be1", rot=0):
    laces = "".join(f'<path d="M{-30} {-200+i*30} L30 {-185+i*30}" stroke="#fff" stroke-width="6"/>' for i in range(5))
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M-40 -230 H40 V-70 Q130 -70 150 -20 V0 H-60 Q-70 -60 -50 -120 Z" fill="{c}" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-44 -230 H44 V-200 H-44 Z" fill="#fff" stroke="{K}" stroke-width="5"/>{laces}'
            f'<path d="M-50 0 V30 M120 0 V30" stroke="{K}" stroke-width="10"/><path d="M-80 34 H150 Q170 34 170 20" fill="none" stroke="{K}" stroke-width="14"/><path d="M-80 34 H150 Q170 34 170 20" fill="none" stroke="#c9ced6" stroke-width="7"/></g>')

def sled(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-220 40 H200 Q250 40 250 0 Q250 -30 220 -30" fill="none" stroke="{K}" stroke-width="18"/><path d="M-220 40 H200 Q250 40 250 0 Q250 -30 220 -30" fill="none" stroke="#c9ced6" stroke-width="9"/>'
            f'<path d="M-160 40 V0 M-60 40 V0 M60 40 V0 M160 40 V0" stroke="{K}" stroke-width="12"/>'
            + "".join(f'<rect x="-210" y="{-40+i*0}" width="400" height="44" rx="10" fill="#c9503a" stroke="{K}" stroke-width="6"/>' for i in range(1))
            + "".join(f'<path d="M{-200+i*80} -36 V0" stroke="#a03a2a" stroke-width="4"/>' for i in range(1, 5))
            + f'<path d="M-210 -18 Q-280 -40 -300 -10" fill="none" stroke="{K}" stroke-width="6"/></g>')

def snowman(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-90 -190 L-190 -260 M-160 -238 L-180 -280 M90 -190 L190 -250 M160 -232 L190 -270" stroke="{K}" stroke-width="12"/><path d="M-90 -190 L-190 -260 M90 -190 L190 -250" stroke="#8a5a36" stroke-width="5"/>'
            f'<circle cx="0" cy="-80" r="120" fill="#fff" stroke="{K}" stroke-width="7"/><circle cx="0" cy="-260" r="90" fill="#fff" stroke="{K}" stroke-width="7"/>'
            f'<circle cx="0" cy="-400" r="66" fill="#fff" stroke="{K}" stroke-width="7"/>'
            + "".join(f'<circle cx="0" cy="{cy}" r="11" fill="#2f9be1" stroke="{K}" stroke-width="4"/>' for cy in (-280, -240, -200, -120, -70))
            + f'<circle cx="-24" cy="-412" r="9" fill="{K}"/><circle cx="24" cy="-412" r="9" fill="{K}"/>'
            f'<path d="M0 -396 L60 -384 L0 -380 Z" fill="#ff8a1c" stroke="{K}" stroke-width="4"/>'
            f'<path d="M-26 -366 Q0 -350 26 -366" fill="none" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-70 -334 Q0 -310 70 -334 L74 -306 Q0 -286 -74 -306 Z" fill="#ef4b3c" stroke="{K}" stroke-width="5"/><path d="M30 -310 L50 -240 L76 -246 L58 -306 Z" fill="#ef4b3c" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-62 -440 Q-60 -510 0 -512 Q60 -510 62 -440 Z" fill="#2f9be1" stroke="{K}" stroke-width="6"/><rect x="-70" y="-452" width="140" height="26" rx="10" fill="#ffd23f" stroke="{K}" stroke-width="5"/>'
            f'<circle cx="0" cy="-520" r="20" fill="#fff" stroke="{K}" stroke-width="5"/></g>')

def mitten(x, y, s=1, c="#ef4b3c", rot=0, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s*f} {s})">'
            f'<path d="M-70 60 V-80 Q-70 -170 10 -170 Q90 -170 90 -80 V60 Z" fill="{c}" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-70 -20 Q-140 -30 -130 -90 Q-120 -130 -80 -100" fill="{c}" stroke="{K}" stroke-width="6"/>'
            f'<rect x="-80" y="50" width="180" height="60" rx="14" fill="#fff" stroke="{K}" stroke-width="6"/>'
            + "".join(f'<path d="M{-60+i*36} 56 V104" stroke="#c9ced6" stroke-width="6"/>' for i in range(5))
            + flake(10, -70, 40, "#fff") + '</g>')

def coat(x, y, s=1, c="#2f9be1"):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-90 -200 L-200 -120 L-170 100 H-120 L-110 -60 V160 H110 V-60 L120 100 H170 L200 -120 L90 -200 Q0 -150 -90 -200 Z" fill="{c}" stroke="{K}" stroke-width="7"/>'
            + "".join(f'<path d="M-110 {y0} Q0 {y0+14} 110 {y0}" fill="none" stroke="#1f7fc0" stroke-width="5"/>' for y0 in (-90, -20, 50, 120))
            + f'<path d="M0 -160 V160" stroke="{K}" stroke-width="6"/><path d="M0 -160 V160" stroke="#c9ced6" stroke-width="2"/>'
            f'<path d="M-100 -210 Q0 -250 100 -210 Q60 -160 0 -170 Q-60 -160 -100 -210 Z" fill="#fff" stroke="{K}" stroke-width="6"/>'
            f'<rect x="-100" y="30" width="60" height="50" rx="10" fill="#1f7fc0" stroke="{K}" stroke-width="5"/><rect x="40" y="30" width="60" height="50" rx="10" fill="#1f7fc0" stroke="{K}" stroke-width="5"/></g>')

def fireplace(x, y, s=1):
    stones = "".join(f'<rect x="{-230+(i%5)*92+(46 if (i//5)%2 else 0)}" y="{-370+(i//5)*56}" width="86" height="50" rx="12" fill="#b9a48a" stroke="{K}" stroke-width="4"/>' for i in range(35) if -230+(i%5)*92+(46 if (i//5)%2 else 0) < 190)
    return (f'<g transform="translate({x} {y}) scale({s})"><defs><clipPath id="fp"><rect x="-240" y="-380" width="480" height="380"/></clipPath></defs>'
            f'<rect x="-240" y="-380" width="480" height="380" fill="#a89074" stroke="{K}" stroke-width="6"/><g clip-path="url(#fp)">{stones}</g>'
            f'<rect x="-270" y="-410" width="540" height="40" rx="8" fill="#a0683a" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-140 0 V-200 Q0 -300 140 -200 V0 Z" fill="#3b2414" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-90 -40 Q-110 -120 -50 -170 Q-50 -110 -20 -120 Q-20 -200 30 -240 Q20 -160 60 -150 Q70 -190 60 -210 Q130 -140 100 -40 Z" fill="#ff8a1c" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-50 -40 Q-60 -90 -20 -110 Q-10 -80 10 -90 Q20 -130 40 -140 Q80 -90 50 -40 Z" fill="#ffd23f"/>'
            f'<rect x="-110" y="-46" width="220" height="30" rx="14" fill="#8a5a36" stroke="{K}" stroke-width="5" transform="rotate(-6)"/>'
            f'<rect x="-110" y="-34" width="220" height="30" rx="14" fill="#a0683a" stroke="{K}" stroke-width="5" transform="rotate(5)"/>'
            f'<rect x="-280" y="0" width="560" height="40" rx="8" fill="#9aa3ad" stroke="{K}" stroke-width="6"/></g>')

def house(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-120" y="-150" width="240" height="150" fill="#ef4b3c" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-150 -140 L0 -260 L150 -140 Z" fill="#fff" stroke="{K}" stroke-width="6"/>'
            f'<rect x="60" y="-260" width="40" height="70" fill="#a0683a" stroke="{K}" stroke-width="5"/><path d="M80 -270 q20 -30 0 -50 q-20 -30 10 -60" fill="none" stroke="#c9ced6" stroke-width="10"/>'
            f'<rect x="-30" y="-90" width="60" height="90" rx="4" fill="#a0683a" stroke="{K}" stroke-width="5"/>'
            f'<rect x="-100" y="-120" width="50" height="46" rx="4" fill="#ffd23f" stroke="{K}" stroke-width="4"/><rect x="50" y="-120" width="50" height="46" rx="4" fill="#ffd23f" stroke="{K}" stroke-width="4"/></g>')

SNOWGROUND = '<path d="M0 460 Q300 410 600 460 V600 H0 Z" fill="#fff" stroke="#2b2118" stroke-width="5"/>'

P = {}
P["cover"] = svg("#bcd6ee", WA.flakes(40, 5) + SNOWGROUND + WA.pine(90, 500, 260, snow=True) + snowman(330, 560, .78)
  + L.kid(510, 590, .6, shirt="#ef4b3c", pants="#3b4a8f", hair="#2b2118", pose="wave"))
# snow: big snowflake and falling snow
P["p3"] = svg("#bcd6ee", WA.flakes(46, 2) + flake(300, 300, 170) + flake(100, 110, 40) + flake(500, 500, 50))
# ice skates
P["p4"] = svg(ICE, '<ellipse cx="300" cy="560" rx="300" ry="60" fill="#bfe6ff" stroke="#2b2118" stroke-width="5"/>'
  + skate(170, 470, 1.15, "#2f9be1") + skate(340, 520, 1.15, "#9b6bff"))
# sled
P["p5"] = svg("#bcd6ee", WA.flakes(30, 4) + '<path d="M0 360 Q300 300 600 380 V600 H0 Z" fill="#fff" stroke="#2b2118" stroke-width="5"/>'
  + sled(300, 470, 1.15) + WA.pine(520, 380, 180, snow=True))
# snowman
P["p6"] = svg("#bcd6ee", WA.flakes(30, 6) + SNOWGROUND + snowman(300, 555, .9))
# mittens
P["p7"] = svg("#e3f7e0", "".join(f'<path d="M0 {y} H600" stroke="#cfeccc" stroke-width="20"/>' for y in range(20, 600, 60))
  + mitten(170, 300, 1.0, "#ef4b3c", -12) + mitten(430, 320, 1.0, "#ef4b3c", 12, True))
# coat: a warm puffy coat
P["p8"] = svg("#fff3d6", "".join(f'<path d="M{x} 0 V600" stroke="#ffe8b8" stroke-width="24"/>' for x in range(20, 600, 70)) + coat(300, 330, 1.3))
# fire
P["p9"] = svg("#ffe9d6", '<path d="M0 520 H600 V600 H0 Z" fill="#c9a77a"/>' + fireplace(300, 520, 1.0)
  + f'<circle cx="300" cy="380" r="200" fill="#ffd23f" opacity=".12"/>')
# winter: a snowy house, trees and a snowman
P["p10"] = svg("#bcd6ee", WA.flakes(46, 9) + SNOWGROUND + house(300, 470, 1.0) + WA.pine(80, 500, 260, snow=True) + WA.pine(520, 500, 240, snow=True)
  + snowman(470, 580, .35) + L.kid(150, 590, .5, shirt="#2f9be1", pants="#3b4a8f", hair="#7a4a1e", hairstyle="long", pose="up"))
if __name__ == "__main__":
    save("winter", P)
