"""Toys — blocks, bear, paint, drum, plane, wagon, kite, robot."""
import math
from common import *
import make_letters as L     # FONT
import make_school as SC     # drum
import make_picnics as PI    # kite

FONT = L.FONT
FLOOR = '<path d="M0 470 H600 V600 H0 Z" fill="#c9a77a"/>' + "".join(f'<path d="M{x} 470 L{x-40} 600" stroke="#b08c60" stroke-width="4"/>' for x in range(60, 700, 110))

def block(x, y, s, c, letter=""):
    """cube with its front face at (x, y) top-left, size s"""
    d = s * .3
    t = f'<text x="{x+s/2}" y="{y+s*.72:.0f}" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="{s*.6:.0f}" fill="#fff">{letter}</text>' if letter else ""
    return (f'<path d="M{x} {y} L{x+d} {y-d} H{x+s+d} L{x+s} {y} Z" fill="{c}" stroke="{K}" stroke-width="5"/>'
            f'<path d="M{x+s} {y} L{x+s+d} {y-d} V{y+s-d} L{x+s} {y+s} Z" fill="{c}" stroke="{K}" stroke-width="5"/>'
            f'<path d="M{x+s} {y} L{x+s+d} {y-d} V{y+s-d} L{x+s} {y+s} Z" fill="{K}" opacity=".2"/>'
            f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="4" fill="{c}" stroke="{K}" stroke-width="5"/>'
            f'<rect x="{x+8}" y="{y+8}" width="{s-16}" height="{s-16}" rx="4" fill="none" stroke="#fff" stroke-width="4" opacity=".5"/>' + t)

def teddy(x, y, s=1, c="#c98a4b"):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<ellipse cx="-80" cy="40" rx="40" ry="34" fill="{c}" stroke="{K}" stroke-width="6"/><ellipse cx="80" cy="40" rx="40" ry="34" fill="{c}" stroke="{K}" stroke-width="6"/>'
            f'<ellipse cx="-86" cy="44" rx="20" ry="18" fill="#f3dcb8"/><ellipse cx="86" cy="44" rx="20" ry="18" fill="#f3dcb8"/>'
            f'<ellipse cx="0" cy="-10" rx="90" ry="100" fill="{c}" stroke="{K}" stroke-width="6"/><ellipse cx="0" cy="10" rx="56" ry="62" fill="#f3dcb8"/>'
            f'<path d="M-80 -60 Q-140 -30 -120 20" fill="none" stroke="{K}" stroke-width="44"/><path d="M-80 -60 Q-140 -30 -120 20" fill="none" stroke="{c}" stroke-width="32"/>'
            f'<path d="M80 -60 Q140 -30 120 20" fill="none" stroke="{K}" stroke-width="44"/><path d="M80 -60 Q140 -30 120 20" fill="none" stroke="{c}" stroke-width="32"/>'
            f'<circle cx="-62" cy="-190" r="32" fill="{c}" stroke="{K}" stroke-width="6"/><circle cx="62" cy="-190" r="32" fill="{c}" stroke="{K}" stroke-width="6"/>'
            f'<circle cx="-62" cy="-190" r="16" fill="#f3dcb8"/><circle cx="62" cy="-190" r="16" fill="#f3dcb8"/>'
            f'<circle cx="0" cy="-140" r="80" fill="{c}" stroke="{K}" stroke-width="6"/><ellipse cx="0" cy="-112" rx="36" ry="28" fill="#f3dcb8" stroke="{K}" stroke-width="4"/>'
            f'<ellipse cx="0" cy="-124" rx="12" ry="9" fill="{K}"/><path d="M-14 -104 Q0 -92 14 -104" fill="none" stroke="{K}" stroke-width="4"/>'
            f'<circle cx="-30" cy="-158" r="9" fill="{K}"/><circle cx="30" cy="-158" r="9" fill="{K}"/><circle cx="-27" cy="-161" r="3" fill="#fff"/><circle cx="33" cy="-161" r="3" fill="#fff"/>'
            f'<path d="M-40 -62 L0 -50 L40 -62 L36 -34 L0 -46 L-36 -34 Z" fill="#ef4b3c" stroke="{K}" stroke-width="4"/><circle cx="0" cy="-48" r="9" fill="#ef4b3c" stroke="{K}" stroke-width="4"/></g>')

def paintbox(x, y, s=1):
    cols = ["#ef4b3c", "#ff9f1c", "#ffd23f", "#3fae49", "#2f9be1", "#9b6bff", "#ff5fa2", "#8a5a36"]
    pans = "".join(f'<rect x="{-170+(i%4)*88}" y="{-70+(i//4)*76}" width="72" height="56" rx="14" fill="{c}" stroke="{K}" stroke-width="4"/><path d="M{-160+(i%4)*88} {-58+(i//4)*76} q14 -6 28 0" stroke="#fff" stroke-width="4" opacity=".6" fill="none"/>' for i, c in enumerate(cols))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-200 -110 L-190 -250 H190 L200 -110 Z" fill="#fff" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-176 -126 L-168 -230 H168 L176 -126 Z" fill="#e8f6ff" stroke="{K}" stroke-width="4"/>'
            f'<rect x="-200" y="-110" width="400" height="200" rx="18" fill="#2f9be1" stroke="{K}" stroke-width="6"/>{pans}</g>')

def brush(x, y, rot=0, s=1, tip="#ef4b3c"):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 0 H200" stroke="{K}" stroke-width="18"/><path d="M0 0 H200" stroke="#ffd23f" stroke-width="10"/>'
            f'<rect x="-30" y="-12" width="36" height="24" fill="#c9ced6" stroke="{K}" stroke-width="4"/><path d="M-30 -10 Q-70 0 -30 10 Z" fill="{tip}" stroke="{K}" stroke-width="4"/></g>')

def plane(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-60 -100 L40 -100 L30 -70 L-50 -70 Z" fill="#fff" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-30 -70 V-30 M20 -70 V-30" stroke="{K}" stroke-width="8"/>'
            f'<path d="M-180 -40 Q-200 -100 -170 -100 L-130 -30 Z" fill="#ef4b3c" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-180 -30 Q-170 -60 0 -60 Q130 -60 150 -20 Q130 20 0 20 Q-170 20 -180 -30 Z" fill="#3fae49" stroke="{K}" stroke-width="6"/>'
            f'<circle cx="60" cy="-26" r="18" fill="#cfeaff" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-80 -20 L40 -20 L50 20 L-90 20 Z" fill="#fff" stroke="{K}" stroke-width="6"/>'
            f'<circle cx="152" cy="-20" r="14" fill="#2f9be1" stroke="{K}" stroke-width="5"/><ellipse cx="166" cy="-20" rx="10" ry="56" fill="#9aa3ad" stroke="{K}" stroke-width="4" opacity=".9"/>'
            f'<path d="M0 20 L-10 60 M0 20 L20 60" stroke="{K}" stroke-width="6"/><circle cx="4" cy="68" r="16" fill="{K}"/><circle cx="4" cy="68" r="6" fill="#c9ced6"/></g>')

def wagon(x, y, s=1):
    w = lambda cx: f'<circle cx="{cx}" cy="0" r="42" fill="{K}"/><circle cx="{cx}" cy="0" r="18" fill="#e8e8e8" stroke="{K}" stroke-width="4"/>'
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M150 -70 L300 -260" stroke="{K}" stroke-width="18"/><path d="M150 -70 L300 -260" stroke="#ef4b3c" stroke-width="10"/>'
            f'<rect x="270" y="-300" width="70" height="40" rx="14" fill="{K}"/><rect x="282" y="-292" width="46" height="24" rx="8" fill="#5a6a7a"/>'
            f'<path d="M-200 -170 H200 L180 -40 H-180 Z" fill="#ef4b3c" stroke="{K}" stroke-width="7"/><path d="M-186 -140 H186" stroke="#fff" stroke-width="8" opacity=".6"/>'
            f'<path d="M-140 -40 V-10 M140 -40 V-10" stroke="{K}" stroke-width="10"/>' + w(-140) + w(140) + '</g>')

def robot(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<rect x="-70" y="-60" width="50" height="90" rx="10" fill="#9aa3ad" stroke="{K}" stroke-width="6"/><rect x="20" y="-60" width="50" height="90" rx="10" fill="#9aa3ad" stroke="{K}" stroke-width="6"/>'
            f'<rect x="-84" y="20" width="74" height="34" rx="10" fill="#2f9be1" stroke="{K}" stroke-width="6"/><rect x="10" y="20" width="74" height="34" rx="10" fill="#2f9be1" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-110 -200 L-150 -110" stroke="{K}" stroke-width="26"/><path d="M-110 -200 L-150 -110" stroke="#9aa3ad" stroke-width="16"/>'
            f'<path d="M110 -200 L160 -260" stroke="{K}" stroke-width="26"/><path d="M110 -200 L160 -260" stroke="#9aa3ad" stroke-width="16"/>'
            f'<path d="M-170 -100 a22 22 0 1 1 30 10" fill="none" stroke="{K}" stroke-width="10"/><path d="M180 -270 a22 22 0 1 0 -30 -10" fill="none" stroke="{K}" stroke-width="10"/>'
            f'<rect x="-110" y="-240" width="220" height="190" rx="24" fill="#5ec8ef" stroke="{K}" stroke-width="6"/>'
            f'<rect x="-70" y="-200" width="140" height="80" rx="12" fill="#fff" stroke="{K}" stroke-width="5"/>'
            + "".join(f'<circle cx="{-40+i*40}" cy="-160" r="14" fill="{c}" stroke="{K}" stroke-width="4"/>' for i, c in enumerate(("#ef4b3c", "#ffd23f", "#3fae49")))
            + f'<rect x="-50" y="-100" width="100" height="24" rx="8" fill="#ffd23f" stroke="{K}" stroke-width="4"/>'
            f'<rect x="-20" y="-270" width="40" height="34" fill="#9aa3ad" stroke="{K}" stroke-width="5"/>'
            f'<rect x="-100" y="-420" width="200" height="150" rx="30" fill="#5ec8ef" stroke="{K}" stroke-width="6"/>'
            f'<circle cx="-44" cy="-350" r="30" fill="#fff" stroke="{K}" stroke-width="5"/><circle cx="44" cy="-350" r="30" fill="#fff" stroke="{K}" stroke-width="5"/>'
            f'<circle cx="-40" cy="-348" r="12" fill="{K}"/><circle cx="48" cy="-348" r="12" fill="{K}"/>'
            f'<path d="M-40 -300 H40" stroke="{K}" stroke-width="8"/><path d="M-30 -300 V-290 M-10 -300 V-290 M10 -300 V-290 M30 -300 V-290" stroke="{K}" stroke-width="5"/>'
            f'<path d="M0 -420 V-470" stroke="{K}" stroke-width="8"/><circle cx="0" cy="-478" r="16" fill="#ef4b3c" stroke="{K}" stroke-width="5"/>'
            f'<rect x="-122" y="-370" width="22" height="50" rx="8" fill="#ffd23f" stroke="{K}" stroke-width="5"/><rect x="100" y="-370" width="22" height="50" rx="8" fill="#ffd23f" stroke="{K}" stroke-width="5"/></g>')

def toybox(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-200" y="-150" width="400" height="150" rx="14" fill="#ff9f1c" stroke="{K}" stroke-width="6"/>'
            f'<text x="0" y="-55" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="64" fill="#fff" stroke="{K}" stroke-width="3">TOYS</text></g>')

P = {}
P["cover"] = svg("#e8f0ff", FLOOR + robot(170, 400, .5) + teddy(420, 380, .6) + PI.kite(300, 140, .5)
  + block(250, 300, 70, "#3fae49", "B") + toybox(300, 580, 1.1))
# blocks: a stack of letter blocks
P["p3"] = svg("#fff3d6", FLOOR + block(100, 420, 110, "#ef4b3c", "A") + block(220, 420, 110, "#2f9be1", "B") + block(340, 420, 110, "#3fae49", "C")
  + block(160, 300, 110, "#ffd23f", "D") + block(280, 300, 110, "#9b6bff", "E") + block(220, 180, 110, "#ff9f1c", "F"))
# bear
P["p4"] = svg("#e3f7e0", FLOOR + shadow(300, 550, 160) + teddy(300, 460, 1.25))
# paint
P["p5"] = svg("#fff3d6", '<rect width="600" height="600" fill="#fff3d6"/>' + paintbox(300, 400, 1.2) + brush(170, 520, -15))
# drum: a drum with two sticks
sticks = (f'<path d="M230 280 L330 150 M370 280 L270 150" stroke="{K}" stroke-width="18"/><path d="M230 280 L330 150 M370 280 L270 150" stroke="#e8b468" stroke-width="10"/>'
          f'<circle cx="335" cy="144" r="16" fill="#e8b468" stroke="{K}" stroke-width="5"/><circle cx="265" cy="144" r="16" fill="#e8b468" stroke="{K}" stroke-width="5"/>')
P["p6"] = svg("#ffe3ea", FLOOR + shadow(300, 540, 170) + SC.drum(300, 530, 2.2) + sticks
  + f'<g fill="none" stroke="{K}" stroke-width="6"><path d="M120 250 q-20 -20 -10 -40"/><path d="M480 250 q20 -20 10 -40"/></g>')
# plane: a toy plane flying
P["p7"] = svg(SKY, cloud(120, 110) + cloud(470, 450, 1.1) + plane(300, 320, 1.4)
  + f'<path d="M30 300 H110 M50 340 H120" stroke="#fff" stroke-width="10"/>')
# wagon: a red pull wagon
P["p8"] = svg("#e3f7e0", grass(470, "#8bd46a") + shadow(230, 560, 190) + wagon(220, 530, 1.0) + block(120, 350, 60, "#2f9be1", "")
  + block(200, 360, 54, "#ffd23f", ""))
# kite: a kite up in the sky
P["p9"] = svg(SKY, cloud(130, 90) + cloud(470, 160, .8) + grass(520, "#8bd46a") + f'<path d="M320 330 Q260 450 200 600" fill="none" stroke="{K}" stroke-width="4"/>' + PI.kite(320, 180, 1.6))
# robot
P["p10"] = svg("#e8f0ff", FLOOR + shadow(300, 560, 150) + robot(300, 520, 1.0))
if __name__ == "__main__":
    save("toys", P)
