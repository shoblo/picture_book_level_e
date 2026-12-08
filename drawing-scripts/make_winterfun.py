"""Winter Fun — new pictures for Picture books 3rd.
Four friends dressed for the snow: woolly hats with pompoms, big boots, long scarves blowing in the
wind, mittens on a washing line, puffy snow pants for jumping, warm coats for a snowball fight, two
sleds racing down a hill, and everyone cheering round a snowman.
Moving parts: snow drifts, pompoms bob, scarf ends wag, kids bounce, snowballs fly, sleds slide."""
import common, math
from b3lib import *
import kids as KD

w = borrow("make_winter.py", ["snowman", "sled", "mitten", "flake"])

# the four friends: (look, skin)
MIA = (KD.P(style="braids", hair="#2b2118", bow="#ef4b3c"), "#8a5a3a")
SAM = (KD.P(style="messy", hair="#d9a43a"), "#f3cfa8")
LEE = (KD.P(style="short", hair="#2b2118"), "#e8b48a")
ZOE = (KD.P(style="long", hair="#c0601e"), "#f6c9a0")

def beanie(c="#ef4b3c", c2="#fff", pom="#ffd23f"):
    """a woolly hat in head coordinates (head radius 98, centre 0 0)"""
    return part("bob", f'<path d="M-104 -46 Q-108 -166 0 -172 Q108 -166 104 -46 Z" fill="{c}" {O}/><rect x="-110" y="-74" width="220" height="40" rx="14" fill="{c2}" {O}/>'
                + "".join(f'<path d="M{bx} -150 v60" stroke="{c2}" stroke-width="6" opacity=".6"/>' for bx in (-50, 0, 50))
                + f'<circle cx="0" cy="-180" r="28" fill="{pom}" {O}/>')

def kidhead(who, x, y, s, expr="happy", hat=("#ef4b3c", "#fff", "#ffd23f"), scarf=None):
    p, skin = who
    sc = ""
    if scarf:
        sc = (f'<path d="M-90 80 Q0 120 90 80 L90 120 Q0 160 -90 120 Z" fill="{scarf}" {O}/>'
              + part("wag", f'<path d="M40 110 l10 110 l46 -6 l-16 -110 Z" fill="{scarf}" {O}/><path d="M50 210 l40 -6" stroke="#fff" stroke-width="8"/>', "50% 0%"))
    return f'<g transform="translate({x} {y})">' + KD.kid(p, skin, expr, 0, 0, s, body=False) + f'<g transform="scale({s})">{beanie(*hat) if hat else ""}{sc}</g></g>'

def wk(x, y, s, who, coat="#2f9be1", pants="#3f6fb5", hat=("#ef4b3c", "#fff", "#ffd23f"), scarf="#ffd23f", mitts="#ef4b3c", boots="#7a4a22", wave=False, expr="happy", rot=0):
    """a whole kid in winter clothes, feet at (x, y)"""
    p, skin = who
    base = KD.fullkid(0, 0, 1, p, skin, wear=("jacket", "pants"), expr=expr, wave=wave, colors=dict(jacket=coat, pants=pants))
    puff = (f'<path d="M-76 -380 Q0 -402 76 -380 L84 -228 Q0 -214 -84 -228 Z" fill="{coat}" {O}/><path d="M0 -392 V-222" stroke="{K}" stroke-width="4"/>'
            + "".join(f'<path d="M-80 {py} Q0 {py+12} 80 {py}" fill="none" stroke="{K}" stroke-width="3" opacity=".35"/>' for py in (-340, -290)))
    lh = (-128, -478) if wave == "both" else (-92, -226)
    rh = (128, -478) if wave else (92, -226)
    mit = "".join(f'<ellipse cx="{hx}" cy="{hy}" rx="26" ry="30" fill="{mitts}" {O}/><ellipse cx="{hx + (16 if hx > 0 else -16)}" cy="{hy+8}" rx="10" ry="14" fill="{mitts}" {O4}/>' for hx, hy in (lh, rh)) if mitts else ""
    bt = "".join(f'<path d="M{sx*36-26} -90 H{sx*36+26} V-30 Q{sx*36+50} -30 {sx*36+50} -10 V4 H{sx*36-30} Z" fill="{boots}" {O}/><path d="M{sx*36-30} -4 H{sx*36+50}" stroke="#e6e1d8" stroke-width="8"/>' for sx in (-1, 1))
    sc = (f'<path d="M-50 -410 Q0 -380 50 -410 L52 -380 Q0 -356 -52 -380 Z" fill="{scarf}" {O}/>'
          + part("wag", f'<path d="M20 -384 l8 80 l30 -4 l-8 -80 Z" fill="{scarf}" {O4}/>', "50% 0%")) if scarf else ""
    hatg = f'<g transform="translate(0 -470) scale(.62)">{beanie(*hat)}</g>' if hat else ""
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + base + puff + bt + mit + sc + hatg + '</g>'

def snowfall(n=24, seed=2):
    return part("drift", "".join(f'<circle cx="{(i*89+seed*31) % 600}" cy="{(i*53+seed*17) % 560}" r="{4 + i % 3 * 2}" fill="#fff" {O4}/>' for i in range(n)))

def snowy(bg="#cfe6fb", gy=440):
    return f'<rect width="600" height="600" fill="{bg}"/><path d="M-10 {gy} Q300 {gy-40} 610 {gy} V610 H-10 Z" fill="#ffffff" {O}/>'

def snowball(x, y, r=22):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" {O4}/><path d="M{x-r*.4:.0f} {y-r*.2:.0f} q6 -6 12 0" fill="none" stroke="#c9d6e3" stroke-width="3"/>'

P = {}
# cover: Mia and Sam by a snowman, with a sled
P["cover"] = svg("#cfe6fb", snowy() + pine(70, 450, .8, "#2f7a3a") + w["snowman"](300, 490, .72) + w["sled"](440, 560, .35)
    + wk(130, 570, .5, MIA, coat="#ff5fa2", wave=True) + wk(480, 520, .45, SAM, coat="#3fbf7f", hat=("#2f6fd6", "#fff", "#ef4b3c"), scarf="#ef4b3c", mitts="#ffd23f") + snowfall())

# p3 these are winter hats: four smiling faces, four woolly hats
P["p3"] = svg("#cfe6fb", f'<rect width="600" height="600" fill="#cfe6fb"/>' + snowfall(18, 5)
    + part("bob", kidhead(MIA, 160, 200, .78, "excited", ("#ef4b3c", "#fff", "#ffd23f")))
    + part("bob", kidhead(SAM, 440, 200, .78, "happy", ("#2f6fd6", "#ffd23f", "#ef4b3c")))
    + part("bob", kidhead(LEE, 160, 470, .78, "happy", ("#3fbf7f", "#fff", "#7c4dff")))
    + part("bob", kidhead(ZOE, 440, 470, .78, "excited", ("#9b6bff", "#ff5fa2", "#fff"))))

# p4 these are winter boots: Lee stamps through the snow, a spare pair waits by the door
boot = lambda x, y, c: f'<path d="M{x-40} {y-150} H{x+40} V{y-50} Q{x+90} {y-50} {x+90} {y-16} V{y} H{x-46} Z" fill="{c}" {O}/><path d="M{x-46} {y-6} H{x+90}" stroke="#e6e1d8" stroke-width="12"/><path d="M{x-40} {y-130} H{x+40}" stroke="#fff" stroke-width="10"/>'
P["p4"] = svg("#cfe6fb", snowy(gy=470) + f'<rect x="420" y="140" width="150" height="320" fill="#c98a5a" {O}/><circle cx="440" cy="310" r="8" fill="#ffd23f" {O4}/>'
    + boot(110, 560, "#2f9be1") + boot(230, 570, "#2f9be1")
    + part("hop", wk(370, 585, .6, LEE, coat="#ff9f1c", pants="#2f6fd6", hat=("#3fbf7f", "#fff", "#7c4dff"), boots="#ef4b3c", scarf=None))
    + part("drift", "".join(f'<ellipse cx="{fx}" cy="590" rx="24" ry="8" fill="#dbe8f5"/>' for fx in (300, 420, 520))) + snowfall(12, 8))

# p5 these are winter scarves: Zoe and Mia in the wind, scarves flying
P["p5"] = svg("#cfe6fb", snowy() + tree(520, 440, .55) + part("drift", f'<path d="M40 120 q40 -20 80 0 M60 170 q50 -20 100 0 M420 110 q40 -20 80 0" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round"/>')
    + wk(190, 570, .5, ZOE, coat="#7c4dff", pants="#3f6fb5", hat=("#9b6bff", "#ff5fa2", "#fff"), scarf="#ff5fa2", mitts="#ff5fa2")
    + wk(410, 570, .5, MIA, coat="#ef4b3c", pants="#2b2b6b", hat=("#ffd23f", "#fff", "#ef4b3c"), scarf="#2f9be1", mitts="#2f9be1", wave=True)
    + part("wag", f'<path d="M210 380 q60 -30 120 -10 l-6 30 q-60 -20 -110 8 Z" fill="#ff5fa2" {O4}/><path d="M430 380 q60 -30 120 -10 l-6 30 q-60 -20 -110 8 Z" fill="#2f9be1" {O4}/>', "0% 50%")
    + snowfall(12, 4))

# p6 these are winter mittens: mittens hang on a line, Sam holds up his pair
P["p6"] = svg("#cfe6fb", f'<rect width="600" height="600" fill="#cfe6fb"/><path d="M-10 130 Q300 190 610 130" fill="none" stroke="{K}" stroke-width="5"/>'
    + "".join(part("swing", w["mitten"](mx, 210, .45, mc, 0, mx > 300), "50% 0%") for mx, mc in ((90, "#ef4b3c"), (200, "#2f9be1"), (400, "#ffd23f"), (510, "#3fbf7f")))
    + f'<path d="M-10 470 Q300 430 610 470 V610 H-10 Z" fill="#fff" {O}/>'
    + wk(300, 590, .5, SAM, coat="#3fbf7f", pants="#3f6fb5", hat=("#2f6fd6", "#ffd23f", "#ef4b3c"), scarf="#ffd23f", mitts="#ff9f1c", wave="both"))

# p7 these are winter pants: two kids jump high in puffy snow pants
P["p7"] = svg("#7fc4f5", f'<rect width="600" height="600" fill="#7fc4f5"/>' + cloud(110, 80, .8) + f'<path d="M-10 520 Q300 480 610 520 V610 H-10 Z" fill="#fff" {O}/>'
    + part("hop", wk(170, 460, .48, LEE, coat="#2f9be1", pants="#3fd0f0", hat=("#ef4b3c", "#fff", "#ffd23f"), scarf="#ef4b3c", wave="both", expr="excited", rot=-8))
    + part("hop", wk(430, 430, .48, ZOE, coat="#ff9f1c", pants="#ff5fa2", hat=("#9b6bff", "#fff", "#ff5fa2"), scarf="#9b6bff", wave="both", expr="excited", rot=8))
    + part("drift", "".join(snowball(sx, sy, 8) for sx, sy in ((140, 500), (200, 510), (420, 500), (470, 506)))))

# p8 these are winter coats: a snowball fight in warm coats
P["p8"] = svg("#cfe6fb", snowy() + pine(300, 450, .8, "#2f7a3a")
    + wk(140, 570, .5, MIA, coat="#ef4b3c", pants="#2b2b6b", hat=("#ffd23f", "#fff", "#ef4b3c"), scarf="#2f9be1", wave=True, expr="excited")
    + wk(460, 570, .5, SAM, coat="#2f6fd6", pants="#3f6fb5", hat=("#3fbf7f", "#fff", "#ef4b3c"), scarf="#ffd23f", mitts="#ffd23f", wave=True)
    + part("fly", snowball(260, 230) + snowball(350, 180, 18)) + snowfall(10, 6))

# p9 these are winter sleds: two sleds racing down the hill
def rider(x, y, s, who, coat, hat, rot):
    p, skin = who
    body = (f'<path d="M-60 -10 Q0 -40 120 -20 L120 10 H-60 Z" fill="#3f6fb5" {O}/><path d="M-70 -150 Q-80 -60 -50 0 H40 Q40 -100 20 -150 Z" fill="{coat}" {O}/>'
            f'<path d="M0 -120 Q60 -110 100 -80" fill="none" stroke="{K}" stroke-width="34"/><path d="M0 -120 Q60 -110 100 -80" fill="none" stroke="{coat}" stroke-width="22"/>')
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + w["sled"](30, 40, .55) + body
            + kidhead(who, -20, -200, .62, "excited", hat) + '</g>')
P["p9"] = svg("#cfe6fb", f'<rect width="600" height="600" fill="#cfe6fb"/>' + pine(520, 200, .7, "#2f7a3a") + pine(440, 170, .5, "#2f7a3a")
    + f'<path d="M-10 200 L610 560 V610 H-10 Z" fill="#fff" {O}/>'
    + part("glide", rider(200, 330, .75, LEE, "#ff9f1c", ("#3fbf7f", "#fff", "#7c4dff"), 30))
    + part("glide", rider(380, 470, .75, ZOE, "#7c4dff", ("#9b6bff", "#ff5fa2", "#fff"), 30))
    + part("drift", "".join(snowball(sx, sy, 7) for sx, sy in ((100, 300), (70, 280), (290, 440), (260, 420)))))

# p10 this is winter fun: all four friends cheer round their snowman
P["p10"] = svg("#cfe6fb", snowy() + w["snowman"](300, 500, .68)
    + wk(80, 580, .42, MIA, coat="#ef4b3c", pants="#2b2b6b", hat=("#ffd23f", "#fff", "#ef4b3c"), scarf="#2f9be1", wave="both", expr="excited")
    + wk(190, 590, .42, SAM, coat="#3fbf7f", hat=("#2f6fd6", "#ffd23f", "#ef4b3c"), scarf="#ef4b3c", wave="both")
    + wk(410, 590, .42, LEE, coat="#ff9f1c", pants="#2f6fd6", hat=("#3fbf7f", "#fff", "#7c4dff"), scarf="#ffd23f", wave="both", expr="excited")
    + wk(520, 580, .42, ZOE, coat="#7c4dff", hat=("#9b6bff", "#ff5fa2", "#fff"), scarf="#ff5fa2", wave="both")
    + snowfall(20, 9))

save("winter-fun", P)
