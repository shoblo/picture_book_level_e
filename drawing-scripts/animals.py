"""Animals shared by several books: recoloured pets critters (make_pets.py) whose eyes blink and tails wag.
KITTENS lists kitten colourings for critter(x, y, s, "cat", colors)."""
import re, math
import common
from pb2 import K, S, part, eyes
import make_pets as pets

def recolor(s, pairs):
    for a, b in pairs: s = s.replace(a, b)
    return s

def critter(x, y, s, kind, colors=(), wag=True):
    """pets critter, recoloured; its eyes blink and its tail wags"""
    g = pets.critter(0, 0, 1, kind)
    g = re.sub(r'(<circle cx="-28" cy="-188".*?<circle cx="31" cy="-192" r="3.5" fill="#fff"/>)', lambda m: part("blink", m.group(1)), g)
    inner = g[g.index(">") + 1:-4]
    tail = ""
    if wag and kind in ("cat", "dog"):
        m = re.match(r'(<path [^>]*/><path [^>]*/>)', inner)
        tail, inner = part("wag", m.group(1), "0% 100%"), inner[m.end():]
    return recolor(f'<g transform="translate({x} {y}) scale({s})">' + tail + inner + '</g>', colors)

KITTENS = [
    [("#ff9f43", "#ffb26b"), ("#ffe0bd", "#fff1de"), ("#d9782a", "#e88a3a")],   # ginger
    [("#ff9f43", "#b9c3cf"), ("#ffe0bd", "#eef2f6"), ("#d9782a", "#8794a3")],   # grey
    [("#ff9f43", "#4a4a4a"), ("#ffe0bd", "#a9a9a9"), ("#d9782a", "#2b2b2b")],   # black
    [("#ff9f43", "#fff8ee"), ("#ffe0bd", "#ffffff"), ("#d9782a", "#e9d8bd")],   # white
    [("#ff9f43", "#ead2a8"), ("#ffe0bd", "#fff4de"), ("#d9782a", "#7a5a3a")],   # cream
    [("#ff9f43", "#b98a5e"), ("#ffe0bd", "#ecdcc6"), ("#d9782a", "#6e4a2a")],   # brown tabby
    [("#ff9f43", "#f2b8c8"), ("#ffe0bd", "#fff0f4"), ("#d9782a", "#d98aa2")],   # pink-ish
]

def baby(x, y, s, kind, flip=False):
    """a standing baby animal, side view facing right; feet at y=0"""
    c = {"calf": ("#ffffff", "#8a4b2a", "#f2b6b6"), "kid": ("#b9773f", "#7a4a22", "#e8c39a"),
         "lamb": ("#fbf6ea", "#3b3030", "#f4cfcf"), "foal": ("#d79a52", "#5a3418", "#f2d3a6"),
         "cub":  ("#e8b45a", "#b0742a", "#f8e2b0"), "pig": ("#ffb3c1", "#e8879a", "#ff9fb3"), "pup": ("#f0c890", "#8a5a33", "#fbe8cc"),
         "cow":  ("#ffffff", "#2b2118", "#f2b6b6")}[kind]
    body, dark, soft = c
    o = f'stroke="{K}" stroke-width="6"'
    g = []
    leg_h = {"foal": 120, "kid": 96, "calf": 92, "lamb": 80, "cub": 70, "pig": 56, "cow": 96, "pup": 74}[kind]
    by = -leg_h - 50
    hoof = kind not in ("cub", "pup")
    if kind == "cow": kind_ = "cow"; kind = "calf"   # a cow is drawn like the calf, with black patches
    else: kind_ = kind
    def leg(lx, shade):
        col = shade
        foot = (f'<rect x="{lx-15}" y="-18" width="30" height="18" rx="4" fill="{dark if kind != "lamb" else K}" {o}/>' if hoof
                else f'<ellipse cx="{lx+4}" cy="-10" rx="22" ry="13" fill="{col}" {o}/>')
        return f'<rect x="{lx-13}" y="{by+10}" width="26" height="{-by-14}" rx="12" fill="{col}" {o}/>' + foot
    legcol = {"lamb": "#3b3030"}.get(kind, body)
    farcol = {"lamb": "#2a2222", "calf": "#e9e2da", "kid": "#9c612f", "foal": "#bd8443", "cub": "#d39f48", "pig": "#f39aae", "pup": "#d9ad74"}[kind]
    g.append(leg(-50, farcol) + leg(70, farcol))
    # tail
    tails = {"pup": f'<path d="M-100 {by-20} Q-150 {by-40} -150 {by-100}" fill="none" stroke="{K}" stroke-width="22"/><path d="M-100 {by-20} Q-150 {by-40} -150 {by-100}" fill="none" stroke="{body}" stroke-width="12"/>',
             "pig": f'<path d="M-104 {by-20} q-30 -10 -24 -34 q14 -14 22 4 q4 18 -20 18" fill="none" stroke="{K}" stroke-width="7"/>',
             "calf": f'<path d="M-100 {by-20} Q-140 {by+10} -130 {by+60}" fill="none" stroke="{K}" stroke-width="14"/><path d="M-100 {by-20} Q-140 {by+10} -130 {by+60}" fill="none" stroke="{body}" stroke-width="6"/><ellipse cx="-130" cy="{by+66}" rx="10" ry="16" fill="{dark}" {o}/>',
             "kid":  f'<path d="M-104 {by-30} q-30 -20 -24 -50 q20 10 30 44 Z" fill="{dark}" {o}/>',
             "lamb": f'<circle cx="-112" cy="{by-14}" r="20" fill="{body}" {o}/>',
             "foal": f'<path d="M-100 {by-24} Q-160 {by-20} -150 {by+70} Q-120 {by+20} -100 {by} Z" fill="{dark}" {o}/>',
             "cub":  f'<path d="M-100 {by-10} Q-170 {by+10} -160 {by-70}" fill="none" stroke="{K}" stroke-width="14"/><path d="M-100 {by-10} Q-170 {by+10} -160 {by-70}" fill="none" stroke="{body}" stroke-width="6"/><ellipse cx="-160" cy="{by-80}" rx="12" ry="16" fill="{dark}" {o}/>'}
    g.append(part("wag", tails[kind], "100% 0%"))
    hx, hy = 110, by - 70
    if kind != "lamb":
        g.append(f'<path d="M50 {by-30} Q80 {by-90} {hx} {hy} L{hx+30} {hy+30} Q110 {by} 90 {by+10} Z" fill="{body}" {o}/>')
    # body
    if kind == "lamb":
        fl = "".join(f'<circle cx="{fx}" cy="{by+fy}" r="30" fill="{body}" {o}/>' for fx, fy in ((-80, -10), (-50, -45), (-10, -55), (30, -50), (70, -35), (90, 0), (60, 30), (10, 36), (-40, 32), (-80, 20)))
        g.append(fl + f'<ellipse cx="0" cy="{by-6}" rx="98" ry="52" fill="{body}"/>')
        g.append("".join(f'<path d="M{fx} {by+fy} q8 -10 16 0" fill="none" stroke="#d8cdb6" stroke-width="4"/>' for fx, fy in ((-60, -20), (-10, -30), (40, -10), (-30, 10), (20, 20))))
    else:
        g.append(f'<ellipse cx="0" cy="{by}" rx="112" ry="58" fill="{body}" {o}/>')
    if kind == "calf":
        g.append(f'<path d="M-60 {by-50} Q-20 {by-30} -30 {by+10} Q-70 {by+30} -96 {by} Q-100 {by-40} -60 {by-50} Z" fill="{dark}"/><ellipse cx="40" cy="{by+10}" rx="30" ry="22" fill="{dark}"/>')
        g.append(f'<ellipse cx="0" cy="{by}" rx="112" ry="58" fill="none" {o}/>')
    if kind == "cub":
        g.append(f'<ellipse cx="10" cy="{by+24}" rx="70" ry="26" fill="{soft}"/>')
    g.append(leg(-80, legcol) + leg(40, legcol))
    # neck and head
    hx, hy = 110, by - 70
    if kind == "foal":
        g.append(f'<path d="M{hx-50} {hy-34} Q{hx-30} {hy-10} 50 {by-40} Q60 {by-80} {hx-20} {hy-10} Z" fill="{dark}" {o}/>')
    ears = {"pup": "",
            "pig": f'<path d="M{hx-50} {hy-20} L{hx-46} {hy-74} L{hx-12} {hy-44} Z M{hx+50} {hy-20} L{hx+46} {hy-74} L{hx+12} {hy-44} Z" fill="{dark}" {o}/>',
            "calf": f'<ellipse cx="{hx-46}" cy="{hy-18}" rx="30" ry="13" transform="rotate(20 {hx-46} {hy-18})" fill="{body}" {o}/><ellipse cx="{hx+50}" cy="{hy-26}" rx="30" ry="13" transform="rotate(-20 {hx+50} {hy-26})" fill="{body}" {o}/>'
                    f'<path d="M{hx-16} {hy-44} q-4 -18 4 -22 M{hx+18} {hy-44} q4 -18 -4 -22" stroke="{K}" stroke-width="14"/><path d="M{hx-16} {hy-44} q-4 -18 4 -22 M{hx+18} {hy-44} q4 -18 -4 -22" stroke="#e8d9b8" stroke-width="6"/>',
            "kid":  f'<ellipse cx="{hx-48}" cy="{hy-4}" rx="34" ry="13" transform="rotate(35 {hx-48} {hy-4})" fill="{body}" {o}/><ellipse cx="{hx+50}" cy="{hy-8}" rx="34" ry="13" transform="rotate(-35 {hx+50} {hy-8})" fill="{body}" {o}/>'
                    f'<path d="M{hx-14} {hy-40} l-6 -22 l14 4 Z M{hx+14} {hy-40} l6 -22 l-14 4 Z" fill="#e8d9b8" {o}/>',
            "lamb": f'<ellipse cx="{hx-52}" cy="{hy-4}" rx="32" ry="13" transform="rotate(15 {hx-52} {hy-4})" fill="{dark}" {o}/><ellipse cx="{hx+52}" cy="{hy-4}" rx="32" ry="13" transform="rotate(-15 {hx+52} {hy-4})" fill="{dark}" {o}/>',
            "foal": f'<path d="M{hx-30} {hy-30} l-6 -46 l30 30 Z M{hx+30} {hy-30} l6 -46 l-30 30 Z" fill="{body}" {o}/>',
            "cub":  f'<circle cx="{hx-38}" cy="{hy-36}" r="20" fill="{body}" {o}/><circle cx="{hx+38}" cy="{hy-36}" r="20" fill="{body}" {o}/><circle cx="{hx-38}" cy="{hy-36}" r="9" fill="{dark}"/><circle cx="{hx+38}" cy="{hy-36}" r="9" fill="{dark}"/>'}
    head = ears[kind]
    face_c = {"lamb": dark}.get(kind, body)
    head += f'<ellipse cx="{hx}" cy="{hy}" rx="54" ry="50" fill="{face_c}" {o}/>'
    if kind == "lamb":
        head += "".join(f'<circle cx="{hx+fx}" cy="{hy-44+fy}" r="16" fill="{body}" {o}/>' for fx, fy in ((-24, 4), (0, -6), (24, 4)))
    if kind == "foal":
        head += f'<path d="M{hx-30} {hy-46} q20 -20 50 -4 q-10 20 -30 26 Z" fill="{dark}" {o}/><path d="M{hx-6} {hy-14} l6 -20 l6 20 Z" fill="#fff"/>'
    if kind == "calf":
        head += f'<path d="M{hx+10} {hy-48} Q{hx+60} {hy-40} {hx+50} {hy} Q{hx+20} {hy-10} {hx+10} {hy-48} Z" fill="{dark}"/><ellipse cx="{hx}" cy="{hy}" rx="54" ry="50" fill="none" {o}/>'
    # muzzle
    head += f'<ellipse cx="{hx+4}" cy="{hy+28}" rx="36" ry="24" fill="{soft}" {o}/>'
    nose = f'<ellipse cx="{hx-8}" cy="{hy+22}" rx="5" ry="4" fill="{K}"/><ellipse cx="{hx+16}" cy="{hy+22}" rx="5" ry="4" fill="{K}"/>'
    if kind == "cub":
        nose = f'<path d="M{hx-10} {hy+16} H{hx+18} L{hx+4} {hy+30} Z" fill="#7a3f2a" stroke="{K}" stroke-width="3"/>'
    head += nose + f'<path d="M{hx-10} {hy+38} Q{hx+4} {hy+48} {hx+18} {hy+38}" fill="none" stroke="{K}" stroke-width="4"/>'
    head += eyes([(hx - 22, hy - 8), (hx + 26, hy - 8)], 9)
    if kind == "pup":
        head += (f'<path d="M{hx-40} {hy-40} Q{hx-90} {hy-30} {hx-76} {hy+40} Q{hx-50} {hy+20} {hx-36} {hy-20} Z" fill="{dark}" {o}/>'
                 f'<path d="M{hx+40} {hy-40} Q{hx+90} {hy-30} {hx+76} {hy+40} Q{hx+50} {hy+20} {hx+36} {hy-20} Z" fill="{dark}" {o}/>'
                 f'<ellipse cx="{hx+4}" cy="{hy+20}" rx="12" ry="9" fill="{K}"/><ellipse cx="{hx+10}" cy="{hy-34}" rx="22" ry="16" fill="{dark}" opacity=".9"/>'
                 + f'<path d="M{hx+4} {hy+44} q8 18 18 4" fill="#ff7a8a" stroke="{K}" stroke-width="3"/>')
    head += f'<ellipse cx="{hx-40}" cy="{hy+14}" rx="10" ry="6" fill="#ff8fa3" opacity=".7"/><ellipse cx="{hx+46}" cy="{hy+14}" rx="10" ry="6" fill="#ff8fa3" opacity=".7"/>'
    if kind == "kid":
        head += f'<path d="M{hx-4} {hy+52} q4 22 10 0" fill="#e8d9b8" {o}/>'
    if kind == "pup":
        g.append(f'<path d="M{hx-50} {hy+40} Q{hx} {hy+80} {hx+50} {hy+40}" fill="none" stroke="{K}" stroke-width="20"/><path d="M{hx-50} {hy+40} Q{hx} {hy+80} {hx+50} {hy+40}" fill="none" stroke="#2f9be1" stroke-width="12"/><circle cx="{hx}" cy="{hy+66}" r="10" fill="#ffd23f" {o}/>')
    g.append(part("tilt", f'<g transform="translate({hx} {hy}) scale(1.35) translate({-hx} {-hy})">{head}</g>', "30% 100%"))
    f = -1 if flip else 1
    return f'<g transform="translate({x} {y}) scale({s*f} {s})">' + "".join(g) + '</g>'


def bird(x, y, s, body, belly, wing, beak="#ff9f1c", crest=None, mask=False, hook=False, tail="fan", flip=False, flapping=False, head=None):
    o = f'stroke="{K}" stroke-width="6"'
    g = []
    tails = {"fan":  f'<path d="M-50 10 L-140 50 L-130 80 L-110 70 L-112 96 L-40 40 Z" fill="{wing}" {o}/>',
             "long": f'<path d="M-40 20 L-90 170 L-60 176 L-50 150 L-30 172 L0 40 Z" fill="{wing}" {o}/>',
             "up":   f'<path d="M-50 0 L-130 -70 L-112 -40 L-140 -30 L-60 30 Z" fill="{wing}" {o}/>'}
    g.append(part("wag", tails[tail], "100% 0%"))
    g.append(f'<path d="M-14 56 V86 M26 56 V86" stroke="#e08a2a" stroke-width="8"/><path d="M-26 88 h26 M14 88 h26" stroke="#e08a2a" stroke-width="7"/>')
    g.append(f'<ellipse cx="0" cy="0" rx="76" ry="64" fill="{body}" {o}/><ellipse cx="22" cy="18" rx="46" ry="38" fill="{belly}"/>')
    if crest:
        g.append(f'<path d="M20 -96 L6 -150 L36 -112 L44 -158 L60 -108 Z" fill="{crest}" {o}/>')
    g.append(f'<circle cx="40" cy="-60" r="50" fill="{head or body}" {o}/>')
    if not head: g.append(f'<path d="M-30 -10 Q36 -46 70 -10" fill="none" stroke="{body}" stroke-width="20"/>')  # hide join
    if mask:
        g.append(f'<path d="M50 -82 Q100 -80 98 -46 Q70 -30 44 -50 Z" fill="{K}"/>')
    g.append(eyes([(58, -72)], 10))
    if hook:
        g.append(f'<path d="M84 -80 Q122 -80 116 -40 Q110 -54 86 -48 Z" fill="{beak}" {o}/>')
    else:
        g.append(f'<path d="M86 -74 L126 -62 L86 -48 Z" fill="{beak}" {o}/>')
    g.append('<ellipse cx="66" cy="-40" rx="11" ry="7" fill="#ff8fa3" opacity=".75"/>')
    wing_d = f'<path d="M-50 -20 Q10 -40 30 10 Q0 50 -60 30 Q-74 4 -50 -20 Z" fill="{wing}" {o}/><path d="M-40 8 Q-14 20 10 14 M-46 22 Q-24 32 -4 28" fill="none" stroke="{K}" stroke-width="4" opacity=".4"/>'
    g.append(part("flap" if flapping else "wag", wing_d, "80% 20%"))
    f = -1 if flip else 1
    return f'<g transform="translate({x} {y}) scale({s*f} {s})">' + "".join(g) + '</g>'



O6 = f'stroke="{K}" stroke-width="6"'
def sitter(x, y, s, kind, baby=False):
    """a sitting animal seen from the front, feet at 0,0"""
    col = {"lion": ("#f2b03c", "#fbe0a8", "#c27a1c"), "elephant": ("#9aa3b8", "#c2c9d6", "#6f7891"),
           "giraffe": ("#f2c46a", "#fbe5b0", "#b5732a"), "zebra": ("#ffffff", "#f2f2f2", "#2b2118"),
           "bear": ("#8a5a33", "#c48a5a", "#5e3a1f"), "ape": ("#c0601e", "#f0b48a", "#8a3a10"),
           "kangaroo": ("#c98a5a", "#ecc9a6", "#8a5a33")}[kind]
    body, soft, dark = col
    g = []
    hy = -230
    if kind == "giraffe": hy = -330
    # tail
    tail = {"lion": f'<path d="M60 -40 Q150 -30 140 -110" fill="none" stroke="{K}" stroke-width="14"/><path d="M60 -40 Q150 -30 140 -110" fill="none" stroke="{body}" stroke-width="6"/><ellipse cx="140" cy="-122" rx="12" ry="16" fill="{dark}" {O6}/>',
            "elephant": f'<path d="M70 -50 Q120 -40 120 -90" fill="none" stroke="{K}" stroke-width="10"/>',
            "giraffe": f'<path d="M70 -50 Q130 -40 124 -100" fill="none" stroke="{K}" stroke-width="10"/><ellipse cx="124" cy="-108" rx="8" ry="12" fill="{dark}"/>',
            "zebra": f'<path d="M70 -50 Q130 -40 124 -100" fill="none" stroke="{K}" stroke-width="10"/><ellipse cx="124" cy="-108" rx="9" ry="14" fill="{K}"/>',
            "bear": "", "ape": "",
            "kangaroo": f'<path d="M60 -20 Q170 -10 190 -40" fill="none" stroke="{K}" stroke-width="40"/><path d="M60 -20 Q170 -10 190 -40" fill="none" stroke="{body}" stroke-width="28"/>'}[kind]
    g.append(part("wag", tail, "0% 100%"))
    # body + feet
    g.append(f'<ellipse cx="0" cy="-95" rx="88" ry="98" fill="{body}" {O6}/><ellipse cx="0" cy="-80" rx="54" ry="66" fill="{soft}"/>')
    if kind == "zebra":
        g.append("".join(f'<path d="M{sx*88} {-140+i*34} q{-sx*40} 10 {-sx*56} 30" fill="none" stroke="{K}" stroke-width="12"/>' for sx in (-1, 1) for i in range(4)))
    if kind == "giraffe":
        g.append("".join(f'<path d="M{px} {py} l14 -10 l14 8 l-4 16 l-18 4 Z" fill="{dark}"/>' for px, py in ((-60, -150), (30, -170), (-40, -60), (40, -80), (-10, -120))))
    if kind == "kangaroo":
        g.append(f'<path d="M-50 -90 Q0 -60 50 -90 Q50 -20 0 -10 Q-50 -20 -50 -90 Z" fill="{soft}" {O6}/>')
    g.append(f'<ellipse cx="-46" cy="-12" rx="40" ry="20" fill="{body}" {O6}/><ellipse cx="46" cy="-12" rx="40" ry="20" fill="{body}" {O6}/>')
    if kind == "kangaroo":
        g.append(f'<ellipse cx="-46" cy="-12" rx="70" ry="20" fill="{body}" {O6}/><ellipse cx="46" cy="-12" rx="70" ry="20" fill="{body}" {O6}/>')
    # arms
    g.append(f'<ellipse cx="-60" cy="-120" rx="20" ry="44" transform="rotate(15 -60 -120)" fill="{body}" {O6}/><ellipse cx="60" cy="-120" rx="20" ry="44" transform="rotate(-15 60 -120)" fill="{body}" {O6}/>')
    # neck for giraffe
    if kind == "giraffe":
        g.append(f'<rect x="-30" y="-330" width="60" height="160" fill="{body}" {O6}/>'
                 + "".join(f'<path d="M{px} {py} l12 -8 l12 6 l-4 14 l-16 4 Z" fill="{dark}"/>' for px, py in ((-20, -290), (4, -250), (-16, -210))))
        g.append(f'<path d="M-30 -320 V-200" stroke="{dark}" stroke-width="10"/>')
    # head
    h = []
    if kind == "lion":
        h.append(f'<circle cx="-56" cy="{hy-52}" r="22" fill="{body}" {O6}/><circle cx="56" cy="{hy-52}" r="22" fill="{body}" {O6}/><circle cx="-56" cy="{hy-52}" r="10" fill="{dark}"/><circle cx="56" cy="{hy-52}" r="10" fill="{dark}"/>')
    if kind == "bear":
        h.append(f'<circle cx="-58" cy="{hy-54}" r="26" fill="{body}" {O6}/><circle cx="58" cy="{hy-54}" r="26" fill="{body}" {O6}/><circle cx="-58" cy="{hy-54}" r="12" fill="{soft}"/><circle cx="58" cy="{hy-54}" r="12" fill="{soft}"/>')
    if kind == "elephant":
        h.append(f'<ellipse cx="-92" cy="{hy}" rx="60" ry="74" fill="{body}" {O6}/><ellipse cx="92" cy="{hy}" rx="60" ry="74" fill="{body}" {O6}/><ellipse cx="-92" cy="{hy}" rx="36" ry="50" fill="#e8b6c2"/><ellipse cx="92" cy="{hy}" rx="36" ry="50" fill="#e8b6c2"/>')
    if kind == "giraffe":
        h.append(f'<path d="M-24 {hy-60} V{hy-100} M24 {hy-60} V{hy-100}" stroke="{K}" stroke-width="12"/><circle cx="-24" cy="{hy-104}" r="10" fill="{dark}" {O6}/><circle cx="24" cy="{hy-104}" r="10" fill="{dark}" {O6}/>'
                 f'<ellipse cx="-62" cy="{hy-40}" rx="26" ry="11" transform="rotate(-25 -62 {hy-40})" fill="{body}" {O6}/><ellipse cx="62" cy="{hy-40}" rx="26" ry="11" transform="rotate(25 62 {hy-40})" fill="{body}" {O6}/>')
    if kind == "zebra":
        h.append(f'<path d="M-40 {hy-56} L-50 {hy-110} L-14 {hy-70} Z M40 {hy-56} L50 {hy-110} L14 {hy-70} Z" fill="{body}" {O6}/>'
                 + "".join(f'<path d="M{mx} {hy-72} l8 -24 l8 24" fill="{K}"/>' for mx in range(-24, 20, 14)))
    if kind == "ape":
        h.append(f'<circle cx="-74" cy="{hy}" r="20" fill="{soft}" {O6}/><circle cx="74" cy="{hy}" r="20" fill="{soft}" {O6}/>')
    if kind == "kangaroo":
        h.append(f'<path d="M-30 {hy-50} Q-50 {hy-140} -20 {hy-150} Q0 {hy-100} -10 {hy-50} Z M30 {hy-50} Q50 {hy-140} 20 {hy-150} Q0 {hy-100} 10 {hy-50} Z" fill="{body}" {O6}/>')
    if kind == "lion":   # soft cheek ruff and a tuft on top, so she reads as a lion, not a bear
        h.append("".join(f'<path d="M{70*math.cos(t):.0f} {hy+8+64*math.sin(t):.0f} l{18*math.cos(t):.0f} {18*math.sin(t):.0f}" stroke="{dark}" stroke-width="16" stroke-linecap="round"/>' for t in [math.radians(d) for d in range(-200, 30, 20)]))
    hw, hh = (64, 62) if kind != "zebra" else (52, 74)
    h.append(f'<ellipse cx="0" cy="{hy}" rx="{hw}" ry="{hh}" fill="{body}" {O6}/>')
    if kind == "zebra":
        h.append("".join(f'<path d="M{sx*52} {hy-30+i*24} q{-sx*20} 4 {-sx*28} 14" fill="none" stroke="{K}" stroke-width="9"/>' for sx in (-1, 1) for i in range(3)))
    if kind == "ape":
        h.append(f'<path d="M-50 {hy-10} Q-50 {hy-50} -18 {hy-40} Q0 {hy-30} 18 {hy-40} Q50 {hy-50} 50 {hy-10} Q50 {hy+50} 0 {hy+52} Q-50 {hy+50} -50 {hy-10} Z" fill="{soft}" {O6}/>')
    if kind == "elephant":
        h.append(part("wag", f'<path d="M0 {hy+20} Q-6 {hy+90} 30 {hy+120}" fill="none" stroke="{K}" stroke-width="40"/><path d="M0 {hy+20} Q-6 {hy+90} 30 {hy+120}" fill="none" stroke="{body}" stroke-width="28"/>', "50% 0%"))
        h.append(f'<path d="M-30 {hy+30} q-10 20 -20 24 M30 {hy+30} q10 20 20 24" fill="none" stroke="#fff" stroke-width="10"/>')
    else:
        mz = soft if kind not in ("zebra",) else "#3a3a3a"
        h.append(f'<ellipse cx="0" cy="{hy+28}" rx="34" ry="24" fill="{mz}" {O6}/>')
        h.append(f'<ellipse cx="0" cy="{hy+18}" rx="12" ry="8" fill="{K}"/><path d="M-12 {hy+38} Q0 {hy+46} 12 {hy+38}" fill="none" stroke="{K if kind != "zebra" else "#fff"}" stroke-width="4"/>')
    if kind == "lion":
        h.append(f'<path d="M-14 {hy+12} H14 L0 {hy+26} Z" fill="#7a3f2a" {O6}/><path d="M-8 {hy-58} q8 -22 16 0" fill="{dark}" {O6}/>'
                 + "".join(f'<circle cx="{sx*cx}" cy="{hy+cy}" r="3" fill="{K}"/>' for sx in (-1, 1) for cx, cy in ((16, 30), (24, 26), (22, 36))))
    h.append(part("blink", f'<circle cx="-24" cy="{hy-14}" r="9" fill="{K}"/><circle cx="24" cy="{hy-14}" r="9" fill="{K}"/><circle cx="-21" cy="{hy-18}" r="3.5" fill="#fff"/><circle cx="27" cy="{hy-18}" r="3.5" fill="#fff"/>'))
    h.append(f'<ellipse cx="-42" cy="{hy+10}" rx="10" ry="6" fill="#ff8fa3" opacity=".7"/><ellipse cx="42" cy="{hy+10}" rx="10" ry="6" fill="#ff8fa3" opacity=".7"/>')
    g.append(part("tilt", "".join(h), "50% 100%") if baby else "".join(h))
    return f'<g transform="translate({x} {y}) scale({s})">' + "".join(g) + '</g>'

def dolphin(x, y, s=1, flip=False, c="#7fa7c9", belly="#dfeaf3"):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})">'
            + part("wag", f'<path d="M-170 0 L-230 -50 L-215 0 L-235 45 Z" fill="{c}" {O6}/>', "100% 50%")
            + f'<path d="M-180 0 Q-120 -80 40 -70 Q120 -64 170 -20 L230 -10 L170 10 Q100 50 0 44 Q-120 40 -180 0 Z" fill="{c}" {O6}/>'
            f'<path d="M-130 14 Q0 54 160 6 Q100 40 0 40 Q-100 38 -130 14 Z" fill="{belly}"/>'
            f'<path d="M-10 -66 L20 -120 L50 -66 Z" fill="{c}" {O6}/><path d="M0 30 L-30 70 L30 40 Z" fill="{c}" {O6}/>'
            + part("blink", f'<circle cx="130" cy="-26" r="9" fill="{K}"/><circle cx="133" cy="-30" r="3.5" fill="#fff"/>')
            + f'<path d="M180 2 Q190 10 205 4" fill="none" stroke="{K}" stroke-width="4"/></g>')



def rabbit(x, y, s=1, c="#b98a5e", belly="#f2e2cc", inner="#f4b6c2", pose="sit", fluffy=False, flip=False):
    """pose: sit, tall, lop or run"""
    g = []
    def face(hx, hy, r):
        return (part("blink", f'<circle cx="{hx-r*.35:.0f}" cy="{hy-r*.1:.0f}" r="{r*.13:.0f}" fill="{K}"/><circle cx="{hx+r*.35:.0f}" cy="{hy-r*.1:.0f}" r="{r*.13:.0f}" fill="{K}"/>'
                     f'<circle cx="{hx-r*.31:.0f}" cy="{hy-r*.16:.0f}" r="{r*.05:.0f}" fill="#fff"/><circle cx="{hx+r*.39:.0f}" cy="{hy-r*.16:.0f}" r="{r*.05:.0f}" fill="#fff"/>')
                + part("wag", f'<ellipse cx="{hx}" cy="{hy+r*.2:.0f}" rx="{r*.14:.0f}" ry="{r*.1:.0f}" fill="#ff8fa3" stroke="{K}" stroke-width="3"/>', "50% 50%")
                + f'<path d="M{hx} {hy+r*.3:.0f} V{hy+r*.42:.0f} M{hx} {hy+r*.42:.0f} q-{r*.12:.0f} {r*.1:.0f} -{r*.22:.0f} 0 M{hx} {hy+r*.42:.0f} q{r*.12:.0f} {r*.1:.0f} {r*.22:.0f} 0" fill="none" stroke="{K}" stroke-width="3"/>'
                + f'<path d="M{hx-r*.3:.0f} {hy+r*.3:.0f} h-{r*.5:.0f} M{hx+r*.3:.0f} {hy+r*.3:.0f} h{r*.5:.0f} M{hx-r*.3:.0f} {hy+r*.38:.0f} l-{r*.45:.0f} {r*.12:.0f} M{hx+r*.3:.0f} {hy+r*.38:.0f} l{r*.45:.0f} {r*.12:.0f}" stroke="{K}" stroke-width="2.5" opacity=".6"/>'
                + f'<ellipse cx="{hx-r*.6:.0f}" cy="{hy+r*.15:.0f}" rx="{r*.15:.0f}" ry="{r*.09:.0f}" fill="#ff8fa3" opacity=".6"/><ellipse cx="{hx+r*.6:.0f}" cy="{hy+r*.15:.0f}" rx="{r*.15:.0f}" ry="{r*.09:.0f}" fill="#ff8fa3" opacity=".6"/>')
    def ear(ex, ey, rot, l=70):
        return (f'<g transform="translate({ex} {ey}) rotate({rot})"><ellipse cx="0" cy="{-l}" rx="{l*.3:.0f}" ry="{l}" fill="{c}" {O6}/><ellipse cx="0" cy="{-l}" rx="{l*.15:.0f}" ry="{l*.75:.0f}" fill="{inner}"/></g>')
    def fluff(cx, cy, rx, ry, n=14):
        return "".join(f'<circle cx="{cx+rx*math.cos(a):.0f}" cy="{cy+ry*math.sin(a):.0f}" r="{min(rx, ry)*.3:.0f}" fill="{c}" {O6}/>' for a in [i*2*math.pi/n for i in range(n)])
    if pose in ("sit", "lop"):
        hx, hy, hr = 10, -190, 62
        g.append(f'<circle cx="-78" cy="-50" r="26" fill="#fff" {O6}/>')
        if fluffy: g.append(fluff(0, -80, 84, 80) + fluff(hx, hy, hr + 4, hr + 4, 12))
        g.append(f'<ellipse cx="0" cy="-80" rx="84" ry="82" fill="{c}" {O6}/><ellipse cx="10" cy="-70" rx="50" ry="56" fill="{belly}"/>')
        g.append(f'<ellipse cx="-44" cy="-10" rx="44" ry="20" fill="{c}" {O6}/><ellipse cx="52" cy="-10" rx="44" ry="20" fill="{c}" {O6}/>')
        if pose == "sit":
            g.append(part("wag", ear(hx - 26, hy - 44, -12) + ear(hx + 28, hy - 46, 14), "50% 100%"))
        g.append(f'<circle cx="{hx}" cy="{hy}" r="{hr}" fill="{c}" {O6}/>')
        if pose == "lop":
            g.append(part("wag", f'<ellipse cx="{hx-62}" cy="{hy+30}" rx="22" ry="62" transform="rotate(20 {hx-62} {hy+30})" fill="{c}" {O6}/><ellipse cx="{hx+62}" cy="{hy+30}" rx="22" ry="62" transform="rotate(-20 {hx+62} {hy+30})" fill="{c}" {O6}/>', "50% 0%"))
        g.append(face(hx, hy, hr))
    elif pose == "tall":
        hx, hy, hr = 0, -300, 56
        g.append(f'<ellipse cx="0" cy="-140" rx="64" ry="128" fill="{c}" {O6}/><ellipse cx="4" cy="-130" rx="38" ry="96" fill="{belly}"/>')
        g.append(f'<ellipse cx="-30" cy="-10" rx="50" ry="18" fill="{c}" {O6}/><ellipse cx="34" cy="-10" rx="50" ry="18" fill="{c}" {O6}/>')
        g.append(f'<ellipse cx="-44" cy="-210" rx="16" ry="40" transform="rotate(30 -44 -210)" fill="{c}" {O6}/><ellipse cx="44" cy="-210" rx="16" ry="40" transform="rotate(-30 44 -210)" fill="{c}" {O6}/>')
        g.append(part("wag", ear(hx - 24, hy - 44, -8, 80) + ear(hx + 24, hy - 44, 8, 80), "50% 100%"))
        g.append(f'<circle cx="{hx}" cy="{hy}" r="{hr}" fill="{c}" {O6}/>' + face(hx, hy, hr))
    else:  # run: side view, mid leap
        g.append(part("flap", f'<ellipse cx="-110" cy="-40" rx="60" ry="18" transform="rotate(25 -110 -40)" fill="{c}" {O6}/>', "100% 0%"))
        g.append(f'<circle cx="-120" cy="-110" r="22" fill="#fff" {O6}/>')
        g.append(f'<ellipse cx="0" cy="-100" rx="120" ry="56" transform="rotate(-8 0 -100)" fill="{c}" {O6}/><ellipse cx="20" cy="-80" rx="70" ry="26" fill="{belly}"/>')
        g.append(part("flapR", f'<ellipse cx="110" cy="-50" rx="50" ry="14" transform="rotate(-30 110 -50)" fill="{c}" {O6}/>', "0% 0%"))
        hx, hy, hr = 120, -150, 46
        g.append(part("wag", ear(hx - 30, hy - 20, -70, 64) + ear(hx - 20, hy - 30, -60, 64), "100% 100%"))
        g.append(f'<circle cx="{hx}" cy="{hy}" r="{hr}" fill="{c}" {O6}/>' + face(hx + 8, hy, hr))
    f = -1 if flip else 1
    return f'<g transform="translate({x} {y}) scale({s*f} {s})">' + "".join(g) + '</g>'

