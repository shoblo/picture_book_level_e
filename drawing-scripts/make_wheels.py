"""How Many Wheels? — new pictures for Picture books 4th.
Cartoon vehicles instead of photos, grouped by their wheels: a wheelbarrow and a unicycle, a bike and a scooter,
a tricycle, a car and a wagon, a long truck, a train and a bus, and things with no wheels: a sled and a boat.
Moving parts: wheels spin, eyes blink, waves and snowflakes drift, the boat bobs."""
from b4lib import *
import vehicles as V

def pk(who): p, sk, _ = ROSTER[who]; return p, sk

def road(sky="#cfeeff", y=480):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + cloud(110, 80, .8) + cloud(470, 60, .7) + hills(400)
            + f'<rect y="{y}" width="600" height="{600-y}" fill="#7a8794"/><path d="M0 {y} H600" stroke="{K}" stroke-width="6"/>'
            + "".join(f'<rect x="{x}" y="{y+50}" width="60" height="12" rx="6" fill="#fff"/>' for x in range(20, 640, 130)))

def wheelbarrow(x, y, s=1, c="#3fbf7f"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-160 -150 L-60 -110 M-60 -60 L-80 0" stroke="{K}" stroke-width="12"/>'
            f'<path d="M-130 -150 H120 L80 -60 H-90 Z" fill="{c}" {O}/>' + wheel4(110, -40, 40) + '</g>')

def unicycle(x, y, s=1, c="#ff9f1c"):
    """a unicycle standing on its own, ground at y"""
    return (f'<g transform="translate({x} {y}) scale({s})">' + wheel4(0, -60, 60)
            + f'<path d="M0 -60 V-220" stroke="{K}" stroke-width="16"/><path d="M0 -60 V-220" stroke="{c}" stroke-width="8"/>'
            + f'<path d="M-50 -236 Q0 -260 50 -236 Q0 -214 -50 -236 Z" fill="{K}"/></g>')

def scooter(x, y, s=1, c="#ff5fa2"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-110 -30 H70 L110 -210 M80 -210 H140" fill="none" stroke="{K}" stroke-width="16"/>'
            f'<path d="M-110 -30 H70 L110 -210 M80 -210 H140" fill="none" stroke="{c}" stroke-width="8"/>' + wheel4(-110, -26, 26) + wheel4(90, -26, 26) + '</g>')

def bigtruck(x, y, s=1, c="#ef4b3c", box="#f2f4f7"):
    wh = "".join(wheel4(wx, -34, 34) for wx in (-330, -260, -110, -40, 150, 220))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-380" y="-260" width="420" height="200" rx="10" fill="{box}" {O}/>'
            f'<path d="M-370 -200 H30" stroke="#ef4b3c" stroke-width="12"/>'
            f'<path d="M60 -60 V-200 Q60 -230 90 -230 H190 Q220 -230 240 -190 L280 -120 V-60 Z" fill="{c}" {O}/><path d="M150 -210 H190 L222 -140 H150 Z" fill="#cfeaff" {O4}/>'
            f'<rect x="40" y="-90" width="250" height="30" fill="#9aa3ad" {O4}/>' + wh + '</g>')

def sled(x, y, s=1, rider=""):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-150 0 H130 Q170 0 170 -40" fill="none" stroke="{K}" stroke-width="12"/>'
            f'<path d="M-110 0 V-40 M80 0 V-40" stroke="{K}" stroke-width="10"/></g>' + rider
            + f'<g transform="translate({x} {y}) scale({s})"><rect x="-150" y="-70" width="270" height="34" rx="10" fill="#c9783a" {O}/></g>')

def boat(x, y, s=1, c="#2f9be1"):
    return part("bob", f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -260 V-60" stroke="{K}" stroke-width="10"/><path d="M8 -250 L8 -80 L120 -80 Z" fill="#fff" {O}/>'
                f'<path d="M-150 -60 H150 Q120 10 80 10 H-90 Q-130 10 -150 -60 Z" fill="{c}" {O}/></g>')

P = {}
# cover: a car, a bike and a bus ride along the road together
P["cover"] = svg("#cfeeff", road() + V.schoolbus(150, 505, .55) + V.familycar(480, 590, .48, "#3fbf7f") + V.bike(320, 560, .45, "#ef4b3c", (pk("mia")[0], pk("mia")[1], "#ff5fa2")))

# p3 Many things have wheels. Wheels help things move.
P["p3"] = svg("#cfeeff", road() + V.familycar(190, 560, .62, "#ef4b3c", [(pk("sam")[0], pk("sam")[1], .3)]) + V.skateboard(470, 560, .8)
    + kid("leo", 470, 518, .4, wave=True) + part("drift", f'<path d="M30 470 h40 M20 500 h50" stroke="{K}" stroke-width="6"/>'))

# p4 Some things have one wheel: a wheelbarrow in the garden and a unicycle
P["p4"] = svg("#e6f7e0", yard("#e6f7e0", 450) + kid("leo", 90, 580, .46) + wheelbarrow(250, 560, .9) + f'<path d="M170 430 q20 -30 40 0 q20 -30 40 0" fill="#9a6235" {O4}/>'
    + unicycle(480, 560, 1.0))

# p5 Some things have two wheels: a bike and a scooter
P["p5"] = svg("#fff4d6", yard("#fff4d6", 450, "#b8e08a") + V.bike(190, 555, .7, "#2f9be1", (pk("sam")[0], pk("sam")[1], "#2f9be1")) + scooter(460, 560, 1.0))

# p6 Some things have three wheels: a big tricycle, and Zoe beside it
P["p6"] = svg("#ffe9f0", yard("#ffe9f0", 450, "#b8e08a") + tricycle(260, 560, 1.4, "#7c4dff") + kid("zoe", 500, 580, .46, wave=True))

# p7 Some things have four wheels: a car and a wagon
P["p7"] = svg("#cfeeff", road() + V.familycar(190, 560, .62, "#ffb627") + wagon(460, 560, .55))

# p8 Some things have many wheels: a long truck
P["p8"] = svg("#cfeeff", road() + bigtruck(350, 560, .8))

# p9 These things have many wheels, too: a train and a bus
P["p9"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + cloud(470, 70, .8) + f'<rect y="250" width="600" height="20" fill="#8a5a33"/>'
    + V.train(470, 255, .5, "#7c4dff", 2) + f'<rect y="300" width="600" height="300" fill="#7a8794"/><path d="M0 300 H600" stroke="{K}" stroke-width="6"/>' + V.schoolbus(300, 540, .9))

# p10 Some things have no wheels. How do these things move?  A sled on the snow and a sailing boat on the sea
sky = f'<rect width="600" height="600" fill="#dcecff"/>'
snow = f'<path d="M-10 340 Q300 300 610 350 V610 H-10 Z" fill="#ffffff" {O}/>'
P["p10"] = svg("#dcecff", sky + frostflakes([(70, 70, .8), (200, 120, .6), (330, 60, .7)]) + boat(470, 260, .8)
    + f'<path d="M330 270 Q470 250 610 270 V340 H330 Z" fill="#5ac8f5"/>' + snow
    + sled(220, 520, 1.0, cut_below(bust("mia", 180, 380, .42, "excited"), 470, "sledrider")) + text(500, 500, "?", 100, "#7c4dff", extra=f'stroke="{K}" stroke-width="3"'))

save("how-many-wheels", P)
