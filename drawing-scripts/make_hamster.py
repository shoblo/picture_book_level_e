"""Hamster Home — new pictures for Picture books 2nd.
The hamster is the pets critter (make_pets.py via animals.py) in a honey colour.
Moving parts: eyes blink, the ball and wheel spin, water bubbles and seeds bob."""
import common, math
from pb2 import K, svg, save, part, stars, cloud
from animals import critter
from kids import P, kid

HAM = [("#f0a35e", "#e9b46a"), ("#fff2de", "#fff8ee")]
def ham(x, y, s=1):
    return critter(x, y, s, "hamster", HAM)

def floor(c="#cfe3f2", wall="#fff6e0", y=440):
    return f'<rect width="600" height="600" fill="{wall}"/><rect x="-10" y="{y}" width="620" height="200" fill="{c}" stroke="{K}" stroke-width="6"/>'

def shavings(y=560, n=24):
    return "".join(f'<path d="M{20+i*25} {y+(i*37)%30} q12 -12 26 -2" fill="none" stroke="#e0b878" stroke-width="7"/>' for i in range(n))

def seed(x, y, r=0, s=1):
    return f'<ellipse cx="{x}" cy="{y}" rx="{8*s:.0f}" ry="{14*s:.0f}" transform="rotate({r} {x} {y})" fill="#3a2a20" stroke="#fff" stroke-width="2.5"/>'

def wheel(x, y, r=170):
    spokes = "".join(f'<path d="M0 0 L{r*math.cos(a):.0f} {r*math.sin(a):.0f}" stroke="#7cc7ff" stroke-width="10"/>' for a in [i*math.pi/4 for i in range(8)])
    return (f'<g transform="translate({x} {y})"><path d="M-40 {r+50} L0 0 L40 {r+50}" fill="none" stroke="{K}" stroke-width="16"/><path d="M-40 {r+50} L0 0 L40 {r+50}" fill="none" stroke="#9aa3ad" stroke-width="8"/>'
            + part("spin", f'<circle r="{r}" fill="#dff1ff" fill-opacity=".6" stroke="{K}" stroke-width="8"/><circle r="{r-14}" fill="none" stroke="#2f9be1" stroke-width="10"/>' + spokes
                   + f'<circle r="18" fill="#2f9be1" stroke="{K}" stroke-width="5"/>') + '</g>')

def cage(x, y, w, h, inner=""):
    bars = "".join(f'<path d="M{x+i} {y} V{y+h}" stroke="#9aa3ad" stroke-width="6"/>' for i in range(20, w, 34))
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="#eef6ff" stroke="{K}" stroke-width="6"/>' + inner + bars
            + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="none" stroke="{K}" stroke-width="6"/>'
            f'<rect x="{x-14}" y="{y+h-40}" width="{w+28}" height="56" rx="12" fill="#ef4b3c" stroke="{K}" stroke-width="6"/>'
            f'<path d="M{x+w/2-50} {y} Q{x+w/2} {y-60} {x+w/2+50} {y}" fill="none" stroke="{K}" stroke-width="8"/>')

def tube(pts, c="#3fbf7f"):
    d = "M" + " ".join(f"{px} {py}" for px, py in pts)
    return f'<path d="{d}" fill="none" stroke="{K}" stroke-width="96" stroke-linecap="butt"/><path d="{d}" fill="none" stroke="{c}" stroke-width="82" stroke-linecap="butt"/><path d="{d}" fill="none" stroke="#fff" stroke-width="10" opacity=".4" transform="translate(-14 -14)"/>'

pages = {}
pages["cover"] = svg("#fff3c9", wheel(400, 260, 150) + shavings(520) + ham(240, 540, 1.15)
    + part("bob", seed(240, 410, 0, 1.4)) + stars([(80, 90, 1), (520, 520, .8)], "#ffb627"))

# p3 ball: rolling across the rug
ball = part("spin", f'<circle r="150" fill="#b892ff" fill-opacity=".35" stroke="{K}" stroke-width="7"/>'
            + "".join(f'<path d="M{110*math.cos(a):.0f} {110*math.sin(a):.0f} l{20*math.cos(a):.0f} {20*math.sin(a):.0f}" stroke="#7c4dff" stroke-width="10"/>' for a in [i*math.pi/3 for i in range(6)]))
pages["p3"] = svg("#e9f6ff", floor("#ffd3e2", "#e9f6ff") + '<ellipse cx="300" cy="560" rx="160" ry="24" fill="#2b2118" opacity=".15"/>'
    + ham(300, 500, .85) + f'<g transform="translate(300 400)">{ball}</g>')

# p4 cage: the hamster inside its cage, holding a carrot
carrot = f'<g transform="translate(380 470) rotate(30)"><path d="M-14 -40 L14 -40 L0 50 Z" fill="#ff8a1f" stroke="{K}" stroke-width="5"/><path d="M-6 -40 Q-16 -66 -8 -72 M0 -40 V-74 M6 -40 Q16 -66 8 -72" fill="none" stroke="#3f8f3a" stroke-width="7"/></g>'
pages["p4"] = svg("#fff0e0", floor("#d9a86c", "#fff0e0", 520) + cage(110, 150, 380, 380, shavings(490, 16) + ham(290, 500, .95) + carrot))

# p5 food: a bowl of seeds and veg
bowl = (f'<path d="M340 470 Q340 540 440 540 Q540 540 540 470 Z" fill="#ef6f6f" stroke="{K}" stroke-width="6"/><ellipse cx="440" cy="470" rx="100" ry="22" fill="#c98a4b" stroke="{K}" stroke-width="6"/>'
        + "".join(seed(400 + i * 22, 462 + (i % 2) * 6, i * 30) for i in range(4)) + '<circle cx="480" cy="458" r="12" fill="#3fbf7f" stroke="#2b2118" stroke-width="4"/>')
pages["p5"] = svg("#f1fbe9", floor("#dff1c8", "#f1fbe9") + ham(230, 540, 1.1) + bowl + part("bob", seed(230, 400, -20, 1.5)))

# p6 water: drinking from a bottle
bottle = (f'<rect x="330" y="80" width="120" height="300" rx="40" fill="#dff1ff" stroke="{K}" stroke-width="6"/><path d="M336 200 H444 V340 Q444 376 404 376 H376 Q336 376 336 340 Z" fill="#7cc7ff"/>'
          f'<rect x="360" y="380" width="60" height="40" rx="8" fill="#ffd23f" stroke="{K}" stroke-width="6"/><path d="M380 420 L322 446" stroke="{K}" stroke-width="16"/><path d="M380 420 L322 446" stroke="#c9d1d9" stroke-width="8"/>'
          + part("bob", '<g fill="#fff" stroke="#2f9be1" stroke-width="3"><circle cx="380" cy="300" r="10"/><circle cx="400" cy="260" r="7"/><circle cx="372" cy="232" r="5"/></g>'))
pages["p6"] = svg("#e6f4ff", floor("#cfe3f2", "#e6f4ff", 500) + '<path d="M300 0 V600" stroke="#9aa3ad" stroke-width="8"/>' + bottle + ham(290, 600, .95))

# p7 nest: a little wooden hut full of soft shavings
hut = (f'<path d="M120 520 V300 L300 170 L480 300 V520 Z" fill="#e0a85e" stroke="{K}" stroke-width="6"/><path d="M90 310 L300 150 L510 310" fill="none" stroke="{K}" stroke-width="30"/><path d="M90 310 L300 150 L510 310" fill="none" stroke="#3fbf7f" stroke-width="18"/>'
       f'<path d="M220 520 V420 Q220 340 300 340 Q380 340 380 420 V520 Z" fill="#5a3a22" stroke="{K}" stroke-width="6"/>')
pages["p7"] = svg("#fff6e6", floor("#f6e3b8", "#fff6e6", 520) + hut + part("peek", ham(300, 560, .75)) + shavings(520, 24))

# p8 tube: peeking out of a twisty tube
pages["p8"] = svg("#f3ecff", floor("#e0d4ff", "#f3ecff", 500) + tube([(80, 600), (80, 380), (260, 300), (420, 330)], "#ff9f43")
    + f'<ellipse cx="440" cy="330" rx="34" ry="50" fill="#c96a1a" stroke="{K}" stroke-width="6"/>' + ham(470, 420, .6))

# p9 wheel: running in the wheel
pages["p9"] = svg("#e8f7ff", floor("#cfe3f2", "#e8f7ff", 500) + wheel(300, 290, 200) + part("bob", ham(300, 470, .8)))

# p10 home: the whole cage, with a boy watching
inner = (wheel(400, 330, 70) + tube([(150, 280), (250, 260)], "#b892ff") + f'<path d="M140 430 Q140 460 180 460 Q220 460 220 430 Z" fill="#3fbf7f" stroke="{K}" stroke-width="5"/>'
         + ham(300, 455, .45) + shavings(450, 14))
boy = kid(P(style="short", hair="#2b2118", shirt="#2f9be1"), "#8d5a3b", "happy", 90, 470, .6)
pages["p10"] = svg("#fff3d6", floor("#d9a86c", "#fff3d6", 480) + cage(120, 200, 400, 270, inner) + boy
    + f'<circle cx="540" cy="540" r="40" fill="#b892ff" fill-opacity=".5" stroke="{K}" stroke-width="5"/>')

save("hamster-home", pages)
