"""Pond Animals — new pictures for Picture books 2nd.
A counting book at a pond: 8 dragonflies, 7 ducks, 6 frogs, 5 turtles, 4 fish, 3 worms, 2 swans,
1 pond. A number badge helps counting. Moving parts: wings flap, eyes blink, ducks bob, fish jump, worms wiggle."""
import common, math
from pb2 import K, svg, save, part, stars, cloud, sun

O = f'stroke="{K}" stroke-width="5"'

def pond_bg(sky="#dff3ff", water_y=300):
    reeds = "".join(f'<path d="M{x} {water_y+10} Q{x-8} {water_y-90} {x+6} {water_y-170}" fill="none" stroke="#3f8f3a" stroke-width="9"/>'
                    f'<rect x="{x-2}" y="{water_y-180}" width="16" height="52" rx="8" fill="#8a5a33" {O}/>' for x in (30, 60, 560, 585))
    ripples = part("drift", "".join(f'<path d="M{x} {y} q20 -10 40 0 t40 0" fill="none" stroke="#fff" stroke-width="5" opacity=".8"/>' for x, y in ((120, 360), (380, 400), (220, 520), (460, 560))))
    return (f'<rect width="600" height="600" fill="{sky}"/>' + cloud(300, 70, .9)
            + f'<path d="M-10 {water_y-30} Q300 {water_y-70} 610 {water_y-30} V{water_y+20} H-10 Z" fill="#8bd46a" {O}/>'
            f'<rect x="-10" y="{water_y}" width="620" height="{620-water_y}" fill="#5ac8f5" {O}/>' + reeds + ripples)

def lily(x, y, s=1):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0 0 L40 -18 A64 24 0 1 0 40 18 Z" fill="#5bbf4a" {O}/>'

def badge(n):
    return part("twinkle", f'<circle cx="530" cy="80" r="44" fill="#ffd23f" stroke="{K}" stroke-width="6"/>'
                f'<text x="530" y="102" text-anchor="middle" font-family="Fredoka,Arial,sans-serif" font-weight="700" font-size="60" fill="{K}">{n}</text>')

def dragonfly(x, y, s=1, c="#7c4dff"):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            + part("flap", f'<ellipse cx="-30" cy="-16" rx="34" ry="12" fill="#cfeaff" fill-opacity=".8" {O}/><ellipse cx="-30" cy="12" rx="30" ry="10" fill="#cfeaff" fill-opacity=".8" {O}/>', "100% 50%")
            + part("flapR", f'<ellipse cx="30" cy="-16" rx="34" ry="12" fill="#cfeaff" fill-opacity=".8" {O}/><ellipse cx="30" cy="12" rx="30" ry="10" fill="#cfeaff" fill-opacity=".8" {O}/>', "0% 50%")
            + f'<rect x="-6" y="-10" width="12" height="70" rx="6" fill="{c}" {O}/><circle cy="-20" r="14" fill="{c}" {O}/>'
            + part("blink", f'<circle cx="-6" cy="-24" r="4" fill="#fff"/><circle cx="6" cy="-24" r="4" fill="#fff"/>') + '</g>')

def duck(x, y, s=1, flip=False):
    f = -1 if flip else 1
    return part("bob", f'<g transform="translate({x} {y}) scale({s*f} {s})"><path d="M-60 0 Q-70 -50 -20 -40 Q20 -60 50 -30 Q70 0 40 10 H-50 Z" fill="#ffd23f" {O}/>'
                f'<path d="M-30 -20 Q0 -40 20 -16" fill="none" stroke="#e0a800" stroke-width="5"/><circle cx="40" cy="-60" r="26" fill="#ffd23f" {O}/>'
                f'<path d="M62 -60 L90 -54 L62 -46 Z" fill="#ff8a1f" {O}/>' + part("blink", f'<circle cx="48" cy="-66" r="5" fill="{K}"/>') + '</g>', "50% 100%")

def frog(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-30" rx="50" ry="36" fill="#5bbf4a" {O}/>'
            f'<ellipse cx="-40" cy="-6" rx="24" ry="12" fill="#4aa83a" {O}/><ellipse cx="40" cy="-6" rx="24" ry="12" fill="#4aa83a" {O}/>'
            f'<circle cx="-22" cy="-66" r="16" fill="#5bbf4a" {O}/><circle cx="22" cy="-66" r="16" fill="#5bbf4a" {O}/>'
            + part("blink", f'<circle cx="-22" cy="-66" r="7" fill="{K}"/><circle cx="22" cy="-66" r="7" fill="{K}"/>')
            + f'<path d="M-24 -36 Q0 -20 24 -36" fill="none" stroke="{K}" stroke-width="4"/><ellipse cx="0" cy="-18" rx="26" ry="12" fill="#c8f0a0"/></g>')

def turtle(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="62" cy="-20" rx="22" ry="18" fill="#9ccf5a" {O}/>'
            + part("blink", f'<circle cx="70" cy="-26" r="4" fill="{K}"/>')
            + f'<ellipse cx="-34" cy="0" rx="14" ry="10" fill="#9ccf5a" {O}/><ellipse cx="34" cy="0" rx="14" ry="10" fill="#9ccf5a" {O}/>'
            f'<path d="M-56 0 Q-56 -64 0 -64 Q56 -64 56 0 Z" fill="#3f8f3a" {O}/><path d="M-20 -50 L20 -50 L30 -20 L0 -4 L-30 -20 Z" fill="#6cc04a" {O}/></g>')

def fish(x, y, s=1, c="#ff7a1a", rot=0):
    return part("bob", f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-40 0 L-66 -20 V20 Z" fill="{c}" {O}/><ellipse rx="46" ry="26" fill="{c}" {O}/>'
                + part("blink", f'<circle cx="22" cy="-6" r="7" fill="#fff" {O}/><circle cx="24" cy="-6" r="3" fill="{K}"/>') + '</g>')

def worm(x, y, s=1):
    return part("wag", f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 0 q12 -24 25 0 t25 0 t25 0" fill="none" stroke="{K}" stroke-width="22" stroke-linecap="round"/>'
                f'<path d="M-50 0 q12 -24 25 0 t25 0 t25 0" fill="none" stroke="#ff8fb1" stroke-width="12" stroke-linecap="round"/>'
                f'<circle cx="25" cy="-4" r="3" fill="{K}"/></g>', "0% 50%")

def swan(x, y, s=1, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})"><path d="M-90 0 Q-110 -70 -40 -60 Q30 -70 60 -20 Q70 10 30 12 H-80 Z" fill="#fff" {O}/>'
            f'<path d="M-60 -40 Q-20 -70 20 -40" fill="none" stroke="#d9e2ea" stroke-width="6"/>'
            f'<path d="M40 -20 Q90 -60 60 -120 Q40 -160 80 -170" fill="none" stroke="{K}" stroke-width="30"/><path d="M40 -20 Q90 -60 60 -120 Q40 -160 80 -170" fill="none" stroke="#fff" stroke-width="18"/>'
            f'<circle cx="82" cy="-172" r="20" fill="#fff" {O}/><path d="M98 -176 L128 -166 L98 -160 Z" fill="#ff8a1f" {O}/>' + part("blink", f'<circle cx="86" cy="-178" r="4" fill="{K}"/>') + '</g>')

pages = {}
pages["cover"] = svg("#dff3ff", pond_bg() + lily(250, 460, 1.3) + frog(250, 470, 1.0) + duck(450, 380, .9, True) + dragonfly(150, 170, 1.0) + fish(470, 520, .8, "#ff5fa2", -20))
cols = ["#7c4dff", "#2f9be1", "#ef4b3c", "#3fbf7f", "#ff9f1c", "#ff5fa2", "#2fb5a8", "#b892ff"]
pages["p3"] = svg("#dff3ff", pond_bg() + badge(8) + "".join(dragonfly(x, y, .8, cols[i]) for i, (x, y) in enumerate(((100, 110), (230, 80), (360, 120), (180, 200), (320, 220), (460, 200), (130, 330), (420, 340)))))
pages["p4"] = svg("#e9f8ff", pond_bg("#e9f8ff", 280) + badge(7) + "".join(duck(x, y, s, i % 2 == 1) for i, (x, y, s) in enumerate(((120, 360, .8), (280, 340, .8), (440, 360, .8), (190, 460, .7), (360, 450, .7), (100, 560, .6), (480, 550, .6)))))
pages["p5"] = svg("#e6f7ef", pond_bg("#e6f7ef") + badge(6) + "".join(lily(x, y, 1.0) + frog(x, y + 6, .8) for x, y in ((130, 380), (300, 360), (460, 400), (200, 500), (380, 520), (90, 560))))
log = f'<rect x="40" y="380" width="520" height="70" rx="35" fill="#a0683a" {O}/><ellipse cx="540" cy="415" rx="22" ry="34" fill="#d9a86c" {O}/>'
pages["p6"] = svg("#fff6dc", pond_bg("#fff6dc") + badge(5) + log + "".join(turtle(x, 384, .85) for x in (110, 210, 310, 410)) + turtle(250, 560, .9))
pages["p7"] = svg("#e3f3ff", pond_bg("#e3f3ff", 280) + badge(4) + fish(150, 230, .9, "#ff7a1a", -30) + fish(300, 400, 1.0, "#ffd23f", 0) + fish(450, 250, .9, "#ef4b3c", 30) + fish(220, 520, .9, "#ff5fa2", 10)
    + part("twinkle", "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#fff" {O}/>' for x, y in ((130, 290), (170, 300), (430, 300), (470, 290)))))
bank = f'<path d="M-10 340 Q300 300 610 340 V610 H-10 Z" fill="#c9a36b" {O}/>' + "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#a8824a"/>' for x, y in ((80, 420), (300, 500), (520, 440), (200, 560)))
pages["p8"] = svg("#f0fbe6", f'<rect width="600" height="600" fill="#f0fbe6"/>' + cloud(300, 80) + bank + badge(3) + worm(150, 440, 1.2) + worm(330, 520, 1.3) + worm(460, 420, 1.1))
pages["p9"] = svg("#e9f6ff", pond_bg("#e9f6ff") + badge(2) + lily(120, 520, .9) + swan(200, 430, 1.0) + swan(430, 480, .9, True))
pages["p10"] = svg("#dff3ff", pond_bg() + badge(1) + lily(140, 470, 1.1) + frog(140, 476, .7) + duck(300, 380, .6) + swan(460, 470, .7, True) + turtle(290, 560, .6)
    + fish(160, 560, .5, "#ff7a1a") + dragonfly(240, 170, .6) + dragonfly(380, 200, .5, "#2f9be1"))

save("pond-animals", pages)
