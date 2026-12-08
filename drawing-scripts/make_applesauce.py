"""Applesauce — new pictures for Picture books 3rd.
A crate of red apples under the tree, green apples on a branch with a bird, yellow apples in a bowl
by the kitchen window, apples cut on a board, a pot on the stove, a boy mashing apples in a bowl,
Grandma wondering about cinnamon, and a girl with a big bowl of applesauce.
Moving parts: apples smile and blink, steam drifts, spoons stir, birds flap, sparkles twinkle."""
import common, math
from b3lib import *
import animals as A, kids as KD, fruits as F, make_family as MF

old = borrow("make_shapes.py", ["ladybug"])

def ap(kind, x, y, s=.5, rot=0, mood="smile"):
    return part("bob", F.fruit(kind, x, y, s, True, rot, mood), "50% 100%")

def window(x=330, y=50, w=230, h=200):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#cfeaff" {O}/>' + sun(x + w - 60, y + 60, 26)
            + f'<path d="M{x+w/2} {y} V{y+h} M{x} {y+h/2} H{x+w}" stroke="{K}" stroke-width="8"/><path d="M{x+w/2} {y} V{y+h} M{x} {y+h/2} H{x+w}" stroke="#fff" stroke-width="3"/>')

def sparkles(pts):
    return stars([(x, y, s) for x, y, s in pts], "#fff36b")

P = {}
# cover: a bowl of applesauce with apples and a cinnamon shaker on the kitchen table
P["cover"] = svg("#ffeede", kitchen_bg("#ffeede", 380, "#ffdcbf") + window(60, 60, 200, 170)
    + f'<rect x="-10" y="380" width="620" height="230" fill="#d99a5b" {O}/><path d="M-10 420 H610" stroke="#b97a3e" stroke-width="5"/>'
    + bowl(300, 520, 1.35, "#ff8fb1", "#ffe08a") + spoon(360, 380, .9, 25)
    + ap("apple", 90, 530, .7) + ap("green apple", 515, 535, .7) + ap("yellow apple", 450, 460, .55)
    + shaker(520, 360, .9, 0) + sparkles(((180, 330, .8), (420, 300, .6))))

# p3 some are red: a crate of red apples under the tree
P["p3"] = svg("#e6f6ff", f'<rect width="600" height="600" fill="#e6f6ff"/>' + cloud(470, 80, .8)
    + f'<path d="M-10 400 Q300 370 610 400 V610 H-10 Z" fill="#8bd46a" {O}/>' + tree(120, 430, .85, fruit="#e53935")
    + f'<rect x="250" y="400" width="300" height="150" rx="10" fill="#d99a5b" {O}/><path d="M250 450 H550 M250 500 H550" stroke="#b97a3e" stroke-width="6"/>'
    + "".join(ap("apple", x, y, .75, r) for x, y, r in ((300, 380, -8), (400, 370, 6), (500, 385, 8)))
    + old["ladybug"](400, 515, .45) + ap("apple", 170, 540, .6, 20))

# p4 some are green: green apples on a branch, a little bird visiting
P["p4"] = svg("#f0fbe6", f'<rect width="600" height="600" fill="#f0fbe6"/>' + sun(510, 90, 40, face=True) + cloud(120, 80, .8)
    + f'<path d="M-10 230 Q300 170 610 250" fill="none" stroke="{K}" stroke-width="40"/><path d="M-10 230 Q300 170 610 250" fill="none" stroke="#9a6235" stroke-width="26"/>'
    + "".join(f'<ellipse cx="{x}" cy="{y}" rx="40" ry="18" transform="rotate({r} {x} {y})" fill="#5bbf4a" {O4}/>' for x, y, r in ((60, 190, -30), (250, 170, 20), (420, 200, -20), (560, 220, 30)))
    + "".join(f'<path d="M{x} {by} V{by+40}" stroke="{K}" stroke-width="7"/>' + ap("green apple", x, by + 110, .85) for x, by in ((130, 200), (320, 190), (490, 215)))
    + A.bird(300, 490, .7, "#ffd23f", "#fff3b0", "#e0a800") + f'<path d="M-10 590 H610" stroke="{K}" stroke-width="0"/>'
    + f'<path d="M-10 560 Q300 530 610 560 V610 H-10 Z" fill="#8bd46a" {O}/>')

# p5 some are yellow: yellow apples in a bowl on the kitchen counter
P["p5"] = svg("#fff6e0", kitchen_bg("#fff6e0", 400, "#ffe9b8") + window()
    + f'<rect x="-10" y="400" width="620" height="210" fill="#f2c46a" {O}/><path d="M-10 440 H610" stroke="#d9a14a" stroke-width="6"/>'
    + "".join(ap("yellow apple", x, y, .62, r) for x, y, r in ((200, 420, -8), (290, 400, 4), (375, 425, 10)))
    + f'<g transform="translate(280 560) scale(1.6)"><path d="M-96 -56 H96 Q90 0 0 0 Q-90 0 -96 -56 Z" fill="#2f9be1" {O}/></g>'
    + ap("yellow apple", 525, 525, .55, 15))

# p6 cut the apples: apples on the chopping board, a knife and slices
P["p6"] = svg("#e9f5ff", kitchen_bg("#e9f5ff", 300, "#d6ecff")
    + f'<rect x="-10" y="300" width="620" height="310" fill="#c8e6a0" {O}/>'
    + board(270, 430, 1.4)
    + half_apple(170, 400, 1.0, "#e53935", 180) + half_apple(290, 430, 1.0, "#8bd34a")
    + "".join(f'<path transform="translate({x} {y}) rotate({r})" d="M-26 0 A26 22 0 0 0 26 0 Z" fill="#fff6d6" stroke="{K}" stroke-width="5"/><path transform="translate({x} {y}) rotate({r})" d="M-26 0 A26 22 0 0 0 26 0" fill="none" stroke="#ffd84a" stroke-width="6"/>' for x, y, r in ((390, 410, 20), (420, 450, -10), (360, 470, 30)))
    + part("tilt", knife(200, 520, 1.0, -10), "0% 50%")
    + ap("apple", 520, 330, .6) + ap("yellow apple", 80, 330, .55))

# p7 cook the apples: the pot on the stove, a wooden spoon stirring
P["p7"] = svg("#fff1e0", kitchen_bg("#fff1e0", 470, "#ffe1c2")
    + f'<rect x="20" y="60" width="160" height="40" rx="10" fill="#9a6235" {O}/>' + "".join(f'<rect x="{x}" y="30" width="34" height="34" rx="6" fill="{c}" {O4}/>' for x, c in ((40, "#ef4b3c"), (90, "#ffd23f"), (136, "#3fbf7f")))
    + stove(470) + pot(300, 480, 1.2, fill="#fff0b0")
    + part("tilt", f'<g transform="translate(360 330) rotate(25)"><rect x="-10" y="-170" width="20" height="170" rx="10" fill="#c98a4b" {O4}/><ellipse cx="0" cy="10" rx="24" ry="30" fill="#c98a4b" {O4}/></g>', "50% 100%")
    + "".join(f'<path transform="translate({x} {y})" d="M-14 0 A14 12 0 0 0 14 0 Z" fill="#fff6d6" {O4}/>' for x, y in ((240, 340), (290, 330), (320, 344))))

# p8 mash the apples: a boy mashing apples in a big bowl
boy = KD.P(style="cap", cap="#2f9be1", shirt="#ef4b3c", hair="#5a2f1b")
P["p8"] = svg("#f3e9ff", f'<rect width="600" height="600" fill="#f3e9ff"/>' + window(340, 40, 200, 160)
    + KD.kid(boy, "#f3cfa8", "excited", 300, 230, .85)
    + f'<rect x="-10" y="440" width="620" height="170" fill="#d99a5b" {O}/>'
    + part("bob", masher(330, 520, 1.1, 8), "50% 100%")
    + f'<g transform="translate(300 590) scale(2)"><path d="M-96 -56 H96 Q90 0 0 0 Q-90 0 -96 -56 Z" fill="#7c4dff" {O}/><ellipse cx="0" cy="-56" rx="96" ry="14" fill="#ffe08a" {O4}/></g>'
    + "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#ffe08a" {O4}/>' for x, y in ((150, 440), (450, 450))))

# p9 add cinnamon? Grandma holds the shaker and wonders
gma = MF.bust("gma", 230, 250, .8)
P["p9"] = svg("#fff3ea", f'<rect width="600" height="600" fill="#fff3ea"/>' + gma
    + f'<rect x="-10" y="470" width="620" height="140" fill="#d99a5b" {O}/>'
    + bowl(250, 570, 1.5, "#4fc3f7", "#ffe08a")
    + part("tilt", shaker(450, 300, 1.0, -30), "50% 100%")
    + f'<g transform="translate(430 230)">' + part("twinkle", "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#a0522d"/>' for x, y in ((-50, 60), (-70, 90), (-40, 110), (-80, 130)))) + '</g>'
    + part("twinkle", f'<text x="520" y="160" text-anchor="middle" {FONT} font-size="120" fill="#ff9f1c" stroke="{K}" stroke-width="5">?</text>'))

# p10 applesauce! a girl with a big bowl of applesauce
girl = KD.P(style="bun", hair="#2b2118", shirt="#3fae49")
P["p10"] = svg("#fffbe0", f'<rect width="600" height="600" fill="#fffbe0"/>'
    + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity=".5"/>' for x, y, r, c in ((90, 120, 50, "#ffd0c4"), (520, 140, 60, "#cfeaff"), (500, 420, 40, "#e2d4ff")))
    + KD.kid(girl, "#c98a5a", "happy", 300, 250, .85)
    + f'<rect x="-10" y="470" width="620" height="140" fill="#ef4b3c" {O}/>' + "".join(f'<circle cx="{x}" cy="{y}" r="10" fill="#fff" opacity=".6"/>' for x in range(30, 600, 80) for y in (510, 570))
    + bowl(300, 580, 1.7, "#ffd23f", "#ffe08a") + spoon(420, 380, 1.0, 30)
    + ap("apple", 80, 525, .55) + ap("green apple", 525, 530, .55)
    + sparkles(((110, 300, .8), (500, 260, .9), (160, 160, .6), (450, 120, .6))))

save("applesauce", P)
