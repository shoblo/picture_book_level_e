"""Pond Life — new pictures for Picture books 3rd.
Around one pond: reeds and water lilies, goldfish seen under the water, snails on the lily pads,
a dragonfly and a water strider, a duck family, turtles sunning on a log, a beaver by its stick lodge,
and two boys splashing in the shallows.
Moving parts: fish wag, wings flap, ripples drift, eyes blink, splashes twinkle."""
import common, math
from b3lib import *
import kids as KD

old = borrow("make_pond.py", ["duck", "lily", "dragonfly"]) | borrow("make_opposites.py", ["snail"])

def pond(bg="#dff3ff", wy=330):
    return (f'<rect width="600" height="600" fill="{bg}"/>' + cloud(110, 80, .8) + cloud(480, 60, .7)
            + f'<path d="M-10 {wy-30} Q300 {wy-60} 610 {wy-30} V{wy+20} H-10 Z" fill="#8bd46a" {O}/><rect x="-10" y="{wy}" width="620" height="{620-wy}" fill="#5ac8f5" {O}/>'
            + part("drift", "".join(f'<path d="M{x} {y} q20 -10 40 0 t40 0" fill="none" stroke="#fff" stroke-width="5" opacity=".8"/>' for x, y in ((80, wy + 60), (380, wy + 90), (200, wy + 200), (460, wy + 230)))))

def waterlily(x, y, s=1, c="#ff8fb1"):
    pet = "".join(f'<ellipse cx="{math.cos(a)*22:.0f}" cy="{math.sin(a)*10-10:.0f}" rx="16" ry="24" transform="rotate({math.degrees(a)+90:.0f} {math.cos(a)*22:.0f} {math.sin(a)*10-10:.0f})" fill="{c}" {O4}/>' for a in [math.pi + i * math.pi / 5 for i in range(6)])
    return old["lily"](x, y + 10, s) + f'<g transform="translate({x} {y}) scale({s})">' + part("bob", pet + f'<circle cy="-10" r="10" fill="#ffd23f" {O4}/>', "50% 100%") + '</g>'

def reeds(xs, y, h=180):
    return "".join(f'<path d="M{x} {y} Q{x-10} {y-h*.5} {x+6} {y-h}" fill="none" stroke="#3f8f3a" stroke-width="10"/><rect x="{x-2}" y="{y-h-10}" width="18" height="56" rx="9" fill="#8a5a33" {O4}/>' for x in xs)

def strider(x, y, s=1):
    legs = "".join(f'<path d="M0 0 L{sx*70} {dy} M{sx*70} {dy} l{sx*20} 4" stroke="{K}" stroke-width="5" fill="none"/>' for sx in (-1, 1) for dy in (-40, 0, 40))
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("wag", legs, "50% 50%") + f'<ellipse rx="12" ry="36" fill="#5a4a3a" {O4}/>'
            + "".join(f'<ellipse cx="{sx*90}" cy="{dy+4}" rx="14" ry="5" fill="none" stroke="#fff" stroke-width="3"/>' for sx in (-1, 1) for dy in (-40, 0, 40)) + '</g>')

def turtle(x, y, s=1):
    return tortoise(x, y, s, shell="#4f8f3a", skin="#9ccf5a")

def beaver(x, y, s=1):
    c = "#8a5a33"
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("wag", f'<ellipse cx="-120" cy="-20" rx="70" ry="26" fill="#5a3a20" {O}/><path d="M-170 -20 H-70 M-150 -34 V-6 M-120 -38 V-2 M-90 -34 V-6" stroke="#3d2a1e" stroke-width="3"/>', "100% 50%")
            + f'<ellipse cx="0" cy="-70" rx="90" ry="80" fill="{c}" {O}/><ellipse cx="10" cy="-50" rx="56" ry="54" fill="#c48a5a"/>'
            + f'<circle cx="50" cy="-170" r="60" fill="{c}" {O}/><circle cx="10" cy="-220" r="16" fill="{c}" {O4}/><circle cx="90" cy="-220" r="16" fill="{c}" {O4}/>'
            + f'<ellipse cx="80" cy="-150" rx="32" ry="24" fill="#c48a5a" {O4}/><ellipse cx="86" cy="-162" rx="12" ry="8" fill="{K}"/>'
            + f'<rect x="70" y="-130" width="24" height="24" rx="4" fill="#fff" {O4}/><path d="M82 -130 V-106" stroke="{K}" stroke-width="3"/>'
            + part("blink", f'<circle cx="40" cy="-186" r="8" fill="{K}"/><circle cx="76" cy="-190" r="8" fill="{K}"/>')
            + f'<ellipse cx="-30" cy="0" rx="30" ry="14" fill="#5a3a20" {O4}/><ellipse cx="40" cy="0" rx="30" ry="14" fill="#5a3a20" {O4}/></g>')

def lodge(x, y, s=1):
    sticks = "".join(f'<path d="M{-140+i*24} {-10-(i%4)*30} l{60-(i%3)*30} {-30+(i%2)*20}" stroke="#7a4f2a" stroke-width="8"/>' for i in range(12))
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-170 0 Q-160 -170 0 -180 Q160 -170 170 0 Z" fill="#a8743f" {O}/>{sticks}</g>'

P = {}
# cover: the pond with a duck, lily pads and a dragonfly
P["cover"] = svg("#dff3ff", pond() + reeds((40, 70, 550), 340) + waterlily(170, 430, 1.0) + old["duck"](380, 430, 1.1) + old["dragonfly"](300, 200, .9))

# p3 plants: reeds and water lilies
P["p3"] = svg("#e9f7ef", pond("#e9f7ef") + reeds((40, 80, 120, 470, 510, 550), 360, 220)
    + waterlily(200, 430, 1.1) + waterlily(380, 500, 1.0, "#fff") + waterlily(270, 560, .8, "#ffd0e0") + old["lily"](480, 450, .8))

# p4 fish: under the water, two goldfish swim between the weeds
P["p4"] = svg("#5ac8f5", f'<rect width="600" height="600" fill="#cfeaff"/><rect x="-10" y="90" width="620" height="530" fill="#5ac8f5" {O}/>'
    + old["lily"](140, 96, .7) + old["lily"](420, 96, .9)
    + "".join(f'<path d="M{x} 610 Q{x-20} 520 {x+10} 440 Q{x+30} 380 {x} 320" fill="none" stroke="#3f8f3a" stroke-width="12"/>' for x in (60, 540))
    + fish(220, 300, .9, "#ff9f1c", "#ffd23f") + fish(400, 450, .8, "#ef4b3c", "#ffb627", True)
    + part("bob", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#dff6ff" {O4}/>' for x, y, r in ((300, 240, 10), (320, 200, 7), (470, 390, 9)))))

# p5 snails on the lily pads
P["p5"] = svg("#e9f7ef", pond("#e9f7ef") + old["lily"](180, 470, 1.6) + old["lily"](440, 520, 1.4)
    + part("drift", old["snail"](180, 452, .55)) + part("drift", old["snail"](440, 505, .45)) + reeds((540, 570), 340))

# p6 bugs: a dragonfly above, a water strider on the water
P["p6"] = svg("#e3f4ff", pond("#e3f4ff", 300) + reeds((40, 560), 310) + old["dragonfly"](360, 170, 1.5, "#2f9be1") + strider(240, 470, 1.1))

# p7 ducks: a mother duck and her ducklings
P["p7"] = svg("#dff3ff", pond() + reeds((560,), 340) + old["duck"](380, 440, 1.3) + old["duck"](230, 470, .55) + old["duck"](140, 500, .5) + old["duck"](60, 520, .45))

# p8 turtles: sunning on a log
P["p8"] = svg("#fff6dc", pond("#fff6dc") + sun(510, 80, 36)
    + f'<rect x="40" y="420" width="520" height="70" rx="35" fill="#a0683a" {O}/><ellipse cx="540" cy="455" rx="22" ry="35" fill="#d9a86c" {O}/>'
    + turtle(150, 430, .55) + turtle(300, 430, .55) + turtle(440, 430, .5))

# p9 beavers: a beaver by its stick lodge
P["p9"] = svg("#e9f7ef", pond("#e9f7ef") + lodge(440, 420, .8) + beaver(220, 470, .95)
    + part("drift", "".join(f'<path d="M{x} 500 q20 -10 40 0" fill="none" stroke="#fff" stroke-width="5"/>' for x in (80, 330))))

# p10 boys: two boys splash in the shallows
water_front = f'<path d="M-10 470 Q300 440 610 470 V610 H-10 Z" fill="#5ac8f5" fill-opacity=".85" {O}/>'
splash = part("twinkle", "".join(f'<path d="M{x} 460 q{dx} -50 {dx*2} -60" fill="none" stroke="#dff6ff" stroke-width="10"/>' for x, dx in ((90, -20), (120, 10), (500, 20), (480, -10))))
P["p10"] = svg("#dff3ff", pond("#dff3ff", 300) + sun(510, 70, 34) + tree(60, 300, .5)
    + KD.kid(KD.P(style="messy", hair="#2b2118", shirt="#ef4b3c"), "#c98a5a", "excited", 200, 360, .55, arms=part("wag", KD.arm("M-150 230 Q-220 140 -210 40", "#ef4b3c", -210, 30, "#c98a5a"), "100% 100%"))
    + KD.kid(KD.P(style="short", hair="#d9a43a", shirt="#2f9be1"), "#f3cfa8", "happy", 400, 370, .55, arms=part("wag", KD.arm("M150 230 Q220 140 210 40", "#2f9be1", 210, 30, "#f3cfa8"), "0% 100%"))
    + water_front + splash)

save("pond-life", P)
