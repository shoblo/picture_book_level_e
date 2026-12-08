"""Shared drawings for "Picture books 6th" (RAZ level E).

Builds on b5lib (kids roster, grown-ups with hats and uniforms, rooms, yards, streets, animals, ...) and
saves into the 6th site (pb6.save).  b5lib and the older helpers are imported, never edited.
borrow6() copies drawing functions out of older book scripts with the whole b5lib toolbox as their globals.
Moving parts use the classes index.html animates: blink, wag, flap, flapR, spin, bob, twinkle, talk,
tilt, drift (pivot with --o via part(cls, body, "x% y%"))."""
import ast, os, math, random
import b5lib as _B5
from b5lib import *                       # noqa: F401,F403
from b5lib import borrow, O, O4, FONT, ROSTER, SKINS, KD
from pb6 import save, SITE6                # pictures go to the 6th site (not site 5)
import vehicles as V
import animals as A
import b3lib as B3                          # B3.bed is the quilt bed (b4lib.bed is another one)

HERE = os.path.dirname(os.path.abspath(__file__))

def borrow6(fn, names, **extra):
    """return {name: function} copied from an older script (which is not run), with that script's simple
    top-level constants; the functions see every b5lib name (O, O4, A, blob, ...) plus extra"""
    g = dict(vars(_B5)); g.update(extra)
    path = os.path.join(HERE, fn)
    tree = ast.parse(open(path).read())
    for node in tree.body:
        if isinstance(node, ast.Assign):
            try: exec(compile(ast.Module([node], []), path, "exec"), g)
            except Exception: pass
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and (node.name in names or node.name.startswith("_")):
            exec(compile(ast.Module([node], []), path, "exec"), g)
    return {n: g[n] for n in names}


# ---------------- a standing, front-facing animal with free arms (beaver, bear, kangaroo, raccoon) ----------------
BIPEDS = {   # body, belly/muzzle, dark (ears, tail, nose details)
    "beaver": ("#a8643a", "#e3b585", "#6e3f22"),
    "bear": ("#c98a4b", "#f0cf9e", "#8a5626"),
    "kangaroo": ("#d9935a", "#f6d6b0", "#a8643a"),
    "raccoon": ("#9aa3ad", "#e9edf1", "#3d4651"),
    "monster": ("#8fd16a", "#d9f2b8", "#4f9a3a"),     # earless, with a spiky tail; recolour with colors=
}
BIPED_SHOULDERS = ((-62, -190), (62, -190))

def _face(expr, eye_y=-292, mouth_y=-238, beaver=False):
    """eyes, brows and mouth for biped(); head coordinates are the biped's body coordinates"""
    g = []
    ex = (-26, 26)
    if expr in ("happy", "chew", "mean", "upset", "surprised", "look"):
        r = 13 if expr == "surprised" else 10
        dx = 6 if expr == "look" else 0
        g.append(part("blink", "".join(f'<ellipse cx="{x}" cy="{eye_y}" rx="{r}" ry="{r + 3}" fill="{K}"/><circle cx="{x + 3 + dx}" cy="{eye_y - 4}" r="3.5" fill="#fff"/>' for x in ex), f"50% 50%"))
    if expr == "proud":
        g.append("".join(f'<path d="M{x - 12} {eye_y + 4} Q{x} {eye_y - 10} {x + 12} {eye_y + 4}" fill="none" stroke="{K}" stroke-width="6"/>' for x in ex))
    if expr == "sleepy":
        g.append("".join(f'<path d="M{x - 12} {eye_y} Q{x} {eye_y + 8} {x + 12} {eye_y}" fill="none" stroke="{K}" stroke-width="6"/>' for x in ex))
    if expr == "mean":
        g.append(f'<path d="M-44 {eye_y - 26} L-10 {eye_y - 12} M44 {eye_y - 26} L10 {eye_y - 12}" stroke="{K}" stroke-width="8"/>')
    if expr == "upset":
        g.append(f'<path d="M-42 {eye_y - 14} L-12 {eye_y - 26} M42 {eye_y - 14} L12 {eye_y - 26}" stroke="{K}" stroke-width="6"/>')
    # mouths
    if expr in ("happy", "proud", "look"):
        g.append(f'<path d="M-22 {mouth_y} Q0 {mouth_y + 22} 22 {mouth_y}" fill="#8a2a3a" stroke="{K}" stroke-width="5"/>')
    elif expr == "sleepy":
        g.append(f'<path d="M-10 {mouth_y + 4} Q0 {mouth_y + 10} 10 {mouth_y + 4}" fill="none" stroke="{K}" stroke-width="5"/>')
    elif expr == "chew":
        g.append(part("talk", f'<ellipse cx="0" cy="{mouth_y + 4}" rx="16" ry="11" fill="#8a2a3a" stroke="{K}" stroke-width="5"/>', "50% 0%"))
    elif expr == "mean":
        g.append(f'<rect x="-28" y="{mouth_y - 4}" width="56" height="22" rx="8" fill="#fff" stroke="{K}" stroke-width="5"/><path d="M-14 {mouth_y - 4} V{mouth_y + 18} M0 {mouth_y - 4} V{mouth_y + 18} M14 {mouth_y - 4} V{mouth_y + 18}" stroke="{K}" stroke-width="3"/>')
    elif expr in ("upset", "surprised"):
        g.append(f'<ellipse cx="0" cy="{mouth_y + 6}" rx="12" ry="16" fill="#8a2a3a" stroke="{K}" stroke-width="5"/>')
    if beaver and expr not in ("mean",):
        g.append(f'<path d="M-11 {mouth_y - 12} h22 v18 h-22 Z M0 {mouth_y - 12} v18" fill="#fff" stroke="{K}" stroke-width="4"/>')
    g.append(f'<ellipse cx="-44" cy="{eye_y + 26}" rx="11" ry="7" fill="#ff8fa3" opacity=".7"/><ellipse cx="44" cy="{eye_y + 26}" rx="11" ry="7" fill="#ff8fa3" opacity=".7"/>')
    return "".join(g)

def biped(x, y, s=1, kind="bear", hands=((-80, -100), (80, -100)), expr="happy", hat="", over="", held="", flip=False, tilt=0, colors=None):
    """a standing cartoon animal seen from the front, feet at x,y, about 360*s tall.
    hands: the two hand points in body coordinates (feet 0,0; shoulders at (+-62, -190)), e.g.
    down (+-80,-100), out (+-150,-210), up (+-100,-360), holding in front (+-34,-160).
    hat: head coordinates (head centre 0,0, radius 68); over: body coordinates, drawn over the body and under the arms;
    held: body coordinates, drawn after the arms (things in the hands). tilt: head tilt in degrees."""
    c, soft, dark = colors or BIPEDS[kind]
    g = []
    # tail behind
    if kind == "beaver":
        g.append(f'<g transform="rotate(-20 60 -40)"><ellipse cx="120" cy="-40" rx="70" ry="30" fill="#5a3a24" {O}/>'
                 f'<path d="M80 -58 L160 -22 M80 -22 L160 -58 M110 -66 L110 -14 M138 -62 L138 -18" stroke="#3a2414" stroke-width="4"/></g>')
    elif kind == "bear":
        g.append(f'<circle cx="0" cy="-60" r="22" fill="{c}" {O}/>')
    elif kind == "kangaroo":
        g.append(part("wag", f'<path d="M40 -60 Q150 -30 190 30" fill="none" stroke="{K}" stroke-width="54"/><path d="M40 -60 Q150 -30 190 30" fill="none" stroke="{c}" stroke-width="40"/>', "10% 10%"))
    elif kind == "raccoon":
        g.append(part("wag", f'<path d="M40 -50 Q130 -60 150 -150" fill="none" stroke="{K}" stroke-width="58"/><path d="M40 -50 Q130 -60 150 -150" fill="none" stroke="{c}" stroke-width="44"/>'
                 f'<path d="M96 -70 l26 -14 M128 -102 l24 -6 M142 -132 l20 2" stroke="{dark}" stroke-width="16"/>', "10% 90%"))
    elif kind == "monster":
        g.append(part("wag", f'<path d="M40 -50 Q140 -40 170 -110" fill="none" stroke="{K}" stroke-width="40"/><path d="M40 -50 Q140 -40 170 -110" fill="none" stroke="{c}" stroke-width="28"/>'
                 f'<path d="M160 -120 l14 -40 l14 44 Z M120 -66 l10 -36 l20 30 Z" fill="{dark}" {O4}/>', "10% 90%"))
    # feet
    fw = 50 if kind == "kangaroo" else 34
    g.append(f'<ellipse cx="-40" cy="-12" rx="{fw}" ry="18" fill="{dark if kind == "beaver" else c}" {O}/><ellipse cx="40" cy="-12" rx="{fw}" ry="18" fill="{dark if kind == "beaver" else c}" {O}/>')
    # body and belly
    g.append(f'<ellipse cx="0" cy="-125" rx="82" ry="108" fill="{c}" {O}/><ellipse cx="0" cy="-110" rx="54" ry="74" fill="{soft}"/>')
    if kind == "kangaroo":
        g.append(f'<path d="M-40 -96 Q0 -76 40 -96" fill="none" stroke="{dark}" stroke-width="5"/>')
    g.append(over)
    # head
    h = []
    if kind == "kangaroo":
        h.append("".join(f'<g transform="rotate({a} {sx * 30} -320)"><ellipse cx="{sx * 30}" cy="-360" rx="20" ry="52" fill="{c}" {O}/><ellipse cx="{sx * 30}" cy="-358" rx="9" ry="34" fill="{soft}"/></g>' for sx, a in ((-1, -18), (1, 18))))
        h.append(f'<ellipse cx="0" cy="-282" rx="60" ry="64" fill="{c}" {O}/><ellipse cx="0" cy="-250" rx="38" ry="30" fill="{soft}"/>')
    elif kind == "monster":
        h.append(f'<circle cx="0" cy="-280" r="70" fill="{c}" {O}/><ellipse cx="0" cy="-250" rx="40" ry="28" fill="{soft}"/>'
                 + "".join(f'<circle cx="{sx}" cy="{sy}" r="7" fill="{dark}"/>' for sx, sy in ((-44, -320), (40, -330), (-50, -240), (52, -250))))
    else:
        er = 24 if kind != "beaver" else 16
        ey = -330 if kind != "beaver" else -322
        h.append("".join(f'<circle cx="{sx * 52}" cy="{ey}" r="{er}" fill="{c}" {O}/><circle cx="{sx * 52}" cy="{ey}" r="{er * .5:.0f}" fill="{soft}"/>' for sx in (-1, 1)))
        h.append(f'<circle cx="0" cy="-280" r="68" fill="{c}" {O}/><ellipse cx="0" cy="-252" rx="38" ry="28" fill="{soft}"/>')
        if kind == "raccoon":
            h.append(f'<path d="M-62 -300 Q-30 -318 0 -296 Q30 -318 62 -300 Q56 -272 30 -276 Q12 -278 0 -284 Q-12 -278 -30 -276 Q-56 -272 -62 -300 Z" fill="{dark}"/>')
    h.append(f'<ellipse cx="0" cy="-266" rx="13" ry="9" fill="{K}"/>')
    h.append(_face(expr, beaver=(kind == "beaver")))
    if hat:
        h.append(f'<g transform="translate(0 -280)">{hat}</g>')
    g.append(f'<g transform="rotate({tilt} 0 -220)">' + "".join(h) + '</g>')
    # arms
    for (sx, sy), (hx, hy) in zip(BIPED_SHOULDERS, hands):
        mx, my = (sx + hx) / 2, (sy + hy) / 2 + 14
        d = f'M{sx} {sy} Q{mx} {my} {hx} {hy}'
        g.append(f'<path d="{d}" fill="none" stroke="{K}" stroke-width="36"/><path d="{d}" fill="none" stroke="{c}" stroke-width="24"/><circle cx="{hx}" cy="{hy}" r="17" fill="{c}" {O4}/>')
    g.append(held)
    f = -1 if flip else 1
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">' + "".join(g) + '</g>'

# clothes for biped() (head coordinates for hats, body coordinates for the rest)
def b_apron(c="#e8b7f2", tie="#c77ee0"):
    return (f'<path d="M-46 -200 H46 L60 -40 Q0 -20 -60 -40 Z" fill="{c}" {O4}/><path d="M-46 -200 Q-70 -220 -60 -236 M46 -200 Q70 -220 60 -236" stroke="{tie}" stroke-width="8" fill="none"/>'
            f'<rect x="-28" y="-130" width="56" height="36" rx="6" fill="none" stroke="{tie}" stroke-width="5"/>')

def b_beanie(c="#ef3b2c", c2="#fff"):
    return (f'<path d="M-66 -26 Q-70 -92 0 -96 Q70 -92 66 -26 Z" fill="{c}" {O}/><rect x="-70" y="-38" width="140" height="24" rx="10" fill="{c}" {O4}/>'
            f'<path d="M-50 -34 V-18 M-26 -34 V-18 M0 -34 V-18 M26 -34 V-18 M50 -34 V-18" stroke="{c2}" stroke-width="4" opacity=".6"/><circle cx="0" cy="-100" r="16" fill="{c2}" {O4}/>')

def b_nightcap(c="#7cc7ff", c2="#fff"):
    return (f'<path d="M-66 -22 Q-60 -96 10 -96 Q70 -90 110 -10 L90 6 Q60 -50 40 -50 Q30 -40 66 -22 Z" fill="{c}" {O}/>'
            f'<rect x="-70" y="-34" width="140" height="22" rx="10" fill="{c2}" {O4}/><circle cx="102" cy="2" r="16" fill="{c2}" {O4}/>')

def b_glasses():
    return f'<circle cx="-26" cy="-12" r="20" fill="none" stroke="{K}" stroke-width="5"/><circle cx="26" cy="-12" r="20" fill="none" stroke="{K}" stroke-width="5"/><path d="M-6 -12 H6" stroke="{K}" stroke-width="5"/>'

def ribbon(x, y, s=1, c="#2f9be1", label=""):
    """a prize rosette with two tails"""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-16 10 L-30 70 L-14 60 L-4 76 L2 14 Z M16 10 L30 70 L14 60 L4 76 L-2 14 Z" fill="{c}" {O4}/>'
            + "".join(f'<circle cx="{24 * math.cos(a * math.pi / 6):.1f}" cy="{24 * math.sin(a * math.pi / 6):.1f}" r="12" fill="{c}" {O4}/>' for a in range(12))
            + f'<circle r="22" fill="#ffd23f" {O4}/><text x="0" y="7" text-anchor="middle" {FONT} font-size="20" font-weight="700" fill="{K}">{label}</text></g>')

def arrow(x, y, w=90, rot=0, c="#fff"):
    """a fat outlined arrow centred x,y, pointing right before rotating by rot degrees"""
    return f'<g transform="translate({x} {y}) rotate({rot})"><path d="M{-w / 2} -14 H{w / 2 - 30} V-34 L{w / 2 + 10} 0 L{w / 2 - 30} 34 V14 H{-w / 2} Z" fill="{c}" {O4}/></g>'

def horns(c="#ffd23f", kind="pointy"):
    """monster horns for biped(hat=...) (head coordinates)"""
    if kind == "curly":
        return "".join(f'<path d="M{sx * 40} -50 Q{sx * 90} -90 {sx * 70} -120 Q{sx * 50} -136 {sx * 46} -110" fill="none" stroke="{K}" stroke-width="22"/><path d="M{sx * 40} -50 Q{sx * 90} -90 {sx * 70} -120 Q{sx * 50} -136 {sx * 46} -110" fill="none" stroke="{c}" stroke-width="12"/>' for sx in (-1, 1))
    if kind == "antenna":
        return "".join(f'<path d="M{sx * 24} -64 L{sx * 50} -130" stroke="{K}" stroke-width="8"/><circle cx="{sx * 50}" cy="-134" r="16" fill="{c}" {O4}/>' for sx in (-1, 1))
    return f'<path d="M-50 -46 L-70 -120 L-20 -64 Z M50 -46 L70 -120 L20 -64 Z" fill="{c}" {O4}/>'

def granny(x, y, s=1, expr="smile", wave=False, over=""):
    """b4lib's grandma (feet at x,y) with an overlay in body coordinates like person(over=...): hands at (+-92, -226)"""
    return grandma(x, y, s, expr=expr, wave=wave) + f'<g transform="translate({x} {y}) scale({s})">{over}</g>'

# ---------------- more roster kids for this site ----------------
ROSTER.update({
    "billy": (KD.P(style="short", hair="#e0b040", shirt="#3fbf7f"), SKINS["light"], dict(shirt="#3fbf7f", pants="#3d4b5c", shoes="#ef4b3c")),
    "kai": (KD.P(style="messy", hair="#2b2118", shirt="#ef4b3c"), SKINS["tan"], dict(shirt="#ef4b3c", pants="#3f6fb5", shoes="#ffd23f")),
})

# ---------------- shoes (side view, toe to the right, sole on y; about 220 wide at s=1) ----------------
def shoe(kind, x, y, s=1, c="#2f9be1", c2="#ffffff", flip=False):
    f = -1 if flip else 1
    g = []
    if kind == "flipflop":
        g.append(f'<path d="M-100 0 Q-110 -24 -60 -26 H80 Q116 -24 110 0 Z" fill="{c}" {O}/><path d="M-110 -6 H110" stroke="{c2}" stroke-width="6"/>'
                 f'<path d="M40 -26 Q20 -80 -30 -40 M40 -26 Q30 -70 -60 -30" fill="none" stroke="{K}" stroke-width="14"/><path d="M40 -26 Q20 -80 -30 -40 M40 -26 Q30 -70 -60 -30" fill="none" stroke="{c2}" stroke-width="7"/>')
    elif kind in ("sneaker", "cleats"):
        g.append(f'<path d="M-100 -10 Q-104 -90 -60 -96 L-10 -80 Q40 -66 90 -52 Q120 -40 112 -10 Z" fill="{c}" {O}/>'
                 f'<path d="M-106 -14 H114 V4 Q0 14 -104 4 Z" fill="{c2}" {O4}/><path d="M-30 -84 L20 -62 M-40 -70 L10 -50 M-50 -56 L0 -38" stroke="{c2}" stroke-width="7"/>'
                 f'<path d="M40 -60 Q70 -40 100 -40" fill="none" stroke="{c2}" stroke-width="8"/>')
        if kind == "cleats":
            g.append("".join(f'<rect x="{sx}" y="2" width="14" height="16" rx="3" fill="{K}"/>' for sx in (-90, -60, 20, 50, 80)))
    elif kind in ("hiking", "work", "winter"):
        top = -170
        g.append(f'<path d="M-90 0 V{top} H10 V-80 Q70 -70 100 -50 Q118 -30 112 0 Z" fill="{c}" {O}/>'
                 f'<path d="M-96 -16 H116 V6 Q0 12 -96 6 Z" fill="{c2 if kind != "work" else "#5a3a20"}" {O4}/>')
        if kind == "winter":
            g.append(f'<rect x="-100" y="{top - 26}" width="120" height="44" rx="20" fill="#f6efe2" {O}/>')
        else:
            g.append("".join(f'<path d="M-6 {yy} l20 8 M-6 {yy + 8} l20 -8" stroke="{K}" stroke-width="5"/>' for yy in range(-150, -70, 24)))
            if kind == "hiking":
                g.append(f'<path d="M-90 -110 H10" stroke="#ef4b3c" stroke-width="10"/>')
    elif kind == "wingtip":
        g.append(f'<path d="M-100 -6 Q-104 -70 -60 -76 L0 -66 Q60 -56 100 -40 Q120 -26 112 -6 Z" fill="{c}" {O}/><path d="M-106 -10 H114 V4 H-104 Z" fill="#3a2414" {O4}/>'
                 + "".join(f'<circle cx="{dx}" cy="{-50 + (dx - 50) * .1:.0f}" r="3" fill="#f2c69a"/>' for dx in range(40, 110, 12)) + f'<path d="M30 -62 Q50 -30 30 -8" fill="none" stroke="{K}" stroke-width="4"/>')
    elif kind == "pump":
        g.append(f'<path d="M-100 -50 L-94 0 H-80 L-84 -44 Z" fill="{c}" {O4}/>'
                 f'<path d="M-104 -86 Q-80 -96 -60 -74 Q10 -50 60 -50 Q118 -50 112 -4 Q60 -8 20 -14 Q-40 -30 -100 -52 Z" fill="{c}" {O}/>'
                 f'<path d="M-100 -52 Q-40 -30 20 -14 Q60 -8 112 -4" fill="none" stroke="{K}" stroke-width="9"/><path d="M-96 -82 Q-40 -74 30 -42 Q-30 -54 -96 -76 Z" fill="#5a3a24"/>')
    elif kind == "slipper":
        g.append(f'<path d="M-100 -6 Q-104 -60 -40 -64 Q40 -80 100 -40 Q120 -20 110 -2 Z" fill="{c}" {O}/>'
                 f'<path d="M-104 -8 H114 V6 Q0 14 -104 6 Z" fill="{c2}" {O4}/><path d="M-40 -56 Q20 -70 80 -40" fill="none" stroke="{c2}" stroke-width="10"/>')
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">' + "".join(g) + '</g>'

def shoepair(kind, x, y, s=1, c="#2f9be1", c2="#ffffff"):
    """two shoes, one a little behind the other"""
    return shoe(kind, x - 40 * s, y - 24 * s, s * .95, c, c2) + shoe(kind, x + 30 * s, y, s, c, c2)

def shoe_scene(place):
    """backgrounds for the two shoe books: beach, park, soccer, woods, work, snow, dance, home"""
    if place == "beach":
        return (f'<rect width="600" height="600" fill="#bfe9ff"/>' + sun(510, 90, 44, True) + f'<rect y="250" width="600" height="120" fill="#5ab8e6"/>'
                + part("drift", '<path d="M40 300 q30 -16 60 0 t60 0 M300 330 q30 -16 60 0 t60 0" fill="none" stroke="#fff" stroke-width="7"/>') + f'<path d="M-10 360 Q300 330 610 360 V610 H-10 Z" fill="#f2d79a" {O}/>')
    if place == "park":
        return yard("#dff3ff", 420) + tree(90, 440, .7) + f'<path d="M-10 520 Q300 470 610 520" fill="none" stroke="#d7dde3" stroke-width="60"/>'
    if place == "soccer":
        return (f'<rect width="600" height="600" fill="#dff3ff"/><rect y="330" width="600" height="270" fill="#7cc25a"/><path d="M0 330 H600" stroke="#fff" stroke-width="8"/>'
                f'<rect x="330" y="140" width="250" height="190" fill="none" stroke="#fff" stroke-width="12"/>' + "".join(f'<path d="M{x} 140 V330" stroke="#fff" stroke-width="2" opacity=".6"/>' for x in range(350, 580, 25)))
    if place == "woods":
        return f'<rect width="600" height="600" fill="#e0f2e0"/>' + "".join(pine(x, 420, .7) for x in (60, 200, 420, 550)) + f'<path d="M-10 420 Q300 400 610 420 V610 H-10 Z" fill="#9a7a52" {O}/><path d="M200 610 Q300 500 360 420" fill="none" stroke="#c9a77a" stroke-width="60"/>'
    if place == "work":
        return (f'<rect width="600" height="600" fill="#dff3ff"/>' + building(30, 430, 150, 330, "#9bb7d4") + building(400, 430, 170, 380, "#b9a0e8")
                + f'<path d="M260 430 V60 H520 M260 100 L300 60" stroke="#ffd23f" stroke-width="14" fill="none"/><path d="M500 60 V150" stroke="{K}" stroke-width="4"/><rect y="430" width="600" height="170" fill="#c9a77a"/>')
    if place == "snow":
        return (f'<rect width="600" height="600" fill="#e3f0ff"/>' + pine(80, 400, .6) + pine(520, 420, .6) + f'<path d="M-10 400 Q300 370 610 400 V610 H-10 Z" fill="#fff" {O}/>'
                + part("twinkle", "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#fff" stroke="{K}" stroke-width="2"/>' for x, y in ((60, 80), (200, 150), (350, 60), (500, 140), (300, 230)))))
    if place == "dance":
        return (f'<rect width="600" height="600" fill="#3b2f6b"/>' + part("twinkle", stars([(80, 80, .8), (300, 50, .9), (520, 90, .8)], "#ffd23f"))
                + f'<circle cx="300" cy="40" r="40" fill="#d7dde3" {O}/><rect y="420" width="600" height="180" fill="#c98a4b"/>' + "".join(f'<rect x="{x}" y="420" width="60" height="180" fill="#b07840"/>' for x in range(0, 600, 120)))
    return room("#ffe9d6", "#c9a77a", 440, None) + B3.bed(470, 470, .8, "#7c4dff", "#ffd23f") + f'<rect x="40" y="250" width="70" height="190" fill="#a0683a" {O}/><path d="M30 250 L60 150 H90 L120 250 Z" fill="#ffe8a3" {O}/>'
