import os, math
OUT = "/home/claude/site/books/on"
os.makedirs(OUT, exist_ok=True)
K = "#2b2118"
G, BELLY = "#6cc04a", "#dff3a8"

def svg(bg, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600">\n'
            f'<defs><clipPath id="card"><rect width="600" height="600" rx="40"/></clipPath></defs>\n'
            f'<g clip-path="url(#card)" stroke-linejoin="round" stroke-linecap="round">\n'
            f'<rect width="600" height="600" fill="{bg}"/>\n{body}\n</g>\n</svg>\n')

def limb(d, w=24):
    return (f'<path d="{d}" fill="none" stroke="{K}" stroke-width="{w+11}"/>'
            f'<path d="{d}" fill="none" stroke="{G}" stroke-width="{w}"/>')

def frog(x, y, s=1, arms="sit", skates=False, flip=False):
    """Frog sitting; (x, y) = seat/feet point."""
    A = {
        "sit":   [("M-44 -86 Q-70 -60 -58 -36", (-58, -34)), ("M44 -86 Q70 -60 58 -36", (58, -34))],
        "wave":  [("M-44 -86 Q-70 -60 -58 -36", (-58, -34)), ("M44 -90 Q100 -110 96 -170", (96, -176))],
        "up":    [("M-44 -90 Q-100 -110 -96 -170", (-96, -176)), ("M44 -90 Q100 -110 96 -170", (96, -176))],
        "hold":  [("M-44 -90 Q-80 -96 -80 -150", (-80, -156)), ("M44 -90 Q80 -96 80 -150", (80, -156))],
        "reach": [("M-30 -92 Q60 -60 160 -96", (162, -98)), ("M40 -92 Q120 -96 176 -112", (178, -114))],
    }[arms]
    o = f'stroke="{K}" stroke-width="6"'
    t = f"translate({x} {y}) scale({-s if flip else s} {s})"
    feet = ""
    for sx in (-1, 1):
        if skates:
            feet += (f'<path d="M{sx*62-30} -26 h52 q12 0 12 14 v14 h-64 z" fill="#ff5fa2" {o}/>'
                     f'<rect x="{sx*62-34}" y="0" width="72" height="10" rx="5" fill="#9aa3ad" {o}/>'
                     + "".join(f'<circle cx="{sx*62-24+i*22}" cy="18" r="10" fill="#ffd23f" {o}/>' for i in range(4)))
        else:
            feet += f'<ellipse cx="{sx*66}" cy="-6" rx="34" ry="11" fill="{G}" {o}/>'
    return (f'<g transform="{t}">'
            + feet
            + f'<ellipse cx="-46" cy="-34" rx="40" ry="30" fill="{G}" {o}/><ellipse cx="46" cy="-34" rx="40" ry="30" fill="{G}" {o}/>'
            + f'<ellipse cx="0" cy="-66" rx="56" ry="60" fill="{G}" {o}/>'
            + f'<ellipse cx="0" cy="-56" rx="38" ry="42" fill="{BELLY}"/>'
            + limb(A[0][0]) + f'<circle cx="{A[0][1][0]}" cy="{A[0][1][1]}" r="13" fill="{G}" {o}/>'
            + f'<ellipse cx="0" cy="-142" rx="72" ry="48" fill="{G}" {o}/>'
            + "".join(f'<circle cx="{sx*38}" cy="-184" r="27" fill="{G}" {o}/><circle cx="{sx*38}" cy="-186" r="18" fill="#fff"/>'
                      f'<circle cx="{sx*38+3}" cy="-184" r="9" fill="{K}"/><circle cx="{sx*38+6}" cy="-188" r="3" fill="#fff"/>' for sx in (-1, 1))
            + f'<path d="M-42 -134 Q0 -98 42 -134" fill="none" stroke="{K}" stroke-width="6"/>'
            + '<ellipse cx="-50" cy="-126" rx="11" ry="7" fill="#ff8fa3" opacity=".7"/><ellipse cx="50" cy="-126" rx="11" ry="7" fill="#ff8fa3" opacity=".7"/>'
            + f'<circle cx="-8" cy="-150" r="3" fill="{K}"/><circle cx="8" cy="-150" r="3" fill="{K}"/>'
            + limb(A[1][0]) + f'<circle cx="{A[1][1][0]}" cy="{A[1][1][1]}" r="13" fill="{G}" {o}/>'
            + '</g>')

def cloud(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="#fff"><circle cx="-30" cy="0" r="24"/><circle cx="0" cy="-12" r="30"/>'
            '<circle cx="32" cy="0" r="24"/><rect x="-54" y="0" width="110" height="24" rx="12"/></g>')
SUN = '<circle cx="520" cy="80" r="40" fill="#ffd23f"/>'
GRASS = '<path d="M0 500 Q300 470 600 500 V600 H0 Z" fill="#8bd46a"/>'
def motion(x, y, n=3, L=50, gap=22):
    return "".join(f'<path d="M{x} {y+i*gap} h{-L + i*10}" stroke="{K}" stroke-width="6"/>' for i in range(n))
def flower(x, y, c):
    return (f'<path d="M{x} {y} v40" stroke="#3f8f3a" stroke-width="6"/>'
            + "".join(f'<circle cx="{x+14*math.cos(a)}" cy="{y+14*math.sin(a)}" r="11" fill="{c}" stroke="{K}" stroke-width="3"/>' for a in [i*1.2566 for i in range(5)])
            + f'<circle cx="{x}" cy="{y}" r="9" fill="#ffd23f" stroke="{K}" stroke-width="3"/>')

pages = {}

# cover: frog on a toadstool
pages["cover"] = svg("#d9f2ff", cloud(120, 110) + cloud(470, 170, .8) + GRASS
  + f'<path d="M250 560 Q240 470 262 400 H338 Q360 470 350 560 Z" fill="#fff4dc" stroke="{K}" stroke-width="6"/>'
  + f'<path d="M120 410 Q120 290 300 280 Q480 290 480 410 Q300 440 120 410 Z" fill="#ef4b3c" stroke="{K}" stroke-width="6"/>'
  + '<g fill="#fff"><circle cx="190" cy="370" r="18"/><circle cx="410" cy="372" r="16"/><circle cx="250" cy="320" r="12"/><circle cx="360" cy="318" r="14"/></g>'
  + frog(300, 300, .9, "wave") + flower(90, 500, "#ff5fa2") + flower(520, 510, "#7c4dff"))

# p3: on the house
pages["p3"] = svg("#d9f2ff", cloud(110, 90) + SUN + GRASS
  + f'<rect x="140" y="300" width="320" height="240" fill="#7cc6ee" stroke="{K}" stroke-width="6"/>'
  + f'<path d="M100 310 L230 220 H370 L500 310 Z" fill="#c0563a" stroke="{K}" stroke-width="6"/>'
  + f'<rect x="270" y="420" width="70" height="120" rx="6" fill="#ffd23f" stroke="{K}" stroke-width="6"/><circle cx="326" cy="482" r="6" fill="{K}"/>'
  + f'<rect x="170" y="350" width="70" height="60" fill="#fff8d0" stroke="{K}" stroke-width="6"/><path d="M205 350 V410 M170 380 H240" stroke="{K}" stroke-width="4"/>'
  + f'<rect x="370" y="350" width="70" height="60" fill="#fff8d0" stroke="{K}" stroke-width="6"/><path d="M405 350 V410 M370 380 H440" stroke="{K}" stroke-width="4"/>'
  + frog(300, 226, .75, "up"))

# p4: on the bike
wheel = lambda cx: (f'<circle cx="{cx}" cy="470" r="78" fill="none" stroke="{K}" stroke-width="14"/>'
                    f'<circle cx="{cx}" cy="470" r="78" fill="none" stroke="#3b3b3b" stroke-width="6"/>'
                    + "".join(f'<path d="M{cx} 470 L{cx+70*math.cos(a):.0f} {470+70*math.sin(a):.0f}" stroke="#9aa3ad" stroke-width="3"/>' for a in [i*.785 for i in range(8)])
                    + f'<circle cx="{cx}" cy="470" r="10" fill="#9aa3ad" stroke="{K}" stroke-width="4"/>')
pages["p4"] = svg("#fff1d6", '<rect x="0" y="548" width="600" height="60" fill="#c9b18a"/>' + cloud(120, 100, .9)
  + wheel(160) + wheel(440)
  + f'<path d="M160 470 L280 470 L240 340 Z M280 470 L410 330 L240 340 M410 330 L440 470" fill="none" stroke="{K}" stroke-width="16"/>'
  + f'<path d="M160 470 L280 470 L240 340 Z M280 470 L410 330 L240 340 M410 330 L440 470" fill="none" stroke="#2f9be1" stroke-width="8"/>'
  + f'<path d="M410 330 L392 272 L362 266" fill="none" stroke="{K}" stroke-width="10"/>'
  + f'<rect x="200" y="322" width="80" height="22" rx="10" fill="{K}"/>'
  + frog(240, 326, .7, "reach") + motion(70, 330) + motion(60, 420))

# p5: on the swing
pages["p5"] = svg("#e3f7e0", GRASS
  + f'<path d="M-10 70 Q300 40 610 80 L610 110 Q300 76 -10 104 Z" fill="#a86b3c" stroke="{K}" stroke-width="6"/>'
  + '<g fill="#4cb85c"><circle cx="60" cy="40" r="60"/><circle cx="540" cy="40" r="60"/><circle cx="300" cy="10" r="50"/></g>'
  + f'<path d="M220 86 V400 M380 86 V400" stroke="{K}" stroke-width="10"/><path d="M220 86 V400 M380 86 V400" stroke="#f1d38a" stroke-width="4"/>'
  + f'<rect x="180" y="396" width="240" height="26" rx="10" fill="#ef4b3c" stroke="{K}" stroke-width="6"/>'
  + frog(300, 400, .95, "hold") + flower(80, 520, "#ff9f1c") + flower(520, 530, "#ff5fa2"))

# p6: on the bed
pages["p6"] = svg("#efe6ff",
  f'<rect x="420" y="70" width="110" height="90" fill="#fff" stroke="{K}" stroke-width="6"/><circle cx="475" cy="112" r="22" fill="#ffd23f"/>'
  + '<rect x="0" y="500" width="600" height="100" fill="#c9a77c"/>'
  + f'<rect x="60" y="260" width="40" height="290" rx="14" fill="#8a5a2b" stroke="{K}" stroke-width="6"/>'
  + f'<rect x="510" y="360" width="34" height="190" rx="12" fill="#8a5a2b" stroke="{K}" stroke-width="6"/>'
  + f'<rect x="90" y="380" width="440" height="110" rx="20" fill="#fff" stroke="{K}" stroke-width="6"/>'
  + f'<path d="M220 380 H530 V476 Q530 500 506 500 H220 Z" fill="#2f9be1" stroke="{K}" stroke-width="6"/>'
  + '<g fill="#fff" opacity=".7">' + "".join(f'<circle cx="{x}" cy="{y}" r="8"/>' for x in range(260, 520, 50) for y in (415, 460)) + '</g>'
  + f'<ellipse cx="160" cy="360" rx="62" ry="36" fill="#ffc2d4" stroke="{K}" stroke-width="6"/>'
  + frog(360, 382, .85, "up") + f'<path d="M250 300 q-14 14 0 28 M470 300 q14 14 0 28" fill="none" stroke="{K}" stroke-width="6"/>')

# p7: on the airplane
pages["p7"] = svg("#cfeaff", cloud(110, 120) + cloud(480, 500, 1.1) + cloud(100, 520, .8)
  + f'<path d="M150 400 L80 300 L130 300 L220 380 Z" fill="#ffd23f" stroke="{K}" stroke-width="6"/>'
  + f'<ellipse cx="300" cy="400" rx="210" ry="56" fill="#ef4b3c" stroke="{K}" stroke-width="6"/>'
  + f'<path d="M260 410 L360 500 L410 500 L350 410 Z" fill="#ffd23f" stroke="{K}" stroke-width="6"/>'
  + "".join(f'<circle cx="{x}" cy="392" r="14" fill="#cfeaff" stroke="{K}" stroke-width="5"/>' for x in (380, 420, 460))
  + f'<rect x="508" y="380" width="22" height="40" rx="8" fill="#9aa3ad" stroke="{K}" stroke-width="5"/>'
  + f'<ellipse cx="536" cy="400" rx="12" ry="70" fill="#5b5b5b" stroke="{K}" stroke-width="5" opacity=".85"/>'
  + frog(270, 350, .75, "wave") + motion(60, 380, 3, 40))

# p8: on the fence
pick = "".join(f'<path d="M{x} 560 V360 L{x+30} 330 L{x+60} 360 V560 Z" fill="#fff8e6" stroke="{K}" stroke-width="6"/>' for x in range(-20, 620, 76))
pages["p8"] = svg("#d9f2ff", SUN + cloud(130, 110) + '<rect x="0" y="480" width="600" height="120" fill="#8bd46a"/>'
  + pick + f'<rect x="-10" y="390" width="620" height="26" fill="#f1d38a" stroke="{K}" stroke-width="6"/>'
  + f'<rect x="-10" y="490" width="620" height="26" fill="#f1d38a" stroke="{K}" stroke-width="6"/>'
  + f'<rect x="150" y="318" width="300" height="24" rx="10" fill="#f1d38a" stroke="{K}" stroke-width="6"/>'
  + frog(300, 322, .9, "up") + flower(60, 540, "#ef4b3c") + flower(540, 545, "#7c4dff"))

# p9: on the table
cup = (f'<path d="M400 380 L392 320 H468 L460 380 Z" fill="#ffc2d4" stroke="{K}" stroke-width="6"/>'
       f'<path d="M386 322 Q430 260 474 322 Z" fill="#fff" stroke="{K}" stroke-width="6"/><circle cx="430" cy="282" r="12" fill="#ef4b3c" stroke="{K}" stroke-width="4"/>')
pages["p9"] = svg("#fff3d6", '<rect x="0" y="500" width="600" height="100" fill="#e6c79a"/>'
  + f'<rect x="120" y="390" width="22" height="170" fill="#a86b3c" stroke="{K}" stroke-width="6"/><rect x="458" y="390" width="22" height="170" fill="#a86b3c" stroke="{K}" stroke-width="6"/>'
  + f'<rect x="80" y="376" width="440" height="30" rx="8" fill="#c98a4b" stroke="{K}" stroke-width="6"/>'
  + f'<path d="M120 380 H480 L460 450 L420 430 L380 450 L340 430 L300 450 L260 430 L220 450 L180 430 L140 450 Z" fill="#fff" stroke="{K}" stroke-width="5"/>'
  + '<g fill="#ef4b3c" opacity=".7">' + "".join(f'<rect x="{x}" y="384" width="20" height="20"/>' for x in range(130, 470, 40)) + '</g>'
  + cup + frog(240, 382, .9, "wave"))

# p10: on the skates
pages["p10"] = svg("#fff0f6", '<path d="M0 470 H600 V600 H0 Z" fill="#c9d3dd"/><path d="M0 470 H600" stroke="#2b2118" stroke-width="6"/>'
  + cloud(460, 110, .9) + frog(300, 440, 1, "up", skates=True) + motion(150, 330, 4, 70, 30))

for n, s in pages.items():
    open(f"{OUT}/{n}.svg", "w").write(s)
print("ok")
