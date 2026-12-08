"""Kid characters for Picture books 2nd: the family hair styles (make_family.py) on a new head
with a face for each feeling: happy, sad, sorry, excited, scared, shy, mad, sleepy.
kid(p, skin, expr, x, y, s, arms, over, hat) draws a bust; arm() adds a sleeve and hand."""
import common
from pb2 import K, part
import make_family as mf

W = 5
def P(**k):
    base = dict(hair="#2b2118", style="messy", shirt="#ff9f1c", neck="round")
    base.update(k); return base

def brows(kind):
    d = {"up":     "M-56 -40 Q-36 -56 -16 -44 M16 -44 Q36 -56 56 -40",
         "worry":  "M-56 -30 Q-36 -36 -16 -50 M16 -50 Q36 -36 56 -30",
         "mad":    "M-58 -50 L-14 -30 M14 -30 L58 -50",
         "calm":   "M-54 -32 Q-36 -44 -18 -34 M18 -34 Q36 -44 54 -32"}[kind]
    return f'<path d="{d}" fill="none" stroke="{K}" stroke-width="8"/>'

def face(expr):
    """features drawn on a head of radius 98 centred at 0,0"""
    cheeks = '<ellipse cx="-60" cy="30" rx="17" ry="10" fill="#ff8fa3" opacity=".6"/><ellipse cx="60" cy="30" rx="17" ry="10" fill="#ff8fa3" opacity=".6"/>'
    nose = f'<path d="M-8 16 Q0 26 8 16" fill="none" stroke="{K}" stroke-width="5"/>'
    dot = lambda pts, r=11: part("blink", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{K}"/><circle cx="{x+3}" cy="{y-4}" r="4" fill="#fff"/>' for x, y in pts))
    if expr == "happy":
        return (brows("up") + part("blink", f'<path d="M-52 -2 Q-36 -20 -20 -2 M20 -2 Q36 -20 52 -2" fill="none" stroke="{K}" stroke-width="8"/>') + cheeks + nose
                + f'<path d="M-48 32 Q0 104 48 32 Z" fill="#b3261e" stroke="{K}" stroke-width="{W}"/>'
                  f'<path d="M-42 36 H42 Q38 50 30 52 H-30 Q-38 50 -42 36 Z" fill="#fff"/><path d="M-20 74 Q0 62 20 74 Q0 86 -20 74 Z" fill="#ff8fa3"/>')
    if expr == "sad":
        tears = part("bob", '<path d="M-40 18 q-12 20 0 28 q12 -8 0 -28 Z M40 18 q-12 20 0 28 q12 -8 0 -28 Z" fill="#6ec3ff" stroke="#2f7de1" stroke-width="3"/>')
        return (brows("worry") + dot([(-36, -4), (36, -4)]) + cheeks + nose + tears
                + f'<path d="M-30 62 Q0 36 30 62" fill="none" stroke="{K}" stroke-width="7"/>')
    if expr == "sorry":
        return (brows("worry") + part("blink", f'<circle cx="-40" cy="2" r="10" fill="{K}"/><circle cx="32" cy="2" r="10" fill="{K}"/>') + cheeks + nose
                + f'<path d="M-24 54 Q-12 46 0 54 Q12 62 24 54" fill="none" stroke="{K}" stroke-width="6"/>')
    if expr == "excited":
        return (brows("up") + part("blink", "".join(f'<circle cx="{x}" cy="-6" r="17" fill="#fff" stroke="{K}" stroke-width="5"/><circle cx="{x}" cy="-4" r="10" fill="{K}"/><circle cx="{x+4}" cy="-8" r="4" fill="#fff"/>' for x in (-38, 38)))
                + cheeks + nose + part("talk", f'<ellipse cx="0" cy="56" rx="34" ry="30" fill="#b3261e" stroke="{K}" stroke-width="{W}"/><ellipse cx="0" cy="70" rx="18" ry="10" fill="#ff8fa3"/>'))
    if expr == "scared":
        sweat = part("bob", '<path d="M82 -60 q-14 22 0 30 q14 -8 0 -30 Z" fill="#bfe6ff" stroke="#2f7de1" stroke-width="3"/>')
        return (brows("worry") + part("blink", "".join(f'<circle cx="{x}" cy="-4" r="20" fill="#fff" stroke="{K}" stroke-width="5"/><circle cx="{x}" cy="-2" r="7" fill="{K}"/>' for x in (-38, 38)))
                + nose + sweat + f'<path d="M-26 60 q6 -10 13 0 q6 10 13 0 q6 -10 13 0 q6 10 13 0" fill="none" stroke="{K}" stroke-width="6"/>')
    if expr == "shy":
        blush = '<ellipse cx="-58" cy="28" rx="24" ry="14" fill="#ff6f91" opacity=".7"/><ellipse cx="58" cy="28" rx="24" ry="14" fill="#ff6f91" opacity=".7"/>'
        return (brows("calm") + part("blink", f'<circle cx="-26" cy="0" r="10" fill="{K}"/><circle cx="46" cy="0" r="10" fill="{K}"/><circle cx="-23" cy="-4" r="4" fill="#fff"/><circle cx="49" cy="-4" r="4" fill="#fff"/>')
                + blush + nose + f'<path d="M-16 48 Q0 60 16 48" fill="none" stroke="{K}" stroke-width="6"/>')
    if expr == "mad":
        red = '<ellipse cx="-56" cy="28" rx="22" ry="13" fill="#ff4d4d" opacity=".55"/><ellipse cx="56" cy="28" rx="22" ry="13" fill="#ff4d4d" opacity=".55"/>'
        return (brows("mad") + dot([(-36, -6), (36, -6)], 10) + red + nose
                + f'<path d="M-30 52 Q0 40 30 52 V66 Q0 56 -30 66 Z" fill="#fff" stroke="{K}" stroke-width="{W}"/><path d="M-30 59 Q0 48 30 59 M-10 46 V62 M10 46 V62" fill="none" stroke="{K}" stroke-width="3"/>')
    if expr == "sleepy":
        return (f'<path d="M-54 -26 Q-36 -32 -18 -26 M18 -26 Q36 -32 54 -26" fill="none" stroke="{K}" stroke-width="7"/>'
                f'<path d="M-52 2 Q-36 14 -20 2 M20 2 Q36 14 52 2" fill="none" stroke="{K}" stroke-width="7"/>' + cheeks + nose
                + part("talk", f'<ellipse cx="0" cy="58" rx="20" ry="24" fill="#7a1f1a" stroke="{K}" stroke-width="{W}"/>', "50% 0%"))
    if expr == "smile":   # open eyes and a big closed smile (used for close-ups of the face)
        return (brows("calm") + dot([(-36, -4), (36, -4)], 12) + cheeks + nose
                + f'<path d="M-38 42 Q0 84 38 42" fill="none" stroke="{K}" stroke-width="7"/><path d="M-30 50 Q0 74 30 50" fill="none" stroke="#fff" stroke-width="5" opacity=".0"/>')
    if expr in ("lookup", "lookdown"):   # big round eyes with the pupils looking up or down
        dy = -12 if expr == "lookup" else 8
        return (brows("up" if expr == "lookup" else "calm") + part("blink", "".join(f'<circle cx="{x}" cy="-4" r="20" fill="#fff" stroke="{K}" stroke-width="5"/><circle cx="{x}" cy="{-4+dy}" r="10" fill="{K}"/><circle cx="{x+3}" cy="{-8+dy}" r="3.5" fill="#fff"/>' for x in (-38, 38)))
                + cheeks + nose + f'<path d="M-24 50 Q0 70 24 50" fill="none" stroke="{K}" stroke-width="6"/>')
    raise ValueError(expr)

def kid(p, skin, expr, x, y, s=1, arms="", over="", hat="", body=True):
    mf.SKIN = skin
    head = (mf.back_hair(p) + "".join(f'<circle cx="{sx*96}" cy="12" r="20" fill="{skin}" stroke="{K}" stroke-width="{W}"/>' for sx in (-1, 1))
            + f'<circle cx="0" cy="0" r="98" fill="{skin}" stroke="{K}" stroke-width="{W}"/>' + face(expr) + mf.front_hair(p) + hat)
    return f'<g transform="translate({x} {y}) scale({s})">' + (mf.body(p) if body else "") + head + arms + over + '</g>'

def arm(d, shirt, hx, hy, skin):
    mf.SKIN = skin
    return mf.sleeve(d, shirt) + mf.hand(hx, hy)



# ---------- whole-body kids (feet at 0,0) ----------
def _limb(d, c, w=34):
    return f'<path d="{d}" fill="none" stroke="{K}" stroke-width="{w+12}"/><path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"/>'

def fullkid(x, y, s, p, skin, wear=(), expr="happy", wave=False, colors=None):
    """a standing kid seen from the front. wear: any of shirt pants belt socks shoes glasses jacket backpack; wave: False, True (right arm) or "both" """
    c = dict(shirt="#ff7a59", pants="#3f6fb5", socks="#ffd23f", shoes="#ef4b3c", jacket="#3fbf7f", bag="#7c4dff", vest="#ffffff", shorts="#7cc7ff")
    c.update(colors or {})
    w = set(wear)
    o = f'stroke="{K}" stroke-width="5"'
    g = []
    if "backpack" in w:   # bag behind the body
        g.append(f'<rect x="-96" y="-370" width="192" height="170" rx="40" fill="{c["bag"]}" {o}/>')
    # legs and feet
    for sx in (-1, 1):
        g.append(_limb(f"M{sx*30} -250 L{sx*32} -30", skin, 30))
        g.append(f'<ellipse cx="{sx*36}" cy="-14" rx="28" ry="16" fill="{skin}" {o}/>')
    if "socks" in w:
        for sx in (-1, 1):
            g.append(f'<path d="M{sx*32-17} -100 V-20 Q{sx*32-17} -2 {sx*36} -2 Q{sx*36+30} -2 {sx*36+28} -18 L{sx*32+17} -30 V-100 Z" fill="{c["socks"]}" {o}/><path d="M{sx*32-17} -86 H{sx*32+17}" stroke="#ef4b3c" stroke-width="6"/>')
    if "shoes" in w:
        for sx in (-1, 1):
            g.append(f'<path d="M{sx*36-34} -4 Q{sx*36-34} -40 {sx*36} -40 Q{sx*36+36} -40 {sx*36+36} -4 Z" fill="{c["shoes"]}" {o}/><path d="M{sx*36-34} -4 H{sx*36+36}" stroke="#fff" stroke-width="8"/><path d="M{sx*36-12} -32 l14 0 M{sx*36-10} -22 l16 0" stroke="#fff" stroke-width="4"/>')
    if "pants" in w:
        g.append(f'<path d="M-66 -262 H66 L60 -40 H8 L2 -180 L-4 -180 L-8 -40 H-60 Z" fill="{c["pants"]}" {o}/><path d="M-40 -230 q10 20 30 0" fill="none" stroke="{K}" stroke-width="3" opacity=".4"/>')
    else:
        g.append(f'<path d="M-64 -262 H64 L66 -180 H6 L0 -196 L-6 -180 H-66 Z" fill="{c["shorts"]}" {o}/>')
    if "belt" in w:
        g.append(f'<rect x="-68" y="-266" width="136" height="20" rx="4" fill="#8a5a33" {o}/><rect x="-14" y="-270" width="28" height="28" rx="4" fill="#ffd23f" {o}/>')
    # arms
    left = "M-62 -360 Q-110 -420 -128 -470" if wave == "both" else "M-62 -360 Q-96 -300 -92 -232"
    lh = (-128, -478) if wave == "both" else (-92, -226)
    right = "M62 -360 Q110 -420 128 -470" if wave else "M62 -360 Q96 -300 92 -232"
    rh = (128, -478) if wave else (92, -226)
    sleeve = c["jacket"] if "jacket" in w else (c["shirt"] if "shirt" in w else None)
    for d in (left, right):
        g.append(_limb(d, skin, 30))
        if sleeve: g.append(_limb(d, sleeve, 34))
    g.append(f'<circle cx="{lh[0]}" cy="{lh[1]}" r="19" fill="{skin}" {o}/><circle cx="{rh[0]}" cy="{rh[1]}" r="19" fill="{skin}" {o}/>')
    # body
    top = c["shirt"] if "shirt" in w else c["vest"]
    g.append(f'<path d="M-68 -372 Q0 -392 68 -372 L66 -250 H-66 Z" fill="{top}" {o}/>')
    if "shirt" in w:
        g.append(f'<path d="M-20 -384 L0 -350 L20 -384" fill="#fff" {o}/><path d="M0 -350 V-256" stroke="{K}" stroke-width="3"/><g fill="{K}"><circle cx="0" cy="-330" r="4"/><circle cx="0" cy="-300" r="4"/><circle cx="0" cy="-272" r="4"/></g>')
        g.append(f'<path d="M-60 -340 H-20 M-62 -300 H-20 M20 -340 H60 M20 -300 H62" stroke="#e0503a" stroke-width="5" opacity=".6"/>')
    if "belt" in w and "pants" in w:
        pass
    if "jacket" in w:
        g.append(f'<path d="M-70 -374 Q-40 -386 -22 -380 L-30 -246 H-70 Z M70 -374 Q40 -386 22 -380 L30 -246 H70 Z" fill="{c["jacket"]}" {o}/><path d="M-52 -290 h20 M32 -290 h20" stroke="{K}" stroke-width="4"/>')
    if "backpack" in w:
        g.append(f'<path d="M-50 -378 Q-58 -310 -50 -250 M50 -378 Q58 -310 50 -250" fill="none" stroke="{K}" stroke-width="20"/><path d="M-50 -378 Q-58 -310 -50 -250 M50 -378 Q58 -310 50 -250" fill="none" stroke="{c["bag"]}" stroke-width="10"/>')
    # head
    g.append(f'<rect x="-14" y="-410" width="28" height="30" fill="{skin}" {o}/>')
    gl = ""
    if "glasses" in w:
        gl = (f'<g fill="#fff" fill-opacity=".3" stroke="#2f7de1" stroke-width="6"><circle cx="-36" cy="-4" r="24"/><circle cx="36" cy="-4" r="24"/></g>'
              f'<path d="M-12 -6 Q0 -14 12 -6 M-60 -8 L-94 -16 M60 -8 L94 -16" fill="none" stroke="#2f7de1" stroke-width="6"/>')
    g.append(kid(p, skin, expr, 0, -470, .62, body=False, over=gl))
    return f'<g transform="translate({x} {y}) scale({s})">' + "".join(g) + '</g>'

def runner(x, y, s, p, skin, shirt="#ffd23f", pants="#3f6fb5", bag="#ef4b3c", shoes="#2f9be1"):
    """a kid running to the right (feet near 0,0); legs and arms swing while reading"""
    o = f'stroke="{K}" stroke-width="5"'
    leg = lambda: (_limb("M0 0 L10 110 L0 200", pants, 34) + f'<path d="M-24 196 Q-24 172 6 172 Q44 172 48 196 Z" fill="{shoes}" {o}/>')
    arm_ = lambda: _limb("M0 0 Q20 60 60 80", shirt, 30) + f'<circle cx="64" cy="82" r="18" fill="{skin}" {o}/>'
    g = [part("flap", f'<g transform="translate(-8 -230) rotate(-30)">{leg()}</g>', "50% 0%"),
         part("flapR", f'<g transform="translate(-30 -390) rotate(40)">{arm_()}</g>', "0% 0%"),
         f'<rect x="-120" y="-420" width="80" height="120" rx="24" fill="{bag}" {o}/><path d="M-110 -370 H-50" stroke="{K}" stroke-width="4"/>',
         f'<path d="M-50 -420 Q10 -440 40 -400 L30 -250 Q-10 -230 -50 -250 Z" fill="{shirt}" {o}/>',
         f'<path d="M-46 -250 Q-6 -236 32 -256 L34 -220 Q-6 -206 -48 -222 Z" fill="{pants}" {o}/>',
         part("flapR", f'<g transform="translate(10 -230) rotate(30)">{leg()}</g>', "50% 0%"),
         f'<path d="M-30 -418 Q-40 -360 -40 -300" fill="none" stroke="{K}" stroke-width="16"/><path d="M-30 -418 Q-40 -360 -40 -300" fill="none" stroke="{bag}" stroke-width="8"/>',
         part("flap", f'<g transform="translate(0 -390) rotate(-50)">{arm_()}</g>', "0% 0%"),
         kid(p, skin, "happy", 0, -480, .6, body=False)]
    return f'<g transform="translate({x} {y}) scale({s})">' + "".join(g) + '</g>'
