"""Light and Heavy — new pictures for Picture books 3rd.
Kai (a new boy in a yellow top) tries to lift things in the garden: a huge dog (no!) and a puppy (yes),
a boulder (no) and a pebble (yes), a log (no) and a stick (yes), and his dad (no) — but Dad can lift Kai!
The cover is a see-saw with Kai up high and a big rock down low.
Moving parts: strain lines and sweat drops twinkle, light things bob up, tails wag, eyes blink."""
import common, math
from b3lib import *
import animals as A, kids as KD

KAI = KD.P(style="messy", hair="#2b2118", shirt="#ffd23f")
KSK = "#c98a5a"
DAD = KD.P(style="short", hair="#2b2118")

def kai(expr, x, y, s=.45, wave=False):
    return KD.fullkid(x, y, s, KAI, KSK, wear=("shirt", "pants", "shoes"), expr=expr, wave=wave, colors=dict(shirt="#ffd23f", pants="#3f6fb5", shoes="#2f9be1"))

def strain(x, y):
    return part("twinkle", f'<path d="M{x-40} {y} l-20 -10 M{x-40} {y+20} l-24 0 M{x+40} {y} l20 -10 M{x+40} {y+20} l24 0" stroke="{K}" stroke-width="6"/>'
                f'<path d="M{x+50} {y-40} q-10 16 0 22 q10 -6 0 -22" fill="#8fd0f5" stroke="#2f7de1" stroke-width="3"/>')

def yard(bg="#e8f7ff", gy=430):
    return f'<rect width="600" height="600" fill="{bg}"/>' + cloud(110, 80, .8) + cloud(480, 70, .7) + f'<path d="M-10 {gy} Q300 {gy-40} 610 {gy} V610 H-10 Z" fill="#8bd46a" {O}/>'

def hold_up(item, x, y, s=.75, expr="happy"):
    """Kai (bust) holds something up with both hands"""
    arms = (KD.arm("M-150 250 Q-190 40 -110 -150", KAI["shirt"], -106, -160, KSK) + KD.arm("M150 250 Q190 40 110 -150", KAI["shirt"], 106, -160, KSK))
    return KD.kid(KAI, KSK, expr, x, y, s, arms=part("bob", f'<g transform="translate(0 -175)">{item}</g>', "50% 100%") + arms)

def hug(item, x, y, s=.75, expr="happy"):
    arms = KD.arm("M-150 250 Q-120 212 -70 214", KAI["shirt"], -64, 212, KSK) + KD.arm("M150 250 Q120 212 70 214", KAI["shirt"], 64, 212, KSK)
    return KD.kid(KAI, KSK, expr, x, y, s, arms=part("bob", f'<g transform="translate(0 190)">{item}</g>', "50% 100%") + arms)

P = {}
# cover: a see-saw, Kai up high and a big rock down low
plank = f'<g transform="rotate(18 300 470)"><rect x="60" y="455" width="480" height="28" rx="12" fill="#ef4b3c" {O}/></g>'
P["cover"] = svg("#e8f7ff", yard() + f'<path d="M260 540 L300 470 L340 540 Z" fill="#9aa3ad" {O}/>' + plank
    + kai("excited", 130, 418, .35, "both") + rock(470, 530, 1.3, "#9aa3ad"))

# p3 this dog is heavy: Kai pushes a huge sleepy dog
P["p3"] = svg("#fff6dc", yard("#fff6dc") + A.critter(360, 590, 1.6, "dog", (("#c98a4b", "#6b4a2a"), ("#f3dcb8", "#c98a4b")))
    + kai("mad", 140, 580, .5) + strain(140, 330))

# p4 this dog is light: Kai holds a little puppy up
P["p4"] = svg("#f0fbe6", yard("#f0fbe6") + hold_up(A.critter(0, 0, .85, "dog"), 300, 420, .62, "excited") + stars(((110, 200, .7), (500, 220, .6)), "#fff36b"))

# p5 this rock is heavy: a giant boulder
P["p5"] = svg("#eef3f8", yard("#eef3f8", 420) + rock(370, 560, 2.6, "#b8b0a6") + f'<path d="M300 420 q20 20 40 10 M420 470 q20 -14 40 0" fill="none" stroke="#8a8278" stroke-width="5"/>'
    + kai("mad", 140, 580, .5) + strain(140, 330))

# p6 this rock is light: a smooth little pebble held up high
pebble = f'<ellipse cx="0" cy="0" rx="46" ry="32" fill="#9aa3ad" {O}/><ellipse cx="-14" cy="-10" rx="14" ry="7" fill="#fff" opacity=".5"/>'
P["p6"] = svg("#eef3f8", yard("#eef3f8") + hold_up(pebble, 300, 420, .62, "happy") + rock(90, 560, .5) + rock(520, 570, .4))

# p7 this log is heavy: a long fallen log
log = f'<rect x="150" y="470" width="420" height="100" rx="50" fill="#a0683a" {O}/><ellipse cx="560" cy="520" rx="30" ry="50" fill="#d9a86c" {O}/><path d="M540 520 a20 30 0 1 0 0.1 0" fill="none" stroke="#a0683a" stroke-width="4"/>'
P["p7"] = svg("#e9f7ef", yard("#e9f7ef", 420) + pine(560, 440, .8) + log + kai("mad", 100, 585, .5) + strain(100, 335))

# p8 this stick is light: Kai holds a stick over his head
stick = f'<path d="M-170 0 L170 -10" stroke="{K}" stroke-width="20"/><path d="M-170 0 L170 -10" stroke="#a0683a" stroke-width="10"/><path d="M60 -4 l30 -30" stroke="{K}" stroke-width="8"/><ellipse cx="96" cy="-40" rx="16" ry="8" fill="#5bbf4a" {O4}/>'
P["p8"] = svg("#fff3e0", yard("#fff3e0") + tree(90, 440, .6) + hold_up(stick, 300, 420, .62, "excited"))

# p9 Dad is heavy: Kai hugs Dad's leg and tries to lift him
P["p9"] = svg("#e8f7ff", yard() + KD.fullkid(380, 580, .9, DAD, "#a8673f", wear=("shirt", "pants", "shoes"), expr="happy", colors=dict(shirt="#2f9be1", pants="#3b4a8f", shoes="#2b2b2b"))
    + kai("mad", 230, 585, .45) + strain(230, 360))

# p10 I am light: Dad lifts Kai high in the air like an aeroplane
flying = f'<g transform="translate(300 246) rotate(-90) translate(0 100)">' + kai("excited", 0, 0, .36, "both") + '</g>'
P["p10"] = svg("#e6f4ff", yard("#e6f4ff") + sun(510, 90, 36, face=True)
    + KD.fullkid(300, 600, .65, DAD, "#a8673f", wear=("shirt", "pants", "shoes"), expr="excited", wave="both", colors=dict(shirt="#2f9be1", pants="#3b4a8f", shoes="#2b2b2b"))
    + part("bob", flying, "50% 100%") + stars(((90, 200, .7), (520, 240, .6)), "#fff36b"))

save("light-and-heavy", P)
