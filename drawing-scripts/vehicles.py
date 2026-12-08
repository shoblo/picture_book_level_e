"""Vehicles for Picture books 2nd (Going Places, He Runs): plane, train, ferry, bus, family car,
bike and skateboard. All face right; wheels are in "spin" groups so they turn while reading.
heads(...) puts kids.py faces in windows."""
import math
from pb2 import K, part
from kids import kid

O = f'stroke="{K}" stroke-width="6"'

def wheel(cx, cy, r=30, hub="#d7dde3"):
    return part("spin", f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{K}"/><circle cx="{cx}" cy="{cy}" r="{r*.45:.0f}" fill="{hub}"/>'
                f'<path d="M{cx} {cy-r*.85:.0f} V{cy+r*.85:.0f} M{cx-r*.85:.0f} {cy} H{cx+r*.85:.0f}" stroke="{hub}" stroke-width="{max(3, r/7):.0f}"/>')

def head(p, skin, x, y, s, expr="happy"):
    return kid(p, skin, expr, x, y, s, body=False)

def plane(x, y, s=1, c="#ffffff", stripe="#2f9be1", faces=()):
    win = "".join(f'<circle cx="{wx}" cy="-30" r="16" fill="#cfeaff" {O}/>' for wx in range(-150, 130, 50))
    fc = "".join(head(p, sk, -150 + i * 50, -30, .13) for i, (p, sk) in enumerate(faces))
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-60 0 L-140 110 H-90 L40 10 Z" fill="#c9d1d9" {O}/>'
            f'<path d="M-200 -20 L-250 -120 H-200 L-150 -40 Z" fill="{stripe}" {O}/>'
            f'<path d="M-220 -40 Q-220 -70 -170 -70 H170 Q250 -66 270 -20 Q250 20 170 24 H-180 Q-220 20 -220 -40 Z" fill="{c}" {O}/>'
            f'<path d="M-214 0 H230" stroke="{stripe}" stroke-width="12"/>' + win + fc
            + f'<path d="M200 -56 Q240 -50 254 -30 H210 Z" fill="#cfeaff" {O}/>'
            f'<path d="M-40 4 L-110 -90 H-70 L40 -10 Z" fill="#dfe5ea" {O}/></g>')

def train(x, y, s=1, c="#ef4b3c", cars=2, faces=()):
    g = ""
    for i in range(cars):
        cx = -230 * (i + 1)
        g += (f'<rect x="{cx-100}" y="-170" width="210" height="140" rx="16" fill="{c}" {O}/>'
              + "".join(f'<rect x="{cx-80+k*70}" y="-150" width="50" height="50" rx="8" fill="#cfeaff" {O}/>' for k in range(3))
              + wheel(cx - 50, -20, 26) + wheel(cx + 60, -20, 26) + f'<path d="M{cx+110} -60 H{cx+130}" stroke="{K}" stroke-width="10"/>')
    fc = "".join(head(p, sk, -230 * (1 + i // 3) - 55 + (i % 3) * 70, -125, .15) for i, (p, sk) in enumerate(faces))
    eng = (f'<path d="M-100 -170 H120 Q220 -170 230 -60 V-30 H-100 Z" fill="{c}" {O}/>'
           f'<path d="M130 -150 Q190 -146 204 -90 H130 Z" fill="#cfeaff" {O}/><rect x="-70" y="-150" width="70" height="56" rx="8" fill="#cfeaff" {O}/>'
           f'<path d="M-100 -70 H230" stroke="#fff" stroke-width="12"/><circle cx="214" cy="-50" r="10" fill="#ffd23f" {O}/>'
           + wheel(-40, -20, 30) + wheel(150, -20, 30))
    return f'<g transform="translate({x} {y}) scale({s})">' + g + eng + fc + '</g>'

def ferry(x, y, s=1, faces=()):
    fc = "".join(head(p, sk, -110 + i * 80, -150, .2) for i, (p, sk) in enumerate(faces))
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<rect x="-20" y="-300" width="40" height="80" fill="#ffd23f" {O}/><rect x="-24" y="-310" width="48" height="16" fill="{K}"/>'
            f'<rect x="-160" y="-220" width="300" height="90" rx="12" fill="#fff" {O}/>'
            + "".join(f'<rect x="{wx}" y="-200" width="44" height="44" rx="8" fill="#cfeaff" {O}/>' for wx in (-140, -60, 20, 90)) + fc +
            f'<path d="M-240 -130 H250 L200 0 H-200 Z" fill="#3fbf7f" {O}/><path d="M-226 -96 H236" stroke="#fff" stroke-width="10"/>'
            + "".join(f'<circle cx="{px}" cy="-60" r="12" fill="#fff" {O}/>' for px in (-120, -40, 40, 120)) + '</g>')

def schoolbus(x, y, s=1, faces=()):
    win = "".join(f'<rect x="{wx}" y="-160" width="58" height="56" rx="8" fill="#cfeaff" {O}/>' for wx in (-180, -110, -40, 30))
    fc = "".join(head(p, sk, -151 + i * 70, -128, .18) for i, (p, sk) in enumerate(faces))
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-200 -180 H120 Q150 -180 160 -150 L180 -90 Q230 -86 230 -40 V-20 H-200 Z" fill="#ffc21a" {O}/>' + win + fc
            + f'<rect x="104" y="-160" width="52" height="130" rx="6" fill="#cfeaff" {O}/><path d="M-200 -80 H230" stroke="{K}" stroke-width="5"/>'
            f'<rect x="210" y="-60" width="18" height="16" rx="4" fill="#fff" {O}/>'
            + wheel(-120, -20, 34) + wheel(130, -20, 34) + '</g>')

def familycar(x, y, s=1, c="#2f9be1", faces=()):
    """faces: list of (p, skin, scale) shown in the windows"""
    fc = "".join(head(p, sk, fx, fy, fs) for (p, sk, fs), (fx, fy) in zip(faces, ((-50, -146), (-108, -140), (80, -146))))
    win = f'<path d="M-150 -112 L-100 -192 H0 V-112 Z M20 -112 V-192 H120 Q140 -192 150 -176 L186 -112 Z" fill="#cfeaff" stroke="{K}" stroke-width="5"/>'
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-250 -20 Q-252 -100 -170 -110 L-110 -200 Q-96 -220 -60 -220 H120 Q150 -220 166 -196 L210 -110 Q260 -104 262 -40 V-20 Q262 0 240 0 H-230 Q-252 0 -250 -20 Z" fill="{c}" {O}/>'
            + win + fc + win.replace('fill="#cfeaff"', 'fill="none"')
            + f'<rect x="230" y="-70" width="24" height="18" rx="5" fill="#ffd23f" stroke="{K}" stroke-width="4"/>'
            + wheel(-150, 0, 44) + wheel(160, 0, 44) + '</g>')

def bike(x, y, s=1, c="#ef4b3c", rider=None):
    """rider: (p, skin, shirt) — a kid sits on the bike"""
    def w(cx):
        return part("spin", f'<circle cx="{cx}" cy="0" r="56" fill="none" stroke="{K}" stroke-width="12"/>'
                    + "".join(f'<path d="M{cx} 0 L{cx+50*math.cos(a):.0f} {50*math.sin(a):.0f}" stroke="#9aa3ad" stroke-width="3"/>' for a in [i*.785 for i in range(8)]))
    fr = "M-100 0 L-10 0 L-40 -80 Z M-10 0 L80 -90 L-40 -80 M80 -90 L100 0"
    r = ""
    if rider:
        p, sk, shirt = rider
        r = (f'<path d="M-40 -96 L0 -20 L-10 0" fill="none" stroke="{K}" stroke-width="40"/><path d="M-40 -96 L0 -20 L-10 0" fill="none" stroke="#3f6fb5" stroke-width="28"/>'
             f'<path d="M-60 -200 Q-50 -140 -40 -96" fill="none" stroke="{K}" stroke-width="66"/><path d="M-60 -200 Q-50 -140 -40 -96" fill="none" stroke="{shirt}" stroke-width="54"/>'
             f'<path d="M-50 -180 Q20 -150 74 -124" fill="none" stroke="{K}" stroke-width="36"/><path d="M-50 -180 Q20 -150 74 -124" fill="none" stroke="{shirt}" stroke-width="24"/>'
             f'<circle cx="80" cy="-124" r="16" fill="{sk}" {O}/>' + head(p, sk, -56, -270, .55))
    return (f'<g transform="translate({x} {y}) scale({s})">' + w(-100) + w(100)
            + f'<path d="{fr}" fill="none" stroke="{K}" stroke-width="14"/><path d="{fr}" fill="none" stroke="{c}" stroke-width="7"/>'
            + f'<rect x="-72" y="-96" width="60" height="16" rx="8" fill="{K}"/><path d="M80 -90 L72 -124 L100 -130" fill="none" stroke="{K}" stroke-width="9"/>' + r + '</g>')

def skateboard(x, y, s=1, c="#7c4dff"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-130 -40 Q-150 -40 -150 -60 M130 -40 Q150 -40 150 -60" fill="none" stroke="{K}" stroke-width="6"/>'
            f'<rect x="-140" y="-56" width="280" height="24" rx="12" fill="{c}" {O}/>' + wheel(-90, -14, 16, "#ffd23f") + wheel(90, -14, 16, "#ffd23f") + '</g>')
