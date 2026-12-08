import os, math, sys
sys.path.insert(0, "/home/claude")
import make_ball as B
import make_pets as P
OUT = "/home/claude/site/books/spring"
os.makedirs(OUT, exist_ok=True)
K = "#2b2118"
S = f'stroke="{K}" stroke-width="6"'
SKY = "#cfeaff"

def svg(bg, body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600">\n'
            f'<defs><clipPath id="card"><rect width="600" height="600" rx="40"/></clipPath>{defs}</defs>\n'
            f'<g clip-path="url(#card)" stroke-linejoin="round" stroke-linecap="round">\n'
            f'<rect width="600" height="600" fill="{bg}"/>\n{body}\n</g>\n</svg>\n')
GRASS = '<path d="M0 450 Q300 420 600 450 V600 H0 Z" fill="#8bd46a"/>'
def cloud(x, y, s=1, c="#fff"):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="{c}"><circle cx="-30" cy="0" r="24"/><circle cx="0" cy="-12" r="30"/>'
            '<circle cx="32" cy="0" r="24"/><rect x="-54" y="0" width="110" height="24" rx="12"/></g>')
def sun(x, y, r=40):
    rays = "".join(f'<path d="M{x+(r+10)*math.cos(a):.0f} {y+(r+10)*math.sin(a):.0f} L{x+(r+28)*math.cos(a):.0f} {y+(r+28)*math.sin(a):.0f}" stroke="#ffb627" stroke-width="7"/>' for a in [i*math.pi/4 for i in range(8)])
    return rays + f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffd23f" stroke="{K}" stroke-width="5"/>'
def tulip(x, y, h, c, lean=0):
    tx = x + lean
    return (f'<path d="M{x} {y} Q{x} {y-h/2} {tx} {y-h}" fill="none" stroke="#3f8f3a" stroke-width="10"/>'
            f'<path d="M{x} {y} Q{x-50} {y-h*.4} {x-30} {y-h*.6} Q{x-10} {y-h*.3} {x} {y}" fill="#6cc04a" stroke="{K}" stroke-width="4"/>'
            f'<path d="M{tx-34} {y-h-50} L{tx-20} {y-h-20} L{tx} {y-h-56} L{tx+20} {y-h-20} L{tx+34} {y-h-50} Q{tx+40} {y-h+10} {tx} {y-h+8} Q{tx-40} {y-h+10} {tx-34} {y-h-50} Z" fill="{c}" {S}/>')
def daisy(x, y, s=1, c="#fff"):
    pet = "".join(f'<ellipse cx="{x+22*s*math.cos(a):.0f}" cy="{y+22*s*math.sin(a):.0f}" rx="{14*s:.0f}" ry="{8*s:.0f}" transform="rotate({math.degrees(a):.0f} {x+22*s*math.cos(a):.0f} {y+22*s*math.sin(a):.0f})" fill="{c}" stroke="{K}" stroke-width="3"/>' for a in [i*math.pi/4 for i in range(8)])
    return pet + f'<circle cx="{x}" cy="{y}" r="{12*s:.0f}" fill="#ffd23f" stroke="{K}" stroke-width="3"/>'
def butterfly(x, y, s=1, c="#ff9f1c"):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="-18" cy="-12" rx="18" ry="22" fill="{c}" {S}/><ellipse cx="18" cy="-12" rx="18" ry="22" fill="{c}" {S}/>'
            f'<ellipse cx="-14" cy="16" rx="12" ry="14" fill="{c}" {S}/><ellipse cx="14" cy="16" rx="12" ry="14" fill="{c}" {S}/>'
            f'<rect x="-5" y="-26" width="10" height="52" rx="5" fill="{K}"/><path d="M-3 -26 q-8 -14 -16 -14 M3 -26 q8 -14 16 -14" fill="none" stroke="{K}" stroke-width="3"/></g>')

pages = {}
pages["cover"] = svg(SKY, sun(500, 100) + cloud(120, 90) + GRASS
  + tulip(180, 540, 200, "#ef4b3c", -10) + tulip(300, 540, 260, "#ff5fa2") + tulip(420, 540, 210, "#7c4dff", 10)
  + daisy(100, 480, 1.1) + daisy(520, 490, 1.1) + butterfly(440, 210, 1.1))
pages["p3"] = svg(SKY, cloud(120, 90) + cloud(480, 130, .8) + GRASS + B.shadow(300, 520, 140) + B.soccer(300, 380, 150, "sb")
  + daisy(90, 520) + daisy(520, 540, .8), B.clip("sb", 300, 380, 150))
def bike(ox, oy, s, c):
    w = lambda cx: (f'<circle cx="{cx}" cy="0" r="56" fill="none" stroke="{K}" stroke-width="12"/>'
                    + "".join(f'<path d="M{cx} 0 L{cx+50*math.cos(a):.0f} {50*math.sin(a):.0f}" stroke="#9aa3ad" stroke-width="3"/>' for a in [i*.785 for i in range(8)]))
    fr = "M-100 0 L-10 0 L-40 -80 Z M-10 0 L80 -90 L-40 -80 M80 -90 L100 0"
    return (f'<g transform="translate({ox} {oy}) scale({s})">' + w(-100) + w(100)
            + f'<path d="{fr}" fill="none" stroke="{K}" stroke-width="14"/><path d="{fr}" fill="none" stroke="{c}" stroke-width="7"/>'
            + f'<rect x="-72" y="-96" width="60" height="16" rx="8" fill="{K}"/><path d="M80 -90 L72 -124 L100 -130" fill="none" stroke="{K}" stroke-width="9"/></g>')
pages["p4"] = svg(SKY, cloud(130, 90) + sun(510, 90, 34) + GRASS + bike(330, 330, .9, "#ef4b3c") + bike(250, 500, 1.15, "#2f9be1"))
branch = f'<path d="M-20 200 Q300 150 640 240" fill="none" stroke="#7a4f2a" stroke-width="22"/><path d="M-20 420 Q300 380 640 470" fill="none" stroke="#7a4f2a" stroke-width="22"/>'
leaves = "".join(f'<ellipse cx="{x}" cy="{y}" rx="26" ry="14" transform="rotate({r} {x} {y})" fill="#8fd16a" stroke="{K}" stroke-width="3"/>' for x, y, r in ((60, 180, -30), (540, 210, 20), (80, 400, 30), (560, 440, -20), (300, 160, 10)))
pages["p5"] = svg(SKY, branch + leaves + P.bird(160, 110, .62) + P.bird(420, 140, .62) + P.bird(300, 330, .62))
pages["p6"] = svg(SKY, GRASS + tulip(110, 600, 300, "#ef4b3c", -10) + tulip(230, 600, 360, "#ff9f1c") + tulip(360, 600, 320, "#7c4dff", 10) + tulip(480, 600, 280, "#ff5fa2", 6)
  + daisy(170, 520, 1.3) + daisy(420, 530, 1.3) + daisy(300, 470, 1))
drops = "".join(f'<path d="M{x} {y} q8 14 0 22 q-8 -8 0 -22 Z" fill="#5ec8ef" stroke="{K}" stroke-width="3"/>' for x in range(110, 520, 50) for y in ((240 + (x*7) % 90), (340 + (x*13) % 80)))
pages["p7"] = svg("#c9d6e3", '<path d="M0 470 Q300 440 600 470 V600 H0 Z" fill="#6cc04a"/>'
  + cloud(300, 140, 3.2, "#9aa3ad") + cloud(140, 110, 1.6, "#b8c2cc") + drops
  + '<ellipse cx="300" cy="520" rx="140" ry="26" fill="#5ec8ef" stroke="#2b2118" stroke-width="5"/><ellipse cx="300" cy="520" rx="70" ry="10" fill="none" stroke="#fff" stroke-width="4"/>')
cols = ["#ef4b3c", "#ff9f1c", "#ffd23f", "#3fae49", "#2f9be1", "#7c4dff"]
rainbow = "".join(f'<path d="M{60+i*28} 520 A{240-i*28} {260-i*28} 0 0 1 {540-i*28} 520" fill="none" stroke="{c}" stroke-width="30"/>' for i, c in enumerate(cols))
pages["p8"] = svg(SKY, sun(80, 80, 30) + rainbow + GRASS + cloud(80, 470, 1.4) + cloud(520, 470, 1.4))
pages["p9"] = svg("#e3f7e0", '<path d="M0 450 Q300 420 600 450 V600 H0 Z" fill="#8bd46a"/>' + sun(510, 90, 34)
  + P.critter(300, 540, 1.1, "bunny") + daisy(90, 520) + daisy(510, 530) + butterfly(130, 160, .9, "#ff5fa2"))
pages["p10"] = svg(SKY, sun(480, 110, 50) + cloud(150, 100) + GRASS
  + tulip(110, 600, 200, "#ef4b3c") + tulip(200, 600, 240, "#ff5fa2") + tulip(480, 600, 220, "#7c4dff")
  + P.bird(330, 250, .6) + butterfly(150, 260, .9) + butterfly(470, 330, .8, "#ff5fa2") + daisy(330, 520, 1.2))

for n, s in pages.items():
    open(f"{OUT}/{n}.svg", "w").write(s)
print("ok")
