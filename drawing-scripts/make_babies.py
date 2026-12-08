"""Baby Animals — new pictures for Picture books 2nd.
Kitten and puppy reuse the pets critters (make_pets.py) in new colours; the farm babies
(calf, kid, lamb, foal) and the lion cub come from one new standing-baby drawing.
Moving parts: eyes blink, tails wag, chick wings flap, butterfly flutters."""
import math, re
import common
from pb2 import K, S, svg, save, part, eyes, stars, cloud, grass, sun, shadow, hills
import make_pets as pets
from animals import recolor, critter, baby

def chick(x, y, s=1):
    wing = lambda sx: part("flap" if sx < 0 else "flapR", f'<path d="M{sx*58} -60 q{sx*44} -10 {sx*40} 30 q{-sx*20} 6 {-sx*34} -6 Z" fill="#ffc400" stroke="{K}" stroke-width="5"/>', "0% 50%" if sx > 0 else "100% 50%")
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-24 0 v18 l-14 10 M-24 18 l0 12 M-24 18 l12 10 M24 0 v18 l-14 10 M24 18 l0 12 M24 18 l12 10" fill="none" stroke="#ff8a1f" stroke-width="7"/>'
            + wing(-1) + wing(1) +
            f'<ellipse cx="0" cy="-70" rx="70" ry="74" fill="#ffe14d" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-12 -150 q4 -20 14 -14 q4 -16 14 -4" fill="none" stroke="{K}" stroke-width="5"/>'
            + eyes([(-24, -88), (24, -88)], 9) +
            f'<path d="M-12 -70 L12 -70 L0 -52 Z" fill="#ff8a1f" stroke="{K}" stroke-width="4"/>'
            '<ellipse cx="-44" cy="-62" rx="11" ry="7" fill="#ff8fa3" opacity=".7"/><ellipse cx="44" cy="-62" rx="11" ry="7" fill="#ff8fa3" opacity=".7"/>'
            # eggshell hat
            f'<path d="M-46 -128 Q-40 -176 0 -178 Q40 -176 46 -128 L32 -116 L20 -132 L6 -114 L-8 -132 L-22 -114 L-34 -130 Z" fill="#fff8ea" stroke="{K}" stroke-width="5"/>'
            '<circle cx="-14" cy="-156" r="5" fill="#9fd3ff"/><circle cx="16" cy="-150" r="4" fill="#9fd3ff"/></g>')

def nest(x, y, w=180):
    straw = "".join(f'<path d="M{x-w+i*22} {y-30+(i%3)*6} q20 -14 44 4" fill="none" stroke="#a8742f" stroke-width="5"/>' for i in range(int(w*2/22)))
    return (f'<path d="M{x-w} {y-40} Q{x-w} {y+40} {x} {y+44} Q{x+w} {y+40} {x+w} {y-40} Z" fill="#d9a352" stroke="{K}" stroke-width="6"/>' + straw)

def butterfly(x, y, s=1):
    return part("bob", f'<g transform="translate({x} {y}) scale({s})">'
        + part("flap", f'<path d="M0 0 Q-40 -50 -50 -10 Q-46 20 0 6 Z" fill="#ff7ac1" stroke="{K}" stroke-width="4"/>', "100% 50%")
        + part("flapR", f'<path d="M0 0 Q40 -50 50 -10 Q46 20 0 6 Z" fill="#ff7ac1" stroke="{K}" stroke-width="4"/>', "0% 50%")
        + f'<ellipse cx="0" cy="2" rx="6" ry="20" fill="{K}"/><path d="M-2 -16 q-6 -14 -14 -14 M2 -16 q6 -14 14 -14" fill="none" stroke="{K}" stroke-width="3"/></g>')

def daisy(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<ellipse cx="{18*math.cos(a):.0f}" cy="{18*math.sin(a):.0f}" rx="12" ry="7" transform="rotate({math.degrees(a):.0f} {18*math.cos(a):.0f} {18*math.sin(a):.0f})" fill="#fff" stroke="{K}" stroke-width="3"/>' for a in [i*math.pi/4 for i in range(8)])
            + f'<circle r="9" fill="#ffd23f" stroke="{K}" stroke-width="3"/></g>')

def fence(y, c="#fff4e0"):
    posts = "".join(f'<rect x="{px}" y="{y-120}" width="26" height="130" rx="6" fill="{c}" stroke="{K}" stroke-width="5"/>' for px in range(20, 600, 120))
    return f'<rect x="-10" y="{y-100}" width="620" height="22" fill="{c}" stroke="{K}" stroke-width="5"/><rect x="-10" y="{y-50}" width="620" height="22" fill="{c}" stroke="{K}" stroke-width="5"/>' + posts

pages = {}
# cover: lamb with a chick riding on its back, kitten watching
pages["cover"] = svg("#e9f7ff", sun(510, 90, 40) + cloud(130, 100) + grass(450, "#9edc76")
    + shadow(290, 520, 150) + baby(270, 520, 1.0, "lamb") + chick(240, 330, .55)
    + critter(470, 545, .55, "cat", [("#ff9f43", "#b9c3cf"), ("#ffe0bd", "#eef2f6"), ("#d9782a", "#8794a3")]))

# p3 kitten in a basket with a ball of wool
grey = [("#ff9f43", "#ffb26b"), ("#ffe0bd", "#fff1de"), ("#d9782a", "#e88a3a")]
basket = (f'<path d="M110 430 Q110 560 300 560 Q490 560 490 430 Z" fill="#d9a352" stroke="{K}" stroke-width="6"/>'
          + "".join(f'<path d="M{130+i*40} 440 Q{150+i*40} 500 {140+i*40} 550" fill="none" stroke="#a8742f" stroke-width="5"/>' for i in range(9))
          + f'<rect x="96" y="410" width="408" height="34" rx="17" fill="#c98a3a" stroke="{K}" stroke-width="6"/>')
wool = part("bob", f'<circle cx="500" cy="200" r="44" fill="#4fc3f7" stroke="{K}" stroke-width="6"/><path d="M466 186 Q500 166 534 186 M462 210 Q500 192 538 210" fill="none" stroke="#1e88c7" stroke-width="4"/>')
pages["p3"] = svg("#fff0f6", '<rect x="0" y="470" width="600" height="130" fill="#ffd3e2"/>' + wool
    + f'<path d="M460 230 Q420 300 470 380" fill="none" stroke="#4fc3f7" stroke-width="5"/>'
    + critter(300, 500, 1.05, "cat", grey) + basket)

# p4 puppy (spotty, black ears) with a red ball
spot = [("#c98a4b", "#ffffff"), ("#f3dcb8", "#fff7ea"), ("#7a4f2a", "#2b2118")]
spots = '<g transform="translate(270 520) scale(1.25)" fill="#2b2118"><circle cx="-58" cy="-96" r="10"/><circle cx="56" cy="-104" r="12"/><circle cx="62" cy="-40" r="8"/></g>'
pages["p4"] = svg("#e3f7e0", cloud(110, 90) + cloud(480, 140, .8) + grass(450)
    + shadow(270, 520, 130) + critter(270, 520, 1.25, "dog", spot) + spots
    + part("bob", f'<circle cx="480" cy="480" r="40" fill="#ef4b3c" stroke="{K}" stroke-width="6"/><path d="M446 470 Q480 490 514 470" fill="none" stroke="#fff" stroke-width="6"/>'))

# p5 chick wearing its eggshell as a hat, in a straw nest
pages["p5"] = svg("#fff6d6", sun(90, 90, 36) + stars([(500, 90, 1), (540, 200, .7)], "#ffb627")
    + nest(300, 490, 230) + chick(300, 460, 1.5)
    + f'<path d="M110 470 Q100 530 160 530 L140 500 L160 480 Z" fill="#fff8ea" stroke="{K}" stroke-width="5"/>')

# p6 lion cub chasing a butterfly
pages["p6"] = svg("#fff1c9", '<path d="M0 420 Q300 380 600 420 V600 H0 Z" fill="#e7c86a"/>'
    + "".join(f'<path d="M{gx} 600 q-6 -50 4 -90 M{gx+10} 600 q8 -40 22 -70" fill="none" stroke="#c9a23a" stroke-width="6"/>' for gx in (40, 480, 540))
    + shadow(250, 550, 170) + baby(240, 550, 1.25, "cub") + butterfly(480, 150, 1.1))

# p7 calf with a bell in a flower meadow
bell = f'<path d="M352 418 l-10 30 h28 Z" fill="#ffd23f" stroke="{K}" stroke-width="4"/>'
pages["p7"] = svg("#dff3ff", cloud(120, 90) + sun(500, 80, 36) + hills(420)
    + "".join(daisy(fx, fy, .9) for fx, fy in ((80, 520), (520, 500), (140, 470), (470, 560)))
    + shadow(260, 550, 180) + baby(250, 550, 1.2, "calf"))

# p8 goat kid hopping on rocks
rocks = (f'<path d="M60 600 Q70 470 200 460 Q330 450 360 600 Z" fill="#a9b4bf" stroke="{K}" stroke-width="6"/>'
         f'<path d="M330 600 Q360 520 460 520 Q560 520 580 600 Z" fill="#c3ccd5" stroke="{K}" stroke-width="6"/>')
pages["p8"] = svg("#e6f4ff", cloud(470, 100, 1.2) + hills(400, "#b6e08f", "#8fd16a") + rocks + baby(210, 475, 1.05, "kid"))

# p9 lamb with daisies on a hill
pages["p9"] = svg("#f2ecff", cloud(110, 110) + cloud(480, 80, .8)
    + f'<path d="M-20 460 Q300 360 620 460 V620 H-20 Z" fill="#9edc76" stroke="{K}" stroke-width="5"/>'
    + "".join(daisy(fx, fy) for fx, fy in ((90, 500), (500, 470), (540, 560), (60, 570)))
    + shadow(280, 540, 180) + baby(260, 540, 1.3, "lamb"))

# p10 foal by a fence
pages["p10"] = svg("#ffeede", sun(480, 100, 40) + fence(470) + '<path d="M0 470 Q300 450 600 470 V600 H0 Z" fill="#8bd46a"/>'
    + shadow(290, 560, 150) + baby(260, 570, 1.05, "foal"))

save("baby-animals", pages)
