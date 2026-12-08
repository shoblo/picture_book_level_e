"""Swamp Music — new pictures for Picture books 5th.
Ben Bear thinks the swamp is too quiet, so the animals form a band: Snap the crayfish snaps his claws, Ben
drums his belly, Gabby Grasshopper zings her legs and Sissy Snake hisses — until the whole swamp joins in.
Every page has its own big comic sound word (SNAP, BOOM, ZING, SSSS) in the musician's colour.
Moving parts: eyes blink, claws and legs wag, sound words and notes twinkle, reeds tilt, ripples drift."""
from b5lib import *

def ben(x, y, s=1):
    """Ben Bear sitting, seen from the front (animals.sitter bear)"""
    return A.sitter(x, y, s, "bear")

def snap(x, y, s=1, flip=False, claws_up=True):
    """Snap the red crayfish, front view: two big claws, feelers, little legs"""
    f = -1 if flip else 1
    c, c2 = "#e8443a", "#ff7a6b"
    ang = -40 if claws_up else 10
    claw = lambda sx: part("wag", f'<g transform="rotate({-sx * ang} {sx * 40} -60)"><path d="M{sx * 40} -60 L{sx * 90} -130" stroke="{K}" stroke-width="22"/><path d="M{sx * 40} -60 L{sx * 90} -130" stroke="{c}" stroke-width="12"/>'
                                 f'<path d="M{sx * 90} -130 Q{sx * 70} -200 {sx * 110} -210 Q{sx * 130} -170 {sx * 100} -150 Q{sx * 140} -160 {sx * 140} -130 Q{sx * 120} -110 {sx * 90} -130 Z" fill="{c}" {O}/></g>', "50% 100%")
    g = ("".join(f'<path d="M{sx * 30} {ly} l{sx * 40} 20" stroke="{K}" stroke-width="6"/>' for sx in (-1, 1) for ly in (-40, -24, -8))
         + f'<path d="M-36 -60 Q-40 10 0 20 Q40 10 36 -60 Q20 -100 0 -100 Q-20 -100 -36 -60 Z" fill="{c}" {O}/>'
         + "".join(f'<path d="M-30 {by} Q0 {by + 8} 30 {by}" fill="none" stroke="{K}" stroke-width="3"/>' for by in (-40, -20, 0))
         + claw(-1) + claw(1) + f'<path d="M-10 -96 Q-40 -160 -90 -170 M10 -96 Q40 -160 90 -170" fill="none" stroke="{K}" stroke-width="4"/>'
         + part("blink", f'<circle cx="-14" cy="-84" r="9" fill="#fff" {O4}/><circle cx="14" cy="-84" r="9" fill="#fff" {O4}/><circle cx="-14" cy="-84" r="4" fill="{K}"/><circle cx="14" cy="-84" r="4" fill="{K}"/>')
         + f'<path d="M-10 -64 Q0 -56 10 -64" fill="none" stroke="{K}" stroke-width="3"/><path d="M-36 -60 Q0 -70 36 -60" fill="none" stroke="{c2}" stroke-width="5"/>')
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{g}</g>'

def gabby(x, y, s=1, flip=False, fiddle=False):
    """Gabby Grasshopper, side view facing right; fiddle=True rubs her back legs (they wag)"""
    f = -1 if flip else 1
    c, c2 = "#8fd14f", "#5aa02a"
    leg = f'<path d="M-30 -30 L-70 -110 L-20 0" fill="none" stroke="{K}" stroke-width="14"/><path d="M-30 -30 L-70 -110 L-20 0" fill="none" stroke="{c2}" stroke-width="7"/>'
    g = ((part("wag", leg, "100% 100%") if fiddle else leg)
         + f'<path d="M-90 -30 Q-80 -60 20 -60 Q60 -56 60 -36 Q40 -10 -80 -14 Z" fill="{c}" {O}/>'
         + f'<path d="M-60 -50 Q0 -80 40 -50" fill="none" stroke="{c2}" stroke-width="10"/>'
         + "".join(f'<path d="M{lx} -16 l-6 30 M{lx} -16 l10 30" stroke="{K}" stroke-width="5"/>' for lx in (10, 34))
         + f'<ellipse cx="80" cy="-52" rx="34" ry="30" fill="{c}" {O}/>' + part("blink", f'<circle cx="92" cy="-62" r="10" fill="#fff" {O4}/><circle cx="95" cy="-62" r="5" fill="{K}"/>')
         + f'<path d="M100 -40 Q108 -32 100 -26" fill="none" stroke="{K}" stroke-width="3"/><path d="M76 -80 Q60 -150 10 -170 M86 -80 Q100 -150 140 -170" fill="none" stroke="{K}" stroke-width="4"/>')
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{g}</g>'

def sissy(x, y, s=1, flip=False):
    return snake(x, y, s, "#ffb627", "#e0703a", flip)

def heron(x, y, s=1, flip=False):
    f = -1 if flip else 1
    g = (f'<path d="M-10 0 V-120 M20 0 V-120" stroke="#e8a06b" stroke-width="7"/><ellipse cx="0" cy="-160" rx="70" ry="46" fill="#ffffff" {O}/>'
         + f'<path d="M40 -190 Q90 -260 50 -300 Q30 -320 40 -340" fill="none" stroke="{K}" stroke-width="26"/><path d="M40 -190 Q90 -260 50 -300 Q30 -320 40 -340" fill="none" stroke="#fff" stroke-width="16"/>'
         + f'<circle cx="46" cy="-350" r="26" fill="#fff" {O}/><path d="M66 -356 L130 -346 L66 -340 Z" fill="#ffd23f" {O4}/>' + part("blink", f'<circle cx="54" cy="-356" r="5" fill="{K}"/>'))
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{g}</g>'

def gator(x, y, s=1, flip=False):
    f = -1 if flip else 1
    c = "#5fb34a"
    g = (f'<path d="M-200 0 Q-150 -40 -40 -40 Q60 -46 150 -30 L220 -20 Q230 0 150 4 H-200 Z" fill="{c}" {O}/>'
         + "".join(f'<path d="M{bx} -40 l14 -16 l14 16" fill="{c}" {O4}/>' for bx in range(-150, 60, 40))
         + f'<circle cx="120" cy="-46" r="16" fill="{c}" {O}/>' + part("blink", f'<circle cx="124" cy="-50" r="7" fill="#fff"/><circle cx="125" cy="-50" r="3.5" fill="{K}"/>')
         + "".join(f'<path d="M{tx} -6 l6 -10 l6 10" fill="#fff"/>' for tx in range(140, 214, 16)))
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{g}</g>'

def swamp(bg="#e8f2c4", wy=430, water="#6fb8a8"):
    return (f'<rect width="600" height="600" fill="{bg}"/><rect y="{wy}" width="600" height="{600 - wy}" fill="{water}"/><path d="M0 {wy} H600" stroke="{K}" stroke-width="6"/>'
            + part("drift", "".join(f'<path d="M{rx} {ry} q20 -8 40 0 t40 0" fill="none" stroke="#fff" stroke-width="4" opacity=".7"/>' for rx, ry in ((60, wy + 60), (380, wy + 100), (220, wy + 140)))))

def reedsclump(x, y, n=5, h=200):
    return part("tilt", "".join(f'<path d="M{x + i * 16} {y} Q{x + i * 16 + (i % 3 - 1) * 16} {y - h * .6} {x + i * 16 + (i % 3 - 1) * 30} {y - h - (i % 2) * 30}" fill="none" stroke="{K}" stroke-width="12"/>'
                                f'<path d="M{x + i * 16} {y} Q{x + i * 16 + (i % 3 - 1) * 16} {y - h * .6} {x + i * 16 + (i % 3 - 1) * 30} {y - h - (i % 2) * 30}" fill="none" stroke="#6cc04a" stroke-width="6"/>' for i in range(n))
                + f'<path d="M{x + 30} {y} V{y - h - 40}" stroke="#3f8f3a" stroke-width="6"/><rect x="{x + 22}" y="{y - h - 90}" width="16" height="56" rx="8" fill="#a0683a" {O4}/>', "50% 100%")

def logs(x, y, w=360):
    return f'<rect x="{x - w / 2}" y="{y - 60}" width="{w}" height="60" rx="30" fill="#a0683a" {O}/><ellipse cx="{x + w / 2 - 20}" cy="{y - 30}" rx="20" ry="28" fill="#d9a86a" {O}/>'

def bubble_say(x, y, words, size=34, w=None):
    return bubble(x, y, words, size)

BOOM, SNAPC, ZING, HISS = "#7c4dff", "#ef4b3c", "#5aa02a", "#ff8a1f"

P = {}
# cover: Gabby zings on Ben's head, sound words flying
P["cover"] = svg("#fff3b0", swamp("#fff3b0", 470) + logs(300, 560, 420) + ben(300, 520, 1.0) + gabby(300, 250, .55, fiddle=True)
    + soundword(110, 130, "zing!", 40, "#fff", burst=ZING) + soundword(480, 150, "zing!", 40, "#fff", burst=ZING))

# p3 "The swamp is too quiet," said Ben Bear. "We need more fun."  Ben slumps on a log by still water, chin on paws
P["p3"] = svg("#d9e8d0", swamp("#d9e8d0", 420) + reedsclump(470, 430) + logs(260, 470, 420) + ben(250, 440, .9)
    + snap(470, 560, .5) + text(300, 110, "...", 70, "#9aa3ad"))

# p4 "A band would be fun," said Snap the crayfish.  Snap pops up in the reeds, claws raised, with a music note
P["p4"] = svg("#f2e2d0", swamp("#f2e2d0", 470, "#7cc0b0") + reedsclump(60, 480, 6, 260) + reedsclump(440, 480, 6, 280) + snap(300, 470, 1.4) + notes([(470, 160, 1.2), (130, 120, 1)], SNAPC))

# p5 "A band!" Gabby Grasshopper said. "What can we play?"  Gabby on a log, one arm up
P["p5"] = svg("#dff2e2", swamp("#dff2e2", 460) + logs(300, 520, 460) + gabby(300, 460, 1.5) + reedsclump(510, 470, 4, 200) + notes([(120, 160, 1)], ZING))

# p6 "I could snap my claws like this," said Snap. Snap-snap, snap-snap.  Snap snaps; Ben and Sissy look surprised
P["p6"] = svg("#e8f2c4", swamp() + logs(380, 440, 360) + ben(420, 410, .6) + sissy(140, 560, .9) + snap(320, 560, .8)
    + soundword(220, 170, "SNAP!", 54, "#fff", burst=SNAPC) + soundword(120, 320, "SNAP!", 34, "#fff", burst=SNAPC))

# p7 "I can play my belly," said Ben. "It can go boom-boom."  Ben drums his round belly on the log
P["p7"] = svg("#d8ecf2", swamp("#d8ecf2", 470) + logs(300, 560, 480) + ben(300, 530, 1.1) + soundword(120, 130, "BOOM!", 50, "#fff", burst=BOOM) + soundword(470, 110, "BOOM!", 56, "#fff", burst=BOOM))

# p8 "I can play my legs," said Gabby. "They can zing-zing-zing."  Close-up: Gabby rubs her legs like a fiddle
P["p8"] = svg("#fff3b0", f'<circle cx="300" cy="320" r="240" fill="#fff9d6"/>' + gabby(300, 420, 2.2, fiddle=True)
    + soundword(110, 120, "zing!", 40, "#fff", burst=ZING) + soundword(480, 110, "zing!", 44, "#fff", burst=ZING) + soundword(500, 520, "zing!", 36, "#fff", burst=ZING))

# p9 "I can go sissssss with my tongue!" said Sissy Snake.  Sissy coils by the water, tongue out
P["p9"] = svg("#f2ecd0", swamp("#f2ecd0", 480) + reedsclump(40, 490, 5, 220) + sissy(300, 520, 1.6)
    + text(300, 200, "Sssss!", 80, HISS, extra=f'stroke="{K}" stroke-width="3"'))

# p10 "Then we can make music!" said Gabby. "It will be fun!"  The four band members gather on the bank
P["p10"] = svg("#e8f2c4", swamp("#e8f2c4", 470) + logs(300, 500, 520) + ben(160, 470, .6) + gabby(330, 440, .8) + snap(470, 490, .6) + sissy(260, 580, .7)
    + notes([(250, 150, 1.2), (330, 110, 1), (410, 160, 1.1)], BOOM))

# p11 What is that sound? Where is it coming from? It's swamp music!  A heron, a frog and a gator look up at the noise
P["p11"] = svg("#dff2e2", swamp("#dff2e2", 420) + reedsclump(500, 430, 5, 220) + heron(150, 430, .9) + frog(360, 460, .6) + gator(320, 560, .9)
    + soundword(420, 120, "BOOM!", 40, "#fff", burst=BOOM) + soundword(250, 90, "SNAP!", 32, "#fff", burst=SNAPC) + soundword(520, 260, "zing!", 30, "#fff", burst=ZING))

# p12 Snap-snap, boom-boom, sissssss, and zing-zing-zing. The whole swamp came to dance and sing.  Everyone dances
P["p12"] = svg("#ffe9c9", swamp("#ffe9c9", 450) + logs(300, 470, 520) + part("bob", ben(300, 440, .65) + gabby(470, 260, .7, fiddle=True) + snap(140, 450, .55))
    + heron(530, 500, .6, flip=True) + frog(90, 560, .5, "up") + gator(330, 580, .7) + sissy(150, 330, .55)
    + notes([(100, 120, 1), (300, 90, 1.2), (480, 120, 1)], BOOM) + stars([(220, 180, 1), (400, 200, 1)]))

save("swamp-music", P)
