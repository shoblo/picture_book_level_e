"""Shared drawings for "Picture books 4th" (RAZ level C).

Builds on b3lib (borrow, bubble, notes, tree, bush, rock, waves, shark, birdie, ...) and saves into the
4th site (pb4.save).  New here: the site-4 kid roster, sitting / running pets in new colours, a side-view
cat, shop fronts, party things, a backyard pool, fall things, sharks of many kinds and a few room props.
Moving parts use the classes index.html animates: blink, wag, flap, flapR, spin, bob, twinkle, talk,
tilt, drift (pivot with --o via part(cls, body, "x% y%"))."""
import math, random
from b3lib import *                      # noqa: F401,F403
from b3lib import borrow, O, O4, FONT     # names starting with O are not exported by *
from pb4 import save, SITE4               # pictures go to the 4th site (not site 3)
import animals as A, kids as KD
import make_family as MF

# ---------------- borrowed props (copied, the old scripts are not run) ----------------
_b = {}
for _f, _n in [("make_faces.py", ["balloon"]), ("make_summer.py", ["icecream"]), ("make_toys.py", ["teddy", "robot", "block", "wagon"]),
               ("make_fall.py", ["leaf", "pumpkin", "acorn"]), ("make_classroom.py", ["desk", "board", "chair"]), ("make_school.py", ["easel"]),
               ("make_myroom.py", ["bed"]), ("make_shapes.py", ["moon"]), ("make_birdcolors.py", ["owl"]), ("make_forest.py", ["squirrel"]),
               ("make_winter.py", ["flake"]), ("make_opposites.py", ["mouse"])]:
    _b.update(borrow(_f, _n))
balloon, icecream, teddy, robot, block, wagon = _b["balloon"], _b["icecream"], _b["teddy"], _b["robot"], _b["block"], _b["wagon"]
leaf, pumpkin, acorn, desk, board, chair, easel = _b["leaf"], _b["pumpkin"], _b["acorn"], _b["desk"], _b["board"], _b["chair"], _b["easel"]
bed, moon, owl, squirrel, flake, mouse = _b["bed"], _b["moon"], _b["owl"], _b["squirrel"], _b["flake"], _b["mouse"]

def text(x, y, t, size=40, c=K, anchor="middle", extra=""):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" {FONT} font-size="{size}" fill="{c}" {extra}>{t}</text>'

# ---------------- kids of this site ----------------
SKINS = dict(light="#f3cfa8", tan="#e0a878", brown="#c98a5a", dark="#8a5a33")
ROSTER = {
    "sam": (KD.P(style="messy", hair="#2b2118", shirt="#2f9be1"), SKINS["light"], dict(shirt="#2f9be1", pants="#3f6fb5", shoes="#ef4b3c")),
    "mia": (KD.P(style="braids", hair="#2b2118", bow="#ffd23f", shirt="#ff5fa2"), SKINS["dark"], dict(shirt="#ff5fa2", pants="#7c4dff", shoes="#ffd23f", shorts="#7c4dff")),
    "zoe": (KD.P(style="long", hair="#c0601e", shirt="#3fbf7f"), SKINS["light"], dict(shirt="#3fbf7f", pants="#ffb627", shoes="#7c4dff")),
    "leo": (KD.P(style="cap", hair="#2b2118", cap="#ffb627", shirt="#ef4b3c"), SKINS["brown"], dict(shirt="#ef4b3c", pants="#3f6fb5", shoes="#2f9be1")),
    "jack": (KD.P(style="messy", hair="#3b2414", shirt="#ffb627"), SKINS["tan"], dict(shirt="#ffb627", pants="#2f7de1", shoes="#ef4b3c")),
    "dad": (KD.P(style="short", hair="#2b2118", shirt="#3fae49", neck="collar"), SKINS["brown"], dict(shirt="#3fae49")),
    "mom": (KD.P(style="bun", hair="#5a2f1b", shirt="#7c4dff"), SKINS["tan"], dict(shirt="#7c4dff")),
    "teacher": (KD.P(style="long", hair="#e0b25a", shirt="#ff7a59", neck="collar"), SKINS["light"], dict(shirt="#ff7a59")),
}

def kid(who, x, y, s=1, expr="happy", wear=("shirt", "pants", "shoes"), wave=False, hat="", colors=None):
    """a whole standing kid from the roster, feet at x,y. hat: svg drawn on the head (head centre 0,0, radius 98)"""
    p, skin, c = ROSTER[who]
    cc = dict(c); cc.update(colors or {})
    g = KD.fullkid(x, y, s, p, skin, wear=wear, expr=expr, wave=wave, colors=cc)
    if hat:
        g += f'<g transform="translate({x} {y}) scale({s}) translate(0 -470) scale(.62)">{hat}</g>'
    return g

def bust(who, x, y, s=1, expr="happy", arms="", over="", hat=""):
    """head and shoulders of a roster person (head centre x,y, radius 98*s); the body runs far down, so put it behind something"""
    p, skin, _ = ROSTER[who]
    return KD.kid(p, skin, expr, x, y, s, arms=arms, over=over, hat=hat)

def arm(who, d, hx, hy):
    """sleeve along path d (bust coordinates) ending in a hand at hx,hy"""
    p, skin, _ = ROSTER[who]
    return KD.arm(d, p["shirt"], hx, hy, skin)

def partyhat(c="#7c4dff", c2="#ffd23f"):
    return (f'<g transform="translate(0 -80) rotate(8)"><path d="M-50 0 L0 -130 L50 0 Z" fill="{c}" {O}/>'
            f'<path d="M-30 -50 L-12 -40 M10 -90 L24 -80 M14 -30 L34 -20" stroke="{c2}" stroke-width="10"/>'
            + part("twinkle", f'<circle cx="0" cy="-136" r="18" fill="{c2}" {O4}/>') + '</g>')

def runkid(who, x, y, s=1):
    p, skin, c = ROSTER[who]
    return KD.runner(x, y, s, p, skin, shirt=c["shirt"], pants=c["pants"], shoes=c["shoes"], bag=c["shirt"])

# ---------------- pets ----------------
def fluffy(x, y, s=1, ear="#e2b47a", collar="#ef4b3c", bow=None, flip=False, sleepy=False, specs=None):
    """a white fluffy dog sitting, seen from the front, feet at x,y (A.critter dog, recoloured)"""
    g = A.critter(0, 0, 1, "dog", [("#c98a4b", "#ffffff"), ("#f3dcb8", "#f3eee6"), ("#7a4f2a", ear)])
    fur = "".join(f'<circle cx="{fx}" cy="{fy}" r="16" fill="#ffffff"/>' for fx, fy in ((-30, -248), (-8, -254), (16, -250), (36, -242)))
    extra = (f'<path d="M-46 -118 Q0 -96 46 -118" fill="none" stroke="{K}" stroke-width="20"/><path d="M-46 -118 Q0 -96 46 -118" fill="none" stroke="{collar}" stroke-width="12"/>'
             f'<circle cx="0" cy="-94" r="11" fill="#ffd23f" {O4}/>')
    if bow:
        extra += part("bob", f'<g transform="translate(-6 -254)"><path d="M0 0 L-30 -18 L-30 18 Z M0 0 L30 -18 L30 18 Z" fill="{bow}" {O4}/><circle r="9" fill="{bow}" {O4}/></g>')
    if sleepy:    # closed eyes drawn over the open ones
        extra += "".join(f'<circle cx="{ex}" cy="-188" r="14" fill="#ffffff"/><path d="M{ex-12} -188 q12 10 24 0" fill="none" stroke="{K}" stroke-width="5"/>' for ex in (-28, 28))
    if specs:     # round glasses
        extra += (f'<g fill="#fff" fill-opacity=".25" stroke="{specs}" stroke-width="6"><circle cx="-28" cy="-188" r="22"/><circle cx="28" cy="-188" r="22"/></g>'
                  f'<path d="M-6 -190 Q0 -196 6 -190" fill="none" stroke="{specs}" stroke-width="6"/>')
    f = -1 if flip else 1
    return f'<g transform="translate({x} {y}) scale({s*f} {s})">' + fur.replace('fill="#ffffff"', f'fill="#ffffff" stroke="{K}" stroke-width="5"') + g + extra + '</g>'

def runpup(x, y, s=1, ear="#e2b47a", collar="#ef4b3c", flip=False):
    """a white pup standing / running, side view facing right (A.baby pup, recoloured), feet at y"""
    g = A.baby(0, 0, 1, "pup", flip=flip)
    g = A.recolor(g, [("#f0c890", "#ffffff"), ("#8a5a33", ear), ("#fbe8cc", "#f3eee6"), ("#d9ad74", "#e6e0d6")])
    return f'<g transform="translate({x} {y}) scale({s})">' + g + '</g>'

def standdog(x, y, s=1, flip=False, head_dy=0, patch="#e2b47a"):
    """white dog with a tan patch standing side view (b3lib.sniffer); head_dy<0 lifts the head"""
    return sniffer(x, y, s, flip, c="#ffffff", patch=patch, head_dy=head_dy)

LILY = [("#ff9f43", "#b9c3cf"), ("#ffe0bd", "#eef2f6"), ("#d9782a", "#8794a3")]   # grey cat with a white tummy
def sitcat(x, y, s=1, colors=LILY, collar="#2f9be1", flip=False):
    """a cat sitting, seen from the front (A.critter cat), with a collar and bell"""
    f = -1 if flip else 1
    c = (f'<path d="M-46 -120 Q0 -98 46 -120" fill="none" stroke="{K}" stroke-width="18"/><path d="M-46 -120 Q0 -98 46 -120" fill="none" stroke="{collar}" stroke-width="10"/>'
         f'<circle cx="0" cy="-98" r="10" fill="#ffd23f" {O4}/>')
    return f'<g transform="translate({x} {y}) scale({s*f} {s})">' + A.critter(0, 0, 1, "cat", colors) + c + '</g>'

def sidecat(x, y, s=1, c="#b9c3cf", belly="#eef2f6", dark="#8794a3", collar="#2f9be1", pose="walk", flip=False):
    """a cat side view facing right, feet at y. pose: walk | run | crouch (front low, eating)"""
    f = -1 if flip else 1
    run = pose == "run"; low = pose == "crouch"
    def leg(lx, ang, cls):
        return part(cls, f'<g transform="rotate({ang} {lx} -70)"><rect x="{lx-12}" y="-80" width="24" height="80" rx="11" fill="{c}" {O}/><ellipse cx="{lx+6}" cy="-4" rx="17" ry="9" fill="{c}" {O4}/></g>', "50% 0%")
    by = -100 if not low else -84
    hy, hx = (-150, 112) if not low else (-90, 120)
    a1, a2 = (-30, 30) if run else (0, 0)
    g = [shadow(0, 2, 100)]
    g.append(part("wag", f'<path d="M-80 {by} Q-150 {by-10} -140 {by-110}" fill="none" stroke="{K}" stroke-width="28"/><path d="M-80 {by} Q-150 {by-10} -140 {by-110}" fill="none" stroke="{c}" stroke-width="16"/>'
                  f'<path d="M-146 {by-80} l12 -2 M-150 {by-50} l14 0" stroke="{dark}" stroke-width="6"/>', "100% 100%"))
    g.append(leg(-50, a1, "wag") + leg(60, a2, "tilt"))
    g.append(f'<ellipse cx="0" cy="{by}" rx="100" ry="46" fill="{c}" {O}/><ellipse cx="10" cy="{by+18}" rx="66" ry="20" fill="{belly}"/>'
             f'<path d="M-40 {by-42} q10 20 0 36 M-10 {by-46} q10 20 0 36 M20 {by-44} q10 20 0 34" fill="none" stroke="{dark}" stroke-width="7"/>')
    g.append(leg(-30, a2, "tilt") + leg(80, a1, "wag"))
    head = (f'<path d="M{hx-40} {hy-30} L{hx-36} {hy-84} L{hx-4} {hy-50} Z M{hx+40} {hy-30} L{hx+36} {hy-84} L{hx+4} {hy-50} Z" fill="{c}" {O4}/>'
            f'<path d="M{hx-30} {hy-42} L{hx-30} {hy-68} L{hx-14} {hy-52} Z" fill="#ff9fb0"/>'
            f'<circle cx="{hx}" cy="{hy}" r="50" fill="{c}" {O}/><ellipse cx="{hx+14}" cy="{hy+16}" rx="26" ry="18" fill="{belly}"/>'
            + part("blink", f'<circle cx="{hx-4}" cy="{hy-10}" r="7" fill="{K}"/><circle cx="{hx+30}" cy="{hy-10}" r="7" fill="{K}"/>')
            + f'<path d="M{hx+10} {hy+8} h12 l-6 7 Z" fill="#ff7a9a"/><path d="M{hx+16} {hy+15} q-8 10 -16 4 M{hx+16} {hy+15} q8 10 16 4" fill="none" stroke="{K}" stroke-width="3"/>'
            f'<path d="M{hx+34} {hy+10} h34 M{hx+34} {hy+18} l30 8 M{hx-6} {hy+10} h-30" stroke="{K}" stroke-width="2.5"/>'
            f'<path d="M{hx-40} {hy+34} Q{hx} {hy+50} {hx+40} {hy+34}" fill="none" stroke="{K}" stroke-width="16"/><path d="M{hx-40} {hy+34} Q{hx} {hy+50} {hx+40} {hy+34}" fill="none" stroke="{collar}" stroke-width="9"/>'
            f'<circle cx="{hx}" cy="{hy+50}" r="8" fill="#ffd23f" {O4}/>')
    g.append(f'<path d="M60 {by-20} Q{hx-30} {hy+10} {hx} {hy+20}" stroke="{K}" stroke-width="60"/><path d="M60 {by-20} Q{hx-30} {hy+10} {hx} {hy+20}" stroke="{c}" stroke-width="48"/>')
    g.append(part("tilt", head, "50% 100%"))
    return f'<g transform="translate({x} {y}) scale({s*f} {s})">' + "".join(g) + '</g>'

def curlcat(x, y, s=1, c="#b9c3cf", belly="#eef2f6", dark="#8794a3", sleep=True):
    """a cat curled up in a ball, bottom at y"""
    eyes_ = (f'<path d="M-30 -66 q8 6 16 0 M6 -66 q8 6 16 0" fill="none" stroke="{K}" stroke-width="4"/>' if sleep
             else part("blink", f'<circle cx="-22" cy="-68" r="6" fill="{K}"/><circle cx="14" cy="-68" r="6" fill="{K}"/>'))
    return (f'<g transform="translate({x} {y}) scale({s})">' + shadow(0, 2, 110)
            + f'<ellipse cx="0" cy="-50" rx="110" ry="54" fill="{c}" {O}/>'
            + f'<path d="M-70 -86 q10 20 0 36 M70 -86 q-10 20 0 36" fill="none" stroke="{dark}" stroke-width="7"/>'
            + part("bob", f'<path d="M-30 -100 L-26 -146 L4 -116 Z M30 -100 L26 -146 L-4 -116 Z" fill="{c}" {O4}/><ellipse cx="-4" cy="-72" rx="48" ry="40" fill="{c}" {O}/>'
                   + f'<ellipse cx="-4" cy="-54" rx="22" ry="14" fill="{belly}"/>' + eyes_ + f'<path d="M-10 -58 h10 l-5 6 Z" fill="#ff7a9a"/>', "50% 100%")
            + f'<path d="M90 -30 Q120 10 40 6 Q-60 4 -90 -16" fill="none" stroke="{K}" stroke-width="28"/><path d="M90 -30 Q120 10 40 6 Q-60 4 -90 -16" fill="none" stroke="{c}" stroke-width="16"/>'
            + '</g>')

def runcat(x, y, s=1, c="#ffb26b", belly="#fff1de", dark="#e88a3a", flip=False):
    return sidecat(x, y, s, c, belly, dark, collar="#7c4dff", pose="run", flip=flip)

# ---------------- rooms and outdoor ----------------
def room(wall="#fff1d6", floor="#d9a066", fy=470, window=None):
    w = (f'<rect width="600" height="{fy}" fill="{wall}"/><rect y="{fy}" width="600" height="{600-fy}" fill="{floor}"/>'
         f'<path d="M0 {fy} H600" stroke="{K}" stroke-width="6"/>'
         + "".join(f'<path d="M{x} {fy} L{x-60} 600" stroke="{K}" stroke-width="3" opacity=".25"/>' for x in range(60, 700, 120)))
    if window:
        wx, wy = window
        w += (f'<rect x="{wx}" y="{wy}" width="150" height="130" rx="10" fill="#cfeaff" {O}/>'
              f'<path d="M{wx+75} {wy} V{wy+130} M{wx} {wy+65} H{wx+150}" stroke="{K}" stroke-width="6"/>')
    return w

def yard(sky="#dff3ff", gy=420, gc="#8bd46a", clouds=True):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + (cloud(110, 80, .8) + cloud(470, 60, .7) if clouds else "")
            + f'<path d="M-10 {gy} Q300 {gy-30} 610 {gy} V610 H-10 Z" fill="{gc}" {O}/>')

def sofa(x, y, w=380, c="#ef6f6c", c2="#d95654"):
    """a sofa, front feet at y, centred on x; seat top at y-110"""
    l, r = x - w / 2, x + w / 2
    return (f'<rect x="{l+20}" y="{y-250}" width="{w-40}" height="160" rx="40" fill="{c2}" {O}/>'
            f'<rect x="{l+30}" y="{y-120}" width="{w-60}" height="70" rx="20" fill="{c}" {O}/>'
            f'<rect x="{l}" y="{y-170}" width="60" height="140" rx="28" fill="{c}" {O}/><rect x="{r-60}" y="{y-170}" width="60" height="140" rx="28" fill="{c}" {O}/>'
            f'<rect x="{l+20}" y="{y-50}" width="{w-40}" height="40" rx="10" fill="{c2}" {O}/>'
            f'<rect x="{l+30}" y="{y-14}" width="22" height="14" fill="{K}"/><rect x="{r-52}" y="{y-14}" width="22" height="14" fill="{K}"/>')

def table(x, y, w=420, top=150, c="#e8b468", cloth=None):
    """a table seen from the front: top at y-top, legs to y"""
    l = x - w / 2
    g = (f'<rect x="{l+30}" y="{y-top}" width="24" height="{top}" fill="#a0683a" {O}/><rect x="{l+w-54}" y="{y-top}" width="24" height="{top}" fill="#a0683a" {O}/>'
         f'<rect x="{l}" y="{y-top-26}" width="{w}" height="34" rx="10" fill="{c}" {O}/>')
    if cloth:
        g += f'<path d="M{l-6} {y-top-28} H{l+w+6} L{l+w-4} {y-top+40} Q{x} {y-top+60} {l+4} {y-top+40} Z" fill="{cloth}" {O}/>'
    return g

def rug(x, y, rx=230, ry=46, c="#7cc7ff", c2="#ffffff"):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" {O}/><ellipse cx="{x}" cy="{y}" rx="{rx*.72:.0f}" ry="{ry*.62:.0f}" fill="none" stroke="{c2}" stroke-width="6" stroke-dasharray="14 12"/>'

def bowlfood(x, y, s=1, c="#ff5fa2", food="#c9783a"):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-34" rx="60" ry="16" fill="{food}" {O4}/>'
            f'<path d="M-64 -34 Q-60 6 0 6 Q60 6 64 -34 Z" fill="{c}" {O}/></g>')

def plate(x, y, rx=80, food=""):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx*.3:.0f}" fill="#fff" {O}/><ellipse cx="{x}" cy="{y}" rx="{rx*.66:.0f}" ry="{rx*.18:.0f}" fill="none" stroke="#c8d4df" stroke-width="4"/>' + food

def heart(x, y, s=1, c="#ff5c8a", cls="bob"):
    return part(cls, f'<path transform="translate({x} {y}) scale({s})" d="M0 30 C-60 -10 -40 -60 0 -30 C40 -60 60 -10 0 30 Z" fill="{c}" {O4}/>')

def thought(x, y, w=200, h=140, inner="", tail=(0, 0)):
    """a cloud-shaped thought bubble centred x,y with dots trailing to tail"""
    tx, ty = tail
    dots = "".join(f'<circle cx="{x+(tx-x)*k:.0f}" cy="{y+h/2+(ty-y-h/2)*k:.0f}" r="{16-k*8:.0f}" fill="#fff" {O4}/>' for k in (.35, .65, .9))
    bumps = "".join(f'<circle cx="{x+w/2*math.cos(a):.0f}" cy="{y+h/2*math.sin(a):.0f}" r="{min(w, h)*.28:.0f}" fill="#fff" {O}/>' for a in [i * math.pi / 4 for i in range(8)])
    return part("bob", dots + bumps + f'<ellipse cx="{x}" cy="{y}" rx="{w/2:.0f}" ry="{h/2:.0f}" fill="#fff"/>' + inner)

def confetti(n=24, seed=3, y0=20, y1=300, cols=("#ef4b3c", "#ffd23f", "#2f9be1", "#3fbf7f", "#ff5fa2", "#7c4dff")):
    r = random.Random(seed)
    return part("twinkle", "".join(f'<rect x="{r.randint(20, 570)}" y="{r.randint(y0, y1)}" width="14" height="8" rx="2" fill="{cols[i % len(cols)]}" transform="rotate({r.randint(0, 180)} {300} {300})"/>' for i in range(n)))

def sparkle(pts, c="#fff36b"):
    return stars([(x, y, k) for x, y, k in pts], c)

# ---------------- shops and party ----------------
def shop(x, y, w=300, h=330, wall="#ffd27a", awn="#ef4b3c", sign="SHOP", window="", door="#2f9be1", sign_c="#fff"):
    """a shop front: bottom-left corner x,y; window contents drawn in the window box (x+20, y-210, w*.55 x 150)"""
    stripes = "".join(f'<path d="M{x-10+i*(w+20)/8:.0f} {y-h+70} h{(w+20)/16:.0f} l4 46 h-{(w+20)/16:.0f} Z" fill="#fff"/>' for i in range(8))
    ww = w * .55
    return (f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{wall}" {O}/>'
            f'<rect x="{x+16}" y="{y-h+12}" width="{w-32}" height="52" rx="10" fill="{sign_c}" {O4}/>'
            + text(x + w / 2, y - h + 52, sign, 36)
            + f'<path d="M{x-10} {y-h+70} H{x+w+10} L{x+w+20} {y-h+120} H{x-20} Z" fill="{awn}" {O}/>' + stripes
            + f'<path d="M{x-20} {y-h+120} q{(w+40)/16:.0f} 22 {(w+40)/8:.0f} 0' + f' t{(w+40)/8:.0f} 0' * 7 + f'" fill="{awn}" {O4}/>'
            + f'<rect x="{x+20}" y="{y-210}" width="{ww:.0f}" height="150" rx="8" fill="#e6f6ff" {O}/>' + window
            + f'<rect x="{x+ww+40:.0f}" y="{y-215}" width="{w-ww-60:.0f}" height="215" rx="8" fill="{door}" {O}/>'
            + f'<rect x="{x+ww+54:.0f}" y="{y-200}" width="{w-ww-88:.0f}" height="80" rx="6" fill="#e6f6ff" {O4}/>'
            + f'<circle cx="{x+ww+54:.0f}" cy="{y-100}" r="7" fill="#ffd23f" {O4}/>')

def street(sky="#dff3ff", y=470):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + cloud(470, 70, .7)
            + f'<rect y="{y}" width="600" height="{600-y}" fill="#c9ced6"/><path d="M0 {y} H600" stroke="{K}" stroke-width="6"/>'
            + "".join(f'<path d="M{x} {y} L{x-40} 600" stroke="{K}" stroke-width="3" opacity=".25"/>' for x in range(80, 700, 140)))

def cake(x, y, s=1, c="#ff8fb1", c2="#ffffff", candles=5, flames=True):
    """a two-layer birthday cake on a stand, bottom at y"""
    cs = ""
    for i in range(candles):
        cx = -70 + i * (140 / max(1, candles - 1)) if candles > 1 else 0
        cs += f'<rect x="{cx-7:.0f}" y="-250" width="14" height="44" rx="4" fill="{("#2f9be1", "#ffd23f", "#3fbf7f", "#7c4dff", "#ef4b3c")[i % 5]}" {O4}/>'
        if flames:
            cs += part("twinkle", f'<path d="M{cx:.0f} -278 q-12 14 0 24 q12 -10 0 -24 Z" fill="#ffb627" stroke="#e0502a" stroke-width="3"/>', "50% 100%")
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-10" rx="140" ry="22" fill="#fff" {O}/>'
            f'<rect x="-120" y="-120" width="240" height="104" rx="18" fill="{c}" {O}/>'
            f'<path d="M-120 -96 q20 30 40 0 t40 0 t40 0 t40 0 t40 0 t40 0" fill="{c2}" {O4}/>'
            f'<rect x="-90" y="-206" width="180" height="92" rx="18" fill="{c}" {O}/>'
            f'<path d="M-90 -184 q15 26 30 0 t30 0 t30 0 t30 0 t30 0 t30 0" fill="{c2}" {O4}/>'
            + "".join(f'<circle cx="{px}" cy="{py}" r="7" fill="{pc}"/>' for px, py, pc in ((-80, -50, "#2f9be1"), (-30, -40, "#ffd23f"), (20, -56, "#3fbf7f"), (70, -44, "#7c4dff"), (-50, -140, "#ef4b3c"), (10, -150, "#2f9be1"), (60, -136, "#ffd23f")))
            + cs + '</g>')

def card(x, y, s=1, c="#ff5fa2", rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-70 -90 L0 -80 L0 90 L-70 80 Z" fill="#ffe08a" {O}/>'
            f'<path d="M0 -80 L80 -96 L80 76 L0 90 Z" fill="{c}" {O}/>' + f'<path transform="translate(40 -6) scale(.7)" d="M0 30 C-60 -10 -40 -60 0 -30 C40 -60 60 -10 0 30 Z" fill="#fff" {O4}/>' + '</g>')

def gift(x, y, s=1, c="#2f9be1", rib="#ffd23f"):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-60" y="-100" width="120" height="100" rx="8" fill="{c}" {O}/>'
            f'<rect x="-70" y="-124" width="140" height="30" rx="8" fill="{c}" {O}/><rect x="-12" y="-124" width="24" height="124" fill="{rib}" {O4}/>'
            f'<path d="M0 -124 Q-50 -170 -40 -130 Z M0 -124 Q50 -170 40 -130 Z" fill="{rib}" {O4}/></g>')

def balloons(pts, strings_to=None):
    """pts: (x, y, colour); each balloon bobs"""
    out = ""
    for i, (bx, by, bc) in enumerate(pts):
        st = ""
        if strings_to:
            sx, sy = strings_to
            st = f'<path d="M{bx} {by+62} Q{(bx+sx)/2+10:.0f} {(by+sy)/2:.0f} {sx} {sy}" fill="none" stroke="{K}" stroke-width="3"/>'
        out += st + part("bob", balloon(bx, by, bc, None, 1, string=not strings_to), "50% 100%")
    return out

# ---------------- pool ----------------
def pool(cx, cy, bathers="", rx=250, ry=60, h=120, c="#2f9be1", c2="#ffd23f", cid="poolclip"):
    """a round paddling pool with people / animals in it: their bodies are hidden below the front wall"""
    clip = (f'<clipPath id="{cid}"><path d="M-10 -10 H610 V{cy} H{cx+rx} V{cy+h} A{rx} {ry} 0 0 1 {cx-rx} {cy+h} V{cy} H-10 Z"/></clipPath>')
    return pool_back(cx, cy, rx, ry, c) + clip + f'<g clip-path="url(#{cid})">{bathers}</g>' + pool_front(cx, cy, rx, ry, h, c, c2)

def pool_back(cx, cy, rx=250, ry=60, c="#2f9be1"):
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{c}" {O}/>'
            f'<ellipse cx="{cx}" cy="{cy+8}" rx="{rx-26}" ry="{ry-18}" fill="#7fd8f7" {O4}/>')

def pool_front(cx, cy, rx=250, ry=60, h=120, c="#2f9be1", c2="#ffd23f"):
    """the front of a round paddling pool (draw after the bathers); water shows over their bodies"""
    water = f'<path d="M{cx-rx+26} {cy+8} A{rx-26} {ry-18} 0 0 0 {cx+rx-26} {cy+8} Z" fill="#7fd8f7" opacity=".6"/>'
    ripple = part("drift", f'<path d="M{cx-120} {cy+20} q20 -10 40 0 t40 0 M{cx+40} {cy+28} q20 -10 40 0 t40 0" fill="none" stroke="#fff" stroke-width="5"/>')
    wall = f'<path d="M{cx-rx} {cy} A{rx} {ry} 0 0 0 {cx+rx} {cy} V{cy+h} A{rx} {ry} 0 0 1 {cx-rx} {cy+h} Z" fill="{c}" {O}/>'
    rim = f'<path d="M{cx-rx} {cy} A{rx} {ry} 0 0 0 {cx+rx} {cy}" fill="none" stroke="#fff" stroke-width="10"/><path d="M{cx-rx} {cy} A{rx} {ry} 0 0 0 {cx+rx} {cy}" fill="none" stroke="{K}" stroke-width="4"/>'
    band = f'<path d="M{cx-rx} {cy+h*.45:.0f} A{rx} {ry} 0 0 0 {cx+rx} {cy+h*.45:.0f} V{cy+h*.7:.0f} A{rx} {ry} 0 0 1 {cx-rx} {cy+h*.7:.0f} Z" fill="{c2}" {O4}/>'
    fish = "".join(f'<path transform="translate({cx+dx} {cy+ry+h*.25:.0f})" d="M-16 0 Q0 -12 16 0 Q0 12 -16 0 Z M16 0 L28 -10 V10 Z" fill="#fff" opacity=".8"/>' for dx in (-160, -60, 50, 150))
    return water + ripple + wall + band + fish + rim

def splash(x, y, s=1):
    return part("twinkle", "".join(f'<path transform="translate({x} {y}) scale({s})" d="M{dx} 0 q{dx*.3:.0f} -50 {dx*.8:.0f} -70" fill="none" stroke="#bfe9ff" stroke-width="12"/>' for dx in (-70, -30, 30, 70))
                + "".join(f'<circle cx="{x+dx*s:.0f}" cy="{y+dy*s:.0f}" r="{9*s:.0f}" fill="#bfe9ff" {O4}/>' for dx, dy in ((-80, -90), (-20, -110), (40, -100), (90, -80))), "50% 100%")

def float_ring(x, y, s=1, c="#ef4b3c"):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse rx="70" ry="26" fill="{c}" {O}/><ellipse rx="34" ry="11" fill="#7fd8f7" {O4}/>'
            f'<path d="M-50 -16 l12 30 M50 -16 l-12 30" stroke="#fff" stroke-width="12"/></g>')

def rubber_duck(x, y, s=1):
    return part("bob", f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 0 Q-60 -50 -10 -46 Q-20 -90 20 -90 Q56 -90 50 -50 Q80 -50 60 0 Z" fill="#ffd23f" {O}/>'
                f'<path d="M48 -66 L76 -60 L50 -52 Z" fill="#ff9f1c" {O4}/><circle cx="26" cy="-70" r="6" fill="{K}"/><path d="M-30 -30 q20 14 40 0" fill="none" stroke="{K}" stroke-width="4"/></g>')

# ---------------- fall ----------------
def cornstalk(x, y, h=380, s=1, cob=True):
    """a tall corn plant with a yellow cob, bottom at y"""
    t = y - h * s
    leaves = "".join(f'<path d="M{x} {y-h*s*k:.0f} Q{x+d*90*s:.0f} {y-h*s*k-60*s:.0f} {x+d*150*s:.0f} {y-h*s*k+10*s:.0f} Q{x+d*80*s:.0f} {y-h*s*k-20*s:.0f} {x} {y-h*s*k+20*s:.0f} Z" fill="#9ccf5a" {O4}/>'
                     for k, d in ((.2, 1), (.38, -1), (.55, 1), (.72, -1)))
    c = ""
    if cob:
        cy = y - h * s * .5
        c = (f'<g transform="translate({x+18*s:.0f} {cy:.0f}) rotate(20) scale({s})"><ellipse cx="0" cy="-10" rx="26" ry="62" fill="#ffd23f" {O}/>'
             + "".join(f'<path d="M-18 {yy} H18" stroke="#e0a91a" stroke-width="4"/>' for yy in range(-56, 40, 14))
             + f'<path d="M-30 50 Q-40 -20 -6 -60 Q-20 0 0 52 Z M30 50 Q40 -20 6 -60 Q20 0 0 52 Z" fill="#7cbf3a" {O4}/></g>')
    return (f'<path d="M{x} {y} V{t:.0f}" stroke="{K}" stroke-width="{18*s:.0f}"/><path d="M{x} {y} V{t:.0f}" stroke="#6cae3a" stroke-width="{10*s:.0f}"/>'
            + leaves + part("wag", f'<path d="M{x} {t:.0f} l-20 -40 M{x} {t:.0f} l0 -50 M{x} {t:.0f} l22 -40" stroke="#c9a24a" stroke-width="{8*s:.0f}"/>', "50% 100%") + c)

def tuft(x, y, s=1, c="#b98a4a"):
    return f'<path transform="translate({x} {y}) scale({s})" d="M-30 0 L-40 -60 L-16 -10 L-6 -80 L6 -10 L22 -70 L18 -4 L40 -50 L30 0 Z" fill="{c}" {O4}/>'

def frostflakes(pts, c="#ffffff"):
    return part("twinkle", "".join(f'<g transform="translate({x} {y}) scale({s})" stroke="{c}" stroke-width="5" fill="none">'
                + "".join(f'<path d="M0 0 L{24*math.cos(a):.1f} {24*math.sin(a):.1f} M{14*math.cos(a):.1f} {14*math.sin(a):.1f} l{8*math.cos(a+.8):.1f} {8*math.sin(a+.8):.1f} M{14*math.cos(a):.1f} {14*math.sin(a):.1f} l{8*math.cos(a-.8):.1f} {8*math.sin(a-.8):.1f}"/>' for a in [i * math.pi / 3 for i in range(6)])
                + '</g>' for x, y, s in pts))

def falling_leaves(pts):
    """pts: (x, y, scale, rot, colour) maple leaves that drift"""
    return part("drift", "".join(leaf(x, y, s, r, c) for x, y, s, r, c in pts))

def basket(x, y, s=1, c="#c98a4b"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-80 -70 Q0 -170 80 -70" fill="none" stroke="{K}" stroke-width="14"/><path d="M-80 -70 Q0 -170 80 -70" fill="none" stroke="{c}" stroke-width="7"/>'
            f'<path d="M-90 -70 H90 L70 0 H-70 Z" fill="{c}" {O}/><path d="M-84 -46 H84 M-78 -24 H78" stroke="#8a5a33" stroke-width="5"/></g>')

def apple(x, y, r=18, c="#e53935"):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {O4}/><path d="M{x} {y-r} l3 -10" stroke="{K}" stroke-width="4"/><path d="M{x+3} {y-r-6} q12 -8 18 2 q-10 6 -18 -2" fill="#5bbf4a" stroke="{K}" stroke-width="2"/>'

# ---------------- sharks ----------------
def sharkk(x, y, s=1, kind="grey", flip=False, mouth="smile"):
    """a cartoon shark side view facing right, centre x,y (about 440 wide at s=1).
    kind: grey | whale | tiger | zebra | blue | white | hammer | lemon | nurse"""
    col = {"grey": ("#8f9aa8", "#eef2f6"), "whale": ("#3d5a80", "#e6eef6"), "tiger": ("#6f8f7a", "#e8efe0"), "zebra": ("#e8c890", "#fbf0d8"),
           "blue": ("#2f7de1", "#e6f2ff"), "white": ("#7d8a99", "#ffffff"), "hammer": ("#8aa0b4", "#eef2f6"), "lemon": ("#d9c46a", "#fbf4d0"),
           "nurse": ("#b98a5e", "#f2e2cc")}[kind]
    body, belly = col
    slim = kind in ("blue",)
    f = -1 if flip else 1
    ry = 44 if slim else (70 if kind == "whale" else 56)
    tail_len = 360 if kind == "zebra" else 240
    g = []
    if kind == "zebra":   # a long tapering tail with a fin along its top
        g.append(part("wag", f'<path d="M-170 -26 Q-280 -40 -380 -6 Q-386 6 -376 10 Q-280 30 -170 26 Z" fill="{body}" {O}/>'
                      f'<path d="M-250 -30 Q-310 -60 -370 -10 Q-310 -26 -250 -30 Z" fill="{body}" {O4}/>', "100% 50%"))
    else:
        g.append(part("wag", f'<path d="M-180 0 L-{tail_len} -80 L-{tail_len-30} 0 L-{tail_len} 50 Z" fill="{body}" {O}/>', "100% 50%"))
    g.append(f'<path d="M-30 -{ry-6} L{-10 if not slim else 0} -{ry+70} L40 -{ry-6} Z" fill="{body}" {O}/>')
    g.append(f'<path d="M-120 -{ry*.6:.0f} L-110 -{ry+20} L-90 -{ry*.6:.0f} Z" fill="{body}" {O4}/>')
    g.append(f'<path d="M-185 0 Q-100 -{ry+14} 60 -{ry} Q190 -{ry-10} 215 0 Q190 {ry-8} 60 {ry-6} Q-100 {ry+4} -185 0 Z" fill="{body}" {O}/>')
    g.append(f'<path d="M-160 12 Q0 {ry} 200 10 Q170 {ry-10} 60 {ry-8} Q-80 {ry-4} -160 12 Z" fill="{belly}"/>')
    if kind == "whale":
        g.append("".join(f'<circle cx="{px + (13 if (py // 22) % 2 else 0)}" cy="{py}" r="6" fill="#ffffff"/>' for px in range(-150, 118, 26) for py in range(-52, 22, 22) if abs(py + 10) < 58 - abs(px) / 6))
        g.append(f'<path d="M-120 -40 Q0 -60 150 -36" fill="none" stroke="#bcd0e6" stroke-width="5"/>')
    if kind == "tiger":
        g.append("".join(f'<path d="M{px} -{ry-8} q8 20 0 40" fill="none" stroke="#d7e8c0" stroke-width="9"/>' for px in range(-150, 120, 34)))
    if kind == "zebra":
        g.append("".join(f'<circle cx="{px}" cy="{py}" r="{r}" fill="#3b2a1a"/>' for px, py, r in ((-140, -10, 8), (-100, -30, 9), (-60, 0, 8), (-30, -38, 10), (10, -16, 9), (50, -40, 8), (80, -8, 9), (120, -30, 8), (150, -6, 7), (-200, -4, 6), (-240, 4, 6), (-280, -2, 6))))
    if kind == "nurse":
        g.append(f'<path d="M200 12 q10 20 -4 34 M186 14 q8 20 -6 30" fill="none" stroke="{K}" stroke-width="5"/>')
    g.append(f'<path d="M0 {ry-14} L-40 {ry+40} L50 {ry-20} Z" fill="{body}" {O4}/>')
    if kind == "blue":
        g.append(f'<path d="M10 {ry-14} L-90 {ry+50} L50 {ry-18} Z" fill="{body}" {O4}/>')
    ex, ey = 140, -14
    if kind == "hammer":
        g.append(f'<path d="M150 -30 Q170 -40 186 -70 Q192 -96 214 -92 Q232 -86 228 -60 L222 30 Q218 50 200 46 Q176 30 160 24 Z" fill="{body}" {O}/>')
        ex, ey = 212, -72
    g.append(part("blink", f'<circle cx="{ex}" cy="{ey}" r="9" fill="{K}"/><circle cx="{ex+3}" cy="{ey-3}" r="3" fill="#fff"/>'))
    if mouth == "teeth":
        g.append(f'<path d="M120 10 Q170 2 214 4 Q200 50 140 46 Z" fill="#b3261e" {O4}/>'
                 + "".join(f'<path d="M{tx} {6 if tx < 200 else 6} l7 14 l7 -14 Z" fill="#fff" stroke="{K}" stroke-width="2"/>' for tx in range(128, 206, 14))
                 + "".join(f'<path d="M{tx} 44 l7 -12 l7 12 Z" fill="#fff" stroke="{K}" stroke-width="2"/>' for tx in range(138, 196, 14)))
    elif kind == "whale":
        g.append(f'<path d="M168 16 Q196 20 216 4" fill="none" stroke="{K}" stroke-width="6"/>')
    else:
        g.append(f'<path d="M150 22 Q172 30 194 18" fill="none" stroke="{K}" stroke-width="4"/>')
    g.append("".join(f'<path d="M{gx} -22 q-6 14 0 28" fill="none" stroke="{K}" stroke-width="3"/>' for gx in (88, 102, 116)))
    return f'<g transform="translate({x} {y}) scale({s*f} {s})">' + "".join(g) + '</g>'

def angelshark(x, y, s=1, c="#c9a27a", rot=0):
    """an angel shark seen from above: flat with wide wing-like fins"""
    spots = "".join(f'<circle cx="{px}" cy="{py}" r="5" fill="#8a6a4a"/>' for px, py in ((-40, -60), (30, -40), (-20, 10), (40, 30), (-50, 60), (10, 90), (0, -110), (-70, -10), (70, -10)))
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            + part("wag", f'<path d="M0 180 L-40 300 L0 270 L40 300 Z" fill="{c}" {O}/>', "50% 0%")
            + f'<path d="M-24 140 L0 200 L24 140 Z" fill="{c}" {O}/>'
            + part("flap", f'<path d="M-40 -60 Q-200 -40 -180 60 Q-100 50 -40 60 Z" fill="{c}" {O}/>', "100% 50%")
            + part("flapR", f'<path d="M40 -60 Q200 -40 180 60 Q100 50 40 60 Z" fill="{c}" {O}/>', "0% 50%")
            + f'<path d="M-50 100 Q-120 130 -110 170 Q-70 160 -30 130 Z M50 100 Q120 130 110 170 Q70 160 30 130 Z" fill="{c}" {O4}/>'
            + f'<path d="M0 -170 Q60 -160 60 -60 Q60 100 0 190 Q-60 100 -60 -60 Q-60 -160 0 -170 Z" fill="{c}" {O}/>' + spots
            + part("blink", f'<circle cx="-24" cy="-120" r="9" fill="{K}"/><circle cx="24" cy="-120" r="9" fill="{K}"/>') + '</g>')

def seabed(y=500, sand="#f2d79a"):
    weeds = "".join(part("wag", f'<path d="M{wx} {y+10} q-20 -50 0 -100 q20 -50 0 -100" fill="none" stroke="{K}" stroke-width="16"/><path d="M{wx} {y+10} q-20 -50 0 -100 q20 -50 0 -100" fill="none" stroke="#3fbf7f" stroke-width="8"/>', "50% 100%") for wx in (40, 560))
    return weeds + f'<path d="M-10 {y} Q150 {y-30} 300 {y} T610 {y-10} V610 H-10 Z" fill="{sand}" {O}/>' + rock(470, y + 30, .5, "#a9b4bf")

def bubbles(pts):
    return part("bob", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" fill-opacity=".5" stroke="#ffffff" stroke-width="3"/>' for x, y, r in pts))

def sea(bg="#5ab8f0", deep="#2f86d0"):
    return (f'<rect width="600" height="600" fill="{bg}"/><path d="M0 300 Q300 260 600 300 V600 H0 Z" fill="{deep}" opacity=".45"/>'
            + part("drift", "".join(f'<path d="M{x} {yy} l30 300" stroke="#ffffff" stroke-width="18" opacity=".12"/>' for x, yy in ((80, -20), (220, -40), (380, -30), (500, -20)))))

def littlefish(x, y, s=1, c="#ffd23f", flip=False):
    f = -1 if flip else 1
    return part("drift", f'<g transform="translate({x} {y}) scale({s*f} {s})"><path d="M-30 0 Q0 -24 30 0 Q0 24 -30 0 Z" fill="{c}" {O4}/><path d="M-28 0 L-48 -16 V16 Z" fill="{c}" {O4}/><circle cx="14" cy="-4" r="4" fill="{K}"/></g>')

def cut_below(content, y, cid):
    """show content only above height y (hides the long body of a bust under a table or sofa); cid must be unique in the picture"""
    return f'<clipPath id="{cid}"><rect x="-10" y="-10" width="620" height="{y+10}"/></clipPath><g clip-path="url(#{cid})">{content}</g>'

# ---------------- batch 2: vehicles, little creatures, monsters ----------------
def wheel4(cx, cy, r=30, c="#3d4b5c", hub="#d7dde3"):
    """a wheel that spins while reading"""
    return part("spin", f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}" {O}/><circle cx="{cx}" cy="{cy}" r="{r*.45:.0f}" fill="{hub}" {O4}/>'
                f'<path d="M{cx-r*.45:.0f} {cy} H{cx+r*.45:.0f} M{cx} {cy-r*.45:.0f} V{cy+r*.45:.0f}" stroke="{K}" stroke-width="3"/>')

def tricycle(x, y, s=1, c="#ef4b3c"):
    """a tricycle side view, ground at y: one big front wheel and two small back wheels (one behind the other, a little offset)"""
    return (f'<g transform="translate({x} {y}) scale({s})">' + wheel4(-96, -34, 30, "#3d4b5c") + wheel4(-60, -34, 30)
            + f'<path d="M-80 -40 L20 -110 L60 -64 M20 -110 L-60 -120 M60 -64 L60 -170 L30 -186" fill="none" stroke="{K}" stroke-width="18"/>'
            + f'<path d="M-80 -40 L20 -110 L60 -64 M20 -110 L-60 -120 M60 -64 L60 -170 L30 -186" fill="none" stroke="{c}" stroke-width="9"/>'
            + f'<rect x="-90" y="-136" width="60" height="18" rx="9" fill="{K}"/><path d="M20 -186 h30" stroke="{K}" stroke-width="14"/>'
            + wheel4(60, -64, 64) + '</g>')

def kite(x, y, s=1, c="#ef4b3c", c2="#ffd23f", tail_to=None):
    tx, ty = tail_to or (x - 40 * s, y + 200 * s)
    bows = "".join(f'<path transform="translate({x+(tx-x)*k:.0f} {y+80*s+(ty-y-80*s)*k:.0f})" d="M0 0 l-12 -8 v16 Z M0 0 l12 -8 v16 Z" fill="{c2}" stroke="{K}" stroke-width="2.5"/>' for k in (.3, .6, .9))
    return part("bob", f'<path d="M{x} {y+80*s:.0f} Q{(x+tx)/2-30:.0f} {(y+ty)/2:.0f} {tx} {ty}" fill="none" stroke="{K}" stroke-width="3"/>' + bows
                + f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -80 L56 0 L0 80 L-56 0 Z" fill="{c}" {O}/><path d="M0 -80 L0 80 M-56 0 H56" stroke="{c2}" stroke-width="6"/>'
                + f'<path d="M0 -80 L56 0 L0 80 L-56 0 Z" fill="none" {O4}/></g>', "50% 100%")

def octopus(x, y, s=1, c="#7c9cf0"):
    arms = "".join(part("wag", f'<path d="M{-70+i*20} 40 Q{-150+i*43} 120 {-170+i*48} 200 q20 10 26 -6" fill="none" stroke="{K}" stroke-width="30"/>'
                        f'<path d="M{-70+i*20} 40 Q{-150+i*43} 120 {-170+i*48} 200 q20 10 26 -6" fill="none" stroke="{c}" stroke-width="18"/>', "0% 0%") for i in range(8))
    return (f'<g transform="translate({x} {y}) scale({s})">' + arms
            + f'<path d="M-110 50 Q-130 -150 0 -160 Q130 -150 110 50 Q0 80 -110 50 Z" fill="{c}" {O}/>'
            + part("blink", f'<circle cx="-40" cy="-30" r="16" fill="#fff" {O4}/><circle cx="40" cy="-30" r="16" fill="#fff" {O4}/><circle cx="-36" cy="-28" r="8" fill="{K}"/><circle cx="44" cy="-28" r="8" fill="{K}"/>')
            + f'<path d="M-24 14 Q0 34 24 14" fill="none" stroke="{K}" stroke-width="6"/><ellipse cx="-70" cy="0" rx="14" ry="8" fill="#ff8fa3" opacity=".6"/><ellipse cx="70" cy="0" rx="14" ry="8" fill="#ff8fa3" opacity=".6"/></g>')

def dragonfly(x, y, s=1, c="#2f9be1"):
    w = lambda d, cls, o: part(cls, f'<ellipse cx="{d*95}" cy="{o}" rx="95" ry="26" fill="#dff4ff" fill-opacity=".85" {O4} transform="rotate({d*-8} {d*95} {o})"/>', ("100%" if d < 0 else "0%") + " 50%")
    return (f'<g transform="translate({x} {y}) scale({s})">' + w(-1, "flap", -20) + w(1, "flapR", -20) + w(-1, "flapR", 30) + w(1, "flap", 30)
            + f'<rect x="-12" y="-10" width="24" height="230" rx="12" fill="{c}" {O}/>' + "".join(f'<path d="M-12 {yy} H12" stroke="{K}" stroke-width="3"/>' for yy in range(60, 220, 26))
            + f'<ellipse cx="0" cy="-10" rx="22" ry="30" fill="{c}" {O}/><circle cx="0" cy="-58" r="26" fill="{c}" {O}/>'
            + part("blink", f'<circle cx="-16" cy="-64" r="12" fill="{K}"/><circle cx="16" cy="-64" r="12" fill="{K}"/><circle cx="-12" cy="-68" r="4" fill="#fff"/><circle cx="20" cy="-68" r="4" fill="#fff"/>') + '</g>')

def frogeggs(x, y, s=1, n=22, seed=2, hatch=0):
    """a cluster of jelly frog eggs with dark dots; hatch = how many are empty (broken)"""
    r = random.Random(seed)
    pts = [(r.uniform(-90, 90), r.uniform(-60, 60)) for _ in range(n)]
    out = ""
    for i, (ex, ey) in enumerate(pts):
        out += f'<circle cx="{ex:.0f}" cy="{ey:.0f}" r="20" fill="#f4fbff" fill-opacity=".85" stroke="#7fb7d6" stroke-width="3"/>'
        if i >= hatch:
            out += f'<circle cx="{ex:.0f}" cy="{ey:.0f}" r="7" fill="{K}"/>'
    return part("bob", f'<g transform="translate({x} {y}) scale({s})">{out}</g>')

def tadpole(x, y, s=1, stage=0, rot=0, c="#6b7d3a", tail=None):
    """stage 0 plain, 1 back legs, 2 back + front legs, 3 froglet (green, short tail); tail = length to override"""
    if stage == 3: c = "#6cc04a"
    tail = tail if tail is not None else {0: 150, 1: 150, 2: 120, 3: 50}[stage]
    legs = ""
    if stage >= 1:
        legs += f'<path d="M-30 20 q-20 30 -50 30 M-30 -20 q-20 -30 -50 -30" fill="none" stroke="{K}" stroke-width="14"/><path d="M-30 20 q-20 30 -50 30 M-30 -20 q-20 -30 -50 -30" fill="none" stroke="{c}" stroke-width="7"/>'
    if stage >= 2:
        legs += f'<path d="M30 26 l10 30 M30 -26 l10 -30" stroke="{K}" stroke-width="12"/><path d="M30 26 l10 30 M30 -26 l10 -30" stroke="{c}" stroke-width="6"/>'
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            + part("wag", f'<path d="M-40 0 Q-{40+tail*.5:.0f} -30 -{40+tail} 0 Q-{40+tail*.5:.0f} 26 -40 0 Z" fill="{c}" fill-opacity=".85" {O4}/>', "100% 50%")
            + legs + f'<ellipse cx="0" cy="0" rx="54" ry="40" fill="{c}" {O}/>'
            + part("blink", f'<circle cx="26" cy="-18" r="9" fill="#fff" {O4}/><circle cx="26" cy="18" r="9" fill="#fff" {O4}/><circle cx="29" cy="-18" r="4" fill="{K}"/><circle cx="29" cy="18" r="4" fill="{K}"/>')
            + '</g>')

def pondwater(top=110, c="#7ccbd8"):
    """underwater pond: a sky strip, the water surface line, weeds and a muddy bottom"""
    weeds = "".join(part("wag", f'<path d="M{wx} 600 q-24 -60 0 -130 q24 -60 0 -130" fill="none" stroke="{K}" stroke-width="16"/><path d="M{wx} 600 q-24 -60 0 -130 q24 -60 0 -130" fill="none" stroke="#3f9f4a" stroke-width="8"/>'
                        f'<ellipse cx="{wx+22}" cy="440" rx="22" ry="10" fill="#5bbf4a" {O4}/><ellipse cx="{wx-20}" cy="380" rx="22" ry="10" fill="#5bbf4a" {O4}/>', "50% 100%") for wx in (50, 550))
    return (f'<rect width="600" height="600" fill="{c}"/><rect width="600" height="{top}" fill="#dff3ff"/>'
            + f'<path d="M-10 {top} q40 -14 80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0" fill="none" stroke="#fff" stroke-width="8"/>'
            + weeds + f'<path d="M-10 540 Q300 500 610 540 V610 H-10 Z" fill="#a98a5a" {O}/>')

def peacock(x, y, s=1):
    feathers = "".join(f'<g transform="rotate({a})"><path d="M0 0 Q-24 -120 0 -220 Q24 -120 0 0 Z" fill="#2f9f8a" {O4}/><ellipse cx="0" cy="-190" rx="18" ry="24" fill="#ffd23f" {O4}/><circle cx="0" cy="-190" r="10" fill="#2f5bd9"/></g>' for a in range(-80, 81, 16))
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("tilt", f'<g transform="translate(0 -110)">{feathers}</g>', "50% 100%")
            + f'<path d="M-20 -40 L-24 0 M20 -40 L24 0" stroke="{K}" stroke-width="8"/>'
            + f'<ellipse cx="0" cy="-90" rx="50" ry="60" fill="#2f5bd9" {O}/><path d="M10 -130 Q30 -200 10 -250" fill="none" stroke="{K}" stroke-width="34"/><path d="M10 -130 Q30 -200 10 -250" fill="none" stroke="#2f5bd9" stroke-width="22"/>'
            + f'<circle cx="12" cy="-262" r="28" fill="#2f5bd9" {O}/><path d="M36 -262 L62 -254 L36 -246 Z" fill="#ffb627" {O4}/>'
            + part("blink", f'<circle cx="22" cy="-268" r="6" fill="{K}"/>') + "".join(f'<path d="M{cx} -290 l{cx/3:.0f} -26" stroke="{K}" stroke-width="3"/><circle cx="{cx+cx/3:.0f}" cy="-318" r="6" fill="#2f5bd9" {O4}/>' for cx in (-6, 6, 18)) + '</g>')

def slug(x, y, s=1, c="#d9a85a"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-150 0 Q-150 -50 -80 -56 Q20 -70 100 -60 Q150 -56 150 0 Z" fill="{c}" {O}/>'
            + part("wag", f'<path d="M110 -56 L130 -110 M140 -54 L170 -100" stroke="{K}" stroke-width="6"/><circle cx="130" cy="-114" r="9" fill="{K}"/><circle cx="170" cy="-104" r="9" fill="{K}"/>', "0% 100%")
            + f'<path d="M110 -20 q14 10 26 0" fill="none" stroke="{K}" stroke-width="4"/>' + part("drift", f'<path d="M-170 6 h-60" stroke="#fff" stroke-width="8" opacity=".7"/>') + '</g>')

def monster(x, y, s=1, c="#6cd36c", c2="#3f9f4a"):
    """a silly scary monster (round, horns, teeth) — scary but friendly"""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 -150 L-80 -220 L-30 -170 Z M60 -150 L80 -220 L30 -170 Z" fill="#ffd23f" {O4}/>'
            + part("wag", f'<path d="M-110 -40 Q-170 -90 -160 -140" fill="none" stroke="{K}" stroke-width="34"/><path d="M-110 -40 Q-170 -90 -160 -140" fill="none" stroke="{c}" stroke-width="22"/>', "100% 100%")
            + f'<path d="M-110 0 Q-130 -170 0 -180 Q130 -170 110 0 Z" fill="{c}" {O}/>' + "".join(f'<circle cx="{px}" cy="{py}" r="12" fill="{c2}"/>' for px, py in ((-70, -60), (60, -120), (80, -40), (-40, -140)))
            + part("blink", f'<circle cx="-36" cy="-110" r="22" fill="#fff" {O4}/><circle cx="36" cy="-110" r="22" fill="#fff" {O4}/><circle cx="-32" cy="-106" r="10" fill="{K}"/><circle cx="40" cy="-106" r="10" fill="{K}"/>')
            + part("talk", f'<path d="M-60 -60 Q0 0 60 -60 Z" fill="#b3261e" {O4}/>' + "".join(f'<path d="M{tx} -58 l8 14 l8 -14 Z" fill="#fff" stroke="{K}" stroke-width="2"/>' for tx in (-44, -20, 4, 28)), "50% 0%")
            + '</g>')

def fishbowl(x, y, s=1, inner=""):
    """a round fish bowl standing on y; inner is drawn inside (bowl centre is x, y-130*s)"""
    cid = f"bowl{x}{y}"
    return (f'<clipPath id="{cid}"><circle cx="{x}" cy="{y-130*s:.0f}" r="{126*s:.0f}"/></clipPath>'
            f'<circle cx="{x}" cy="{y-130*s:.0f}" r="{130*s:.0f}" fill="#d8f2ff" fill-opacity=".7" {O}/>'
            f'<g clip-path="url(#{cid})"><rect x="{x-140*s:.0f}" y="{y-200*s:.0f}" width="{280*s:.0f}" height="{220*s:.0f}" fill="#7fd0f2" opacity=".8"/>'
            f'<ellipse cx="{x}" cy="{y-14*s:.0f}" rx="{110*s:.0f}" ry="{24*s:.0f}" fill="#f2d79a"/>{inner}</g>'
            f'<ellipse cx="{x}" cy="{y-252*s:.0f}" rx="{70*s:.0f}" ry="{14*s:.0f}" fill="#eaf8ff" {O4}/>'
            f'<path d="M{x-80*s:.0f} {y-200*s:.0f} q-30 50 -10 110" fill="none" stroke="#fff" stroke-width="{10*s:.0f}" opacity=".8"/>')

def in_circle(content, cx, cy, r, cid):
    """show content only inside a circle (a porthole or window)"""
    return f'<clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><g clip-path="url(#{cid})">{content}</g>'

# ---------------- batch 3: food, peacocks, house things ----------------
import b3lib as B3      # b3lib.board is the cutting board (the name board above is the classroom chalkboard)

def food(kind, x, y, s=1):
    """simple cartoon foods, centred x,y: chicken beef tuna pork turkey salmon pie potato pepper greenpepper onion tomato lemon cilantro chips"""
    g = {
     "chicken": f'<path d="M-50 -10 Q-60 -60 -10 -60 Q40 -60 40 -10 Q30 30 -10 30 Q-40 30 -50 -10 Z" fill="#d9883a" {O}/><path d="M30 10 L70 40" stroke="{K}" stroke-width="22"/><path d="M30 10 L70 40" stroke="#fff6e0" stroke-width="12"/><circle cx="74" cy="34" r="12" fill="#fff6e0" {O4}/><circle cx="68" cy="50" r="12" fill="#fff6e0" {O4}/>',
     "beef": f'<path d="M-70 -20 Q-60 -60 0 -56 Q70 -50 66 0 Q60 40 0 40 Q-74 36 -70 -20 Z" fill="#b5523a" {O}/><path d="M-30 -20 q20 -10 40 0 M-20 10 q20 -10 40 0" fill="none" stroke="#ffd9c9" stroke-width="6"/>',
     "tuna": f'<rect x="-60" y="-34" width="120" height="68" rx="14" fill="#c9d1d9" {O}/><rect x="-60" y="-14" width="120" height="30" fill="#2f9be1" {O4}/><path d="M-30 0 Q0 -16 30 0 Q0 16 -30 0 Z M30 0 l10 -8 v16 Z" fill="#fff"/>',
     "pork": f'<path d="M-60 -10 Q-60 -50 -10 -50 Q60 -50 60 0 Q60 40 0 40 Q-30 40 -40 20 Q-80 20 -60 -10 Z" fill="#f2b8a0" {O}/><path d="M-60 -10 Q-80 20 -40 20" fill="none" stroke="#fff" stroke-width="8"/>',
     "turkey": f'<path d="M-80 20 Q-90 -60 0 -60 Q90 -60 80 20 Z" fill="#c9783a" {O}/><path d="M-60 -10 L-90 -40 M60 -10 L90 -40" stroke="{K}" stroke-width="18"/><path d="M-60 -10 L-90 -40 M60 -10 L90 -40" stroke="#fff6e0" stroke-width="9"/><path d="M-40 -30 q20 -14 40 0" fill="none" stroke="#e8a65a" stroke-width="6"/>',
     "salmon": f'<path d="M-70 10 Q-60 -40 0 -40 Q70 -40 70 10 Q40 34 -40 30 Q-70 28 -70 10 Z" fill="#ff8f6b" {O}/><path d="M-40 -20 q10 20 0 40 M-10 -26 q10 24 0 50 M20 -26 q10 24 0 50" fill="none" stroke="#ffd0c0" stroke-width="5"/>',
     "pie": f'<path d="M-80 0 L80 0 L0 -60 Z" fill="#ffb347" {O}/><path d="M-80 0 H80 V24 H-80 Z" fill="#e8a65a" {O}/><path d="M-50 -20 q20 -10 40 0" fill="none" stroke="#fff" stroke-width="10"/>',
     "potato": f'<path d="M-50 0 Q-56 -40 -10 -40 Q50 -44 52 -6 Q54 34 0 34 Q-46 34 -50 0 Z" fill="#c9a06a" {O}/><circle cx="-20" cy="-10" r="4" fill="#8a6a3a"/><circle cx="20" cy="10" r="4" fill="#8a6a3a"/><circle cx="10" cy="-20" r="3" fill="#8a6a3a"/>',
     "pepper": f'<path d="M-40 -30 Q-60 30 -20 50 Q0 60 20 50 Q60 30 40 -30 Q0 -50 -40 -30 Z" fill="#ef4b3c" {O}/><path d="M0 -40 V-70 l14 -6" fill="none" stroke="#3f8f3a" stroke-width="10"/>',
     "greenpepper": f'<path d="M-40 -30 Q-60 30 -20 50 Q0 60 20 50 Q60 30 40 -30 Q0 -50 -40 -30 Z" fill="#5bbf4a" {O}/><path d="M0 -40 V-70 l14 -6" fill="none" stroke="#2f6f2a" stroke-width="10"/>',
     "onion": f'<path d="M0 -70 Q10 -50 40 -30 Q70 10 40 40 Q0 60 -40 40 Q-70 10 -40 -30 Q-10 -50 0 -70 Z" fill="#e8b46a" {O}/><path d="M-20 -30 Q-30 10 -14 40 M20 -30 Q30 10 14 40" fill="none" stroke="#c98a3a" stroke-width="4"/>',
     "tomato": f'<circle r="50" fill="#e53935" {O}/><path d="M-20 -50 L0 -36 L20 -50 L10 -40 L0 -60 L-10 -40 Z" fill="#3f8f3a" {O4}/><ellipse cx="-20" cy="-14" rx="10" ry="6" fill="#fff" opacity=".5"/>',
     "lemon": f'<ellipse rx="60" ry="42" fill="#ffd23f" {O}/><path d="M56 -6 l14 -4 M-56 6 l-14 4" stroke="{K}" stroke-width="6"/>',
     "cilantro": f'<path d="M0 50 V-10 M0 10 L-30 -30 M0 0 L30 -40" stroke="#3f8f3a" stroke-width="6"/>' + "".join(f'<circle cx="{lx}" cy="{ly}" r="16" fill="#5bbf4a" {O4}/>' for lx, ly in ((-34, -36), (34, -46), (0, -20), (-14, -50), (14, -60))),
     "chips": "".join(f'<path transform="rotate({r} {cx} {cy})" d="M{cx-26} {cy+14} L{cx} {cy-26} L{cx+26} {cy+14} Z" fill="#ffd27a" {O4}/>' for cx, cy, r in ((-30, 0, 10), (10, -10, -20), (40, 6, 30), (0, 16, 0))),
    }[kind]
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'

def peafowl(x, y, s=1, body="#2f5bd9", fan="#2f9f8a", eye="#2f5bd9", open_=True, flip=False, blush=False, hen=False, extra="", bow=False):
    """a peacock (fan open or trailing) or a peahen (hen=True, brown), side view facing right, feet at y.
    extra is drawn on the head (head centre 12,-262). bow=True: a shy bird with its head bowed low"""
    f = -1 if flip else 1
    if hen: body, fan = "#a88a6a", "#c9b08a"
    if open_ and not hen:
        feathers = "".join(f'<g transform="rotate({a})"><path d="M0 0 Q-26 -130 0 -230 Q26 -130 0 0 Z" fill="{fan}" {O4}/><ellipse cx="0" cy="-200" rx="19" ry="25" fill="#ffd23f" {O4}/><circle cx="0" cy="-200" r="10" fill="{eye}"/></g>' for a in range(-84, 85, 14))
        tail = part("tilt", f'<g transform="translate(-10 -110)">{feathers}</g>', "50% 100%")
    else:
        n = 3 if hen else 6
        tail = part("wag", "".join(f'<path d="M-30 -80 Q-140 {-60+i*8} -{200 if not hen else 110} {-10+i*10} Q-130 {-30+i*8} -30 -60 Z" fill="{fan}" {O4}/>'
                            + ("" if hen else f'<ellipse cx="-{180}" cy="{-12+i*10}" rx="12" ry="8" fill="#ffd23f" {O4}/>') for i in range(n)), "100% 50%")
    neck = "M10 -130 Q60 -160 70 -150" if bow else "M10 -130 Q30 -200 10 -250"
    head_at = "translate(58 112) rotate(30 12 -262)" if bow else "translate(0 0)"
    b = (tail + f'<path d="M-20 -40 L-24 0 M20 -40 L24 0" stroke="{K}" stroke-width="8"/><path d="M-34 0 h20 M14 0 h20" stroke="{K}" stroke-width="6"/>'
         + f'<ellipse cx="0" cy="-90" rx="50" ry="60" fill="{body}" {O}/><path d="{neck}" fill="none" stroke="{K}" stroke-width="34"/><path d="{neck}" fill="none" stroke="{body}" stroke-width="22"/>'
         + part("tilt", f'<g transform="{head_at}"><circle cx="12" cy="-262" r="28" fill="{body}" {O}/><path d="M36 -262 L62 -254 L36 -246 Z" fill="#ffb627" {O4}/>'
                + part("blink", f'<circle cx="22" cy="-268" r="6" fill="{K}"/>')
                + "".join(f'<path d="M{cx} -290 l{cx/3:.0f} -26" stroke="{K}" stroke-width="3"/><circle cx="{cx+cx/3:.0f}" cy="-318" r="6" fill="{body}" {O4}/>' for cx in (-6, 6, 18))
                + (f'<ellipse cx="28" cy="-252" rx="9" ry="5" fill="#ff6f91" opacity=".8"/>' if blush else "") + extra + '</g>', "50% 100%"))
    return f'<g transform="translate({x} {y}) scale({s*f} {s})">{b}</g>'

def birdcage(x, y, s=1, open_=False, birds=""):
    """a domed birdcage hanging from a hook, bottom at y"""
    bars = "".join(f'<path d="M{bx} -20 V-200" stroke="#c9a24a" stroke-width="5"/>' for bx in range(-90, 91, 30))
    door = (f'<path d="M-30 -20 V-120 H30 V-20" fill="none" stroke="#c9a24a" stroke-width="6"/>' if not open_
            else f'<path d="M-30 -120 L-90 -100 V-10 L-30 -20" fill="none" stroke="#c9a24a" stroke-width="6"/>')
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -300 V-260" stroke="{K}" stroke-width="6"/><circle cx="0" cy="-310" r="12" fill="none" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-100 -200 Q-100 -260 0 -260 Q100 -260 100 -200" fill="none" stroke="#c9a24a" stroke-width="8"/>' + bars + '</g>' + birds
            + f'<g transform="translate({x} {y}) scale({s})">' + door + f'<rect x="-110" y="-24" width="220" height="24" rx="8" fill="#a0683a" {O}/></g>')

def dresser(x, y, s=1, open_drawer=None, c="#ff9f6b"):
    """a chest of three drawers, bottom at y; open_drawer = 0, 1 or 2 pulls one out"""
    g = f'<rect x="-150" y="-300" width="300" height="290" rx="10" fill="{c}" {O}/>'
    for i in range(3):
        dy = -280 + i * 92
        if open_drawer == i:
            g += (f'<path d="M-130 {dy} L-150 {dy+60} H150 L130 {dy} Z" fill="#8a5a33" {O4}/><rect x="-160" y="{dy+40}" width="320" height="70" rx="6" fill="{c}" {O}/>'
                  f'<circle cx="0" cy="{dy+75}" r="12" fill="#ef4b3c" {O4}/>' + "".join(f'<rect x="{-100+k*60}" y="{dy+18}" width="44" height="30" rx="6" fill="{cc}" {O4}/>' for k, cc in enumerate(("#7cc7ff", "#ff8fb1", "#ffd23f", "#9ee07a"))))
        else:
            g += f'<rect x="-130" y="{dy}" width="260" height="76" rx="6" fill="{c}" {O4}/><circle cx="0" cy="{dy+38}" r="12" fill="#ef4b3c" {O4}/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}<rect x="-140" y="-12" width="20" height="14" fill="{K}"/><rect x="120" y="-12" width="20" height="14" fill="{K}"/></g>'

def grandma(x, y, s=1, expr="smile", wave=False):
    """Grandma: a whole standing figure with white hair in a bun and glasses (kids.fullkid with wear=glasses)"""
    p = KD.P(style="bun", hair="#e4e4e4", shirt="#c9a2e8", neck="cardigan", inner="#fff")
    return KD.fullkid(x, y, s, p, SKINS["light"], wear=("shirt", "pants", "shoes", "glasses"), expr=expr, wave=wave,
                      colors=dict(shirt="#c9a2e8", pants="#7a6a8a", shoes="#5a3a24"))

def soundword(x, y, word, size=70, c="#ffd23f", rot=-8, burst="#ff6b5b"):
    """a comic sound word in a spiky burst"""
    rx = max(110, len(word) * size * .42) / (size / 70)      # wide enough for the word
    pts = " ".join(f'{x+(rx if i % 2 == 0 else rx*.7)*math.cos(math.radians(i*20))*size/70:.0f},{y+(84 if i % 2 == 0 else 56)*math.sin(math.radians(i*20))*size/70:.0f}' for i in range(18))
    return part("twinkle", f'<polygon points="{pts}" fill="{burst}" {O}/>' + f'<g transform="rotate({rot} {x} {y})">' + text(x, y + size * .35, word, size, c, extra=f'stroke="{K}" stroke-width="3"') + '</g>')
