"""Bananas Sometimes — new pictures for Picture books 3rd.
A monkey (from make_in.py) and a girl play with bananas: a bunch like a waving hand, a banana boat
with a mouse sailor, a banana drawing a line like a pencil, a bunch hanging like a spider, the monkey
on a banana phone, a plate face with a banana smile and then a banana frown, and a banana picnic.
Moving parts: hands wave, boats bob, eyes blink, the spider swings, ring lines twinkle."""
import common, math, re
from b3lib import *
import kids as KD
import make_in as MI
old = borrow("make_opposites.py", ["mouse"]) | borrow("make_classroom.py", ["pencil"])

def monkey(x, y, s=1, arms="up", rot=0):
    g = MI.monkey(x, y, s, arms, rot)
    return re.sub(r'(<circle cx="-18" cy="-86".*?<circle cx="21" cy="-89" r="3" fill="#fff"/>)', lambda m: part("blink", m.group(1)), g)

GIRL = KD.P(style="braids", hair="#2b2118", shirt="#2f9be1", bow="#ff5fa2")
SK = "#c98a5a"

def table(y=470, c="#d99a5b"):
    return f'<rect x="-10" y="{y}" width="620" height="{620-y}" fill="{c}" {O}/><path d="M-10 {y+40} H610" stroke="#b97a3e" stroke-width="5"/>'

def ring(x, y):
    return part("twinkle", "".join(f'<path d="M{x+math.cos(a)*40:.0f} {y+math.sin(a)*40:.0f} L{x+math.cos(a)*64:.0f} {y+math.sin(a)*64:.0f}" stroke="#ef4b3c" stroke-width="7"/>' for a in (-2.4, -1.9, -1.4)))

P = {}
# cover: a monkey and a big smiling bunch of bananas
P["cover"] = svg("#fff6c8", f'<rect width="600" height="600" fill="#fff6c8"/>'
    + "".join(f'<ellipse cx="{x}" cy="{y}" rx="70" ry="26" transform="rotate({r} {x} {y})" fill="#6cc04a" {O4}/>' for x, y, r in ((60, 60, 30), (540, 70, -30), (580, 160, -60)))
    + table(450, "#c98a4b") + bunch(200, 470, 1.2, -10) + banana(330, 520, .55, -5, True)
    + part("tilt", monkey(450, 330, .95, "wave"), "50% 100%"))

# p3 like hands: the girl waves; the bunch held up beside her hand looks just like it
wave = part("wag", KD.arm("M150 230 Q220 140 200 30", GIRL["shirt"], 200, 20, SK), "0% 100%")
P["p3"] = svg("#e8f7ff", f'<rect width="600" height="600" fill="#e8f7ff"/>' + cloud(110, 80, .8)
    + KD.kid(GIRL, SK, "happy", 220, 330, .85, arms=wave)
    + part("wag", bunch(470, 360, .9, 10), "50% 100%") + table(500))

# p4 like boats: a mouse sails a banana boat across the pond
sail = f'<path d="M300 180 V380" stroke="{K}" stroke-width="8"/><path d="M306 190 L420 330 H306 Z" fill="#fff" {O}/><path d="M300 180 l-40 14 l40 14 Z" fill="#ef4b3c" {O4}/>'
P["p4"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + sun(510, 90, 40, face=True) + cloud(120, 100, .8)
    + f'<rect x="-10" y="380" width="620" height="230" fill="#5ac8f5" {O}/>'
    + part("bob", sail + old["mouse"](250, 385, .9) + banana(300, 400, 1.6, 0), "50% 100%")
    + part("drift", "".join(f'<path d="M{x} {y} q20 -12 40 0 t40 0" fill="none" stroke="#fff" stroke-width="6"/>' for x, y in ((60, 520), (420, 560), (200, 580)))))

# p5 like pencils: a banana stands on the paper next to a real pencil, drawing a wavy line
paper = f'<g transform="rotate(-4 300 420)"><rect x="70" y="290" width="460" height="260" rx="10" fill="#fff" {O}/>' + "".join(f'<path d="M100 {y} H500" stroke="#bfe0ff" stroke-width="3"/>' for y in range(340, 540, 40)) + '</g>'
P["p5"] = svg("#f2eaff", f'<rect width="600" height="600" fill="#f2eaff"/>' + table(260, "#e8b468") + paper
    + f'<path d="M110 470 q30 -40 60 0 t60 0 t60 0" fill="none" stroke="#e0a800" stroke-width="10"/>'
    + part("tilt", banana(330, 330, 1.0, -60, True), "0% 100%") + old["pencil"](480, 380, .9, 30))

# p6 like spiders: a bunch hangs upside down from a thread, with eyes and wiggly legs
spider = (f'<path d="M300 0 V200" stroke="{K}" stroke-width="4"/>' + bunch(300, 210, 1.05, 180, 6)
          + part("blink", f'<circle cx="280" cy="230" r="14" fill="#fff" {O4}/><circle cx="320" cy="230" r="14" fill="#fff" {O4}/><circle cx="282" cy="232" r="6" fill="{K}"/><circle cx="322" cy="232" r="6" fill="{K}"/>'))
web = "".join(f'<path d="M0 0 L{math.cos(a)*220:.0f} {math.sin(a)*220:.0f}" stroke="#fff" stroke-width="3"/>' for a in [i * math.pi / 10 for i in range(6)]) + "".join(f'<path d="M{r} 0 Q{r*.7:.0f} {r*.3:.0f} {r*.81:.0f} {r*.59:.0f} Q{r*.5:.0f} {r*.6:.0f} {r*.31:.0f} {r*.95:.0f}" fill="none" stroke="#fff" stroke-width="3"/>' for r in (80, 140, 200))
P["p6"] = svg("#3d3a6b", f'<rect width="600" height="600" fill="#3d3a6b"/>' + f'<g opacity=".7">{web}</g>'
    + f'<circle cx="500" cy="90" r="44" fill="#fff6c8" {O}/>' + stars(((420, 60, .6), (560, 190, .5)))
    + part("tilt", spider, "50% 0%")
    + f'<rect x="-10" y="500" width="620" height="110" fill="#4a7a3a" {O}/>'
    + KD.kid(KD.P(style="cap", cap="#ffd23f", shirt="#ef4b3c"), "#f3cfa8", "scared", 470, 520, .55))

# p7 like telephones: the monkey chats on a banana phone
P["p7"] = svg("#ffe9f0", f'<rect width="600" height="600" fill="#ffe9f0"/>'
    + f'<rect x="60" y="80" width="170" height="130" rx="12" fill="#cfeaff" {O}/>' + table(470, "#b97a3e")
    + f'<rect x="200" y="300" width="200" height="190" rx="40" fill="#7c4dff" {O}/>'
    + monkey(300, 330, 1.15, "wave") + banana(395, 200, .5, 65)
    + ring(470, 230) + ring(150, 300))

# p8 like smiles: a plate face — grape eyes, a strawberry nose and a banana smile
grapes = lambda x, y: "".join(f'<circle cx="{x+dx}" cy="{y+dy}" r="18" fill="#7c4dff" {O4}/>' for dx, dy in ((0, 0),))
face = lambda: grapes(240, 230) + grapes(360, 230) + part("blink", f'<circle cx="246" cy="224" r="5" fill="#fff"/><circle cx="366" cy="224" r="5" fill="#fff"/>') + f'<path d="M300 260 l-20 40 h40 Z" fill="#ef4b3c" {O4}/>'
P["p8"] = svg("#e9fbe9", f'<rect width="600" height="600" fill="#e9fbe9"/>' + table(470, "#9ccf5a")
    + plate(300, 300, 210) + face() + part("bob", banana(300, 360, .95, 0), "50% 50%")
    + f'<g transform="translate(100 520)">{spoon(0, 0, .6, -20)}</g>' + stars(((520, 120, .9), (80, 120, .7))))

# p9 like frowns: the same plate face, the banana turned over into a frown, a grey cloud above
P["p9"] = svg("#e6ebf2", f'<rect width="600" height="600" fill="#e6ebf2"/>' + table(470, "#b9c3cf")
    + plate(300, 320, 210) + f'<g transform="translate(0 20)">{face()}</g>' + banana(300, 420, .95, 180)
    + greycloud(470, 90, .9) + rain(6, "#5aa9e6", 120, 200, 3))

# p10 always good to eat: the girl and the monkey share a banana snack
P["p10"] = svg("#fff3d6", f'<rect width="600" height="600" fill="#fff3d6"/>'
    + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffe08a" opacity=".7"/>' for x, y, r in ((90, 110, 60), (520, 90, 50)))
    + KD.kid(GIRL, SK, "excited", 190, 280, .75) + monkey(440, 300, .95, "down")
    + table(450) + bunch(330, 480, .75, 0) + banana(120, 520, .5, -10) + banana(480, 525, .5, 10)
    + stars(((300, 120, .8), (40, 300, .6), (570, 260, .6))))

save("bananas-sometimes", P)
