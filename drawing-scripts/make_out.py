import os, math, sys
sys.path.insert(0, "/home/claude")
import make_jump as J
OUT = "/home/claude/site/books/out"
os.makedirs(OUT, exist_ok=True)
K = "#2b2118"
S = f'stroke="{K}" stroke-width="6"'

def svg(bg, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600">\n'
            f'<defs><clipPath id="card"><rect width="600" height="600" rx="40"/></clipPath></defs>\n'
            f'<g clip-path="url(#card)" stroke-linejoin="round" stroke-linecap="round">\n'
            f'<rect width="600" height="600" fill="{bg}"/>\n{body}\n</g>\n</svg>\n')

def bunny(x=420, y=230, s=.85, rot=-14, extra=""):
    return J.leaper("bunny", x, y, s, rot) + extra
def arc(x1, y1, x2, y2, h=120):
    mx = (x1 + x2) / 2
    return (f'<path d="M{x1} {y1} Q{mx} {min(y1, y2) - h} {x2} {y2}" fill="none" stroke="{K}" stroke-width="5" stroke-dasharray="4 16" opacity=".6"/>')
def drops(pts, c="#5ec8ef"):
    return "".join(f'<path transform="translate({x} {y}) rotate({r})" d="M0 -14 Q10 0 0 10 Q-10 0 0 -14 Z" fill="{c}" stroke="{K}" stroke-width="3"/>' for x, y, r in pts)
def cloud(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="#fff"><circle cx="-30" cy="0" r="24"/><circle cx="0" cy="-12" r="30"/>'
            '<circle cx="32" cy="0" r="24"/><rect x="-54" y="0" width="110" height="24" rx="12"/></g>')
GRASS = '<path d="M0 440 Q300 410 600 440 V600 H0 Z" fill="#8bd46a"/>'
SKY = "#d9f2ff"

pages = {}

# cover: out of a burrow
pages["cover"] = svg(SKY, cloud(110, 100) + cloud(480, 70, .8) + GRASS
  + f'<ellipse cx="190" cy="470" rx="90" ry="30" fill="#5a3a1e" {S}/><path d="M100 470 Q190 420 280 470" fill="#8bd46a" stroke="none"/>'
  + arc(190, 450, 380, 300, 90) + bunny(400, 260, .95, -18)
  + '<g fill="#ff5fa2"><circle cx="520" cy="500" r="10"/><circle cx="80" cy="540" r="9"/></g>')

# p3: out of the car
car = (f'<path d="M30 440 V360 Q34 330 70 326 L120 270 H250 L300 330 Q330 334 330 370 V440 Z" fill="#ffd23f" {S}/>'
       f'<path d="M132 282 H190 V330 H92 Z M204 282 H244 L284 330 H204 Z" fill="#cfeaff" {S}/>'
       f'<path d="M204 334 V430 L330 300 L300 280 Z" fill="#ffb627" {S}/>'
       + "".join(f'<circle cx="{x}" cy="444" r="36" fill="{K}"/><circle cx="{x}" cy="444" r="16" fill="#9aa3ad"/>' for x in (90, 270)))
pages["p3"] = svg(SKY, cloud(450, 90) + '<rect x="0" y="440" width="600" height="160" fill="#b9c3cc"/><path d="M0 520 H600" stroke="#fff" stroke-width="8" stroke-dasharray="40 30"/>'
  + car + arc(250, 320, 440, 250, 80) + bunny(450, 250))

# p4: out of the wagon
wagon = (f'<path d="M50 330 H300 L284 420 H66 Z" fill="#ef4b3c" {S}/><path d="M60 352 H290" stroke="#fff" stroke-width="5" opacity=".6"/>'
         + "".join(f'<circle cx="{x}" cy="440" r="30" fill="#2f9be1" {S}/><circle cx="{x}" cy="440" r="9" fill="#fff"/>' for x in (100, 250))
         + f'<path d="M300 400 L380 450" stroke="{K}" stroke-width="10"/><circle cx="384" cy="452" r="12" fill="#2b2118"/>')
pages["p4"] = svg("#fff1d6", GRASS + cloud(110, 90) + wagon + arc(220, 320, 430, 240, 90) + bunny(440, 240)
  + '<g fill="#ff9f1c" stroke="#2b2118" stroke-width="3"><path d="M150 120 q14 -14 28 0 q-14 14 -28 0z"/><path d="M520 450 q14 -14 28 0 q-14 14 -28 0z"/></g>')

# p5: out of the boat
pages["p5"] = svg(SKY, cloud(460, 80)
  + '<rect x="0" y="380" width="600" height="220" fill="#4aa8e0"/><path d="M0 410 q40 -14 80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0" fill="none" stroke="#bfe6ff" stroke-width="5"/>'
  + f'<path d="M20 360 H300 Q280 450 160 450 Q50 450 20 360 Z" fill="#c0563a" {S}/><path d="M34 384 H290" stroke="#ffd23f" stroke-width="8"/>'
  + f'<rect x="400" y="350" width="220" height="30" fill="#c98a4b" {S}/>' + "".join(f'<rect x="{x}" y="380" width="22" height="120" fill="#8a5a2b" {S}/>' for x in (420, 520))
  + arc(220, 340, 430, 260, 80) + bunny(430, 240) + drops([(330, 300, 20), (300, 270, -10)]))

# p6: out of the house
pages["p6"] = svg(SKY, cloud(470, 80) + GRASS
  + f'<rect x="30" y="230" width="270" height="230" fill="#f6b6c8" {S}/><path d="M10 240 L165 120 L320 240 Z" fill="#7c4dff" {S}/>'
  + f'<rect x="60" y="280" width="70" height="60" fill="#fff8d0" {S}/><path d="M95 280 V340 M60 310 H130" stroke="{K}" stroke-width="4"/>'
  + f'<rect x="170" y="320" width="80" height="140" fill="#3a2a20" {S}/><path d="M250 320 L300 300 V478 L250 460 Z" fill="#ffd23f" {S}/>'
  + '<path d="M210 460 Q260 520 300 600 H380 Q320 520 250 460 Z" fill="#e6d3b3"/>'
  + arc(220, 400, 440, 260, 60) + bunny(450, 260))

# p7: out of the water
pages["p7"] = svg("#e3f7e0", GRASS
  + f'<ellipse cx="180" cy="470" rx="190" ry="70" fill="#4aa8e0" {S}/><ellipse cx="180" cy="470" rx="120" ry="34" fill="none" stroke="#bfe6ff" stroke-width="5"/>'
  + f'<path d="M120 460 q30 -40 60 0 q30 -40 60 0" fill="none" stroke="#fff" stroke-width="7"/>'
  + drops([(150, 380, -20), (200, 360, 10), (250, 390, 30), (330, 300, 20), (360, 270, 10)])
  + arc(200, 440, 430, 260, 80) + bunny(440, 250) + cloud(110, 90))

# p8: out of the grass
blades = "".join(f'<path d="M{x} 470 Q{x+d} {300+h} {x+d*2} {220+h}" fill="none" stroke="{K}" stroke-width="20"/><path d="M{x} 470 Q{x+d} {300+h} {x+d*2} {220+h}" fill="none" stroke="{c}" stroke-width="10"/>'
                 for x, d, h, c in ((60, -10, 20, "#3f8f3a"), (100, 10, -10, "#4cb85c"), (140, -14, 30, "#6cc04a"), (180, 16, 0, "#3f8f3a"),
                                    (220, -8, 40, "#4cb85c"), (260, 18, 20, "#6cc04a"), (300, 6, 60, "#3f8f3a")))
pages["p8"] = svg("#fff8d6", '<circle cx="520" cy="80" r="40" fill="#ffd23f"/>' + GRASS + blades
  + arc(260, 300, 440, 250, 60) + bunny(450, 240)
  + f'<path transform="translate(330 170) rotate(30)" d="M0 0 q10 -20 20 0 q-10 20 -20 0z" fill="#6cc04a" {S}/>')

# p9: out of the mud (with mud splats on the bunny)
mud_spots = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#7a4f2a" opacity=".85"/>' for x, y, r in ((420, 250, 12), (456, 228, 9), (395, 272, 8), (480, 262, 10)))
pages["p9"] = svg("#e3f7e0", GRASS + cloud(470, 90)
  + f'<path d="M20 470 Q40 420 150 425 Q280 410 320 460 Q300 510 160 505 Q30 510 20 470 Z" fill="#7a4f2a" {S}/>'
  + '<g fill="#a0703f"><ellipse cx="100" cy="460" rx="30" ry="10"/><ellipse cx="230" cy="470" rx="40" ry="12"/></g>'
  + drops([(200, 380, -20), (260, 360, 10), (300, 400, 30), (150, 390, -30)], "#7a4f2a")
  + arc(220, 430, 430, 260, 80) + bunny(440, 250) + mud_spots)

# p10: out of the bathtub
tiles = "".join(f'<rect x="{x}" y="{y}" width="60" height="60" fill="none" stroke="#cfe3f2" stroke-width="4"/>' for x in range(0, 600, 60) for y in range(0, 420, 60))
bubbles = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#9cc9e6" stroke-width="3"/>' for x, y, r in ((60, 340, 26), (100, 320, 30), (150, 330, 24), (200, 316, 30), (250, 336, 22), (140, 280, 14), (230, 270, 12), (300, 230, 10)))
pages["p10"] = svg("#eaf6ff", tiles + '<rect x="0" y="470" width="600" height="130" fill="#ffe3a3"/>'
  + f'<path d="M10 350 H330 V420 Q330 480 270 480 H70 Q10 480 10 420 Z" fill="#fff" {S}/>' + bubbles
  + f'<rect x="40" y="480" width="26" height="40" rx="8" fill="#ffd23f" {S}/><rect x="270" y="480" width="26" height="40" rx="8" fill="#ffd23f" {S}/>'
  + drops([(360, 330, 20), (390, 300, 10), (500, 330, -20), (520, 200, 30), (380, 190, -10)])
  + arc(260, 340, 440, 250, 70) + bunny(450, 250))

for n, s in pages.items():
    open(f"{OUT}/{n}.svg", "w").write(s)
print("ok")
