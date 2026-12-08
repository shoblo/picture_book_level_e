"""Lily the Cat — new pictures for Picture books 5th.
Lily, the grey cat from Picture books 4th (b4lib LILY), now with a yellow collar, wakes on the bed and wanders
through the house — door, room, chair, table, couch — until she finds Jack's lap for another nap.
Moving parts: eyes blink, tails wag, the dashed path drifts, z's and stars twinkle."""
from b5lib import *

def door(x, y, w=150, h=300, c="#e8b468", open_=True):
    """a doorway, bottom-left x,y; open_ shows the next room through it with the door swung back"""
    g = f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{"#fff1d6" if open_ else c}" {O}/>'
    if open_:
        g += f'<rect x="{x}" y="{y - 60}" width="{w}" height="60" fill="#c9a77a"/><path d="M{x + w} {y} L{x + w + 60} {y + 20} V{y - h - 10} L{x + w} {y - h} Z" fill="{c}" {O}/><circle cx="{x + w + 44}" cy="{y - h / 2}" r="7" fill="#ffd23f" {O4}/>'
    else:
        g += f'<circle cx="{x + w - 24}" cy="{y - h / 2}" r="8" fill="#ffd23f" {O4}/>' + "".join(f'<rect x="{x + 20}" y="{y - h + 20 + k * (h - 40) / 2:.0f}" width="{w - 40}" height="{(h - 60) / 2:.0f}" rx="6" fill="none" stroke="{K}" stroke-width="4" opacity=".4"/>' for k in range(2))
    return g + f'<rect x="{x - 12}" y="{y - h - 14}" width="{w + 24}" height="16" fill="#a0683a" {O4}/>'

def roundtable(x, y, s=1, top="#ff9f43"):
    sun_ = "".join(f'<path d="M0 0 L{110 * math.cos(math.radians(a)):.0f} {30 * math.sin(math.radians(a)):.0f}" stroke="#ffd23f" stroke-width="6"/>' for a in range(0, 360, 30))
    return (f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<rect x="{lx}" y="-170" width="16" height="170" fill="#7a4f2a" {O4}/>' for lx in (-90, -40, 26, 76))
            + f'<g transform="translate(0 -180)"><ellipse rx="130" ry="38" fill="{top}" {O}/>{sun_}<ellipse rx="130" ry="38" fill="none" {O}/></g></g>')

def bed(x, y, w=420, c="#2f6fd0", cover="#7cc7ff"):
    stars_ = "".join(f'<path transform="translate({x - w / 2 + 40 + k * 60} {y - 70 + (k % 2) * 30}) scale(.7)" d="M0 -16 L4 -5 L16 -5 L6 2 L10 14 L0 7 L-10 14 L-6 2 L-16 -5 L-4 -5 Z" fill="#ffd23f"/>' for k in range(int(w // 60)))
    return (f'<rect x="{x - w / 2 - 20}" y="{y - 260}" width="40" height="260" rx="10" fill="{c}" {O}/>'
            f'<rect x="{x - w / 2}" y="{y - 130}" width="{w}" height="110" rx="20" fill="{cover}" {O}/>' + stars_
            + f'<ellipse cx="{x - w / 2 + 90}" cy="{y - 140}" rx="70" ry="30" fill="#fff" {O}/><rect x="{x - w / 2}" y="{y - 30}" width="{w}" height="30" fill="{c}" {O4}/>')

def jackseated(x, y, s=1):
    """Jack sitting on a sofa seat at height y: his body behind the cushion, legs coming forward"""
    p, skin, c = ROSTER["jack"]
    legs = "".join(f'<path d="M{x + dx} {y - 10} Q{x + dx + 40 * s:.0f} {y + 20} {x + dx + 40 * s:.0f} {y + 110 * s:.0f}" fill="none" stroke="{K}" stroke-width="{46 * s:.0f}"/>'
                   f'<path d="M{x + dx} {y - 10} Q{x + dx + 40 * s:.0f} {y + 20} {x + dx + 40 * s:.0f} {y + 110 * s:.0f}" fill="none" stroke="{c["pants"]}" stroke-width="{34 * s:.0f}"/>'
                   f'<ellipse cx="{x + dx + 52 * s:.0f}" cy="{y + 118 * s:.0f}" rx="{30 * s:.0f}" ry="{14 * s:.0f}" fill="{c["shoes"]}" {O4}/>' for dx in (-30 * s, 30 * s))
    return cut_below(bust("jack", x, y - 200 * s, .5 * s), y, f"jack{x}") + legs

def couch(x, y, w=460, c="#ffffff", c2="#e3e8ee"):
    return sofa(x, y, w, c, c2)

def zzz_(x, y):
    return part("twinkle", text(x, y, "z", 40, "#7c4dff") + text(x + 26, y - 30, "z", 30, "#7c4dff") + text(x + 46, y - 54, "z", 22, "#7c4dff"))

def walkpath(d):
    return part("drift", f'<path d="{d}" fill="none" stroke="#fff" stroke-width="6" stroke-dasharray="14 12"/>')

P = {}
# cover: Lily sits on a round cushion with a ball of wool, sun on the floor
P["cover"] = svg("#e8f0ff", room("#e8f0ff", "#e8b468", 430, (400, 60)) + f'<path d="M380 430 L480 430 L560 600 H420 Z" fill="#ffe9a8" opacity=".7"/>'
    + f'<ellipse cx="260" cy="520" rx="160" ry="50" fill="#ff8fb1" {O}/>' + lily_sit(260, 530, .9)
    + f'<circle cx="470" cy="540" r="34" fill="#ef4b3c" {O}/><path d="M440 530 q30 -20 60 0 M444 552 q26 -16 52 0" fill="none" stroke="#fff" stroke-width="4"/>')

# p3 Lily the cat woke up from her nap.  On a starry blanket, eyes open, teddy beside her
P["p3"] = svg("#d9efc9", room("#d9efc9", "#c9a77a", 480) + bed(300, 600, 500) + teddy(120, 420, .5) + lily_curl(330, 470, .9, sleep=False)
    + part("twinkle", text(430, 300, "!", 70, "#ffd23f", extra=f'stroke="{K}" stroke-width="3"')))

# p4 She jumped down from the bed. She saw a door.  Lily leaps off the bed towards a closed door
P["p4"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 480) + door(400, 480, 150, 320, "#e8b468", open_=False) + bed(80, 600, 300)
    + f'<g transform="rotate(20 260 380)">{lily_side(260, 420, .55, "run")}</g>' + walkpath("M140 360 Q220 260 300 380"))

# p5 She walked through the door. She saw a room.  Lily steps through the open door into a sunny room
P["p5"] = svg("#e3d9ff", room("#e3d9ff", "#7c8fd0", 500) + door(170, 500, 230, 380) + f'<rect x="200" y="160" width="60" height="120" fill="#d9443a" {O4}/>'
    + lily_side(290, 560, .6, "walk"))

# p6 She crossed the room. She saw a chair.  Lily strolls across a pink rug towards the red armchair
P["p6"] = svg("#fff4e0", room("#fff4e0", "#e8b468", 420) + rug(260, 520, 260, 70, "#ffc4c4", "#fff") + armchair(470, 470, .9)
    + lily_side(220, 540, .62, "walk") + walkpath("M40 560 Q120 520 160 540"))

# p7 She circled the chair. She saw a table.  A dashed loop round the chair; Lily peeks out beside the round table
P["p7"] = svg("#e9f7ef", room("#e9f7ef", "#e8b468", 420) + f'<ellipse cx="200" cy="470" rx="170" ry="60" fill="none" stroke="#fff" stroke-width="7" stroke-dasharray="16 12"/>'
    + armchair(200, 480, .8) + roundtable(460, 560, .9) + lily_sit(330, 560, .5, flip=True))

# p8 She strolled under the table. She saw the couch.  Lily walks low between the table legs, the white couch beyond
P["p8"] = svg("#ffefe2", room("#ffefe2", "#e8b468", 430) + couch(450, 480, 300) + rug(300, 560, 280, 40, "#2f9be1")
    + lily_side(250, 570, .55, "crouch", flip=True) + roundtable(250, 590, 1.0))

# p9 She jumped up on the couch. She saw Jack's lap.  Jack on the couch; Lily springs up to join him
P["p9"] = svg("#e8f0ff", room("#e8f0ff", "#e8b468", 470, (60, 60)) + couch(380, 560, 380) + jackseated(400, 450, 1.0)
    + f'<g transform="rotate(-25 150 480)">{lily_side(150, 520, .5, "run")}</g>')

# p10 Lily curled up on Jack's lap to nap.  Jack strokes Lily, curled asleep on his lap
P["p10"] = svg("#fff7d6", room("#fff7d6", "#e8b468", 470) + couch(300, 580, 460, "#ffffff", "#e3e8ee") + jackseated(300, 470, 1.15)
    + lily_curl(310, 486, .62) + zzz_(420, 260) + heart(170, 220, .6))

save("lily-the-cat", P)
