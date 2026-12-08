"""Summer — sunshine, rain, beach, swimsuit, ball, flowers, garden, summer."""
import math
from common import *
import make_spring as SP     # my tulip, daisy, butterfly
import make_ball as B        # my beach ball
import make_letters as L     # my cartoon kid

SEA = "#5ec8ef"
SAND = "#f3d38b"

def sandcastle(x, y, s=1):
    t = lambda tx, ty, w, h: (f'<rect x="{tx-w/2}" y="{ty-h}" width="{w}" height="{h}" fill="#e8b960" stroke="{K}" stroke-width="5"/>'
                              + "".join(f'<rect x="{tx-w/2+i*w/4:.0f}" y="{ty-h-14}" width="{w/8:.0f}" height="16" fill="#e8b960" stroke="{K}" stroke-width="4"/>' for i in range(4)))
    return (f'<g transform="translate({x} {y}) scale({s})">' + t(-60, 0, 60, 90) + t(60, 0, 60, 90) + t(0, 0, 90, 150)
            + f'<path d="M-16 0 V-40 Q0 -58 16 -40 V0 Z" fill="#b5843a" stroke="{K}" stroke-width="4"/>'
            + f'<path d="M0 -164 V-220" stroke="{K}" stroke-width="5"/><path d="M0 -220 L40 -208 L0 -196 Z" fill="#ef4b3c" stroke="{K}" stroke-width="4"/>'
            + f'<circle cx="-60" cy="-50" r="8" fill="#b5843a" stroke="{K}" stroke-width="3"/><circle cx="60" cy="-50" r="8" fill="#b5843a" stroke="{K}" stroke-width="3"/></g>')

def bucket(x, y, s=1, c="#2f9be1"):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-40 -60 Q0 -130 40 -60" fill="none" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-46 -60 H46 L36 0 H-36 Z" fill="{c}" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-42 -40 H42" stroke="#fff" stroke-width="6" opacity=".6"/>'
            f'<path d="M30 -60 L70 -150" stroke="{K}" stroke-width="12"/><path d="M30 -60 L70 -150" stroke="#ffd23f" stroke-width="5"/>'
            f'<path d="M56 -150 Q70 -190 92 -168 Q96 -146 80 -140 Z" fill="#ffd23f" stroke="{K}" stroke-width="5"/></g>')

def starfish(x, y, s=1, c="#ff8f6b", rot=0):
    pts = " ".join(f"{(30 if i % 2 == 0 else 12)*math.cos(math.radians(i*36-90)):.0f},{(30 if i % 2 == 0 else 12)*math.sin(math.radians(i*36-90)):.0f}" for i in range(10))
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><polygon points="{pts}" fill="{c}" stroke="{K}" stroke-width="4"/>'
            '<circle cx="0" cy="-10" r="2.5" fill="#fff"/><circle cx="8" cy="2" r="2.5" fill="#fff"/><circle cx="-8" cy="2" r="2.5" fill="#fff"/></g>')

def sea(y=300):
    return (f'<rect x="0" y="{y}" width="600" height="300" fill="{SEA}"/>'
            + "".join(f'<path d="M{x} {y+30+r*36} q20 -14 40 0 q20 14 40 0" fill="none" stroke="#fff" stroke-width="5" opacity=".8"/>' for r in range(2) for x in range(20 + r*60, 600, 160)))
def beach_sand(y=420):
    return f'<path d="M0 {y} Q200 {y-50} 600 {y-20} V600 H0 Z" fill="{SAND}"/><path d="M0 {y} Q200 {y-50} 600 {y-20}" fill="none" stroke="#fff" stroke-width="10" opacity=".8"/>'

def swimsuit(x, y, s=1):
    body = "M-70 -150 L-50 -230 H-28 Q0 -170 28 -230 H50 L70 -150 Q86 -40 60 40 Q30 60 0 50 Q-30 60 -60 40 Q-86 -40 -70 -150 Z"
    dots = "".join(f'<circle cx="{dx}" cy="{dy}" r="10" fill="#fff"/>' for dx, dy in ((-40, -110), (10, -130), (40, -80), (-20, -60), (30, -20), (-45, -10), (0, 20)))
    return (f'<g transform="translate({x} {y}) scale({s})"><defs><clipPath id="ss"><path d="{body}"/></clipPath></defs>'
            f'<path d="{body}" fill="#ff5fa2"/><g clip-path="url(#ss)">{dots}<rect x="-90" y="-60" width="180" height="22" fill="#ffd23f"/></g>'
            f'<path d="{body}" fill="none" stroke="{K}" stroke-width="6"/>'
            '</g>')

def peg(x, y):
    return f'<rect x="{x-7}" y="{y-24}" width="14" height="40" rx="4" fill="#ffd23f" stroke="{K}" stroke-width="4"/>'

def icecream(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-26 0 L0 70 L26 0 Z" fill="#e8b960" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-16 10 L8 52 M0 4 L16 34 M16 8 L-4 48" stroke="#b5843a" stroke-width="3"/>'
            f'<circle cx="0" cy="-18" r="28" fill="#ffb3c7" stroke="{K}" stroke-width="5"/><circle cx="-4" cy="-50" r="22" fill="#a7e8c2" stroke="{K}" stroke-width="5"/>'
            f'<circle cx="2" cy="-74" r="7" fill="#ef4b3c" stroke="{K}" stroke-width="3"/></g>')

def tree(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-26 0 Q-18 -120 -22 -220 H22 Q18 -120 26 0 Z" fill="#a0683a" stroke="{K}" stroke-width="6"/>'
            f'<path d="M0 -150 L-50 -200 M4 -120 L50 -175" stroke="{K}" stroke-width="16"/><path d="M0 -150 L-50 -200 M4 -120 L50 -175" stroke="#a0683a" stroke-width="7"/>'
            + "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#4fbf4a" stroke="{K}" stroke-width="6"/>' for cx, cy, r in ((-90, -250, 70), (90, -250, 70), (0, -320, 90), (-50, -210, 60), (60, -200, 60)))
            + "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#4fbf4a"/>' for cx, cy, r in ((-40, -260, 70), (40, -260, 70), (0, -230, 60)))
            + "".join(f'<circle cx="{cx}" cy="{cy}" r="9" fill="#ef4b3c" stroke="{K}" stroke-width="3"/>' for cx, cy in ((-80, -270), (40, -330), (90, -230), (-20, -220)))
            + '</g>')

def fence_picket(y=520, c="#fff"):
    return "".join(f'<path d="M{x} {y} V{y-70} L{x+16} {y-90} L{x+32} {y-70} V{y} Z" fill="{c}" stroke="{K}" stroke-width="4"/>' for x in range(-10, 610, 44)) + \
           f'<rect x="-10" y="{y-56}" width="620" height="12" fill="{c}" stroke="{K}" stroke-width="4"/>'

P = {}
P["cover"] = svg(SKY, sun(490, 100, 46, face=True) + cloud(130, 90) + grass(470)
  + B.shadow(440, 540, 80) + B.beach(440, 470, 72, "cb")
  + SP.tulip(130, 560, 150, "#ef4b3c", -8) + sunflower(260, 210, 1.15, 330) + SP.daisy(360, 540, 1.1),
  B.clip("cb", 440, 470, 72))
# sunshine: a big happy sun with long rays
rays = "".join(f'<path d="M{300+130*math.cos(a):.0f} {280+130*math.sin(a):.0f} L{300+230*math.cos(a+.13):.0f} {280+230*math.sin(a+.13):.0f} L{300+230*math.cos(a-.13):.0f} {280+230*math.sin(a-.13):.0f} Z" fill="{"#ffb627" if i % 2 else "#ff8f3a"}" stroke="{K}" stroke-width="5"/>' for i, a in enumerate([j*math.pi/6 for j in range(12)]))
P["p3"] = svg("#bfe6ff", '<circle cx="300" cy="280" r="290" fill="#fff3b0" opacity=".6"/>' + rays
  + f'<circle cx="300" cy="280" r="130" fill="#ffd23f" stroke="{K}" stroke-width="7"/>'
  + f'<circle cx="255" cy="255" r="12" fill="{K}"/><circle cx="345" cy="255" r="12" fill="{K}"/><circle cx="259" cy="250" r="4" fill="#fff"/><circle cx="349" cy="250" r="4" fill="#fff"/>'
  + f'<path d="M245 310 Q300 360 355 310" fill="none" stroke="{K}" stroke-width="8"/>'
  + '<circle cx="215" cy="305" r="18" fill="#ff8f6b" opacity=".6"/><circle cx="385" cy="305" r="18" fill="#ff8f6b" opacity=".6"/>'
  + grass(560, "#8bd46a") + cloud(90, 520, 1.1) + cloud(520, 540, 1))
# rain: grey cloud, drops, child under an umbrella, puddle
drops = "".join(f'<path d="M{x} {y} q9 15 0 24 q-9 -9 0 -24 Z" fill="{SEA}" stroke="{K}" stroke-width="3"/>' for x, y in ((70, 230), (120, 300), (60, 380), (110, 450), (500, 240), (540, 320), (480, 400), (550, 450), (170, 220), (440, 210), (200, 380), (420, 330)))
umb = (f'<path d="M330 150 L330 440" stroke="{K}" stroke-width="8"/><path d="M330 440 q0 22 -20 18" fill="none" stroke="{K}" stroke-width="8"/>'
       f'<path d="M210 210 Q330 60 450 210 Q420 190 390 210 Q360 190 330 210 Q300 190 270 210 Q240 190 210 210 Z" fill="#ffd23f" stroke="{K}" stroke-width="6"/>'
       f'<path d="M330 92 V210 M270 210 Q290 120 330 92 M390 210 Q370 120 330 92" fill="none" stroke="#e5a91a" stroke-width="4"/>')
P["p4"] = svg("#c9d6e3", grass(470, "#7cc35b") + cloud(300, 95, 3.2, "#9aa3ad") + cloud(110, 90, 1.6, "#b8c2cc") + cloud(500, 110, 1.4, "#b8c2cc") + drops
  + f'<ellipse cx="300" cy="545" rx="170" ry="30" fill="{SEA}" stroke="{K}" stroke-width="5"/><ellipse cx="250" cy="545" rx="50" ry="8" fill="none" stroke="#fff" stroke-width="4"/>'
  + L.kid(300, 545, .9, shirt="#ef4b3c", pants="#3b4a8f", pose="hold") + umb)
# beach: sea, sand, sandcastle, bucket, starfish
P["p5"] = svg(SKY, sun(500, 90, 38) + cloud(140, 80) + sea(250) + beach_sand(420)
  + sandcastle(220, 520, 1.05) + bucket(430, 540, .95) + starfish(90, 540, 1, rot=12) + starfish(530, 470, .8, "#ffb627", -20))
# swimsuit: hanging on a washing line in the sun, goggles too
goggles = (f'<g transform="translate(470 205)"><path d="M-40 4 Q0 -110 40 4" fill="none" stroke="#2f9be1" stroke-width="8"/>'
           f'<circle cx="-26" cy="10" r="24" fill="#bfe6ff" stroke="{K}" stroke-width="6"/><circle cx="26" cy="10" r="24" fill="#bfe6ff" stroke="{K}" stroke-width="6"/>'
           f'<path d="M-4 10 H4" stroke="{K}" stroke-width="6"/><path d="M-36 0 q6 -8 14 -6 M16 0 q6 -8 14 -6" stroke="#fff" stroke-width="4" fill="none"/></g>')
P["p6"] = svg("#fff1d6", sun(520, 80, 34) + f'<path d="M-10 130 Q300 190 610 130" fill="none" stroke="{K}" stroke-width="5"/>'
  + swimsuit(270, 400, 1.25) + peg(205, 162) + peg(335, 166) + goggles
  + peg(470, 166)
  + '<path d="M0 560 H600 V600 H0 Z" fill="#8bd46a"/>')
# ball: beach ball on the sand, sea behind
P["p7"] = svg(SKY, cloud(130, 80) + cloud(470, 120, .8) + sea(230) + beach_sand(380)
  + B.shadow(300, 540, 150) + B.beach(300, 390, 150, "sb") + starfish(520, 540, .9, "#ffb627", 10), B.clip("sb", 300, 390, 150))
# flowers: sunflower, tulips and daisies together
P["p8"] = svg("#e3f7e0", grass(500) + sunflower(300, 160, 1.4, 440) + SP.tulip(150, 600, 220, "#ef4b3c", -12) + SP.tulip(460, 600, 200, "#7c4dff", 12)
  + SP.daisy(220, 470, 1.3, "#ff9fd0") + SP.daisy(390, 460, 1.3) + SP.butterfly(110, 150, .9, "#ff5fa2"))
# garden: tall sunflowers at the back, tulips, a little white fence, watering can
can = (f'<g transform="translate(470 520)"><path d="M-50 -80 H40 V0 H-50 Z" fill="#2f9be1" stroke="{K}" stroke-width="6"/>'
       f'<path d="M40 -60 L100 -110" stroke="{K}" stroke-width="16"/><path d="M40 -60 L100 -110" stroke="#2f9be1" stroke-width="8"/>'
       f'<rect x="94" y="-128" width="26" height="22" rx="4" transform="rotate(-40 107 -117)" fill="#2f9be1" stroke="{K}" stroke-width="5"/>'
       f'<path d="M-40 -80 Q-5 -130 30 -80" fill="none" stroke="{K}" stroke-width="7"/></g>')
P["p9"] = svg(SKY, sun(80, 80, 32) + cloud(330, 70, .9) + grass(420, "#a9dd7a")
  + sunflower(120, 150, 1, 300) + sunflower(250, 120, 1.1, 330) + sunflower(390, 160, 1, 290)
  + fence_picket(470) + SP.tulip(70, 600, 140, "#ff5fa2") + SP.tulip(160, 600, 160, "#ff9f1c") + SP.tulip(250, 600, 130, "#ef4b3c") + SP.tulip(340, 600, 150, "#7c4dff")
  + can + SP.daisy(560, 560, .8))
# summer: big tree, sun, child with an ice cream
P["p10"] = svg(SKY, sun(500, 90, 42, face=True) + cloud(330, 70, .8) + grass(450) + tree(160, 520, 1.1)
  + L.kid(400, 545, .95, shirt="#ffd23f", pants="#2f9be1", hairstyle="buns", hair="#3b2414", pose="wave") + icecream(491, 270, .8)
  + SP.daisy(540, 540, .9) + SP.daisy(300, 560, .8, "#ff9fd0") + SP.butterfly(300, 300, .7))
if __name__ == "__main__":
    save("summer", P)
