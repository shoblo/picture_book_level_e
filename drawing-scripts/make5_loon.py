"""Little Loon — new pictures for Picture books 5th.
A loon family on a lake through one day — misty morning, bright noon, golden evening: Little Loon gets cold
and rides on Papa, gets sleepy and naps on Mama, swims off alone among the reeds, is found, and says he got lonely.
Papa has a green sheen on his head, Mama a softer black, so they are easy to tell apart.
Moving parts: eyes blink, wings flap, ripples drift, reeds tilt, z's and stars twinkle."""
from b5lib import *

def loon(x, y, s=1, flip=False, head="#1d2a24", sleepy=False, wings=False, beak_open=False):
    """an adult loon floating, facing right, waterline at y"""
    f = -1 if flip else 1
    spots = "".join(f'<rect x="{sx}" y="{sy}" width="9" height="9" fill="#fff"/>' for sx in range(-120, 60, 22) for sy in range(-62, -20, 18) if (sx // 22 + sy // 18) % 2 == 0)
    eye = (f'<path d="M64 -142 q10 6 20 0" fill="none" stroke="#fff" stroke-width="5"/>' if sleepy
           else part("blink", f'<circle cx="74" cy="-142" r="10" fill="#e0302a" {O4}/><circle cx="76" cy="-142" r="4" fill="{K}"/>'))
    beak = (f'<path d="M100 -140 L176 -136 L100 -128 Z M100 -128 L170 -116 L98 -118 Z" fill="#2b2f33" {O4}/>' if beak_open
            else f'<path d="M100 -142 L180 -128 L100 -122 Z" fill="#2b2f33" {O4}/>')
    wing = (part("flap", f'<path d="M-30 -80 Q-80 -200 -170 -196 Q-150 -150 -120 -130 Q-140 -120 -150 -96 Q-100 -90 -50 -50 Z" fill="#1d2a24" {O}/>' + "".join(f'<rect x="{-120 + k * 20}" y="{-170 + k * 24}" width="8" height="8" fill="#fff"/>' for k in range(4)), "100% 100%") if wings else "")
    g = (wing + f'<path d="M-170 -30 Q-150 -90 -40 -90 Q60 -94 90 -50 Q100 -10 60 0 H-150 Q-176 -6 -170 -30 Z" fill="#1d2a24" {O}/>' + spots
         + f'<path d="M-150 0 Q-40 24 70 0 Z" fill="#ffffff" {O4}/>'
         + f'<path d="M40 -60 Q40 -120 60 -150 Q80 -176 110 -150 Q114 -120 90 -60 Z" fill="{head}" {O}/>'
         + "".join(f'<path d="M{48 + k * 8} -96 l14 -6" stroke="#fff" stroke-width="4"/>' for k in range(4)) + eye + beak)
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{g}</g>'

def chick(x, y, s=1, flip=False, sleepy=False, shiver=False, talk=False):
    """a fluffy grey-brown loon chick, waterline (or seat) at y, facing right"""
    f = -1 if flip else 1
    eye = f'<path d="M30 -78 q8 6 16 0" fill="none" stroke="{K}" stroke-width="4"/>' if sleepy else part("blink", f'<circle cx="38" cy="-80" r="7" fill="{K}"/><circle cx="40" cy="-82" r="2.5" fill="#fff"/>')
    beak = (part("talk", f'<path d="M58 -82 L92 -78 L58 -70 Z" fill="#e8c36a" {O4}/><path d="M58 -70 L88 -64 L58 -64 Z" fill="#e8c36a" {O4}/>', "0% 50%") if talk
            else f'<path d="M58 -82 L92 -74 L58 -66 Z" fill="#e8c36a" {O4}/>')
    sh = part("twinkle", f'<path d="M-90 -60 l-14 -6 M-92 -40 l-16 0 M100 -40 l14 -4" stroke="#7cc7ff" stroke-width="5"/>') if shiver else ""
    g = (f'<path d="M-70 -10 Q-80 -60 -20 -60 Q20 -64 30 -40 Q20 -100 50 -104 Q76 -104 66 -60 Q90 -30 50 0 H-60 Q-76 -2 -70 -10 Z" fill="#a39684" {O}/>'
         + f'<path d="M-50 -40 q10 -6 20 0 M-20 -46 q10 -6 20 0" fill="none" stroke="#7c705f" stroke-width="4"/>' + eye + beak + sh)
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{g}</g>'

def lake(sky_top, sky_bot, water="#5fb8d6", wy=360, hill="#6cc04a", hill2="#4fa53a"):
    return (f'<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky_top}"/><stop offset="1" stop-color="{sky_bot}"/></linearGradient></defs>'
            f'<rect width="600" height="{wy}" fill="url(#sky)"/><path d="M0 {wy - 40} Q150 {wy - 110} 320 {wy - 50} T620 {wy - 60} V{wy} H0 Z" fill="{hill2}" {O}/>'
            f'<path d="M0 {wy - 10} Q200 {wy - 60} 400 {wy - 20} T620 {wy - 30} V{wy} H0 Z" fill="{hill}" {O}/>'
            f'<rect y="{wy}" width="600" height="{600 - wy}" fill="{water}"/><path d="M0 {wy} H600" stroke="{K}" stroke-width="6"/>')

def ripples(pts, c="#ffffff"):
    return part("drift", "".join(f'<path d="M{x - 50} {y} q25 -10 50 0 t50 0" fill="none" stroke="{c}" stroke-width="5" opacity=".8"/>' for x, y in pts))

def reeds(x, y, n=6, s=1, cattails=2):
    g = "".join(f'<path d="M{x + i * 18} {y} Q{x + i * 18 + (i % 3 - 1) * 20} {y - 120 * s} {x + i * 18 + (i % 3 - 1) * 40} {y - (170 + (i % 2) * 40) * s}" fill="none" stroke="{K}" stroke-width="14"/>'
                f'<path d="M{x + i * 18} {y} Q{x + i * 18 + (i % 3 - 1) * 20} {y - 120 * s} {x + i * 18 + (i % 3 - 1) * 40} {y - (170 + (i % 2) * 40) * s}" fill="none" stroke="#5bbf4a" stroke-width="7"/>' for i in range(n))
    g += "".join(f'<path d="M{x + 30 + k * 50} {y} V{y - 230 * s}" stroke="#3f8f3a" stroke-width="6"/><rect x="{x + 22 + k * 50}" y="{y - 260 * s}" width="16" height="{60 * s}" rx="8" fill="#a0683a" {O4}/>' for k in range(cattails))
    return part("tilt", g, "50% 100%")

def lilypad(x, y, rx=60, flower=True):
    g = f'<path d="M{x} {y} L{x + rx * .9:.0f} {y - 8} A{rx} {rx * .3:.0f} 0 1 1 {x + rx * .9:.0f} {y + 4} Z" fill="#6cc04a" {O4}/>'
    if flower:
        g += "".join(f'<path d="M{x} {y - 10} q{dx} -40 {dx * 2} -10 Z" fill="#ff9fd0" {O4}/>' for dx in (-14, 0, 14))
    return g

def zzz_(x, y):
    return part("twinkle", text(x, y, "z", 38, "#7c4dff") + text(x + 24, y - 28, "z", 28, "#7c4dff") + text(x + 42, y - 50, "z", 20, "#7c4dff"))

PAPA, MAMA = "#123a2c", "#1d2a24"

P = {}
# cover: Mama and Papa touch beaks over Little Loon among the reeds at sunset
P["cover"] = svg("#f6c9a8", lake("#c9a2e8", "#ffd2a8", "#7cc7d8", 380) + reeds(20, 420, 5) + reeds(470, 420, 6)
    + loon(170, 470, .8, head=PAPA) + loon(430, 470, .8, flip=True) + chick(300, 490, .7) + ripples([(150, 520), (420, 540)]))

# p3 Little Loon went swimming with Papa. Little Loon got so cold.  Misty morning; the chick shivers beside Papa
P["p3"] = svg("#dfe8f2", lake("#cfd9e8", "#eef2f6", "#7ab3c8", 330) + house(80, 300, 60, 40, "#d9443a", "#7a3a30") + loon(330, 440, 1.0, head=PAPA)
    + chick(110, 470, .8, shiver=True) + ripples([(120, 500), (380, 520), (250, 560)]))

# p4 "Hop on and get warm," said Papa. Little Loon did.  The chick snuggles on Papa's back by a lily pad
P["p4"] = svg("#ffe9c9", lake("#bfe6ff", "#fff1d6", "#5fb8d6", 300) + loon(300, 460, 1.15, head=PAPA) + chick(250, 396, .7)
    + lilypad(110, 540) + reeds(500, 380, 4, .8, 1) + sun(90, 90, 34))

# p5 Little Loon went swimming with Mama. Little Loon got so sleepy.  Noon; the chick yawns next to Mama, a dragonfly zips past
P["p5"] = svg("#cfeaff", lake("#9fd8ff", "#dff3ff", "#4fb3d8", 360) + reeds(20, 400, 5) + loon(380, 470, 1.0, flip=True) + chick(160, 490, .75, sleepy=True)
    + dragonfly(470, 140, .4) + ripples([(200, 540), (420, 560)]))

# p6 "Hop on and sleep," said Mama. Little Loon did.  The chick naps on Mama's back, z's floating up
P["p6"] = svg("#e8f0ff", lake("#bcd4ff", "#e8f0ff", "#6fbfd6", 340) + smallcloud(160, 90, 1.1) + loon(300, 470, 1.1, sleepy=False) + chick(240, 410, .62, sleepy=True)
    + zzz_(300, 300) + ripples([(150, 540), (440, 520)]))

# p7 Little Loon swam all alone.  Just the chick among tall reeds and cattails
P["p7"] = svg("#e9f7ef", lake("#d9f2c9", "#f2fbe9", "#7ccbd8", 420) + reeds(0, 470, 7, 1.2, 2) + reeds(380, 470, 7, 1.2, 1)
    + chick(290, 500, 1.2) + ripples([(290, 540), (200, 570)]))

# p8 "Where is he?" said Mama. "Where is he?" said Papa.  Both parents rise up flapping, looking all round
P["p8"] = svg("#ffe2ea", lake("#c9a2e8", "#ffe2ea", "#6fbfd6", 300) + loon(180, 480, .85, head=PAPA, wings=True) + loon(430, 470, .85, flip=True, wings=True)
    + text(300, 120, "?", 90, "#7c4dff", extra=f'stroke="{K}" stroke-width="4"') + ripples([(180, 520), (430, 520)]))

# p9 "There he is!" they said.  Evening glow; the parents spot him paddling out from the cattails
P["p9"] = svg("#ffd9a8", lake("#ff9f6b", "#ffe2a8", "#5fb0d0", 340) + reeds(0, 380, 6, 1, 2) + loon(380, 470, .9, flip=True, beak_open=True) + loon(510, 420, .6, flip=True, head=PAPA)
    + chick(140, 520, .7) + stars([(200, 120, 1.2), (260, 80, .8)]) + ripples([(150, 560), (400, 520)]))

# p10 "Did you get sleepy?" said Mama. "Did you get cold?" said Papa. "I got lonely," said Little Loon.  All three together at dusk
P["p10"] = svg("#d9c8f2", lake("#7c6fd0", "#ffc9a8", "#5f9fd0", 330) + stars([(80, 60, 1), (500, 80, 1.2), (300, 40, .8)])
    + loon(170, 480, .85, head=PAPA) + loon(440, 480, .85, flip=True) + chick(300, 500, .75, talk=True) + heart(300, 360, .5) + ripples([(300, 560)]))

save("little-loon", P)
