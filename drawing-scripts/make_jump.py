import os, sys, math, random
sys.path.insert(0, "/home/claude")
import make_farm as F        # my dog, goat, cow
import make_letters as L     # my cartoon kid
OUT = "/home/claude/site/books/jump-over"
os.makedirs(OUT, exist_ok=True)
K = F.K
S = f'stroke="{K}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
random.seed(4)

def limb(d, c, w=22):
    return f'<path d="{d}" fill="none" stroke="{K}" stroke-width="{w+10}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
def eye(x, y, r=8):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{K}"/><circle cx="{x+2.5}" cy="{y-2.5}" r="{r*.35:.1f}" fill="#fff"/>'

def leaper(kind, x, y, s=1, rot=-12):
    """Side-view animal in mid-leap, facing right; (x, y) = body centre."""
    c = {"cat": "#ff9f43", "fox": "#f06a2a", "horse": "#a0522d", "deer": "#c08a55", "bunny": "#cfc6bd"}[kind]
    o = []
    # tail
    if kind == "cat":   o.append(limb("M-85 -10 C-130 -30 -140 -90 -110 -110", c, 16))
    if kind == "fox":   o.append(f'<path d="M-80 -10 C-150 -10 -190 -60 -170 -100 C-140 -70 -110 -50 -70 -30 Z" fill="{c}" {S}/><path d="M-170 -100 C-160 -80 -150 -72 -138 -68 L-160 -60 Z" fill="#fff" stroke="{K}" stroke-width="5"/>')
    if kind == "horse": o.append(f'<path d="M-95 -20 C-150 -10 -170 40 -150 80 C-130 40 -110 20 -90 10 Z" fill="#3b2414" {S}/>')
    if kind == "deer":  o.append(f'<path d="M-90 -20 l-26 -24 l10 30 z" fill="#fff" {S}/>')
    if kind == "bunny": o.append(f'<circle cx="-90" cy="-10" r="20" fill="#fff" {S}/>')
    long = kind in ("horse", "deer")
    lc = "#8a5530" if kind == "horse" else c
    # back legs stretched behind, front legs stretched ahead
    if kind == "bunny":
        o.append(limb("M-50 20 L-130 40", c, 26) + limb("M50 20 L110 50", c, 18))
    else:
        bl = "M-55 15 L-120 55 L-160 60" if long else "M-55 15 L-115 45"
        fl = "M55 15 L105 60 L150 62" if long else "M55 15 L110 45"
        o.append(limb(bl, lc, 18 if long else 20) + limb(fl, lc, 18 if long else 20))
        if kind == "horse":
            o.append(f'<path d="M-168 52 l18 0 l2 18 l-22 0 z M142 54 l18 0 l2 18 l-22 0 z" fill="{K}"/>')
        if kind == "fox":
            o.append(f'<circle cx="-118" cy="47" r="12" fill="{K}"/><circle cx="113" cy="47" r="12" fill="{K}"/>')
    body_rx = 105 if long else 90
    o.append(f'<ellipse cx="0" cy="0" rx="{body_rx}" ry="{44 if long else 42}" fill="{c}" {S}/>')
    if kind in ("fox", "deer"):
        o.append(f'<ellipse cx="55" cy="18" rx="40" ry="18" fill="#fff"/>')
    if kind == "cat":
        o.append('<path d="M-40 -38 q8 20 0 40 M-5 -42 q8 20 0 40 M30 -40 q8 20 0 40" fill="none" stroke="#d4701c" stroke-width="9" stroke-linecap="round"/>')
    # neck + head
    if long:
        o.append(f'<path d="M60 -30 L110 -100 L150 -80 L100 10 Z" fill="{c}" {S}/>')
        hx, hy = 140, -100
        if kind == "horse":
            o.append(f'<path d="M70 -40 C80 -80 100 -110 120 -126 C110 -90 95 -60 85 -30 Z" fill="#3b2414" {S}/>')
        o.append(f'<ellipse cx="{hx+20}" cy="{hy}" rx="52" ry="34" fill="{c}" transform="rotate(20 {hx+20} {hy})" {S}/>')
        o.append(f'<path d="M{hx-10} {hy-28} l-6 -34 l24 26 z" fill="{c}" {S}/>')
        if kind == "deer":
            o.append(f'<path d="M{hx} {hy-30} q-10 -50 -40 -60 M{hx-10} {hy-60} q-20 -4 -30 -24 M{hx+10} {hy-30} q10 -50 40 -56 M{hx+30} {hy-62} q10 -16 26 -20" fill="none" stroke="{K}" stroke-width="14" stroke-linecap="round"/>'
                     f'<path d="M{hx} {hy-30} q-10 -50 -40 -60 M{hx-10} {hy-60} q-20 -4 -30 -24 M{hx+10} {hy-30} q10 -50 40 -56 M{hx+30} {hy-62} q10 -16 26 -20" fill="none" stroke="#8b5a2b" stroke-width="6" stroke-linecap="round"/>')
        o.append(eye(hx + 12, hy - 10) + f'<ellipse cx="{hx+62}" cy="{hy+18}" rx="7" ry="5" fill="{K}"/>')
    else:
        hx, hy = 95, -40
        if kind == "bunny":
            o.append(f'<ellipse cx="{hx-20}" cy="{hy-80}" rx="16" ry="50" fill="{c}" transform="rotate(-30 {hx-20} {hy-40})" {S}/>'
                     f'<ellipse cx="{hx+4}" cy="{hy-84}" rx="16" ry="50" fill="{c}" transform="rotate(-10 {hx+4} {hy-40})" {S}/>'
                     f'<ellipse cx="{hx+4}" cy="{hy-84}" rx="7" ry="36" fill="#ffb3c7" transform="rotate(-10 {hx+4} {hy-40})"/>')
        else:
            o.append(f'<path d="M{hx-30} {hy-25} l-4 -46 l36 26 z M{hx+18} {hy-30} l14 -44 l20 40 z" fill="{c}" {S}/>')
        snout = f'<path d="M{hx+30} {hy-10} L{hx+78} {hy+6} L{hx+30} {hy+26} Z" fill="{c}" {S}/>' if kind == "fox" else ""
        o.append(snout + f'<circle cx="{hx}" cy="{hy}" r="44" fill="{c}" {S}/>')
        if kind == "fox":
            o.append(f'<path d="M{hx+8} {hy+8} q20 20 50 6 q-20 -6 -30 -20 z" fill="#fff"/><circle cx="{hx+76}" cy="{hy+6}" r="7" fill="{K}"/>')
        else:
            o.append(f'<ellipse cx="{hx+36}" cy="{hy+8}" rx="7" ry="5" fill="{"#ff8fae" if kind != "cat" else K}"/>')
        if kind == "cat":
            o.append(f'<path d="M{hx+30} {hy+14} h30 M{hx+30} {hy+20} l28 8" stroke="{K}" stroke-width="3" stroke-linecap="round"/>')
        o.append(eye(hx + 14, hy - 8))
    o.append(f'<path d="M{hx+20} {hy+20} q8 6 16 0" fill="none" stroke="{K}" stroke-width="4" stroke-linecap="round"/>')
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + "".join(o) + '</g>'

ARC = lambda d: f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="10" stroke-linecap="round" stroke-dasharray="2 18" opacity=".9"/>'
DEFS = "<defs>" + "".join(F.A.values()) + "</defs>"
def svg(bg, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 600 600">\n{DEFS}\n'
            f'<rect width="600" height="600" rx="40" fill="{bg}"/>\n{body}\n</svg>\n')
def use(i, x, y, s=1, rot=0):
    return f'<use href="#{i}" xlink:href="#{i}" transform="translate({x} {y}) rotate({rot}) scale({s})"/>'
GRASS = '<path d="M0 450 q300 -40 600 0 v150 h-600 z" fill="#8bd46a"/>'
SUN = '<circle cx="520" cy="80" r="40" fill="#ffd23f"/>'
CLOUD = lambda x, y: f'<g fill="#fff"><circle cx="{x}" cy="{y}" r="24"/><circle cx="{x+28}" cy="{y-10}" r="30"/><circle cx="{x+58}" cy="{y}" r="22"/></g>'

pages = {}
carrot = (f'<g transform="translate(300 480) rotate(-80)"><path d="M0 -26 L150 0 L0 26 Q-20 0 0 -26 Z" fill="#ff8a1c" {S}/>'
          '<path d="M40 -14 l8 10 M80 8 l8 -8 M110 -4 l8 6" stroke="#d96a0a" stroke-width="5" stroke-linecap="round"/>'
          f'<path d="M-10 0 l-50 -30 M-10 0 l-56 0 M-10 0 l-50 30" stroke="#3fae49" stroke-width="12" stroke-linecap="round"/></g>')
pages["cover"] = svg("#e6f6ff", SUN + CLOUD(50, 90) + GRASS + carrot + ARC("M110 470 Q200 150 330 200") + leaper("bunny", 330, 220, 1.1, 10))
yarn = (f'<circle cx="300" cy="470" r="70" fill="#ff5fa2" {S}/><path d="M240 440 q60 -30 120 10 M238 480 q70 -40 128 0 M256 520 q50 -30 96 -6 M300 400 q-30 70 0 140" fill="none" stroke="#c2417f" stroke-width="6"/>'
        f'<path d="M370 480 q60 20 90 80" fill="none" stroke="#ff5fa2" stroke-width="6"/>')
pages["p3"] = svg("#efe4ff", '<rect x="0" y="470" width="600" height="130" fill="#d7b98c"/>' + '<rect x="380" y="70" width="150" height="110" rx="8" fill="#fff4e0" stroke="#2b2118" stroke-width="6"/><circle cx="455" cy="125" r="28" fill="#ffd23f"/>'
  + yarn + ARC("M90 470 Q200 160 380 230") + leaper("cat", 310, 250, 1.15))
hurdle = (f'<rect x="170" y="400" width="18" height="120" rx="6" fill="#fff" {S}/><rect x="412" y="400" width="18" height="120" rx="6" fill="#fff" {S}/>'
          f'<rect x="150" y="410" width="300" height="24" rx="12" fill="#fff" {S}/>'
          + "".join(f'<rect x="{x}" y="413" width="30" height="18" fill="#ef3b2d"/>' for x in range(165, 440, 60)))
pages["p4"] = svg("#e6f6ff", SUN + CLOUD(60, 80) + GRASS + hurdle + ARC("M60 470 Q200 120 420 260") + use("dog", 280, 340, .95, -14))
fence = "".join(f'<rect x="{x}" y="380" width="22" height="140" rx="5" fill="#fff4e0" {S}/>' for x in (130, 290, 450)) + \
        f'<rect x="100" y="400" width="400" height="22" rx="8" fill="#ef3b2d" {S}/><rect x="100" y="450" width="400" height="22" rx="8" fill="#fff4e0" {S}/>'
pages["p5"] = svg("#e6f6ff", SUN + CLOUD(40, 100) + GRASS + fence + ARC("M50 470 Q180 130 400 230") + leaper("horse", 280, 270, 1.0, -14))
stream = (f'<path d="M0 470 C150 440 450 500 600 460 V560 C450 600 150 540 0 570 Z" fill="#5ec8ef" {S}/>'
          '<g fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".8"><path d="M80 520 q25 -12 50 0"/><path d="M380 510 q25 -12 50 0 t50 0"/></g>'
          '<g fill="#9aa3ad" stroke="#2b2118" stroke-width="4"><ellipse cx="200" cy="500" rx="26" ry="14"/><ellipse cx="420" cy="540" rx="22" ry="12"/></g>')
trees = "".join(f'<path d="M{x} 440 l40 -120 l40 120 z" fill="#2f8a3b" stroke="#2b2118" stroke-width="5" stroke-linejoin="round"/>' for x in (20, 470, 520))
pages["p6"] = svg("#e9f6ff", CLOUD(220, 70) + '<path d="M0 430 q300 -40 600 0 v170 h-600 z" fill="#8bd46a"/>' + trees + stream + ARC("M60 450 Q200 140 420 230") + leaper("fox", 290, 260, 1.05))
bush = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#3fae49" stroke="#2b2118" stroke-width="5"/>' for x, y, r in [(200, 480, 60), (300, 460, 72), (400, 480, 60), (250, 510, 50), (350, 510, 50)]) + \
       "".join(f'<circle cx="{x}" cy="{y}" r="10" fill="#ff8fc0" stroke="#2b2118" stroke-width="3"/>' for x, y in [(220, 460), (300, 420), (370, 470), (270, 500), (420, 500), (330, 480)])
pages["p7"] = svg("#e6f6ff", SUN + '<path d="M0 420 q200 -90 400 -20 t200 0 v200 h-600 z" fill="#a6d672"/>' + GRASS + bush + ARC("M60 470 Q180 120 410 200") + leaper("deer", 280, 260, .95, -14))
hay = (f'<rect x="180" y="420" width="240" height="110" rx="14" fill="#f2cf6b" {S}/><path d="M195 450 H405 M195 480 H405 M195 505 H405" stroke="#d4ad4a" stroke-width="5"/>'
       + "".join(f'<path d="M{x} 420 l-6 -12 M{x+8} 420 l4 -14" stroke="#d4ad4a" stroke-width="4" stroke-linecap="round"/>' for x in range(195, 410, 26)))
pages["p8"] = svg("#e6f6ff", SUN + CLOUD(60, 90) + GRASS + hay + ARC("M70 470 Q190 140 420 230") + use("goat", 270, 380, .95, -14))
girl = L.kid(300, 430, .95, shirt="#ff5fa2", pants="#2f9be1", pose="down", hairstyle="buns", hair="#3b2414", skin="#d9a066")
rope = f'<path d="M232 335 C180 470 220 520 300 520 C380 520 420 470 368 335" fill="none" stroke="#ef3b2d" stroke-width="7" stroke-linecap="round"/>'
pages["p9"] = svg("#e6f6ff", SUN + CLOUD(50, 100) + '<rect x="0" y="470" width="600" height="130" fill="#c9b28f"/>'
  + '<ellipse cx="300" cy="560" rx="70" ry="12" fill="#2b2118" opacity=".2"/>' + girl + rope
  + f'<rect x="220" y="325" width="22" height="34" rx="8" fill="#ffd23f" {S}/><rect x="358" y="325" width="22" height="34" rx="8" fill="#ffd23f" {S}/>')
stars = "".join(f'<path transform="translate({random.randint(30,570)} {random.randint(30,560)}) scale({random.uniform(.4,.8):.2f})" d="M0 -14 L4 -4 L14 -4 L6 3 L9 13 L0 7 L-9 13 L-6 3 L-14 -4 L-4 -4 Z" fill="#fff6b0"/>' for _ in range(22))
moon = f'<path d="M330 330 a120 120 0 1 0 60 200 a95 95 0 1 1 -60 -200 z" fill="#ffe58a" {S}/>'
pages["p10"] = svg("#2a2f66", stars + moon + ARC("M80 520 Q200 120 460 220") + use("cow", 270, 300, .62, -14))

for n, s in pages.items():
    open(f"{OUT}/{n}.svg", "w").write(s)
print("ok")
