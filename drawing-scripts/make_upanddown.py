"""Up and Down — new pictures for Picture books 2nd.
A girl in a garden follows a buzzing bee with her eyes, then her hands go up and down,
a puppy jumps up for a ball and lands, and a frog leaps off a lily pad and splashes down.
Moving parts: the bee's wings flap, the girl blinks, the puppy's tail wags, ripples drift."""
import common
from pb2 import K, svg, save, part, stars, cloud, sun, grass
from kids import P, kid, fullkid
from animals import baby

O = f'stroke="{K}" stroke-width="6"'
o4 = f'stroke="{K}" stroke-width="4"'
girl = P(style="bun", hair="#e0a020", shirt="#7c4dff")
SK = "#f6d5b8"

def bee(x, y, s=1, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})">'
            + part("flap", f'<ellipse cx="-10" cy="-40" rx="22" ry="32" fill="#dff1ff" {o4} transform="rotate(-20 -10 -40)"/><ellipse cx="18" cy="-38" rx="18" ry="28" fill="#dff1ff" {o4} transform="rotate(20 18 -38)"/>', "50% 100%")
            + f'<ellipse cx="0" cy="0" rx="46" ry="34" fill="#ffd23f" {O}/><path d="M-14 -32 V32 M10 -32 V32" stroke="{K}" stroke-width="12"/>'
            f'<path d="M-46 0 l-18 0" stroke="{K}" stroke-width="6"/><circle cx="38" cy="-6" r="7" fill="{K}"/><path d="M28 12 q8 6 14 0" fill="none" stroke="{K}" stroke-width="3"/>'
            f'<path d="M30 -30 q6 -20 18 -22 M40 -26 q12 -16 22 -14" fill="none" stroke="{K}" stroke-width="3"/></g>')

def flight(d):
    return f'<path d="{d}" fill="none" stroke="{K}" stroke-width="3" stroke-dasharray="8 10" opacity=".5"/>'

def flowers(y=560):
    return "".join(f'<g transform="translate({x} {y})"><path d="M0 0 V-50" stroke="#3f8f3a" stroke-width="6"/>'
                   + "".join(f'<circle cx="{dx}" cy="{-50+dy}" r="12" fill="{c}" {o4}/>' for dx, dy in ((0, -14), (13, -4), (8, 11), (-8, 11), (-13, -4)))
                   + f'<circle cx="0" cy="-50" r="9" fill="#ffd23f" {o4}/></g>' for x, c in ((60, "#ff8fb1"), (540, "#ff9f1c"), (110, "#7cc7ff"), (490, "#ff8fb1")))

def garden(sky="#cfeeff"):
    return f'<rect width="600" height="600" fill="{sky}"/>' + cloud(120, 90, .8) + grass(470, "#8bd46a") + flowers()

def head(expr):
    return garden() + kid(girl, SK, expr, 300, 400, 1.15)

def ball(x, y, r=30):
    return f'<g transform="translate({x} {y})"><circle r="{r}" fill="#ef4b3c" {O}/><path d="M{-r} 0 Q0 {r*.6} {r} 0" fill="none" stroke="#fff" stroke-width="7"/></g>'

def frog(x, y, s=1, jump=False):
    legs = (f'<path d="M-40 40 L-80 110 M40 40 L80 110" stroke="{K}" stroke-width="30" stroke-linecap="round"/><path d="M-40 40 L-80 110 M40 40 L80 110" stroke="#5bbf4a" stroke-width="18" stroke-linecap="round"/>'
            if jump else f'<ellipse cx="-56" cy="40" rx="34" ry="20" fill="#5bbf4a" {O}/><ellipse cx="56" cy="40" rx="34" ry="20" fill="#5bbf4a" {O}/>')
    return (f'<g transform="translate({x} {y}) scale({s})">' + legs
            + f'<ellipse cx="0" cy="10" rx="70" ry="50" fill="#5bbf4a" {O}/><ellipse cx="0" cy="24" rx="40" ry="26" fill="#d8f5b0"/>'
            f'<circle cx="-34" cy="-40" r="24" fill="#5bbf4a" {O}/><circle cx="34" cy="-40" r="24" fill="#5bbf4a" {O}/>'
            + part("blink", f'<circle cx="-34" cy="-42" r="12" fill="#fff" {o4}/><circle cx="34" cy="-42" r="12" fill="#fff" {o4}/><circle cx="-32" cy="-42" r="6" fill="{K}"/><circle cx="36" cy="-42" r="6" fill="{K}"/>')
            + f'<path d="M-30 4 Q0 26 30 4" fill="none" stroke="{K}" stroke-width="5"/><ellipse cx="-44" cy="0" rx="10" ry="6" fill="#ff8fa3" opacity=".7"/><ellipse cx="44" cy="0" rx="10" ry="6" fill="#ff8fa3" opacity=".7"/></g>')

def pond(sky="#bfe6ff"):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + sun(510, 80, 40) + f'<path d="M-10 380 Q300 350 610 380 V610 H-10 Z" fill="#4fa8e0" {O}/>'
            + part("drift", '<path d="M60 450 q20 -8 40 0 M440 520 q20 -8 40 0 M200 560 q20 -8 40 0" fill="none" stroke="#fff" stroke-width="5"/>')
            + "".join(f'<path d="M{x} 380 V280" stroke="#3f8f3a" stroke-width="8"/><ellipse cx="{x}" cy="270" rx="10" ry="30" fill="#8a5a33" {o4}/>' for x in (40, 70, 560)))

PAD = f'<path d="M300 500 m-130 0 a130 40 0 1 0 260 0 a130 40 0 1 0 -260 0" fill="#3fbf7f" {O}/><path d="M300 500 L380 470" stroke="#2c8f5a" stroke-width="6"/>'

pages = {}
pages["cover"] = svg("#cfeeff", garden() + flight("M80 470 Q150 120 300 200 T520 120") + bee(500, 130, .9)
    + fullkid(300, 520, .62, girl, SK, ("shirt", "pants", "shoes"), wave="both", colors={"shirt": "#7c4dff", "pants": "#ff8fb1", "shoes": "#3fbf7f"})
    + f'<g transform="translate(150 330)"><path d="M0 60 V-40 M-30 -10 L0 -44 L30 -10" fill="none" stroke="#ef4b3c" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/></g>'
    + f'<g transform="translate(450 330)"><path d="M0 -60 V40 M-30 10 L0 44 L30 10" fill="none" stroke="#2f7de1" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/></g>'
    + frog(470, 500, .55))
pages["p3"] = svg("#cfeeff", head("lookup") + part("drift", bee(300, 90, .9)))
pages["p4"] = svg("#cfeeff", garden() + kid(girl, SK, "lookdown", 300, 260, 1.15) + part("drift", bee(500, 430, .6, flip=True)))
pages["p5"] = svg("#cfeeff", garden() + fullkid(300, 560, .95, girl, SK, ("shirt", "pants", "shoes"), wave="both", colors={"shirt": "#7c4dff", "pants": "#ff8fb1", "shoes": "#3fbf7f"})
    + bee(500, 120, .6, flip=True))
pages["p6"] = svg("#cfeeff", garden() + fullkid(300, 560, .95, girl, SK, ("shirt", "pants", "shoes"), colors={"shirt": "#7c4dff", "pants": "#ff8fb1", "shoes": "#3fbf7f"})
    + bee(110, 470, .5))
pages["p7"] = svg("#fff3d6", f'<rect width="600" height="600" fill="#fff3d6"/>' + grass(500, "#9edc76") + ball(480, 70)
    + f'<ellipse cx="300" cy="530" rx="90" ry="16" fill="#00000022"/>' + f'<g transform="rotate(-25 300 300)">' + baby(290, 410, 1.0, "pup") + '</g>'
    + '<path d="M230 470 q-10 20 0 40 M370 470 q10 20 0 40" fill="none" stroke="#c9a36b" stroke-width="6"/>')
pages["p8"] = svg("#fff3d6", f'<rect width="600" height="600" fill="#fff3d6"/>' + grass(500, "#9edc76") + baby(290, 530, 1.05, "pup") + ball(470, 500)
    + part("twinkle", stars([(150, 520, .8), (420, 560, .7)], "#c9a36b")))
pages["p9"] = svg("#bfe6ff", pond() + PAD.replace("#3fbf7f", "#3fbf7f") + frog(300, 200, .95, jump=True)
    + flight("M300 470 Q300 380 300 300"))
splash = part("twinkle", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#dff1ff" stroke="#2f7de1" stroke-width="3"/>' for x, y, r in ((170, 440, 12), (430, 430, 14), (200, 400, 8), (400, 390, 9), (300, 380, 7))))
pages["p10"] = svg("#bfe6ff", pond() + PAD + frog(300, 440, .95) + splash)

save("up-and-down", pages)
