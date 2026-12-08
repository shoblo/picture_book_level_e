"""The Forest — new pictures for Picture books 2nd.
A leafy oak forest: a big round oak, a squirrel with an acorn, a rabbit (animals.rabbit),
a deer, a fox, a family of mushrooms, a stream with a fish, then all of them together.
Moving parts: tails wag, eyes blink, leaves drift down, water ripples drift, the fish bobs."""
import common, math
from pb2 import K, svg, save, part, stars, cloud, sun, grass, shadow
from animals import rabbit

O = f'stroke="{K}" stroke-width="6"'
o4 = f'stroke="{K}" stroke-width="4"'

def oak(x, y, s=1):
    crown = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}" {O}/>' for cx, cy, r, c in ((-110, -300, 90, "#4aa83a"), (110, -300, 90, "#4aa83a"), (0, -380, 110, "#5bbf4a"), (-60, -250, 80, "#5bbf4a"), (70, -250, 80, "#5bbf4a")))
    acorns = "".join(f'<g transform="translate({ax} {ay})"><ellipse cy="6" rx="10" ry="13" fill="#c98a4b" {o4}/><path d="M-12 -2 Q0 -14 12 -2 Z" fill="#7a4a2e" {o4}/></g>' for ax, ay in ((-80, -280), (60, -330), (120, -260)))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 0 Q-30 -120 -36 -220 H36 Q30 -120 40 0 Z" fill="#8a5a33" {O}/>'
            f'<path d="M-36 -160 L-90 -230 M30 -180 L80 -240" stroke="{K}" stroke-width="22"/><path d="M-36 -160 L-90 -230 M30 -180 L80 -240" stroke="#8a5a33" stroke-width="12"/>' + crown + acorns + '</g>')

def squirrel(x, y, s=1, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})">'
            + part("wag", f'<path d="M-40 -20 Q-150 -40 -120 -170 Q-100 -230 -40 -200 Q-90 -160 -60 -100 Q-40 -60 -20 -40 Z" fill="#d9773a" {O}/><path d="M-110 -160 Q-90 -190 -60 -190" fill="none" stroke="#f0a870" stroke-width="8"/>', "100% 100%")
            + f'<ellipse cx="0" cy="-60" rx="50" ry="62" fill="#e8884a" {O}/><ellipse cx="10" cy="-50" rx="28" ry="40" fill="#fbe0c4"/>'
            f'<ellipse cx="-24" cy="-4" rx="30" ry="14" fill="#e8884a" {O}/><ellipse cx="30" cy="-4" rx="30" ry="14" fill="#e8884a" {O}/>'
            f'<path d="M-6 -160 L-14 -200 L12 -170 Z M30 -160 L36 -198 L48 -164 Z" fill="#e8884a" {O}/><circle cx="14" cy="-140" r="40" fill="#e8884a" {O}/>'
            + part("blink", f'<circle cx="2" cy="-146" r="6" fill="{K}"/><circle cx="32" cy="-146" r="6" fill="{K}"/>')
            + f'<ellipse cx="18" cy="-124" rx="8" ry="6" fill="#7a3f2a"/><ellipse cx="-8" cy="-126" rx="8" ry="5" fill="#ff8fa3" opacity=".6"/>'
            f'<g transform="translate(20 -84)"><ellipse cy="6" rx="14" ry="18" fill="#c98a4b" {o4}/><path d="M-16 -4 Q0 -20 16 -4 Z" fill="#7a4a2e" {o4}/></g>'
            f'<circle cx="0" cy="-86" r="12" fill="#e8884a" {o4}/><circle cx="40" cy="-86" r="12" fill="#e8884a" {o4}/></g>')

def deer(x, y, s=1):
    c, belly = "#b5773c", "#f2d9b8"
    legs = "".join(f'<rect x="{lx}" y="-130" width="20" height="130" rx="8" fill="{c}" {O}/><rect x="{lx}" y="-12" width="20" height="12" fill="{K}"/>' for lx in (-90, -50, 40, 80))
    return (f'<g transform="translate({x} {y}) scale({s})">' + legs
            + part("wag", f'<ellipse cx="-122" cy="-190" rx="14" ry="22" fill="#fff" {O}/>', "50% 100%")
            + f'<ellipse cx="0" cy="-170" rx="130" ry="60" fill="{c}" {O}/><ellipse cx="0" cy="-150" rx="90" ry="26" fill="{belly}"/>'
            + "".join(f'<circle cx="{dx}" cy="{dy}" r="7" fill="#fff"/>' for dx, dy in ((-60, -200), (-30, -190), (0, -205), (30, -192), (-80, -180)))
            + f'<path d="M80 -200 L120 -300 L170 -290 L130 -180 Z" fill="{c}" {O}/>'
            + part("tilt", f'<path d="M120 -330 L100 -400 M100 -380 L80 -400 M150 -330 L170 -400 M170 -380 L194 -396" stroke="#8a5a33" stroke-width="10" stroke-linecap="round"/>'
                   f'<ellipse cx="96" cy="-330" rx="26" ry="12" transform="rotate(-20 96 -330)" fill="{c}" {O}/><ellipse cx="178" cy="-330" rx="26" ry="12" transform="rotate(20 178 -330)" fill="{c}" {O}/>'
                   f'<ellipse cx="138" cy="-310" rx="40" ry="48" fill="{c}" {O}/><ellipse cx="140" cy="-276" rx="22" ry="16" fill="{belly}" {o4}/><ellipse cx="140" cy="-284" rx="9" ry="7" fill="{K}"/>'
                   + part("blink", f'<circle cx="122" cy="-318" r="7" fill="{K}"/><circle cx="156" cy="-318" r="7" fill="{K}"/>'), "50% 100%") + '</g>')

def fox(x, y, s=1, flip=False):
    c = "#ef7a2a"
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})">'
            + part("wag", f'<path d="M-50 -30 Q-170 -10 -170 -90 Q-120 -60 -60 -70 Z" fill="{c}" {O}/><path d="M-170 -90 Q-150 -60 -128 -66 Q-150 -76 -170 -90 Z" fill="#fff" {o4}/>', "100% 50%")
            + f'<ellipse cx="0" cy="-60" rx="56" ry="62" fill="{c}" {O}/><ellipse cx="8" cy="-50" rx="30" ry="42" fill="#fff"/>'
            f'<ellipse cx="-26" cy="-6" rx="24" ry="12" fill="{K}"/><ellipse cx="30" cy="-6" rx="24" ry="12" fill="{K}"/>'
            f'<path d="M-40 -160 L-46 -220 L-6 -180 Z M40 -160 L50 -220 L8 -180 Z" fill="{c}" {O}/><path d="M-36 -176 L-40 -204 L-20 -184 Z M34 -176 L40 -204 L20 -184 Z" fill="{K}"/>'
            f'<path d="M-56 -150 Q0 -200 56 -150 Q50 -110 0 -96 Q-50 -110 -56 -150 Z" fill="{c}" {O}/><path d="M-40 -130 Q0 -110 40 -130 Q20 -96 0 -94 Q-20 -96 -40 -130 Z" fill="#fff"/>'
            f'<ellipse cx="0" cy="-104" rx="10" ry="7" fill="{K}"/>'
            + part("blink", f'<circle cx="-20" cy="-142" r="7" fill="{K}"/><circle cx="20" cy="-142" r="7" fill="{K}"/>') + '</g>')

def mushroom(x, y, s=1, cap="#ef4b3c", spots=True):
    sp = "".join(f'<ellipse cx="{dx}" cy="{dy}" rx="14" ry="10" fill="#fff"/>' for dx, dy in ((-60, -120), (0, -150), (60, -118), (-20, -100), (36, -96))) if spots else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-36 0 Q-30 -60 -26 -90 H26 Q30 -60 36 0 Z" fill="#fff4e0" {O}/>'
            f'<path d="M-110 -80 Q-110 -180 0 -180 Q110 -180 110 -80 Q0 -60 -110 -80 Z" fill="{cap}" {O}/>' + sp
            + part("blink", f'<circle cx="-12" cy="-44" r="5" fill="{K}"/><circle cx="12" cy="-44" r="5" fill="{K}"/>') + f'<path d="M-8 -30 Q0 -24 8 -30" fill="none" stroke="{K}" stroke-width="3"/></g>')

def woods(sky="#e6f4ff", gy=480):
    trunks = "".join(f'<rect x="{x}" y="-10" width="{w}" height="{gy+20}" fill="#a0683a" {O}/>' for x, w in ((20, 50), (540, 46)))
    canopy = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#5bbf4a" {O}/>' for cx, cy, r in ((40, 20, 90), (560, 30, 90), (150, -20, 70), (450, -20, 70)))
    return f'<rect width="600" height="600" fill="{sky}"/>' + trunks + canopy + grass(gy, "#8bd46a")

falling = part("drift", "".join(f'<path transform="translate({x} {y}) rotate({r})" d="M0 0 Q14 -20 34 -14 Q22 6 0 0 Z" fill="{c}" stroke="{K}" stroke-width="3"/>' for x, y, r, c in ((160, 160, 20, "#ffb627"), (420, 200, -30, "#ef7a2a"), (300, 120, 60, "#8bd46a"))))

def stream(y=420):
    rip = part("drift", "".join(f'<path d="M{x} {yy} q20 -10 40 0 t40 0" fill="none" stroke="#fff" stroke-width="5"/>' for x, yy in ((60, y+60), (300, y+90), (450, y+50), (180, y+130))))
    return (f'<path d="M-10 {y} Q200 {y+40} 300 {y+10} T610 {y+20} V{y+170} Q300 {y+200} -10 {y+160} Z" fill="#5ac8f5" {O}/>' + rip
            + "".join(f'<ellipse cx="{x}" cy="{yy}" rx="{r}" ry="{r*.6:.0f}" fill="#b9c3cf" {O}/>' for x, yy, r in ((80, y+10, 28), (520, y+14, 34), (380, y+168, 26))))

def fish(x, y, s=1):
    return part("bob", f'<g transform="translate({x} {y}) scale({s}) rotate(-20)"><path d="M-40 0 L-66 -20 V20 Z" fill="#ff9f1c" {o4}/><ellipse rx="46" ry="24" fill="#ff9f1c" {O}/>'
                + part("blink", f'<circle cx="22" cy="-6" r="6" fill="#fff" {o4}/>') + '</g>')

pages = {}
pages["cover"] = svg("#e6f4ff", woods() + falling + mushroom(120, 560, .5) + rabbit(470, 560, .55) + fox(280, 560, .9))
pages["p3"] = svg("#dff3ff", '<rect width="600" height="600" fill="#dff3ff"/>' + cloud(110, 80) + sun(510, 80, 34) + grass(500, "#8bd46a") + oak(300, 560, 1.05) + falling)
pages["p4"] = svg("#e6f4ff", '<rect width="600" height="600" fill="#e6f4ff"/>' + f'<path d="M-10 400 Q300 380 610 330" stroke="{K}" stroke-width="50" fill="none"/><path d="M-10 400 Q300 380 610 330" stroke="#a0683a" stroke-width="36" fill="none"/>'
    + "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#5bbf4a" {O}/>' for cx, cy, r in ((60, 60, 90), (540, 80, 100), (300, -20, 90))) + squirrel(330, 380, 1.3))
pages["p5"] = svg("#e9f8e6", woods("#e9f8e6") + f'<path d="M80 600 Q60 470 140 440 Q220 460 200 600 Z M420 600 Q400 480 490 460 Q560 480 540 600 Z" fill="#4aa83a" {O}/>' + shadow(300, 560, 110) + rabbit(300, 560, 1.05, "#9a8270", "#e8dccb"))
pages["p6"] = svg("#e6f4ff", woods() + falling + shadow(300, 560, 170) + deer(290, 560, 1.05))
pages["p7"] = svg("#fff3e0", woods("#fff3e0") + f'<rect x="60" y="500" width="300" height="60" rx="30" fill="#8a5a33" {O}/><ellipse cx="360" cy="530" rx="22" ry="30" fill="#d9a86c" {O}/>' + fox(230, 510, 1.2) + falling)
pages["p8"] = svg("#f0fbe6", woods("#f0fbe6", 500) + mushroom(300, 560, 1.6) + mushroom(130, 570, .7, "#ff9f1c", False) + mushroom(470, 575, .8, "#c98a4b", False))
pages["p9"] = svg("#e6f4ff", woods("#e6f4ff", 380) + stream(400) + fish(300, 500, .9))
pages["p10"] = svg("#e9f6ff", woods("#e9f6ff", 380) + stream(440) + deer(180, 450, .6) + squirrel(560, 210, .5, True) + fox(420, 450, .7, True)
    + rabbit(300, 450, .45) + mushroom(80, 450, .4) + fish(250, 540, .6) + falling)

save("the-forest", pages)
