"""Shared drawings for "Picture books 5th" (RAZ level D).

Builds on b4lib (kids roster, pets, rooms, yards, shops, food, soundword, ...) and saves into the
5th site (pb5.save).  New here: work hats and uniforms for grown-ups (person + hats + overlays),
puffy cloud shapes made of circles, a wide street with buildings, farm buildings, coins and a dollar
bill, the borrowed sitting frog, and a few animals (anteater, lizard, giraffe, turtle, fly).
Moving parts use the classes index.html animates: blink, wag, flap, flapR, spin, bob, twinkle, talk,
tilt, drift (pivot with --o via part(cls, body, "x% y%"))."""
import math, random
from b4lib import *                       # noqa: F401,F403
from b4lib import borrow, O, O4, FONT, ROSTER, SKINS, KD
from pb5 import save, SITE5                # pictures go to the 5th site (not site 4)
import vehicles as V

_f = borrow("make_on.py", ["frog", "limb"])
frog = _f["frog"]                          # frog(x, y, s, arms="sit"|"wave"|"up"|"hold"|"reach", flip=)

# ---------------- more grown-ups for this site ----------------
ROSTER.update({
    "grandpa": (KD.P(style="bald", hair="#e9e9e9", shirt="#a8673f", moustache=True), SKINS["light"], dict(shirt="#a8673f", pants="#6b5a4a", shoes="#5a3a24")),
    "uncle": (KD.P(style="short", hair="#3b2414", shirt="#2f9be1", beard=True), SKINS["tan"], dict(shirt="#2f9be1", pants="#3d4b5c", shoes="#5a3a24")),
    "aunt": (KD.P(style="long", hair="#2b2118", shirt="#ff5fa2"), SKINS["dark"], dict(shirt="#ff5fa2", pants="#3f6fb5", shoes="#7c4dff")),
    "nina": (KD.P(style="long", hair="#f0c64a", shirt="#7cc7ff"), SKINS["light"], dict(shirt="#7cc7ff", pants="#ff5fa2", shoes="#3fbf7f")),
    "ben": (KD.P(style="short", hair="#c0582b", shirt="#ffffff", moustache=True), SKINS["light"], dict(shirt="#ffffff", pants="#3d4b5c", shoes="#2b2b2b")),
})

def person(who, x, y, s=1, expr="happy", hat="", over="", under="", wear=("shirt", "pants", "shoes"), wave=False, colors=None):
    """a whole standing roster person, feet at x,y.  hat: svg in head coordinates (head centre 0,0, radius 98);
    over: svg drawn on top in body coordinates (feet 0,0; chest about y -370..-250; hands at (+-92, -226),
    a waving right hand at (128, -478)); under: body coordinates, drawn behind the person"""
    g = kid(who, 0, 0, 1, expr=expr, wear=wear, wave=wave, hat=hat, colors=colors)
    return f'<g transform="translate({x} {y}) scale({s})">{under}{g}{over}</g>'

# hats: head coordinates (centre 0,0, radius 98)
def hardhat(c="#ffd23f"):
    return (f'<path d="M-100 -40 Q-104 -128 0 -132 Q104 -128 100 -40 Z" fill="{c}" {O}/>'
            f'<rect x="-124" y="-52" width="248" height="26" rx="12" fill="{c}" {O}/><path d="M0 -130 V-56" stroke="{K}" stroke-width="5" opacity=".5"/>')

def firehelmet(c="#ef3b2c"):
    return (f'<path d="M-150 -30 Q0 -6 150 -30 Q140 -10 0 4 Q-140 -10 -150 -30 Z" fill="{c}" {O}/>'
            f'<path d="M-96 -40 Q-100 -134 0 -138 Q100 -134 96 -40 Z" fill="{c}" {O}/><path d="M0 -136 V-50" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-36 -110 H36 L30 -48 H-30 Z" fill="#ffd23f" {O4}/><text x="0" y="-64" text-anchor="middle" {FONT} font-size="40" fill="{K}">1</text>')

def policecap(c="#24407a"):
    return (f'<path d="M-104 -52 Q-110 -126 0 -130 Q110 -126 104 -52 Z" fill="{c}" {O}/>'
            f'<rect x="-104" y="-62" width="208" height="26" fill="#1a2a4f" {O}/><path d="M-90 -40 Q0 -8 90 -40 L80 -24 Q0 4 -80 -24 Z" fill="{K}"/>'
            f'<path d="M0 -118 l14 18 l-6 20 h-16 l-6 -20 Z" fill="#ffd23f" {O4}/>')

def chefhat():
    return (f'<rect x="-70" y="-110" width="140" height="56" fill="#fff" {O}/>'
            + "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" {O}/>' for cx, cy, r in ((-56, -150, 44), (56, -150, 44), (0, -176, 52)))
            + f'<path d="M-66 -120 H66" stroke="#fff" stroke-width="14"/><rect x="-74" y="-80" width="148" height="30" rx="8" fill="#fff" {O}/>')

def strawhat(c="#f2c46a", band="#ef4b3c"):
    return (f'<ellipse cx="0" cy="-58" rx="170" ry="34" fill="{c}" {O}/><path d="M-84 -60 Q-90 -150 0 -152 Q90 -150 84 -60 Z" fill="{c}" {O}/>'
            f'<path d="M-86 -78 Q0 -66 86 -78 L86 -62 Q0 -50 -86 -62 Z" fill="{band}" {O4}/>')

def scrubcap(c="#7cc7ff"):
    return f'<path d="M-102 -20 Q-110 -126 0 -128 Q110 -126 102 -20 Q60 -50 0 -48 Q-60 -50 -102 -20 Z" fill="{c}" {O}/><path d="M-20 -110 q20 -10 40 0" fill="none" stroke="{K}" stroke-width="3" opacity=".4"/>'

def bikehelmet(c="#2f9be1", c2="#fff"):
    return (f'<path d="M-104 -30 Q-108 -134 0 -136 Q108 -134 104 -30 Q60 -56 0 -56 Q-60 -56 -104 -30 Z" fill="{c}" {O}/>'
            f'<path d="M-50 -120 L-40 -70 M0 -134 V-60 M50 -120 L40 -70" stroke="{c2}" stroke-width="12"/>')

def facemask(c="#cfeaff"):
    """a dentist's mask over mouth and nose (head coordinates)"""
    return (f'<path d="M-66 10 Q0 0 66 10 L60 70 Q0 96 -60 70 Z" fill="{c}" {O4}/><path d="M-50 34 H50 M-46 54 H46" stroke="{K}" stroke-width="3" opacity=".35"/>'
            f'<path d="M-66 16 L-96 0 M66 16 L96 0" stroke="{K}" stroke-width="4"/>')

# overlays: body coordinates (feet at 0,0)
def vest(c="#ff8a1f", stripe="#fff36b"):
    return (f'<path d="M-68 -372 L-30 -376 L-14 -250 H-66 Z M68 -372 L30 -376 L14 -250 H66 Z" fill="{c}" {O}/>'
            f'<path d="M-66 -300 H-22 M22 -300 H66 M-66 -276 H-18 M18 -276 H66" stroke="{stripe}" stroke-width="10"/>')

def coat(c="#ffffff"):
    """an open white coat over the shirt, with its sleeves over the arms at the sides"""
    return (f'<path d="M-62 -360 Q-96 -300 -92 -242" fill="none" stroke="{K}" stroke-width="48"/><path d="M-62 -360 Q-96 -300 -92 -242" fill="none" stroke="{c}" stroke-width="36"/>'
            f'<path d="M62 -360 Q96 -300 92 -242" fill="none" stroke="{K}" stroke-width="48"/><path d="M62 -360 Q96 -300 92 -242" fill="none" stroke="{c}" stroke-width="36"/>'
            f'<path d="M-72 -374 Q-40 -388 -20 -382 L-26 -190 H-74 Z M72 -374 Q40 -388 20 -382 L26 -190 H74 Z" fill="{c}" {O}/>'
            f'<rect x="34" y="-322" width="26" height="22" fill="none" stroke="{K}" stroke-width="3"/>')

def stethoscope():
    return (f'<path d="M-30 -382 Q-40 -320 -6 -296 Q30 -320 30 -382" fill="none" stroke="{K}" stroke-width="7"/>'
            f'<path d="M-6 -296 Q-10 -250 -40 -246" fill="none" stroke="{K}" stroke-width="7"/><circle cx="-44" cy="-244" r="14" fill="#c9d1d9" {O4}/>')

def apron(c="#ffffff"):
    return f'<path d="M-50 -360 H50 L60 -150 Q0 -136 -60 -150 Z" fill="{c}" {O}/><rect x="-30" y="-230" width="60" height="40" rx="6" fill="none" stroke="{K}" stroke-width="3"/>'

def scarf(c="#ef3b2c"):
    return f'<path d="M-44 -384 Q0 -360 44 -384 L36 -360 Q0 -340 -36 -360 Z" fill="{c}" {O4}/><path d="M-6 -352 L-24 -300 L4 -306 Z" fill="{c}" {O4}/>'

def badge(x=-40, y=-336, c="#ffd23f"):
    return f'<path transform="translate({x} {y})" d="M0 -16 L6 -6 L16 -5 L9 3 L11 14 L0 9 L-11 14 L-9 3 L-16 -5 L-6 -6 Z" fill="{c}" {O4}/>'

def uniform(c="#3f6fb5"):
    """paint the shirt as a uniform colour (use as person(colors=uniform(...)))"""
    return dict(shirt=c, pants=c)

# ---------------- skies and clouds ----------------
def blob(circles, fill="#ffffff", line=K, w=6, shade=None):
    """a puffy shape made of circles (x, y, r) with one outline round the whole outside;
    shade: a soft colour showing along the lower edge of every puff"""
    out = "".join(f'<circle cx="{x}" cy="{y}" r="{r + w / 2}" fill="{line}"/>' for x, y, r in circles)
    if not shade:
        return out + "".join(f'<circle cx="{x}" cy="{y}" r="{r - w / 2}" fill="{fill}"/>' for x, y, r in circles)
    low = "".join(f'<circle cx="{x}" cy="{y}" r="{r - w / 2}" fill="{shade}"/>' for x, y, r in circles)
    top = "".join(f'<circle cx="{x - r * .06:.1f}" cy="{y - r * .14:.1f}" r="{r * .86:.1f}" fill="{fill}"/><circle cx="{x}" cy="{y - r * .1:.1f}" r="{r * .8:.1f}" fill="{fill}"/>' for x, y, r in circles)
    return out + low + top

def ring_circles(cx, cy, rx, ry, r, n):
    """n circles of radius r spaced round an ellipse (for making cloud edges)"""
    return [(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n), r) for i in range(n)]

def smallcloud(x, y, s=1, c="#ffffff"):
    return f'<g transform="translate({x} {y}) scale({s})">' + blob([(-40, 0, 28), (0, -16, 36), (40, 0, 28), (0, 10, 30)], c, w=5) + '</g>'

# ---------------- town ----------------
def building(x, y, w, h, c="#9bb7d4", win="#fff3b0", rows=None, cols=None, roof=None):
    """a block of flats / office: bottom-left x,y"""
    cols = cols or max(2, int(w // 44)); rows = rows or max(2, int(h // 56))
    while cols > 1 and (w - 24) / cols - 12 < 8:      # narrow towers get fewer, wider windows
        cols -= 1
    wins = "".join(f'<rect x="{x + 12 + i * (w - 24) / cols:.0f}" y="{y - h + 14 + j * (h - 28) / rows:.0f}" width="{(w - 24) / cols - 12:.0f}" height="{(h - 28) / rows - 16:.0f}" rx="3" fill="{win}" stroke="{K}" stroke-width="3"/>'
                   for i in range(cols) for j in range(rows))
    rf = f'<path d="M{x - 8} {y - h} L{x + w / 2} {y - h - roof} L{x + w + 8} {y - h} Z" fill="#ef6f6c" {O}/>' if roof else ""
    return rf + f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{c}" {O}/>' + wins

def road(y=470, c="#7d8794", line="#ffd23f", h=130):
    return (f'<rect x="-10" y="{y}" width="620" height="{h}" fill="{c}" {O}/>'
            + "".join(f'<rect x="{x}" y="{y + h / 2 - 5}" width="50" height="10" rx="4" fill="{line}"/>' for x in range(10, 600, 100)))

def sidewalk(y=440, h=34, c="#d7dde3"):
    return f'<rect x="-10" y="{y}" width="620" height="{h}" fill="{c}" {O}/>' + "".join(f'<path d="M{x} {y} V{y + h}" stroke="{K}" stroke-width="3" opacity=".3"/>' for x in range(60, 600, 90))

def house(x, y, w=150, h=120, c="#ffd27a", roof="#ef6f6c", door="#2f9be1"):
    """a little house, bottom-left x,y"""
    return (f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{c}" {O}/><path d="M{x - 14} {y - h} L{x + w / 2} {y - h - 70} L{x + w + 14} {y - h} Z" fill="{roof}" {O}/>'
            f'<rect x="{x + w * .6:.0f}" y="{y - 70}" width="{w * .26:.0f}" height="70" fill="{door}" {O4}/>'
            f'<rect x="{x + w * .12:.0f}" y="{y - h + 28}" width="{w * .32:.0f}" height="40" fill="#cfeaff" {O4}/>')

def cone(x, y, s=1):
    """an orange traffic cone, base at x,y"""
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-40" y="-10" width="80" height="14" rx="4" fill="#ff8a1f" {O4}/>'
            f'<path d="M-30 -10 L-8 -100 H8 L30 -10 Z" fill="#ff8a1f" {O4}/><path d="M-20 -46 H20 M-14 -72 H14" stroke="#fff" stroke-width="10"/></g>')

# ---------------- money ----------------
def coin(x, y, r, c="#d98b4a", c2="#f0b07a", label="", star=False, rim=True):
    """a plain coin (no faces): metal colour c, shine c2, a number on it"""
    g = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {O}/>'
    if rim:
        g += f'<circle cx="{x}" cy="{y}" r="{r * .82:.0f}" fill="none" stroke="{c2}" stroke-width="{max(3, r * .08):.0f}"/>'
    g += f'<path d="M{x - r * .55:.0f} {y - r * .35:.0f} Q{x - r * .3:.0f} {y - r * .7:.0f} {x + r * .1:.0f} {y - r * .7:.0f}" fill="none" stroke="#fff" stroke-width="{max(3, r * .08):.0f}" opacity=".7"/>'
    if label:
        g += f'<text x="{x}" y="{y + r * .26:.0f}" text-anchor="middle" {FONT} font-size="{r * .72:.0f}" fill="{K}" opacity=".75">{label}</text>'
    if star:
        g += f'<path transform="translate({x} {y + r * .55:.0f}) scale({r / 90:.2f})" d="M0 -16 L4 -5 L16 -5 L6 2 L10 14 L0 7 L-10 14 L-6 2 L-16 -5 L-4 -5 Z" fill="{c2}"/>'
    return g

COINS = dict(penny=("#d98b4a", "#f0b07a", 1), nickel=("#b9c3cf", "#e3e8ee", 5), dime=("#c9d1d9", "#eef2f6", 10),
             quarter=("#c3ccd6", "#eef2f6", 25), half=("#cdd5de", "#f2f5f8", 50))

def bill(x, y, w=220, rot=0, c="#a8d8a0", c2="#5f9e5a"):
    """a plain green one-dollar note (no portrait), centre x,y"""
    h = w * .45
    return (f'<g transform="translate({x} {y}) rotate({rot})"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="8" fill="{c}" {O}/>'
            f'<rect x="{-w / 2 + 10}" y="{-h / 2 + 10}" width="{w - 20}" height="{h - 20}" rx="6" fill="none" stroke="{c2}" stroke-width="4"/>'
            f'<ellipse cx="0" cy="0" rx="{h * .36:.0f}" ry="{h * .3:.0f}" fill="#d9f0d4" stroke="{c2}" stroke-width="4"/>'
            f'<text x="0" y="{h * .14:.0f}" text-anchor="middle" {FONT} font-size="{h * .42:.0f}" fill="{c2}">$1</text>'
            + "".join(f'<text x="{sx * (w / 2 - 24):.0f}" y="{sy * (h / 2 - 22) + 8:.0f}" text-anchor="middle" {FONT} font-size="{h * .2:.0f}" fill="{c2}">1</text>' for sx in (-1, 1) for sy in (-1, 1))
            + '</g>')

def hundred_grid(x, y, cell, n, c="#d98b4a", c2="#f0b07a", hi="#bfe9b6"):
    """a 10 x 10 counting board at top-left x,y; the first n squares get a coin"""
    g = f'<rect x="{x - 8}" y="{y - 8}" width="{cell * 10 + 16}" height="{cell * 10 + 16}" rx="12" fill="#3f9f4a" {O}/>'
    for k in range(100):
        cx, cy = x + (k % 10) * cell, y + (k // 10) * cell
        g += f'<rect x="{cx}" y="{cy}" width="{cell}" height="{cell}" fill="{hi if (k // 10) % 2 == 0 else "#ffffff"}" stroke="#3f9f4a" stroke-width="2"/>'
    for k in range(n):
        cx, cy = x + (k % 10) * cell + cell / 2, y + (k // 10) * cell + cell / 2
        g += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{cell * .4:.1f}" fill="{c}" stroke="{K}" stroke-width="2"/><circle cx="{cx - cell * .1:.1f}" cy="{cy - cell * .12:.1f}" r="{cell * .14:.1f}" fill="{c2}"/>'
    return g

# ---------------- small animals ----------------
def fly(x, y, s=1, rot=0):
    """a cartoon fly with buzzing wings"""
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            + part("flap", f'<ellipse cx="-14" cy="-26" rx="16" ry="26" fill="#e8f6ff" opacity=".9" {O4} transform="rotate(-25 -14 -26)"/>', "60% 100%")
            + part("flapR", f'<ellipse cx="14" cy="-26" rx="16" ry="26" fill="#e8f6ff" opacity=".9" {O4} transform="rotate(25 14 -26)"/>', "40% 100%")
            + f'<ellipse cx="0" cy="0" rx="22" ry="18" fill="#3d4b5c" {O4}/><circle cx="20" cy="-6" r="13" fill="#3d4b5c" {O4}/>'
            + f'<circle cx="26" cy="-10" r="7" fill="#ef4b3c" {O4}/><path d="M-8 16 l-6 12 M6 16 l4 12" stroke="{K}" stroke-width="4"/></g>')

def worm(x, y, s=1, c="#ff8fa3"):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0 0 q20 -24 40 0 t40 0 t40 0" fill="none" stroke="{K}" stroke-width="22"/><path transform="translate({x} {y}) scale({s})" d="M0 0 q20 -24 40 0 t40 0 t40 0" fill="none" stroke="{c}" stroke-width="12"/>'

# ---------------- Halloween night (shared by Maria's Halloween and Nothing Scares Me!) ----------------
NIGHT, DUSK = "#3b2f6b", "#6b4fa0"

def monster_mask():
    return (f'<path d="M-100 -20 Q-110 -130 0 -132 Q110 -130 100 -20 V60 Q0 110 -100 60 Z" fill="#7fd06a" {O}/><path d="M-100 -60 H100" stroke="{K}" stroke-width="18"/>'
            f'<rect x="-110" y="20" width="20" height="26" fill="#9aa3ad" {O4}/><rect x="90" y="20" width="20" height="26" fill="#9aa3ad" {O4}/>'
            f'<circle cx="-36" cy="0" r="14" fill="#fff" {O4}/><circle cx="36" cy="0" r="14" fill="#fff" {O4}/><circle cx="-36" cy="2" r="6" fill="{K}"/><circle cx="36" cy="2" r="6" fill="{K}"/>'
            f'<path d="M-40 50 Q0 70 40 50" fill="none" stroke="{K}" stroke-width="7"/>')

def ghost(x, y, s=1):
    return part("drift", f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 60 Q-70 -80 0 -84 Q70 -80 60 60 L40 40 L20 62 L0 40 L-20 62 L-40 40 Z" fill="#fff" {O}/>'
                f'<circle cx="-20" cy="-30" r="9" fill="{K}"/><circle cx="20" cy="-30" r="9" fill="{K}"/><ellipse cx="0" cy="0" rx="12" ry="14" fill="{K}"/>'
                f'<path d="M-60 -10 q-30 -10 -40 -40 M60 -10 q30 -10 40 -40" fill="none" stroke="{K}" stroke-width="6"/></g>')

def jackolantern(x, y, s=1):
    face = part("twinkle", f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 -90 l20 -26 l20 26 Z M30 -90 l20 -26 l20 26 Z M-80 -40 Q0 20 80 -40 L60 -30 L40 -46 L20 -28 L0 -46 L-20 -28 L-40 -46 L-60 -30 Z" fill="#ffd23f" {O4}/></g>')
    return pumpkin(x, y, s) + face

def moon(x, y, r=50):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff6b0" {O}/><circle cx="{x - r * .3:.0f}" cy="{y - r * .2:.0f}" r="{r * .18:.0f}" fill="#f2e48a"/>'

def nightsky(top=NIGHT):
    return f'<rect width="600" height="600" fill="{top}"/>' + stars([(60, 60, 1), (180, 110, .7), (430, 50, .9), (540, 140, .7)])

# ---------------- Lily the cat (b4lib LILY, now with a yellow collar; Lily the Cat and No, Lily, Don't!) ----------------
LILY_C, LILY_BELLY, LILY_DARK, LILY_BOW = "#b9c3cf", "#eef2f6", "#8794a3", "#ffd23f"

def lily_sit(x, y, s=.6, flip=False):
    return sitcat(x, y, s, LILY, LILY_BOW, flip)

def lily_side(x, y, s=.55, pose="walk", flip=False):
    return sidecat(x, y, s, LILY_C, LILY_BELLY, LILY_DARK, LILY_BOW, pose, flip)

def lily_curl(x, y, s=.6, sleep=True):
    return curlcat(x, y, s, LILY_C, LILY_BELLY, LILY_DARK, sleep)

def lily_leap(x, y, s=.6, flip=False, c=LILY_C, belly=LILY_BELLY, dark=LILY_DARK, collar=LILY_BOW):
    """Lily in mid-air, side view facing right: front paws stretched forward, back legs kicked out, no ground
    shadow (so she can be drawn above the ground).  x, y = the point under her middle."""
    f = -1 if flip else 1
    def leg(lx, ang):
        return f'<g transform="rotate({ang} {lx} -90)"><rect x="{lx - 12}" y="-90" width="24" height="84" rx="11" fill="{c}" {O}/><ellipse cx="{lx + 6}" cy="-10" rx="17" ry="9" fill="{c}" {O4}/></g>'
    by, hx, hy = -100, 118, -140
    g = [part("wag", f'<path d="M-80 {by} Q-160 {by + 10} -170 {by - 70}" fill="none" stroke="{K}" stroke-width="28"/><path d="M-80 {by} Q-160 {by + 10} -170 {by - 70}" fill="none" stroke="{c}" stroke-width="16"/>', "100% 50%"),
         part("flap", leg(-50, 70), "50% 0%"), part("flapR", leg(60, -80), "50% 0%"),
         f'<ellipse cx="0" cy="{by}" rx="104" ry="42" fill="{c}" {O}/><ellipse cx="10" cy="{by + 16}" rx="70" ry="18" fill="{belly}"/>'
         f'<path d="M-40 {by - 38} q10 20 0 34 M-10 {by - 42} q10 20 0 34 M20 {by - 40} q10 20 0 32" fill="none" stroke="{dark}" stroke-width="7"/>',
         part("flap", leg(-30, 60), "50% 0%"), part("flapR", leg(80, -70), "50% 0%")]
    head = (f'<path d="M{hx - 40} {hy - 30} L{hx - 36} {hy - 84} L{hx - 4} {hy - 50} Z M{hx + 40} {hy - 30} L{hx + 36} {hy - 84} L{hx + 4} {hy - 50} Z" fill="{c}" {O4}/>'
            f'<circle cx="{hx}" cy="{hy}" r="50" fill="{c}" {O}/><ellipse cx="{hx + 14}" cy="{hy + 16}" rx="26" ry="18" fill="{belly}"/>'
            + part("blink", f'<circle cx="{hx - 4}" cy="{hy - 10}" r="8" fill="{K}"/><circle cx="{hx + 30}" cy="{hy - 10}" r="8" fill="{K}"/>')
            + f'<path d="M{hx + 10} {hy + 8} h12 l-6 7 Z" fill="#ff7a9a"/><ellipse cx="{hx + 16}" cy="{hy + 24}" rx="9" ry="7" fill="#8a2a3a"/>'
            f'<path d="M{hx + 34} {hy + 10} h34 M{hx + 34} {hy + 18} l30 8" stroke="{K}" stroke-width="2.5"/>'
            f'<path d="M{hx - 40} {hy + 34} Q{hx} {hy + 50} {hx + 40} {hy + 34}" fill="none" stroke="{K}" stroke-width="16"/><path d="M{hx - 40} {hy + 34} Q{hx} {hy + 50} {hx + 40} {hy + 34}" fill="none" stroke="{collar}" stroke-width="9"/>')
    g.append(f'<path d="M60 {by - 20} Q{hx - 30} {hy + 10} {hx} {hy + 20}" stroke="{K}" stroke-width="58"/><path d="M60 {by - 20} Q{hx - 30} {hy + 10} {hx} {hy + 20}" stroke="{c}" stroke-width="46"/>')
    g.append(head)
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">' + "".join(g) + '</g>'

# ---------------- gorilla (Nothing Scares Me! and Sky High!) ----------------
def gorilla(x, y, s=1, flip=False, arms="down", c="#4a4550", face="#9a8f98"):
    """a friendly standing gorilla seen from the front, feet at x,y. arms: down | up (jumping) | wide"""
    f = -1 if flip else 1
    arm = {"down": ("M-90 -300 Q-150 -200 -130 -110", "M90 -300 Q150 -200 130 -110", (-130, -104), (130, -104)),
           "up": ("M-90 -300 Q-170 -380 -150 -470", "M90 -300 Q170 -380 150 -470", (-150, -476), (150, -476)),
           "wide": ("M-90 -300 Q-190 -300 -230 -240", "M90 -300 Q190 -300 230 -240", (-232, -234), (232, -234))}[arms]
    limb = lambda d: f'<path d="{d}" fill="none" stroke="{K}" stroke-width="64"/><path d="{d}" fill="none" stroke="{c}" stroke-width="52"/>'
    g = (limb("M-50 -150 Q-70 -80 -70 -10") + limb("M50 -150 Q70 -80 70 -10")
         + f'<ellipse cx="-74" cy="-6" rx="44" ry="18" fill="{face}" {O4}/><ellipse cx="74" cy="-6" rx="44" ry="18" fill="{face}" {O4}/>'
         + limb(arm[0]) + limb(arm[1]) + "".join(f'<circle cx="{hx}" cy="{hy}" r="30" fill="{face}" {O4}/>' for hx, hy in (arm[2], arm[3]))
         + f'<ellipse cx="0" cy="-230" rx="120" ry="130" fill="{c}" {O}/><ellipse cx="0" cy="-210" rx="74" ry="90" fill="{face}"/>'
         + f'<circle cx="0" cy="-380" r="78" fill="{c}" {O}/><ellipse cx="0" cy="-360" rx="58" ry="52" fill="{face}" {O4}/>'
         + part("blink", f'<circle cx="-22" cy="-392" r="9" fill="{K}"/><circle cx="22" cy="-392" r="9" fill="{K}"/>')
         + f'<path d="M-14 -364 q14 8 28 0" fill="none" stroke="{K}" stroke-width="5"/><path d="M-26 -338 Q0 -318 26 -338" fill="none" stroke="{K}" stroke-width="6"/>')
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{g}</g>'

# ---------------- furniture ----------------
def armchair(x, y, s=1, c="#d9443a", c2="#b8322a"):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-90" y="-250" width="180" height="170" rx="40" fill="{c2}" {O}/>'
            f'<path d="M-70 -230 V-110 M-35 -236 V-110 M0 -238 V-110 M35 -236 V-110 M70 -230 V-110" stroke="{c}" stroke-width="10"/>'
            f'<rect x="-100" y="-120" width="200" height="56" rx="16" fill="{c}" {O}/><rect x="-124" y="-170" width="44" height="120" rx="20" fill="{c}" {O}/><rect x="80" y="-170" width="44" height="120" rx="20" fill="{c}" {O}/>'
            f'<rect x="-104" y="-60" width="18" height="60" fill="#7a4f2a" {O4}/><rect x="86" y="-60" width="18" height="60" fill="#7a4f2a" {O4}/></g>')

# ---------------- woodland animals (The Mitten, The Sky Is Falling, To the Woods, The Busy Pond) ----------------
def fox(x, y, s=1, flip=False, sit=False):
    """a red fox, side view facing right, feet at y; sit=True sits up on its haunches"""
    f = -1 if flip else 1
    c, white, dark = "#e8742a", "#fff8ee", "#3b2414"
    tail = part("wag", f'<path d="M-70 -70 Q-170 -60 -190 -150 Q-120 -150 -70 -110 Z" fill="{c}" {O}/><path d="M-180 -140 Q-176 -150 -190 -150 Q-170 -120 -150 -132 Z" fill="{white}"/>', "100% 100%")
    if sit:
        body = (f'<path d="M-60 0 Q-80 -110 0 -150 Q50 -150 50 -60 Q50 0 20 0 Z" fill="{c}" {O}/><path d="M0 -140 Q30 -100 20 -10 L0 -10 Q10 -90 -14 -130 Z" fill="{white}"/>'
                + "".join(f'<rect x="{lx}" y="-60" width="18" height="60" rx="8" fill="{dark}" {O4}/>' for lx in (0, 24)))
        hx, hy = 30, -170
    else:
        body = ("".join(f'<rect x="{lx}" y="-70" width="18" height="70" rx="8" fill="{dark}" {O4}/>' for lx in (-60, -30, 40, 66))
                + f'<ellipse cx="0" cy="-90" rx="90" ry="40" fill="{c}" {O}/><path d="M-40 -64 Q20 -54 70 -70" fill="none" stroke="{white}" stroke-width="12"/>')
        hx, hy = 100, -120
    head = (f'<path d="M{hx - 26} {hy - 30} L{hx - 18} {hy - 74} L{hx + 6} {hy - 36} Z M{hx + 10} {hy - 36} L{hx + 26} {hy - 76} L{hx + 36} {hy - 30} Z" fill="{c}" {O4}/>'
            f'<path d="M{hx - 40} {hy} Q{hx - 30} {hy - 44} {hx + 10} {hy - 40} Q{hx + 40} {hy - 36} {hx + 80} {hy + 6} Q{hx + 40} {hy + 30} {hx - 10} {hy + 26} Q{hx - 36} {hy + 20} {hx - 40} {hy} Z" fill="{c}" {O}/>'
            f'<path d="M{hx + 10} {hy + 4} Q{hx + 46} {hy + 6} {hx + 78} {hy + 6} Q{hx + 40} {hy + 28} {hx} {hy + 24} Z" fill="{white}"/><circle cx="{hx + 80}" cy="{hy + 4}" r="8" fill="{dark}"/>'
            + part("blink", f'<circle cx="{hx + 18}" cy="{hy - 14}" r="6" fill="{dark}"/>'))
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{tail}{body}{head}</g>'

def deer(x, y, s=1, flip=False, head_down=False):
    """a deer, side view facing right, feet at y"""
    f = -1 if flip else 1
    c, light = "#b9773f", "#f2d3a6"
    legs = "".join(f'<path d="M{lx} -150 V-6" stroke="{K}" stroke-width="20"/><path d="M{lx} -150 V-6" stroke="{c}" stroke-width="10"/>' for lx in (-70, -44, 50, 76))
    neck_to = (130, -120) if head_down else (110, -280)
    hx, hy = neck_to
    g = (legs + part("wag", f'<path d="M-96 -190 q-24 -20 -10 -40 q14 14 14 34 Z" fill="{light}" {O4}/>', "100% 100%")
         + f'<ellipse cx="0" cy="-180" rx="110" ry="50" fill="{c}" {O}/>'
         + "".join(f'<circle cx="{sx}" cy="{sy}" r="7" fill="#fff8ee"/>' for sx, sy in ((-40, -200), (-10, -210), (20, -196), (-60, -180)))
         + f'<path d="M70 -200 Q{(70 + hx) / 2 + 20:.0f} {(hy - 200) / 2:.0f} {hx} {hy}" fill="none" stroke="{K}" stroke-width="56"/><path d="M70 -200 Q{(70 + hx) / 2 + 20:.0f} {(hy - 200) / 2:.0f} {hx} {hy}" fill="none" stroke="{c}" stroke-width="44"/>'
         + f'<ellipse cx="{hx + 20}" cy="{hy}" rx="46" ry="30" fill="{c}" {O}/><ellipse cx="{hx + 56}" cy="{hy + 8}" rx="16" ry="14" fill="{light}" {O4}/><circle cx="{hx + 66}" cy="{hy + 4}" r="6" fill="{K}"/>'
         + f'<path d="M{hx - 10} {hy - 20} L{hx - 50} {hy - 60} L{hx} {hy - 30} Z M{hx + 6} {hy - 26} L{hx - 10} {hy - 74} L{hx + 22} {hy - 30} Z" fill="{c}" {O4}/>'
         + part("blink", f'<circle cx="{hx + 26}" cy="{hy - 8}" r="6" fill="{K}"/>'))
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{g}</g>'

def duck(x, y, s=1, flip=False, c="#a0683a", head="#3f8f5a", baby=False):
    """a duck floating, facing right, waterline at y (baby=True: a yellow duckling)"""
    f = -1 if flip else 1
    if baby:
        c, head = "#ffd23f", "#ffd23f"
    g = (f'<path d="M-90 -20 Q-100 -70 -20 -70 Q40 -74 60 -40 Q70 -10 40 0 H-80 Q-96 -4 -90 -20 Z" fill="{c}" {O}/><path d="M-90 -40 L-120 -60 L-110 -30 Z" fill="{c}" {O4}/>'
         + f'<path d="M-50 -46 Q0 -60 30 -30" fill="none" stroke="#fff8ee" stroke-width="6" opacity=".7"/>'
         + f'<circle cx="54" cy="-86" r="30" fill="{head}" {O}/><path d="M78 -86 L120 -80 Q118 -70 80 -72 Z" fill="#ff8a1f" {O4}/>'
         + part("blink", f'<circle cx="62" cy="-92" r="5" fill="{K}"/>'))
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{g}</g>'

def ant(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<path d="M{lx} 0 l{dx} 18" stroke="{K}" stroke-width="3"/>' for lx in (-6, 0, 6) for dx in (-8, 8))
            + f'<ellipse cx="-16" cy="0" rx="12" ry="9" fill="{K}"/><ellipse cx="0" cy="0" rx="8" ry="7" fill="{K}"/><circle cx="14" cy="-2" r="8" fill="{K}"/>'
            f'<path d="M18 -8 q6 -14 16 -14 M14 -9 q2 -14 8 -18" fill="none" stroke="{K}" stroke-width="2"/><circle cx="17" cy="-4" r="2" fill="#fff"/></g>')

# ---------------- moved from make5_skyhigh.py ----------------
def monkey(x, y, s=1, c="#a8643a", bow=None, arms="down", flip=False):
    """a monkey sitting, seen from the front, bottom at x,y; arms: down | up; curly tail to the side"""
    f = -1 if flip else 1
    face = "#f2cfa0"
    tail = part("wag", f'<path d="M50 -30 Q130 -20 130 -100 Q130 -150 90 -140 Q66 -130 84 -110" fill="none" stroke="{K}" stroke-width="20"/><path d="M50 -30 Q130 -20 130 -100 Q130 -150 90 -140 Q66 -130 84 -110" fill="none" stroke="{c}" stroke-width="10"/>', "0% 100%")
    armd = ("M-46 -90 Q-80 -60 -60 -20", "M46 -90 Q80 -60 60 -20") if arms == "down" else ("M-46 -100 Q-90 -150 -80 -200", "M46 -100 Q90 -150 80 -200")
    hands = ((-60, -16), (60, -16)) if arms == "down" else ((-80, -204), (80, -204))
    limb = lambda d: f'<path d="{d}" fill="none" stroke="{K}" stroke-width="26"/><path d="{d}" fill="none" stroke="{c}" stroke-width="16"/>'
    g = (tail + f'<ellipse cx="-30" cy="-10" rx="30" ry="16" fill="{c}" {O4}/><ellipse cx="30" cy="-10" rx="30" ry="16" fill="{c}" {O4}/>'
         + f'<ellipse cx="0" cy="-60" rx="56" ry="58" fill="{c}" {O}/><ellipse cx="0" cy="-50" rx="34" ry="38" fill="{face}"/>'
         + limb(armd[0]) + limb(armd[1]) + "".join(f'<circle cx="{hx}" cy="{hy}" r="12" fill="{face}" {O4}/>' for hx, hy in hands)
         + f'<circle cx="-56" cy="-160" r="20" fill="{c}" {O4}/><circle cx="56" cy="-160" r="20" fill="{c}" {O4}/><circle cx="-56" cy="-160" r="10" fill="{face}"/><circle cx="56" cy="-160" r="10" fill="{face}"/>'
         + f'<circle cx="0" cy="-160" r="54" fill="{c}" {O}/><path d="M-40 -150 Q-40 -194 -4 -180 Q0 -176 4 -180 Q40 -194 40 -150 Q40 -112 0 -114 Q-40 -112 -40 -150 Z" fill="{face}"/>'
         + part("blink", f'<circle cx="-16" cy="-164" r="7" fill="{K}"/><circle cx="16" cy="-164" r="7" fill="{K}"/>')
         + f'<path d="M-14 -134 Q0 -122 14 -134" fill="none" stroke="{K}" stroke-width="4"/>')
    if bow:
        g += f'<g transform="translate(30 -210)"><path d="M0 0 L-26 -16 L-26 16 Z M0 0 L26 -16 L26 16 Z" fill="{bow}" {O4}/><circle r="8" fill="{bow}" {O4}/></g>'
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{g}</g>'

# ---------------- batch 5 helpers ----------------
def monarch(x, y, s=1, rot=0, c="#ff8a1f"):
    """an orange-and-black butterfly seen from above; both wings flap"""
    def wing(side):
        f = side
        up = f'<path d="M0 -4 Q{60 * f} -90 {110 * f} -60 Q{120 * f} -10 {10 * f} 6 Z" fill="{c}" {O4}/>'
        low = f'<path d="M4 6 Q{90 * f} 10 {70 * f} 70 Q{40 * f} 90 {4 * f} 16 Z" fill="{c}" {O4}/>'
        veins = f'<path d="M{10 * f} 0 Q{60 * f} -40 {100 * f} -56 M{10 * f} 4 Q{60 * f} -10 {108 * f} -20 M{8 * f} 10 Q{50 * f} 30 {66 * f} 64" fill="none" stroke="{K}" stroke-width="5"/>'
        dots = "".join(f'<circle cx="{dx * f}" cy="{dy}" r="5" fill="#fff"/>' for dx, dy in ((96, -50), (106, -30), (64, 70), (80, 50)))
        return part("flap" if side < 0 else "flapR", up + low + veins + dots, ("100%" if side < 0 else "0%") + " 50%")
    body = f'<ellipse cx="0" cy="10" rx="9" ry="40" fill="{K}"/><circle cx="0" cy="-36" r="12" fill="{K}"/><path d="M-4 -44 q-14 -26 -26 -30 M4 -44 q14 -26 26 -30" fill="none" stroke="{K}" stroke-width="4"/>'
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{wing(-1)}{wing(1)}{body}</g>'

def milkweed(x, y, h=360, s=1):
    """a tall plant with long paired leaves (butterfly food plant); grows from x,y"""
    leaves = "".join(f'<path d="M{x} {y - k} Q{x + d * 80 * s} {y - k - 60 * s} {x + d * 150 * s} {y - k - 20 * s} Q{x + d * 80 * s} {y - k + 10 * s} {x} {y - k} Z" fill="#5bbf4a" {O4}/>'
                     f'<path d="M{x} {y - k} Q{x + d * 80 * s} {y - k - 30 * s} {x + d * 140 * s} {y - k - 20 * s}" fill="none" stroke="#3f8f3a" stroke-width="3"/>'
                     for i, k in enumerate(range(int(60 * s), int(h), int(90 * s))) for d in ((-1, 1) if i % 2 == 0 else (1, -1)))
    return part("tilt", f'<path d="M{x} {y} V{y - h}" stroke="{K}" stroke-width="16"/><path d="M{x} {y} V{y - h}" stroke="#4aa63f" stroke-width="8"/>' + leaves, "50% 100%")

def egg_dots(pts):
    return "".join(f'<ellipse cx="{ex}" cy="{ey}" rx="7" ry="9" fill="#fffbe0" {O4}/>' for ex, ey in pts)

def globe(x, y, r=60, arrow=None):
    """a little round globe; arrow='down' (south) or 'up' (north) drawn beside it"""
    g = (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#4fb3e8" {O}/><path d="M{x - r * .6:.0f} {y - r * .5:.0f} q{r * .3:.0f} -10 {r * .5:.0f} 10 q-10 {r * .4:.0f} {r * .1:.0f} {r * .8:.0f} q-{r * .4:.0f} -10 -{r * .6:.0f} -{r * .8:.0f} Z" fill="#6cc04a"/>'
         f'<path d="M{x + r * .1:.0f} {y + r * .1:.0f} q{r * .4:.0f} -10 {r * .5:.0f} {r * .3:.0f} q-{r * .1:.0f} {r * .3:.0f} -{r * .4:.0f} {r * .3:.0f} Z" fill="#6cc04a"/><circle cx="{x}" cy="{y}" r="{r}" fill="none" {O}/>')
    if arrow:
        d = 1 if arrow == "down" else -1
        g += f'<path d="M{x + r + 30} {y - d * 40} V{y + d * 40}" stroke="{K}" stroke-width="12" stroke-linecap="round"/><path d="M{x + r + 12} {y + d * 22} L{x + r + 30} {y + d * 46} L{x + r + 48} {y + d * 22}" fill="none" stroke="{K}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
    return g

def flybat(x, y, s=1, c="#6a5a8a"):
    wing = lambda f: part("flap" if f < 0 else "flapR", f'<path d="M0 0 Q{40 * f} -50 {110 * f} -30 Q{90 * f} -10 {94 * f} 14 Q{70 * f} 0 {56 * f} 22 Q{40 * f} 6 0 14 Z" fill="{c}" {O4}/>', ("100%" if f < 0 else "0%") + " 50%")
    return (f'<g transform="translate({x} {y}) scale({s})">{wing(-1)}{wing(1)}<ellipse cx="0" cy="6" rx="22" ry="28" fill="{c}" {O}/>'
            f'<path d="M-14 -16 L-20 -40 L-4 -22 Z M14 -16 L20 -40 L4 -22 Z" fill="{c}" {O4}/>' + part("blink", f'<circle cx="-8" cy="0" r="4" fill="#fff"/><circle cx="8" cy="0" r="4" fill="#fff"/>') + '</g>')

def whale(x, y, s=1, flip=False, c="#3f6fb5"):
    f = -1 if flip else 1
    g = (part("wag", f'<path d="M-170 -40 L-240 -100 Q-220 -50 -250 -10 Z" fill="{c}" {O}/>', "100% 50%")
         + f'<path d="M-180 -40 Q-150 -150 40 -140 Q190 -130 200 -40 Q190 30 40 30 Q-130 30 -180 -40 Z" fill="{c}" {O}/>'
         + f'<path d="M-120 0 Q40 50 190 -30 Q170 26 40 28 Q-100 28 -120 0 Z" fill="#cfe3ff"/><path d="M100 0 Q140 -6 170 -20" fill="none" stroke="{K}" stroke-width="5"/>'
         + part("blink", f'<circle cx="130" cy="-56" r="9" fill="{K}"/>') + part("bob", f'<path d="M20 -146 q-10 -40 -30 -50 M20 -146 q0 -46 10 -60 M20 -146 q14 -40 34 -46" fill="none" stroke="#9fd8ff" stroke-width="8" stroke-linecap="round"/>'))
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{g}</g>'

def burrower(x, y, s=1, kind="prairie", flip=False):
    """a prairie dog standing up (kind='prairie') or a chubby woodchuck (kind='woodchuck'), feet at y"""
    f = -1 if flip else 1
    if kind == "prairie":
        c, belly = "#d9a868", "#f6e2bf"
        body = f'<ellipse cx="0" cy="-90" rx="46" ry="90" fill="{c}" {O}/><ellipse cx="0" cy="-70" rx="28" ry="60" fill="{belly}"/>'
        hy, hr = -190, 42
    else:
        c, belly = "#8a6a4a", "#c9a682"
        body = f'<ellipse cx="0" cy="-70" rx="90" ry="70" fill="{c}" {O}/><ellipse cx="0" cy="-56" rx="56" ry="44" fill="{belly}"/>'
        hy, hr = -150, 54
    paws = f'<ellipse cx="-20" cy="{hy + hr + 40}" rx="12" ry="16" fill="{c}" {O4}/><ellipse cx="20" cy="{hy + hr + 40}" rx="12" ry="16" fill="{c}" {O4}/>'
    head = (f'<circle cx="{-hr * .7:.0f}" cy="{hy - hr * .7:.0f}" r="12" fill="{c}" {O4}/><circle cx="{hr * .7:.0f}" cy="{hy - hr * .7:.0f}" r="12" fill="{c}" {O4}/><circle cx="0" cy="{hy}" r="{hr}" fill="{c}" {O}/>'
            f'<ellipse cx="0" cy="{hy + hr * .35:.0f}" rx="{hr * .55:.0f}" ry="{hr * .38:.0f}" fill="{belly}"/><ellipse cx="0" cy="{hy + hr * .2:.0f}" rx="9" ry="7" fill="{K}"/>'
            f'<rect x="-9" y="{hy + hr * .45:.0f}" width="8" height="12" fill="#fff" {O4}/><rect x="1" y="{hy + hr * .45:.0f}" width="8" height="12" fill="#fff" {O4}/>'
            + part("blink", f'<circle cx="{-hr * .38:.0f}" cy="{hy - hr * .12:.0f}" r="6" fill="{K}"/><circle cx="{hr * .38:.0f}" cy="{hy - hr * .12:.0f}" r="6" fill="{K}"/>'))
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{body}{paws}{head}</g>'

def cactus_tall(x, y, s=1):
    arm = lambda d: f'<path d="M{x} {y - 160 * s} H{x + d * 70 * s} V{y - 260 * s}" fill="none" stroke="{K}" stroke-width="{58 * s}" stroke-linecap="round" stroke-linejoin="round"/><path d="M{x} {y - 160 * s} H{x + d * 70 * s} V{y - 260 * s}" fill="none" stroke="#4aa65a" stroke-width="{42 * s}" stroke-linecap="round" stroke-linejoin="round"/>'
    return (arm(-1) + f'<g transform="translate(0 {40 * s})">' + arm(1) + '</g>'
            + f'<path d="M{x} {y} V{y - 340 * s}" stroke="{K}" stroke-width="{80 * s}" stroke-linecap="round"/><path d="M{x} {y} V{y - 340 * s}" stroke="#4aa65a" stroke-width="{64 * s}" stroke-linecap="round"/>'
            + f'<path d="M{x - 12 * s} {y - 20 * s} V{y - 320 * s} M{x + 12 * s} {y - 20 * s} V{y - 320 * s}" stroke="#3a8a4a" stroke-width="4"/>')

def palmtree(x, y, s=1):
    fronds = "".join(f'<path d="M0 0 Q{dx * .5} {dy - 40} {dx} {dy} Q{dx * .5} {dy - 10} 0 0 Z" fill="#4fb04a" {O4}/>' for dx, dy in ((-130, 40), (-110, -50), (-40, -100), (40, -100), (110, -50), (130, 40)))
    return (f'<path d="M{x} {y} Q{x - 20 * s} {y - 200 * s} {x + 20 * s} {y - 380 * s}" fill="none" stroke="{K}" stroke-width="{44 * s}"/><path d="M{x} {y} Q{x - 20 * s} {y - 200 * s} {x + 20 * s} {y - 380 * s}" fill="none" stroke="#b07a44" stroke-width="{30 * s}"/>'
            + part("tilt", f'<g transform="translate({x + 20 * s} {y - 380 * s}) scale({s * 1.5})">{fronds}<circle cx="-14" cy="14" r="14" fill="#7a5020" {O4}/><circle cx="12" cy="18" r="14" fill="#7a5020" {O4}/></g>', "50% 100%"))

def soilbed(x, y, w=260, h=60):
    return f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" rx="12" fill="#8a5a33" {O}/>' + "".join(f'<circle cx="{x - w / 2 + 20 + k * 37}" cy="{y - h + 16 + (k % 3) * 12}" r="4" fill="#6a4020"/>' for k in range(int((w - 30) / 37)))

def potplant(x, y, s=1, c="#e0763a", leaf="#5bbf4a", flower=None):
    fl = "" if not flower else "".join(f'<circle cx="{fx}" cy="{fy}" r="14" fill="{flower}" {O4}/><circle cx="{fx}" cy="{fy}" r="5" fill="#ffd23f"/>' for fx, fy in ((-30, -160), (20, -176), (40, -130)))
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("tilt", blob([(-40, -120, 34), (0, -150, 42), (40, -120, 34), (0, -110, 34)], leaf, w=5) + fl, "50% 100%")
            + f'<path d="M-60 -90 H60 L48 0 H-48 Z" fill="{c}" {O}/><rect x="-68" y="-104" width="136" height="24" rx="6" fill="{c}" {O}/></g>')

def sprouts(x, y, s=1, big=False):
    if big:
        return part("tilt", f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-120" stroke="{K}" stroke-width="12"/><path d="M0 0 V-120" stroke="#4aa63f" stroke-width="6"/>'
                    + "".join(f'<path d="M0 {-30 - k * 30} Q{d * 50} {-70 - k * 30} {d * 80} {-40 - k * 30} Q{d * 40} {-20 - k * 30} 0 {-30 - k * 30} Z" fill="#5bbf4a" {O4}/>' for k in range(3) for d in ((-1, 1) if k % 2 else (1, -1))) + '</g>', "50% 100%")
    return part("tilt", f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-40" stroke="{K}" stroke-width="10"/><path d="M0 0 V-40" stroke="#4aa63f" stroke-width="5"/>'
                f'<path d="M0 -40 Q-30 -70 -46 -46 Q-24 -30 0 -40 Z M0 -40 Q30 -70 46 -46 Q24 -30 0 -40 Z" fill="#6cd04a" {O4}/></g>', "50% 100%")

CURIOUS = [("#ff9f43", "#ffc83d"), ("#ffe0bd", "#fff1c0"), ("#d9782a", "#e8a020")]
MOTHER = [("#ff9f43", "#c8742e"), ("#ffe0bd", "#f2c99a"), ("#d9782a", "#9a5420")]

def curious(x, y, s=1, flip=False):
    """Curious Cat: a yellow kitten with a blue bandana"""
    return sitcat(x, y, s, CURIOUS, "#2f9be1", flip)

def mothercat(x, y, s=1, flip=False):
    """Mother Cat: a big brown cat in a pink flowered smock"""
    f = -1 if flip else 1
    smock = (f'<path d="M-70 -110 Q0 -90 70 -110 L96 -10 Q0 10 -96 -10 Z" fill="#ff5fa2" {O}/>'
             + "".join(f'<g transform="translate({fx} {fy})"><circle r="10" fill="#ffd1e8"/><circle r="4" fill="#ffd23f"/></g>' for fx, fy in ((-40, -70), (20, -60), (-10, -30), (50, -24), (-60, -24))))
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">' + A.critter(0, 0, 1, "cat", MOTHER) + smock + '</g>'

def fishbones(x, y, s=1, rot=0, c="#9aa8b8"):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-70 0 H60" stroke="{K}" stroke-width="7"/>' + "".join(f'<path d="M{bx} -22 Q{bx + 8} 0 {bx} 22" fill="none" stroke="{K}" stroke-width="5"/>' for bx in range(-50, 50, 18))
            + f'<path d="M60 0 L96 -24 Q110 0 96 24 Z" fill="{c}" {O4}/><circle cx="92" cy="-4" r="4" fill="{K}"/><path d="M-70 0 L-96 -20 L-96 20 Z" fill="{c}" {O4}/></g>')

def toaster(x, y, s=1, c="#ef3b2c"):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-80" y="-90" width="160" height="90" rx="30" fill="{c}" {O}/><rect x="-50" y="-96" width="36" height="12" rx="4" fill="{K}"/><rect x="14" y="-96" width="36" height="12" rx="4" fill="{K}"/>'
            f'<rect x="78" y="-60" width="16" height="10" rx="3" fill="#555"/><ellipse cx="-40" cy="-60" rx="22" ry="10" fill="#fff" opacity=".4"/></g>')

def pizza(x, y, s=1):
    sl = "".join(f'<circle cx="{px}" cy="{py}" r="14" fill="#d9443a" {O4}/>' for px, py in ((-50, -10), (10, -30), (50, 10), (-10, 24), (-60, 30), (60, -30)))
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse rx="120" ry="60" fill="#e8b060" {O}/><ellipse rx="104" ry="48" fill="#ffd25a"/>{sl}'
            + "".join(f'<path d="M{gx} {gy} q8 -6 16 0" fill="none" stroke="#3fae49" stroke-width="5"/>' for gx, gy in ((-30, 0), (30, 20), (20, -10), (-70, 10))) + '</g>')
