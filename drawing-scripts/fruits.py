"""Cartoon fruit for Picture books 2nd (Fruit, Fruit Colors).
fruit(kind, x, y, s=1, face=True): kind is one of FRUITS; drawn around 0,0 at about 100px wide at s=1.
Faces blink (class blink); leaves can wag."""
import math
from pb2 import K, part

O = f'stroke="{K}" stroke-width="5"'

def leaf(x, y, rot=0, s=1, c="#5bbf4a"):
    return part("wag", f'<path transform="translate({x} {y}) rotate({rot}) scale({s})" d="M0 0 Q18 -26 46 -22 Q32 6 0 0 Z" fill="{c}" {O}/>', "0% 100%")

def face(y=0, s=1, mood="smile"):
    m = {"smile": f'<path d="M-12 8 Q0 20 12 8" fill="none" stroke="{K}" stroke-width="4"/>',
         "open":  f'<path d="M-12 6 Q0 26 12 6 Z" fill="#b3261e" stroke="{K}" stroke-width="3"/>'}[mood]
    return (f'<g transform="translate(0 {y}) scale({s})">'
            + part("blink", f'<circle cx="-16" cy="-6" r="6" fill="{K}"/><circle cx="16" cy="-6" r="6" fill="{K}"/><circle cx="-14" cy="-8" r="2.2" fill="#fff"/><circle cx="18" cy="-8" r="2.2" fill="#fff"/>')
            + '<ellipse cx="-28" cy="6" rx="7" ry="4.5" fill="#ff6f91" opacity=".6"/><ellipse cx="28" cy="6" rx="7" ry="4.5" fill="#ff6f91" opacity=".6"/>' + m + '</g>')

def shine(x, y, r=14):
    return f'<path d="M{x} {y} q{r*.4} {-r} {r*1.4} {-r*1.2}" fill="none" stroke="#fff" stroke-width="6" opacity=".7"/>'

def seeds(pts, c="#3b2414", r=3):
    return "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*1.5}" fill="{c}"/>' for x, y in pts)

def _apple(c, c2):
    return (f'<path d="M0 -36 Q-30 -56 -50 -30 Q-66 10 -40 40 Q-20 58 0 46 Q20 58 40 40 Q66 10 50 -30 Q30 -56 0 -36 Z" fill="{c}" {O}/>'
            f'<path d="M0 -36 q2 -20 8 -28" fill="none" stroke="#6b3e1e" stroke-width="7"/>' + leaf(6, -52, -20) + shine(-36, -6), 4)

def body(kind):
    """returns (svg, face_y) for a fruit centred at 0,0"""
    if kind == "apple":       return _apple("#e53935", "#b71c1c")
    if kind == "green apple": return _apple("#8bd34a", "#5aa02a")
    if kind == "yellow apple":return _apple("#ffd84a", "#e0b020")
    if kind == "cherry":
        return (f'<path d="M-26 0 Q-20 -60 12 -78 M26 6 Q20 -50 12 -78" fill="none" stroke="#3f8f3a" stroke-width="6"/>' + leaf(12, -78, -40, .9)
                + f'<circle cx="-28" cy="18" r="34" fill="#c2185b" {O}/><circle cx="28" cy="22" r="34" fill="#d81b60" {O}/>' + shine(-46, 8, 10) + shine(10, 12, 10), 22)
    if kind == "strawberry":
        return (f'<path d="M0 60 Q-56 20 -50 -16 Q-44 -40 0 -36 Q44 -40 50 -16 Q56 20 0 60 Z" fill="#ef3b4a" {O}/>'
                + seeds([(-26, -8), (0, -16), (26, -8), (-30, 16), (30, 16), (-12, 34), (12, 34), (0, 6)], "#ffe27a")
                + f'<path d="M-30 -38 L-14 -30 L-4 -50 L6 -32 L22 -46 L20 -30 L36 -32 Z" fill="#3fae49" {O}/>', -4)
    if kind == "raspberry":
        bumps = "".join(f'<circle cx="{x}" cy="{y}" r="15" fill="#f0477a" {O}/>' for x, y in ((-24, -10), (0, -16), (24, -10), (-30, 14), (0, 10), (30, 14), (-14, 34), (14, 34)))
        return (bumps + f'<path d="M-18 -26 L0 -40 L18 -26" fill="#3fae49" {O}/>', 6)
    if kind == "pear":
        return (f'<path d="M0 -60 Q-24 -60 -26 -24 Q-60 0 -52 34 Q-40 64 0 64 Q40 64 52 34 Q60 0 26 -24 Q24 -60 0 -60 Z" fill="#b8d94a" {O}/>'
                f'<path d="M0 -60 q4 -16 0 -26" fill="none" stroke="#6b3e1e" stroke-width="7"/>' + leaf(2, -78, -30) + shine(-34, 12), 20)
    if kind == "brown pear":
        return (f'<path d="M0 -60 Q-24 -60 -26 -24 Q-60 0 -52 34 Q-40 64 0 64 Q40 64 52 34 Q60 0 26 -24 Q24 -60 0 -60 Z" fill="#d9a05a" {O}/>'
                f'<path d="M0 -60 q4 -16 0 -26" fill="none" stroke="#6b3e1e" stroke-width="7"/>' + leaf(2, -78, -30) + shine(-34, 12), 20)
    if kind == "lime":
        return (f'<ellipse cx="0" cy="0" rx="48" ry="42" fill="#6cc04a" {O}/><path d="M44 -6 l12 4 l-12 6 Z" fill="#4a9a32" {O}/>' + shine(-30, -8), 4)
    if kind == "lemon":
        return (f'<path d="M-58 0 Q-50 -44 0 -46 Q50 -44 58 0 Q50 44 0 46 Q-50 44 -58 0 Z" fill="#ffe14d" {O}/><path d="M-58 0 l-10 0 M58 0 l10 0" stroke="{K}" stroke-width="8"/>' + shine(-34, -10), 4)
    if kind == "kiwi":
        return (f'<circle r="50" fill="#8a6a3a" {O}/><circle r="40" fill="#9ad35a"/><circle r="14" fill="#f4f7d8"/>'
                + "".join(f'<ellipse cx="{24*math.cos(a):.0f}" cy="{24*math.sin(a):.0f}" rx="2.5" ry="5" transform="rotate({math.degrees(a)+90:.0f} {24*math.cos(a):.0f} {24*math.sin(a):.0f})" fill="{K}"/>' for a in [i*math.pi/6 for i in range(12)]), 999)
    if kind.endswith("grapes"):
        c = {"grapes": "#8e44d8", "green grapes": "#a8dc5a", "purple grapes": "#7b3fc4"}[kind]
        g = "".join(f'<circle cx="{x}" cy="{y}" r="18" fill="{c}" {O}/>' for x, y in ((-36, -30), (-12, -34), (12, -34), (36, -30), (-24, -6), (0, -8), (24, -6), (-12, 18), (12, 18), (0, 42)))
        return (f'<path d="M0 -50 q0 -16 10 -26" fill="none" stroke="#6b3e1e" stroke-width="7"/>' + leaf(8, -66, -20) + g, 999)
    if kind == "watermelon":
        return (f'<path d="M-70 -20 A70 70 0 0 0 70 -20 Z" fill="#3fae49" {O}/><path d="M-60 -20 A60 60 0 0 0 60 -20 Z" fill="#ff5a6e"/>'
                + seeds([(-30, 0), (0, 10), (30, 0), (-14, 24), (14, 24)], K, 3) + f'<path d="M-70 -20 H70" stroke="{K}" stroke-width="5"/>', 999)
    if kind == "whole watermelon":
        stripes = "".join(f'<path d="M{x} -46 Q{x*1.3:.0f} 0 {x} 46" fill="none" stroke="#2e7d32" stroke-width="9"/>' for x in (-40, -14, 14, 40))
        return (f'<ellipse rx="64" ry="50" fill="#5bbf4a" {O}/>' + stripes + f'<ellipse rx="64" ry="50" fill="none" {O}/>', 6)
    if kind == "banana":
        return (f'<path d="M-60 -30 Q-50 50 50 40 Q70 36 64 26 Q-20 30 -40 -40 Z" fill="#ffd93b" {O}/><path d="M-40 -40 l-8 -14 l-12 6 l6 18" fill="#8a6a3a" {O}/><path d="M64 26 l8 -2" stroke="{K}" stroke-width="8"/>', 999)
    if kind == "pineapple":
        crown = "".join(f'<path d="M{dx*.4:.0f} -36 Q{dx-16} -80 {dx*1.5:.0f} -112 Q{dx+16} -74 {dx*.4+14:.0f} -36 Z" fill="#3fae49" {O}/>' for dx in (-30, -8, 14, 34))
        body_ = f'<ellipse cx="0" cy="16" rx="44" ry="58" fill="#ffc93c" {O}/>' + "".join(f'<path d="M-28 {y} L28 {y+32} M28 {y} L-28 {y+32}" stroke="#d99a1a" stroke-width="4"/>' for y in (-22, 2, 26))
        return (crown + body_ + f'<ellipse cx="0" cy="16" rx="44" ry="58" fill="none" {O}/>', 18)
    if kind == "starfruit":
        pts = " ".join(f'{(52 if i % 2 == 0 else 24)*math.cos(i*math.pi/5 - math.pi/2):.0f},{(52 if i % 2 == 0 else 24)*math.sin(i*math.pi/5 - math.pi/2):.0f}' for i in range(10))
        return (f'<polygon points="{pts}" fill="#ffe14d" {O}/><circle r="6" fill="#d9b81a"/>', 999)
    if kind == "orange":
        return (f'<circle r="52" fill="#ff9f1c" {O}/>' + "".join(f'<circle cx="{x}" cy="{y}" r="2.5" fill="#e07a00"/>' for x, y in ((-30, 20), (26, 26), (36, -10), (-10, 34), (-34, -14)))
                + f'<path d="M0 -52 q2 -10 0 -16" stroke="#6b3e1e" stroke-width="7"/>' + leaf(2, -64, -10) + shine(-32, -14), 4)
    if kind == "orange slice":
        segs = "".join(f'<path d="M0 0 L{40*math.cos(a):.1f} {40*math.sin(a):.1f} A40 40 0 0 1 {40*math.cos(a+math.pi/4):.1f} {40*math.sin(a+math.pi/4):.1f} Z" fill="#ffb347" stroke="#fff1d6" stroke-width="4"/>' for a in [i*math.pi/4 for i in range(8)])
        return (f'<circle r="52" fill="#ff9f1c" {O}/><circle r="42" fill="#fff1d6"/>' + segs, 999)
    if kind == "peach":
        return (f'<path d="M0 -40 Q-60 -50 -52 10 Q-44 54 0 52 Q44 54 52 10 Q60 -50 0 -40 Z" fill="#ffab76" {O}/><path d="M0 -40 Q-14 0 0 46" fill="none" stroke="#e8805a" stroke-width="5"/>'
                + leaf(4, -44, -30) + '<ellipse cx="24" cy="-6" rx="18" ry="22" fill="#ff7a6b" opacity=".45"/>', 10)
    if kind == "apricot":
        return (f'<ellipse rx="44" ry="40" fill="#ffb040" {O}/><path d="M0 -40 Q-10 0 0 40" fill="none" stroke="#e08a2a" stroke-width="4"/>' + leaf(2, -40, -20, .8), 8)
    if kind == "melon slice":
        return (f'<path d="M-70 -10 Q0 70 70 -10 Z" fill="#9ccf5a" {O}/><path d="M-60 -10 Q0 56 60 -10 Z" fill="#ffb066"/>'
                + seeds([(-20, 4), (0, 8), (20, 4)], "#fff1d6", 3) + f'<path d="M-70 -10 H70" stroke="{K}" stroke-width="5"/>', 999)
    if kind == "papaya":
        return (f'<path d="M-66 0 Q-50 -40 0 -36 Q50 -40 66 0 Q50 40 0 36 Q-50 40 -66 0 Z" fill="#ff8a3d" {O}/><path d="M-40 0 Q0 -18 40 0 Q0 18 -40 0 Z" fill="#c2410c"/>'
                + seeds([(-24, 0), (-10, -4), (4, 2), (18, -3), (28, 2)], K, 3), 999)
    if kind == "plum":
        return (f'<circle r="46" fill="#7e3fb0" {O}/><path d="M0 -46 Q-12 0 0 46" fill="none" stroke="#5a2a86" stroke-width="5"/>' + leaf(4, -46, -30, .8) + shine(-28, -10), 10)
    if kind == "fig":
        return (f'<path d="M0 -56 Q-14 -40 -36 -10 Q-56 30 -30 50 Q0 64 30 50 Q56 30 36 -10 Q14 -40 0 -56 Z" fill="#6a2e7a" {O}/><path d="M0 -56 v-12" stroke="#3f8f3a" stroke-width="7"/>' + shine(-26, 10), 18)
    if kind == "dragonfruit":
        scales = "".join(f'<path d="M{x} {y} q10 -14 26 -16 q-6 14 -26 16 Z" fill="#7ccf4a" {O}/>' for x, y in ((-50, -10), (30, -30), (-30, 30), (36, 20), (-6, -50)))
        return (f'<ellipse rx="56" ry="62" fill="#ff3d8b" {O}/>' + scales, 6)
    if kind == "grapefruit":
        segs = "".join(f'<path d="M0 0 L{40*math.cos(a):.1f} {40*math.sin(a):.1f} A40 40 0 0 1 {40*math.cos(a+math.pi/5):.1f} {40*math.sin(a+math.pi/5):.1f} Z" fill="#ff7f8f" stroke="#ffe6e0" stroke-width="4"/>' for a in [i*math.pi/5 for i in range(10)])
        return (f'<circle r="52" fill="#ffb35a" {O}/><circle r="44" fill="#ffe6e0"/>' + segs, 999)
    if kind == "guava":
        return (f'<circle r="52" fill="#8bd34a" {O}/><circle r="42" fill="#ff8fa3"/>' + seeds([(-14, -10), (10, -14), (16, 8), (-8, 14), (0, 0), (-20, 6)], "#fff1d6", 3), 999)
    if kind == "blueberry":
        return (f'<circle r="44" fill="#3f6fd8" {O}/><path d="M-10 -40 l10 8 l10 -8 l-4 12 h-12 Z" fill="#2a4a9a"/>' + shine(-26, -6), 8)
    if kind == "tomato":
        return (f'<ellipse cx="0" cy="6" rx="62" ry="52" fill="#f0402f" {O}/><path d="M-30 -36 L-10 -34 L0 -52 L10 -34 L30 -36 L16 -26 L0 -30 L-16 -26 Z" fill="#3fae49" {O}/><path d="M0 -50 v-12" stroke="#3f8f3a" stroke-width="7"/>' + shine(-40, 0), 12)
    if kind == "pomegranate":
        return (f'<circle cy="4" r="50" fill="#c62838" {O}/><path d="M-14 -44 L-18 -60 L-6 -52 L0 -64 L6 -52 L18 -60 L14 -44 Z" fill="#c62838" {O}/>' + shine(-30, -6), 8)
    if kind == "pumpkin":
        ribs = "".join(f'<ellipse cx="{x}" cy="6" rx="{rx}" ry="50" fill="#ff8a1f" {O}/>' for x, rx in ((-40, 34), (40, 34), (-16, 34), (16, 34)))
        return (ribs + f'<ellipse cx="0" cy="6" rx="26" ry="50" fill="#ff9f3a" {O}/>'
                f'<path d="M-4 -40 Q-2 -62 12 -70" fill="none" stroke="{K}" stroke-width="16"/><path d="M-4 -40 Q-2 -62 12 -70" fill="none" stroke="#6b8e23" stroke-width="8"/>' + leaf(6, -52, -10, .8), 12)
    raise ValueError(kind)

FRUITS = ["apple", "green apple", "yellow apple", "cherry", "strawberry", "raspberry", "pear", "brown pear", "lime", "lemon", "kiwi", "grapes",
          "green grapes", "purple grapes", "watermelon", "whole watermelon", "banana", "pineapple", "starfruit", "orange", "orange slice",
          "peach", "apricot", "melon slice", "papaya", "plum", "fig", "dragonfruit", "grapefruit", "guava", "blueberry", "tomato", "pomegranate", "pumpkin"]

def fruit(kind, x, y, s=1, face_on=True, rot=0, mood="smile"):
    b, fy = body(kind)
    f = face(fy, .9, mood) if (face_on and fy != 999) else ""
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}{f}</g>'

def bowl(x, y, s=1, c="#4fc3f7"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-170 0 Q-160 120 0 124 Q160 120 170 0 Z" fill="{c}" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-170 0 H170" stroke="{K}" stroke-width="6"/><path d="M-120 40 Q0 70 120 40" fill="none" stroke="#fff" stroke-width="8" opacity=".5"/></g>')
