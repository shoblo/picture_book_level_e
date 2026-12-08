"""The Trip — clothes, suitcase, map, car, seat belt, dog, book, grandparents."""
import math
from common import *
import make_letters as L     # kid
import make_family as F      # grandma, grandpa
import make_pets as PT       # dog
import make_city as CI       # car, wheel
import make_summer as SU     # tree
import make_school as SC     # open_book_small

ROOM = "#fff1d6"

def shirt(x, y, s=1, c="#2f9be1", rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M-40 -60 L-90 -30 L-70 10 L-50 0 V70 H50 V0 L70 10 L90 -30 L40 -60 Q0 -36 -40 -60 Z" fill="{c}" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-50 20 H50 M-50 44 H50" stroke="#fff" stroke-width="7" opacity=".6"/></g>')

def pants(x, y, s=1, c="#3b4a8f", rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M-50 -60 H50 L56 80 H12 L0 -10 L-12 80 H-56 Z" fill="{c}" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-50 -44 H50" stroke="{K}" stroke-width="4"/></g>')

def sock(x, y, s=1, c="#ff5fa2", rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M-18 -60 H18 V20 Q18 40 40 40 Q60 44 56 60 Q50 70 20 66 H-6 Q-18 64 -18 40 Z" fill="{c}" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-18 -44 H18 M-18 -30 H18" stroke="#fff" stroke-width="5"/></g>')

def sunhat(x, y, s=1, c="#ffd23f"):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="80" ry="22" fill="{c}" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-44 -2 Q-44 -60 0 -60 Q44 -60 44 -2 Z" fill="{c}" stroke="{K}" stroke-width="6"/><path d="M-44 -12 Q0 0 44 -12" fill="none" stroke="#ef4b3c" stroke-width="10"/></g>')

def suitcase(x, y, s=1, c="#ef4b3c", open_=False):
    if not open_:
        return (f'<g transform="translate({x} {y}) scale({s})">'
                f'<path d="M-40 -230 V-290 H40 V-230" fill="none" stroke="{K}" stroke-width="12"/>'
                f'<rect x="-110" y="-230" width="220" height="230" rx="24" fill="{c}" stroke="{K}" stroke-width="6"/>'
                f'<path d="M-60 -220 V-10 M60 -220 V-10" stroke="{K}" stroke-width="4" opacity=".4"/>'
                f'<circle cx="-60" cy="-150" r="22" fill="#ffd23f" stroke="{K}" stroke-width="4"/><rect x="20" y="-90" width="56" height="36" rx="8" fill="#5ec8ef" stroke="{K}" stroke-width="4"/>'
                f'<circle cx="-80" cy="10" r="12" fill="{K}"/><circle cx="80" cy="10" r="12" fill="{K}"/></g>')
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-200 -40 L-180 -200 H180 L200 -40 Z" fill="{c}" stroke="{K}" stroke-width="6"/><path d="M-170 -60 L-156 -180 H156 L170 -60 Z" fill="#ffd9d0" stroke="{K}" stroke-width="4"/>'
            f'<rect x="-210" y="-40" width="420" height="120" rx="18" fill="{c}" stroke="{K}" stroke-width="6"/>'
            f'<rect x="-190" y="-30" width="380" height="96" rx="12" fill="#ffd9d0" stroke="{K}" stroke-width="4"/>'
            + shirt(-110, 10, .7, "#2f9be1", -6) + pants(10, 20, .6, "#3b4a8f", 80) + sock(120, 20, .7, "#ff5fa2", 60)
            + '</g>')

def car_rack(x, y, s=1, c="#3fae49"):
    return CI.car(x, y, s, c) + (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 -122 V-132 H70 V-122" fill="none" stroke="{K}" stroke-width="6"/>'
                                 f'<rect x="-30" y="-190" width="90" height="58" rx="10" fill="#ef4b3c" stroke="{K}" stroke-width="5"/>'
                                 f'<rect x="-34" y="-170" width="40" height="38" rx="8" fill="#ffd23f" stroke="{K}" stroke-width="5"/></g>')

def road(y=520):
    return f'<rect x="0" y="{y}" width="600" height="{600-y}" fill="#7d8794"/>' + "".join(f'<rect x="{x}" y="{y+(600-y)/2-5:.0f}" width="50" height="10" rx="4" fill="#fff"/>' for x in range(10, 600, 90))

def house(x, y, s=1, c="#ffd27a", roof="#ef4b3c"):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-70" y="-110" width="140" height="110" fill="{c}" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-90 -100 L0 -180 L90 -100 Z" fill="{roof}" stroke="{K}" stroke-width="6"/>'
            f'<rect x="-20" y="-60" width="40" height="60" rx="4" fill="#a0683a" stroke="{K}" stroke-width="5"/>'
            f'<rect x="-56" y="-88" width="30" height="28" rx="4" fill="#cfeaff" stroke="{K}" stroke-width="4"/><rect x="26" y="-88" width="30" height="28" rx="4" fill="#cfeaff" stroke="{K}" stroke-width="4"/></g>')

def mapsheet():
    folds = "".join(f'<path d="M{x} 70 V530" stroke="#d9c49a" stroke-width="4"/>' for x in (213, 386))
    route = "M150 450 C200 380 320 420 330 330 C340 240 430 260 450 160"
    mount = lambda x, y: f'<path d="M{x-30} {y} L{x} {y-44} L{x+30} {y} Z" fill="#9cc8f0" stroke="{K}" stroke-width="4"/><path d="M{x-10} {y-30} L{x} {y-44} L{x+10} {y-30} Z" fill="#fff"/>'
    pine = lambda x, y: f'<path d="M{x-18} {y} L{x} {y-46} L{x+18} {y} Z" fill="#3fae49" stroke="{K}" stroke-width="4"/>'
    return (f'<rect x="40" y="70" width="520" height="460" rx="8" fill="#f7ecd0" stroke="{K}" stroke-width="6"/>{folds}'
            f'<path d="M40 380 Q200 340 560 420 V530 H40 Z" fill="#cdeab0"/><path d="M380 70 Q420 200 560 220 V70 Z" fill="#bfe6ff"/>'
            + mount(120, 200) + mount(180, 180) + mount(250, 220) + pine(470, 360) + pine(500, 380) + pine(220, 330) + pine(420, 450)
            + f'<path d="{route}" fill="none" stroke="#ef4b3c" stroke-width="9" stroke-dasharray="18 14"/>'
            + house(150, 470, .38, "#ffd27a", "#2f9be1") + house(470, 170, .38, "#fff", "#ef4b3c")
            + f'<path d="M500 110 V60" stroke="{K}" stroke-width="5"/><path d="M500 60 L530 70 L500 80 Z" fill="#ffd23f" stroke="{K}" stroke-width="4"/>'
            + f'<g transform="translate(500 470)"><circle r="34" fill="#fff" stroke="{K}" stroke-width="4"/><path d="M0 -28 L8 0 L0 28 L-8 0 Z" fill="#ef4b3c" stroke="{K}" stroke-width="3"/></g>')

def seat_scene():
    """child in the back seat with the seat belt done up"""
    belt = (f'<path d="M360 400 L220 590" stroke="{K}" stroke-width="30"/><path d="M360 400 L220 590" stroke="#9aa3ad" stroke-width="18"/>'
            f'<path d="M150 575 H380" stroke="{K}" stroke-width="30"/><path d="M150 575 H380" stroke="#9aa3ad" stroke-width="18"/>'
            f'<rect x="196" y="552" width="64" height="44" rx="8" fill="#c9ced6" stroke="{K}" stroke-width="5"/><rect x="212" y="564" width="30" height="20" rx="4" fill="#ef4b3c"/>')
    window = f'<path d="M420 60 H580 V300 H440 Q410 200 420 60 Z" fill="#cfeaff" stroke="{K}" stroke-width="6"/>' + SU.tree(520, 300, .4)
    seat = (f'<path d="M110 600 V190 Q110 90 210 90 H330 Q420 90 420 190 V600 Z" fill="#5a6a7a" stroke="{K}" stroke-width="6"/>'
            f'<path d="M170 600 V230 Q170 160 230 160 H310 Q360 160 360 230 V600" fill="none" stroke="#4a5866" stroke-width="6"/>')
    return window + seat + L.kid(265, 700, 1.4, shirt="#ff9f1c", pants="#3b4a8f", hair="#2b2118", pose="down") + belt

def dog_in_car():
    # draw the car, then the dog clipped to the window opening, then the door again on top
    body = CI.car(300, 520, 2.0, "#9b6bff")
    win_clip = '<clipPath id="win"><path transform="translate(300 520) scale(2)" d="M-30 -66 L-10 -102 H14 V-66 Z M28 -66 V-102 H40 Q50 -102 56 -94 L72 -66 Z"/></clipPath>'
    dog = f'<g clip-path="url(#win)">{PT.critter(285, 418, .5, "dog")}</g>'
    door = (f'<g transform="translate(300 520) scale(2)"><path d="M-110 -20 Q-112 -62 -70 -64 L-40 -66 H90 Q118 -62 118 -34 V-20 Q118 0 100 0 H-96 Q-112 0 -110 -20 Z" fill="#9b6bff" stroke="{K}" stroke-width="3"/>'
            f'<rect x="104" y="-50" width="12" height="12" rx="3" fill="#ffd23f" stroke="{K}" stroke-width="1.5"/><path d="M-6 -50 H8" stroke="{K}" stroke-width="2.5"/></g>'
            + CI.wheel(180, 520, 52) + CI.wheel(440, 520, 52))
    return body + dog + door, win_clip

P = {}
P["cover"] = svg(SKY, cloud(130, 80) + sun(510, 80, 34) + grass(420, "#8bd46a") + SU.tree(80, 440, .5) + road(460)
  + car_rack(330, 560, 1.4, "#3fae49"))
# clothes: folded clothes, socks and a sun hat ready to pack
P["p3"] = svg(ROOM, '<rect x="40" y="380" width="520" height="160" rx="16" fill="#9cc8f0" stroke="#2b2118" stroke-width="6"/>'
  + shirt(170, 310, 1.2, "#2f9be1", -6) + shirt(170, 250, 1.2, "#ff9f1c", 4) + pants(400, 300, 1.2, "#3b4a8f", 0)
  + sock(120, 500, .8, "#ff5fa2", -10) + sock(200, 500, .8, "#ff5fa2", 6) + sunhat(430, 480, 1.0))
# suitcase: an open suitcase full of clothes
P["p4"] = svg("#e8f0ff", '<path d="M0 470 H600 V600 H0 Z" fill="#c9a77a"/>' + suitcase(300, 480, 1.25, "#ef4b3c", True))
# map: the way from home to the grandparents' house
P["p5"] = svg("#e3f7e0", mapsheet())
# car: the car with bags on top
P["p6"] = svg(SKY, cloud(130, 80) + cloud(460, 110, .8) + grass(400, "#8bd46a") + road(440) + SU.tree(520, 430, .55)
  + car_rack(290, 560, 2.0, "#3fae49"))
# seat belt
P["p7"] = svg("#4a5866", seat_scene())
# dog: the dog looking out of the car window
body, clip = dog_in_car()
P["p8"] = svg(SKY, cloud(130, 70) + grass(470, "#8bd46a") + road(500) + f'<g transform="translate(300 545) scale(1.12) translate(-300 -520)">{body}</g>', clip)
# book: reading a book in the car
P["p9"] = svg("#5a6a7a", f'<path d="M420 60 H580 V300 H440 Q410 200 420 60 Z" fill="#cfeaff" stroke="{K}" stroke-width="6"/>' + SU.tree(520, 300, .4)
  + f'<path d="M110 600 V190 Q110 90 210 90 H330 Q420 90 420 190 V600 Z" fill="#6e7e8e" stroke="{K}" stroke-width="6"/>'
  + L.kid(265, 640, 1.05, shirt="#ff5fa2", pants="#3b4a8f", hair="#7a4a1e", hairstyle="long", pose="hold")
  + f'<g transform="translate(265 470) scale(1.6)"><path d="M-70 -50 L0 -36 L70 -50 V40 L0 54 L-70 40 Z" fill="#3fae49" stroke="{K}" stroke-width="4"/>'
  + f'<circle cx="-36" cy="-4" r="16" fill="#ffd23f" stroke="{K}" stroke-width="3"/><path d="M24 20 L40 -30 L56 20 Z" fill="#ef4b3c" stroke="{K}" stroke-width="3"/></g>')
# grandparents: grandma and grandpa waving at their door
P["p10"] = svg(SKY, cloud(130, 70) + grass(470, "#8bd46a") + house(300, 470, 2.3, "#fff3d6", "#ef4b3c")
  + F.bust("gpa", 190, 380, .55) + F.bust("gma", 410, 380, .55)
  + f'<g fill="none" stroke="{K}" stroke-width="6"><path d="M80 300 q-16 -10 -14 -30"/><path d="M520 300 q16 -10 14 -30"/></g>')
if __name__ == "__main__":
    save("the-trip", P)
