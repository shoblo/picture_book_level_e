"""I See My Colors — new pictures for Picture books 2nd.
Friends (kids.py) on a park day spot one colour on each page; a magnifying glass or the
background tint points at the colour. Moving parts: eyes blink, the bird flaps, flowers sway, crown sparkles."""
import common, math
from pb2 import K, svg, save, part, stars, cloud, sun, grass
from kids import P, kid, arm
from animals import bird
from fruits import fruit, leaf

A = (P(style="messy", hair="#1f1a17", shirt="#ffd23f"), "#8d5a3b")
B = (P(style="braids", hair="#e0b25a", shirt="#9b6bff", bow="#ff5fa2"), "#f6d5b8")
C = (P(style="short", hair="#3b2414", shirt="#3fbf7f"), "#e0ac7e")

def hold2(p, skin, y=212):
    sh = p["shirt"]
    return arm(f"M-150 250 Q-120 {y} -70 {y+2}", sh, -64, y, skin) + arm(f"M150 250 Q120 {y} 70 {y+2}", sh, 64, y, skin)

def lens(x, y, s=1, rot=-30):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 60 V160" stroke="{K}" stroke-width="30"/><path d="M0 60 V160" stroke="#a0683a" stroke-width="18"/>'
            f'<circle r="62" fill="#dff1ff" fill-opacity=".55" stroke="{K}" stroke-width="16"/><circle r="62" fill="none" stroke="#c9d1d9" stroke-width="8"/>'
            f'<path d="M-30 -20 Q-26 -40 -6 -44" fill="none" stroke="#fff" stroke-width="8"/></g>')

def violet(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<ellipse cx="{16*math.cos(a):.0f}" cy="{16*math.sin(a):.0f}" rx="14" ry="11" transform="rotate({math.degrees(a):.0f} {16*math.cos(a):.0f} {16*math.sin(a):.0f})" fill="#8e44d8" stroke="{K}" stroke-width="3"/>' for a in [i*2*math.pi/5 for i in range(5)])
            + f'<circle r="7" fill="#ffd23f" stroke="{K}" stroke-width="3"/></g>')

pages = {}
basket = (f'<path d="M370 470 Q370 560 460 560 Q550 560 550 470 Z" fill="#d9a352" stroke="{K}" stroke-width="6"/><path d="M390 470 Q460 380 530 470" fill="none" stroke="{K}" stroke-width="10"/>'
          + fruit("apple", 420, 465, .5) + fruit("orange", 480, 460, .5))
pages["cover"] = svg("#e9f8ff", sun(500, 80, 36) + cloud(120, 90) + grass(430, "#9edc76")
    + kid(B[0], B[1], "happy", 130, 400, .62) + kid(A[0], A[1], "happy", 290, 380, .66) + kid(C[0], C[1], "happy", 450, 400, .62)
    + f'<path d="M-10 520 L610 500 V610 H-10 Z" fill="#ef4b3c" stroke="{K}" stroke-width="5"/>' + basket)

# blue: a bluebird on a branch
pages["p3"] = svg("#dcecff", cloud(470, 90) + f'<path d="M330 260 L610 230" stroke="{K}" stroke-width="30"/><path d="M330 260 L610 230" stroke="#a0683a" stroke-width="18"/>' + leaf(560, 232, -20, 1.2)
    + bird(450, 180, .8, "#2f7de1", "#bfe3ff", "#1a4fa8", flapping=True)
    + kid(A[0], A[1], "excited", 200, 400, .9, arms=arm("M150 230 Q210 170 210 100", A[0]["shirt"], 212, 96, A[1])) + lens(372, 372, .8, 20))

# green: holding up a big green leaf in the grass
big_leaf = part("wag", f'<g transform="translate(476 330) rotate(15)"><path d="M0 120 Q-110 0 0 -150 Q110 0 0 120 Z" fill="#3fbf7f" stroke="{K}" stroke-width="6"/><path d="M0 140 V-130" stroke="#2e8b57" stroke-width="7"/>'
                + "".join(f'<path d="M0 {y} l{sx*50} -40" stroke="#2e8b57" stroke-width="5"/>' for y in (60, 0, -60) for sx in (-1, 1)) + '</g>', "50% 100%")
pages["p4"] = svg("#e3f7e0", grass(470, "#6cc04a") + kid(B[0], B[1], "happy", 260, 380, .9, arms=arm("M150 230 Q200 170 196 90", B[0]["shirt"], 196, 84, B[1])) + big_leaf)

# purple: smelling purple flowers
bush = (f'<path d="M330 600 Q300 380 450 360 Q600 360 620 600 Z" fill="#5bbf4a" stroke="{K}" stroke-width="6"/>'
        + part("tilt", "".join(violet(x, y, 1.1) for x, y in ((380, 430), (450, 400), (520, 430), (420, 500), (500, 500), (560, 380), (590, 480))), "50% 100%"))
pages["p5"] = svg("#f1e6ff", cloud(120, 90) + grass(500, "#9edc76") + kid(C[0], C[1], "happy", 200, 360, .9) + bush)

# brown: a big brown tree trunk, and a squirrel
trunk = (f'<path d="M360 610 Q380 400 370 0 H560 Q540 400 580 610 Z" fill="#8a5a33" stroke="{K}" stroke-width="6"/>'
         + "".join(f'<path d="M{x} {y} q10 40 0 80" fill="none" stroke="#5e3a1f" stroke-width="6"/>' for x, y in ((410, 80), (500, 200), (430, 330), (520, 440))))
squirrel = part("wag", f'<g transform="translate(470 300)"><path d="M20 20 Q90 0 70 -80 Q50 -110 30 -80" fill="#b0742a" stroke="{K}" stroke-width="5"/>'
                f'<ellipse cx="0" cy="0" rx="34" ry="42" fill="#c98a4b" stroke="{K}" stroke-width="5"/><circle cx="-10" cy="-50" r="26" fill="#c98a4b" stroke="{K}" stroke-width="5"/>'
                f'<circle cx="-18" cy="-54" r="5" fill="{K}"/><path d="M-20 -72 l-6 -16 l14 8 Z" fill="#c98a4b" stroke="{K}" stroke-width="4"/></g>', "50% 100%")
pages["p6"] = svg("#f6ead9", cloud(120, 90) + grass(500, "#9edc76") + trunk + squirrel
    + kid(A[0], A[1], "excited", 190, 380, .9, arms=arm("M150 230 Q220 180 260 120", A[0]["shirt"], 264, 112, A[1])))

# pink: a big pink bow in her hair
big_bow = part("tilt", f'<g transform="translate(300 120)"><path d="M0 0 L-90 -50 Q-110 0 -90 50 Z M0 0 L90 -50 Q110 0 90 50 Z" fill="#ff5fa2" stroke="{K}" stroke-width="6"/><circle r="22" fill="#ff8fc1" stroke="{K}" stroke-width="6"/></g>', "50% 50%")
mirror = f'<g transform="translate(500 300)"><ellipse rx="62" ry="80" fill="#dff1ff" stroke="{K}" stroke-width="8"/><path d="M-20 -40 q6 -20 26 -24" fill="none" stroke="#fff" stroke-width="8"/><rect x="-12" y="78" width="24" height="90" rx="10" fill="#ff8fb1" stroke="{K}" stroke-width="6"/></g>'
pages["p7"] = svg("#ffe8f2", stars([(90, 90, 1), (520, 120, .8)], "#ff8fb1") + mirror + kid(B[0], B[1], "happy", 300, 340, .95) + big_bow)

# red: spreading out the red picnic blanket
blanket = (f'<path d="M60 380 L540 360 L600 610 H0 Z" fill="#ef4b3c" stroke="{K}" stroke-width="6"/>'
           + "".join(f'<path d="M{80+i*80} {378-i*3} L{40+i*95} 610" stroke="#ff8a80" stroke-width="10"/>' for i in range(7))
           + "".join(f'<path d="M{40-i*10} {430+i*50} H{600}" stroke="#ff8a80" stroke-width="10"/>' for i in range(4)))
pages["p8"] = svg("#e9f8ff", sun(500, 80, 36) + grass(400, "#9edc76") + kid(C[0], C[1], "happy", 170, 330, .62) + kid(B[0], B[1], "happy", 420, 330, .62) + blanket)

# orange: an orange in her hands
pages["p9"] = svg("#fff0dc", cloud(470, 90) + kid(B[0], B[1], "excited", 300, 330, 1.0, over=fruit("orange", 0, 200, 1.4) + hold2(B[0], B[1], 230)))

# gold: a shiny gold paper crown
crown = (f'<g transform="translate(0 -96)"><path d="M-100 0 L-110 -100 L-60 -50 L0 -120 L60 -50 L110 -100 L100 0 Z" fill="#ffc21a" stroke="{K}" stroke-width="6"/>'
         + "".join(f'<circle cx="{x}" cy="-24" r="10" fill="{c}" stroke="{K}" stroke-width="3"/>' for x, c in ((-56, "#ef4b3c"), (0, "#2f9be1"), (56, "#3fbf7f"))) + '</g>')
pages["p10"] = svg("#fff8d6", stars([(100, 90, 1.3), (500, 80, 1.2), (80, 330, .9), (520, 320, 1)], "#ffc21a")
    + kid(A[0], A[1], "excited", 300, 360, 1.0, hat=crown))

save("i-see-my-colors", pages)
