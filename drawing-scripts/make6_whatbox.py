"""What Is in the Box? — new pictures for Picture books 6th.
A big brown parcel (string, address label, a red "?") travels a long way: on Kai's bike rack down a
country road, stamped at the post office, squashed under suitcases in a car boot, splashed on a ferry deck,
stacked neatly in a train's goods wagon, torn on the airport baggage belt, tossed into a lorry, dropped by
the van, and finally carried to a green door, where a girl opens it to a "Special Delivery!".
Moving parts: eyes blink, the parcel bobs, wheels spin, splashes and sound words bob, the plane drifts."""
from b6lib import *

BOX, BOX2 = "#d9a066", "#b9803e"
CAP = (f'<path d="M-92 -40 Q-92 -110 0 -112 Q92 -110 92 -40 Z" fill="#2f5f9f" stroke="#2b2118" stroke-width="7"/>'
       f'<path d="M40 -46 Q110 -50 140 -30 Q100 -24 40 -30 Z" fill="#244a7a" stroke="#2b2118" stroke-width="6"/><circle cx="0" cy="-78" r="12" fill="#ffd23f"/>')
UNI = dict(shirt="#3f7fd0", pants="#2f4f7f", shoes="#2b2b2b")

def parcel(x, y, s=1, state="new", rot=0, w=150, h=110):
    """the parcel, bottom centre x,y. state: new | stamped | smashed | wet | torn | dropped"""
    top = -h if state != "smashed" else -h * .7
    face = (f'<path d="M{-w / 2} 0 V{top} L{-w / 2 + 30} {top - 26} H{w / 2 + 30} V-26 L{w / 2} 0 Z" fill="{BOX2}" {O}/>'
            f'<rect x="{-w / 2}" y="{top}" width="{w}" height="{-top}" fill="{BOX}" {O}/>'
            f'<path d="M{-w / 2} {top} L{-w / 2 + 30} {top - 26} H{w / 2 + 30} L{w / 2} {top} Z" fill="#e8b878" {O4}/>'
            f'<path d="M0 {top} V0 M{-w / 2} {top / 2} H{w / 2} M15 {top - 13} H{w / 2 + 15}" stroke="#8a5a2a" stroke-width="5"/>'
            f'<rect x="{-w / 2 + 12}" y="{top + 10}" width="{w * .32}" height="{-top * .3}" rx="3" fill="#fff" {O4}/>' + text(w / 4 + 4, top * .25, "?", 40 if state != "smashed" else 30, "#ef3b2c"))
    if state in ("stamped", "smashed", "wet", "torn", "dropped"):
        face += f'<g transform="rotate(-12 {w / 4} {top * .7})"><rect x="{w / 4 - 26}" y="{top * .7 - 16}" width="52" height="32" rx="4" fill="none" stroke="#ef3b2c" stroke-width="5"/></g>'
    if state == "smashed":
        face += f'<path d="M{-w / 2} {top} q20 18 40 0 q20 18 40 0 q20 18 40 0 q20 18 30 0" fill="none" stroke="{K}" stroke-width="4"/>'
    if state == "wet":
        face += part("bob", "".join(f'<path d="M{dx} {top + dy} q-8 14 0 20 q8 -6 0 -20 Z" fill="#5ab8e6" {O4}/>' for dx, dy in ((-50, 50), (-10, 80), (40, 40), (60, 90))))
        face += f'<rect x="{-w / 2}" y="{top * .45}" width="{w}" height="{-top * .45}" fill="#8a5a2a" opacity=".35"/>'
    if state == "torn":
        face += f'<path d="M{w / 2} {top} L{w / 2 - 40} {top} L{w / 2 - 26} {top + 16} L{w / 2 - 44} {top + 30} L{w / 2 - 20} {top + 44} L{w / 2} {top + 50} Z" fill="#f4e3c4" {O4}/>'
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{face}</g>'

def courier(x, y=596, s=.62, expr="happy", wave=False, over=""):
    return person("dad", x, y, s, expr=expr, wave=wave, hat=CAP, colors=UNI, over=over)

def counter(y=420):
    return (f'<rect x="0" y="{y}" width="600" height="40" fill="#c98a4b" {O}/><rect x="0" y="{y + 40}" width="600" height="{560 - y}" fill="#e8b878" {O}/>'
            + "".join(f'<rect x="{x}" y="{y + 70}" width="120" height="80" rx="6" fill="none" stroke="#c98a4b" stroke-width="6"/>' for x in (40, 240, 440)))

def stamp_tool(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-40" y="-20" width="80" height="22" rx="4" fill="#ef3b2c" {O4}/>'
            f'<rect x="-12" y="-76" width="24" height="56" rx="6" fill="#5a3a24" {O4}/><circle cx="0" cy="-86" r="20" fill="#5a3a24" {O4}/></g>')

def van(x, y, s=1, c="#ffffff", doors_open=False):
    g = (f'<path d="M-200 -30 V-210 H70 Q120 -210 150 -150 L190 -110 V-30 Z" fill="{c}" {O}/><path d="M80 -194 Q114 -194 136 -150 L156 -124 H80 Z" fill="#bfe6ff" {O4}/>'
         f'<path d="M-200 -110 H190" stroke="#ef3b2c" stroke-width="16"/>' + text(-60, -140, "PARCELS", 30, "#2f5f9f"))
    if doors_open:
        g += f'<rect x="-262" y="-206" width="60" height="176" fill="{c}" {O}/><rect x="-196" y="-200" width="80" height="164" fill="#3d4b5c"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}' + part("spin", wheel4(-130, -30, 38)) + part("spin", wheel4(110, -30, 38)) + '</g>'

def lorry(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-220" y="-230" width="280" height="200" rx="6" fill="#3fbf7f" {O}/>'
            f'<rect x="-210" y="-220" width="260" height="180" fill="#2d8f5a"/><path d="M60 -170 H140 L180 -110 V-30 H60 Z" fill="#ffd23f" {O}/>'
            f'<path d="M80 -156 H132 L160 -112 H80 Z" fill="#bfe6ff" {O4}/>' + part("spin", wheel4(-150, -30, 36)) + part("spin", wheel4(120, -30, 36)) + '</g>')

def door(x, y, w=170, h=330, c="#3fbf7f", open_=False):
    frame = f'<rect x="{x - w / 2 - 14}" y="{y - h - 14}" width="{w + 28}" height="{h + 14}" fill="#fff" {O}/>'
    if open_:
        return frame + f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" fill="#ffe9b8"/><path d="M{x - w / 2} {y - h} L{x - w / 2 - 50} {y - h + 20} V{y + 10} L{x - w / 2} {y} Z" fill="{c}" {O}/>'
    return frame + f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" fill="{c}" {O}/><circle cx="{x + w / 2 - 26}" cy="{y - h / 2}" r="10" fill="#ffd23f" {O4}/>' + \
        f'<rect x="{x - w / 2 + 24}" y="{y - h + 30}" width="{w - 48}" height="{h * .35}" fill="none" stroke="{K}" stroke-width="5"/>'

def speed(x, y, n=3, d=60):
    return "".join(f'<path d="M{x} {y + k * 22} h{-d + k * 10}" stroke="{K}" stroke-width="6" stroke-linecap="round"/>' for k in range(n))

P = {}
# cover: the parcel on a little hill road, question marks around it and a plane, a boat and a van far behind
P["cover"] = svg("#dff3ff", yard("#dff3ff", 430) + part("drift", V.plane(430, 110, .45)) + V.ferry(120, 300, .4)
    + part("bob", parcel(300, 520, 1.6)) + text(120, 470, "?", 70, "#7c4dff") + text(500, 450, "?", 60, "#ff8a1f"))

# p3 what is in the box? It is big and brown — strapped to Kai's bike rack on a country road
P["p3"] = svg("#dff3ff", yard("#dff3ff", 400) + hills(380) + palmtree(540, 420, .8) + road(480, "#c9a77a", "#c9a77a", 110)
    + V.bike(260, 560, 1.0, "#2f9be1") + parcel(150, 488, .55) + person("kai", 470, 590, .5, "happy", True))

# p4 into the mail: the post-office clerk thumps a stamp on it — THUMP!
P["p4"] = svg("#fff1d6", f'<rect width="600" height="600" fill="#fff1d6"/>' + cut_below(person("teacher", 470, 620, .62, "smile"), 430, "clerk")
    + counter() + parcel(220, 420, 1.2, "stamped") + stamp_tool(240, 320, 1.1) + soundword(130, 160, "THUMP!", 44))

# p5 into the car: suitcases pile on top and squash it
P["p5"] = svg("#dff3ff", street("#dff3ff", 470) + V.familycar(300, 560, .95, "#ff8a1f")
    + parcel(220, 362, 1.0, "smashed") + f'<rect x="150" y="222" width="150" height="62" rx="10" fill="#7c4dff" {O}/><rect x="200" y="206" width="50" height="20" rx="8" fill="none" stroke="{K}" stroke-width="6"/>'
    + f'<rect x="310" y="280" width="110" height="80" rx="10" fill="#ef4b3c" {O}/>' + soundword(470, 180, "SQUASH!", 38, "#fff", 8, "#7c4dff"))

# p6 on the boat: a wave splashes over the deck — the box gets wet
P["p6"] = svg("#bfe6ff", f'<rect width="600" height="600" fill="#bfe6ff"/>' + cloud(470, 90, .9) + part("bob", V.ferry(300, 470, 1.3) + parcel(90, 302, .7, "wet"))
    + waves(470) + splash(60, 330, 1.2))

# p7 on the train: a worker places it neatly on top of the stack in the goods wagon
P["p7"] = svg("#ffe9d6", f'<rect width="600" height="600" fill="#ffe9d6"/><rect x="0" y="100" width="600" height="400" fill="#a83a3a" {O}/>'
    + f'<rect x="60" y="150" width="380" height="350" fill="#5a2a2a" {O}/>' + text(520, 200, "21", 60, "#ffd23f")
    + parcel(170, 500, .8) + parcel(320, 500, .8) + parcel(240, 412, .8, "stamped")
    + courier(500, 600, .6, "smile") + f'<rect x="0" y="500" width="600" height="100" fill="#7d8794"/><path d="M0 540 H600" stroke="#c9ced6" stroke-width="10"/>')

# p8 on the plane: the baggage belt rips a corner — the box gets torn
P["p8"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/><rect y="470" width="600" height="130" fill="#9aa3ad"/>'
    + V.plane(320, 240, 1.4) + f'<path d="M60 560 L300 420 L340 440 L100 580 Z" fill="#3d4b5c" {O}/>' + parcel(210, 500, .6, "torn", -30)
    + soundword(450, 470, "RIP!", 40, "#fff", 8, "#ef3b2c"))

# p9 in the truck: up it goes — tossed into the back of the lorry
P["p9"] = svg("#e6f7d8", street("#e6f7d8", 480) + lorry(330, 590, 1.2) + part("bob", parcel(160, 230, .8, "stamped", -25))
    + f'<path d="M70 360 Q120 200 200 190" fill="none" stroke="{K}" stroke-width="5" stroke-dasharray="12 10"/>' + courier(80, 600, .5, "excited", True))

# p10 in the van: the van doors swing open and — bump — the box drops onto the road
P["p10"] = svg("#dff3ff", street("#dff3ff", 470) + van(380, 540, 1.1, doors_open=True) + parcel(120, 580, .8, "dropped", 12)
    + part("bob", f'<path d="M50 560 l-20 -20 M70 540 l-6 -26 M200 556 l22 -18" stroke="{K}" stroke-width="6" stroke-linecap="round"/>')
    + soundword(470, 150, "BUMP!", 40, "#fff", -8, "#ff8a1f"))

# p11 the man carries the big brown box to the door and knocks — knock, knock
HOLD = parcel(-30, -170, 1.05, "stamped")
P["p11"] = svg("#ffe1d0", f'<rect width="600" height="600" fill="#ffe1d0"/><rect y="500" width="600" height="100" fill="#c9cfd6"/>'
    + door(430, 500) + potplant(560, 500, .8) + courier(230, 600, .62, "happy", True, over=HOLD) + soundword(370, 120, "Knock!", 36, "#fff", -6, "#3fbf7f"))

# p12 a girl opens the door: "Special Delivery!" says the man
P["p12"] = svg("#ffe1d0", f'<rect width="600" height="600" fill="#ffe1d0"/><rect y="500" width="600" height="100" fill="#c9cfd6"/>'
    + door(410, 500, open_=True) + person("mia", 410, 520, .46, "excited", True) + courier(170, 600, .62, "smile", over=parcel(110, -200, .9, "stamped"))
    + bubble(170, 70, "Special Delivery!", 30))

save("what-is-in-the-box", P)
