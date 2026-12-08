"""Time for Bed — new pictures for Picture books 6th.
Ben (Billy from our roster) plays with a toy truck and blocks until the clock says eight and the moon is up.
Dad looks up from his newspaper, and Ben gets ready: clothes tossed in the laundry basket (plop, plop),
scrubbing his face at the sink, brushing his teeth, a big glass of water, star pajamas, and at last bed,
with Dad reading a story to Ben and his teddy.
Moving parts: eyes blink, the moon and stars twinkle, bubbles and sound words bob, the clock ticks (tilt)."""
from b6lib import *

BEN, SKIN = "billy", ROSTER["billy"][1]
PJ = dict(shirt="#7cc7ff", pants="#7cc7ff", shoes=SKIN)
PJSTARS = "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#ffd23f"/>' for x, y in ((-30, -330), (34, -300), (-20, -250), (40, -360), (-28, -120), (26, -80), (30, -150)))

def ben(x, y=590, s=.5, expr="happy", wave=False, pj=False, over="", wear=("shirt", "pants", "shoes")):
    if pj:
        return person(BEN, x, y, s, expr=expr, wave=wave, wear=("shirt", "pants"), colors=PJ, over=PJSTARS + over)
    return person(BEN, x, y, s, expr=expr, wave=wave, wear=wear, over=over)

def nightwin(x, y, w=170, h=150):
    sky = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#2b2f6b"/>' + part("twinkle", moon(x + w * .7, y + h * .35, 26))
           + stars([(x + 30, y + 40, .6), (x + 60, y + 110, .5), (x + 120, y + 120, .6)]))
    return (sky + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{K}" stroke-width="8"/>'
            f'<path d="M{x + w / 2} {y} V{y + h} M{x} {y + h / 2} H{x + w}" stroke="{K}" stroke-width="6"/>'
            f'<path d="M{x - 20} {y - 10} q20 {h / 2} 0 {h + 30} h30 q-20 {-h / 2} 0 {-h - 30} Z M{x + w + 20} {y - 10} q-20 {h / 2} 0 {h + 30} h-30 q20 {-h / 2} 0 {-h - 30} Z" fill="#ff8fb1" {O4}/>')

def bedroom(wall="#ffe9b8", fy=470, win=(390, 70)):
    return (f'<rect width="600" height="600" fill="{wall}"/><rect y="{fy}" width="600" height="{600 - fy}" fill="#c9a77a"/>'
            f'<path d="M0 {fy} H600" stroke="{K}" stroke-width="6"/>' + (nightwin(*win) if win else ""))

def clock(x, y, h=8, m=0):
    return part("tilt", clockface(x, y, 46, h, m), "50% 0%")

def truck(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-70" y="-60" width="80" height="50" rx="6" fill="#ffd23f" {O}/>'
            f'<path d="M10 -50 h40 l20 26 v14 h-60 Z" fill="#ef4b3c" {O}/><rect x="22" y="-44" width="24" height="18" fill="#bfe6ff" {O4}/>'
            + wheel4(-40, -8, 14) + wheel4(44, -8, 14) + '</g>')

def blocks(x, y, s=1):
    cs = (("#ef4b3c", "A"), ("#2f9be1", "B"), ("#3fbf7f", "C"))
    return "".join(f'<g transform="translate({x + k * 52 * s} {y}) scale({s})"><rect x="-24" y="-48" width="48" height="48" rx="5" fill="{c}" {O4}/>' + text(0, -12, t, 30, "#fff") + '</g>' for k, (c, t) in enumerate(cs))

def newspaper(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-110" y="-80" width="220" height="150" fill="#f4f1ea" {O}/><path d="M0 -80 V70" stroke="{K}" stroke-width="4"/>'
            + "".join(f'<path d="M{sx} {yy} h80" stroke="#9aa3ad" stroke-width="6"/>' for sx in (-96, 14) for yy in (-40, -18, 4, 26, 48))
            + f'<rect x="-96" y="-66" width="80" height="16" fill="{K}"/></g>')

def basket(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 -90 H70 L56 0 H-56 Z" fill="#e8c27a" {O}/>'
            + "".join(f'<path d="M{-60 + k * 24} -84 L{-48 + k * 20} -6" stroke="#c99a4a" stroke-width="5"/>' for k in range(6)) + '</g>')

def tossed(x, y, kind, rot=0, c="#3fbf7f"):
    if kind == "shirt":
        g = f'<path d="M-40 -30 L-16 -40 Q0 -30 16 -40 L40 -30 L52 -6 L32 2 V40 H-32 V2 L-52 -6 Z" fill="{c}" {O4}/>'
    elif kind == "pants":
        g = f'<path d="M-28 -40 H28 L34 40 H8 L0 -6 L-8 40 H-34 Z" fill="{c}" {O4}/>'
    else:
        g = f'<path d="M-10 -30 H10 V10 Q10 24 26 24 V34 H-10 Z" fill="{c}" {O4}/>'
    return part("bob", f'<g transform="translate({x} {y}) rotate({rot})">{g}</g>')

def bathroom(tile="#cfeaff"):
    grid = "".join(f'<path d="M{v} 0 V430" stroke="#a8d4f0" stroke-width="3"/>' for v in range(0, 600, 60)) + "".join(f'<path d="M0 {v} H600" stroke="#a8d4f0" stroke-width="3"/>' for v in range(0, 430, 60))
    return f'<rect width="600" height="600" fill="{tile}"/>' + grid + f'<rect y="430" width="600" height="170" fill="#9fb4c8"/><path d="M0 430 H600" stroke="{K}" stroke-width="6"/>'

def sink(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-26" y="-150" width="52" height="150" fill="#fff" {O}/>'
            f'<path d="M-110 -200 H110 Q100 -140 0 -140 Q-100 -140 -110 -200 Z" fill="#fff" {O}/><path d="M-60 -200 v-16 h30 v8" fill="none" stroke="#9aa3ad" stroke-width="12"/></g>')

def suds(pts):
    return part("bob", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" fill-opacity=".9" {O4}/>' for x, y, r in pts))

def hands(pts, r=24):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{SKIN}" {O4}/>' for x, y in pts)

def glass(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 -80 H30 L24 0 H-24 Z" fill="#dff3ff" fill-opacity=".85" {O4}/>'
            f'<path d="M-27 -50 H27 L24 0 H-24 Z" fill="#7cc7ff"/></g>')

def storybook(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -60 Q-50 -76 -110 -60 V50 Q-50 34 0 50 Z" fill="#fff" {O}/>'
            f'<path d="M0 -60 Q50 -76 110 -60 V50 Q50 34 0 50 Z" fill="#fff" {O}/><circle cx="-56" cy="-8" r="26" fill="#ffd23f"/><path d="M28 -30 h60 M28 -10 h60 M28 10 h44" stroke="#9aa3ad" stroke-width="6"/></g>')

P = {}
# cover: Ben in star pajamas hugs his teddy in front of the moonlit window
P["cover"] = svg("#ffe9b8", bedroom() + bed(230, 560, .85) + ben(500, 596, .55, "smile", pj=True) + teddy(540, 470, .38) + zzz(170, 330))

# p3 Ben plays with his toys; the clock says eight o'clock and the moon is out
P["p3"] = svg("#ffe9b8", bedroom(win=(60, 70)) + clock(470, 150, 8) + rug(300, 540, 260, 46) + truck(190, 540, .9) + blocks(380, 540, .9)
    + ben(300, 560, .5, "excited") + toybox(520, 470, .6))

# p4 Dad looks up from his newspaper: "It is getting late." Ben says "Okay!"
P["p4"] = svg("#e6f7d8", bedroom("#e6f7d8", win=(40, 60)) + armchair(380, 560, 1.4) + cut_below(person("dad", 380, 620, .6, "smile"), 470, "chair")
    + newspaper(380, 470, .7) + clock(530, 120, 8, 15) + ben(130, 590, .5, "happy", True) + bubble(160, 90, "Okay!", 34))

# p5 he takes off his clothes: shirt, trousers and socks fly into the laundry basket — plop, plop
P["p5"] = svg("#ffe9b8", bedroom(win=(400, 60)) + dresser(110, 470, .9) + basket(430, 590, 1.1)
    + tossed(400, 360, "shirt", -20) + tossed(470, 410, "pants", 25, "#3d4b5c") + tossed(360, 440, "sock", 10, "#fff")
    + ben(240, 590, .5, "excited", wear=("pants",)) + soundword(470, 270, "Plop!", 44, "#fff", 8, "#7cc7ff"))

# p6 he washes his hands and face: at the sink, a soapy washcloth, suds everywhere — scrub, scrub
CLOTH = f'<rect x="-128" y="-6" width="56" height="44" rx="10" fill="#ff8fb1" {O4}/>' + f'<circle cx="-110" cy="56" r="24" fill="{SKIN}" {O4}/><circle cx="112" cy="40" r="24" fill="{SKIN}" {O4}/>'
P["p6"] = svg("#cfeaff", bathroom() + f'<rect x="40" y="60" width="120" height="160" rx="14" fill="#e8f7ff" {O}/>'
    + cut_below(bust(BEN, 300, 230, 1.0, "sleepy", arms=CLOTH), 380, "sink6") + sink(300, 600, 1.2)
    + suds([(230, 210, 14), (380, 200, 12), (300, 150, 10), (350, 290, 9), (250, 290, 11)])
    + soundword(480, 110, "Scrub!", 40, "#fff", -8, "#3fbf7f"))

# p7 he brushes his teeth: foam bubbles and a blue toothbrush
BRUSH = (f'<path d="M40 70 L130 40" stroke="{K}" stroke-width="20" stroke-linecap="round"/><path d="M40 70 L130 40" stroke="#2f9be1" stroke-width="12" stroke-linecap="round"/>'
         f'<rect x="20" y="58" width="30" height="16" rx="4" fill="#fff" {O4}/>' + f'<circle cx="140" cy="38" r="26" fill="{SKIN}" {O4}/>')
P["p7"] = svg("#d9f2e6", bathroom("#d9f2e6") + cut_below(bust(BEN, 300, 280, 1.3, "smile", arms=BRUSH), 600, "b7")
    + suds([(260, 380, 14), (330, 392, 12), (220, 350, 10), (380, 360, 9)]) + soundword(130, 120, "Brush!", 40, "#fff", -8, "#2f9be1"))

# p8 he drinks a glass of water — gulp, gulp: a close-up, the glass tipped up at his mouth
DRINK = f'<g transform="rotate(-25 20 60)"><path d="M-10 0 H70 L62 110 H-2 Z" fill="#dff3ff" fill-opacity=".85" {O4}/><path d="M-6 40 H66 L62 110 H-2 Z" fill="#7cc7ff"/></g>' + f'<circle cx="60" cy="140" r="28" fill="{SKIN}" {O4}/>'
P["p8"] = svg("#ffe9b8", bedroom(win=(400, 50)) + cut_below(bust(BEN, 260, 300, 1.2, "sleepy", arms=DRINK), 600, "b8")
    + soundword(470, 330, "Gulp!", 44, "#fff", -8, "#2f9be1"))

# p9 he puts on his pajamas — wiggle, wiggle: star pajamas, motion lines, his day clothes on the chair
P["p9"] = svg("#ffe9b8", bedroom(win=(400, 60)) + ben(260, 590, .55, "excited", True, pj=True)
    + part("wobble", f'<path d="M150 280 q-20 30 0 60 M130 300 q-20 30 0 60 M370 280 q20 30 0 60 M390 300 q20 30 0 60" fill="none" stroke="{K}" stroke-width="6"/>')
    + teddy(480, 560, .4) + soundword(470, 230, "Wiggle!", 36, "#fff", 8, "#ff8fb1"))

# p10 into bed: Dad reads a story to Ben and Bear — ZZZ
P["p10"] = svg("#2b2f6b", f'<rect width="600" height="600" fill="#3b3f7a"/><rect y="470" width="600" height="130" fill="#6b5a8a"/>'
    + stars([(60, 60, 1), (150, 120, .8), (520, 80, 1), (560, 200, .8)]) + part("twinkle", moon(440, 110, 34))
    + bed(260, 580, 1.05) + cut_below(bust(BEN, 120, 420, .5, "sleepy"), 470, "pillow") + teddy(200, 456, .28)
    + person("dad", 520, 600, .6, "smile", over=storybook(0, -230, .8)) + zzz(150, 260))

save("time-for-bed", P)
