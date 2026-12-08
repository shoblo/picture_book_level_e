import os, sys, math
sys.path.insert(0, "/home/claude")
import make_bugs as B        # my ladybug ("lb") and other bug symbols
OUT = "/home/claude/site/books/little"
os.makedirs(OUT, exist_ok=True)
K = "#2b2118"
S = f'stroke="{K}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'

def eye(x, y, r=8):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{K}"/><circle cx="{x+2.5}" cy="{y-2.5}" r="{r*.35:.1f}" fill="#fff"/>'
def svg(bg, body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 600 600">\n{defs}\n'
            f'<rect width="600" height="600" rx="40" fill="{bg}"/>\n{body}\n</svg>\n')
SUN = '<circle cx="520" cy="80" r="40" fill="#ffd23f"/>'
CLOUD = lambda x, y: f'<g fill="#fff"><circle cx="{x}" cy="{y}" r="24"/><circle cx="{x+28}" cy="{y-10}" r="30"/><circle cx="{x+58}" cy="{y}" r="22"/></g>'
GRASS = '<path d="M0 470 q300 -40 600 0 v130 h-600 z" fill="#8bd46a"/>'
pages = {}

# cover: a little chick hatching from an egg
pages["cover"] = svg("#fff4d6", '<path d="M0 470 h600 v130 h-600 z" fill="#f2cf6b"/>'
  + "".join(f'<path d="M{x} 470 l-8 -16 M{x+10} 470 l6 -18" stroke="#d4ad4a" stroke-width="5" stroke-linecap="round"/>' for x in range(20, 600, 40))
  + f'<path d="M190 400 C190 520 410 520 410 400 L380 380 L350 405 L320 375 L290 405 L260 378 L230 405 Z" fill="#fff8ec" {S}/>'
  + f'<circle cx="300" cy="300" r="95" fill="#ffd23f" {S}/>'
  + f'<path d="M190 400 C190 520 410 520 410 400 L380 380 L350 405 L320 375 L290 405 L260 378 L230 405 Z" fill="#fff8ec" {S}/>'
  + eye(268, 285, 11) + eye(332, 285, 11)
  + f'<path d="M285 310 L315 310 L300 332 Z" fill="#ff9f1c" {S}/>'
  + '<circle cx="245" cy="320" r="12" fill="#ff8fa3" opacity=".5"/><circle cx="355" cy="320" r="12" fill="#ff8fa3" opacity=".5"/>'
  + f'<path d="M290 206 q-6 -24 8 -30 M302 206 q6 -26 22 -26" fill="none" stroke="{K}" stroke-width="6" stroke-linecap="round"/>'
  + f'<path d="M235 228 L255 206 L278 224 L300 200 L322 224 L345 206 L365 228 C355 170 245 170 235 228 Z" fill="#fff8ec" {S}/>')
# p3: a little house — red birdhouse on a branch, blue bird nearby
pages["p3"] = svg("#e6f4ff", SUN + CLOUD(40, 90)
  + f'<path d="M-10 470 C200 450 400 480 610 440" stroke="{K}" stroke-width="44" fill="none" stroke-linecap="round"/><path d="M-10 470 C200 450 400 480 610 440" stroke="#8b5a2b" stroke-width="30" fill="none" stroke-linecap="round"/>'
  + "".join(f'<path d="M{x} {y} q40 -30 70 0 q-35 25 -70 0z" fill="#3fae49" {S}/>' for x, y in [(60, 440), (470, 420), (520, 470)])
  + f'<rect x="290" y="300" width="20" height="160" fill="#8b5a2b" {S}/>'
  + f'<rect x="210" y="190" width="180" height="150" rx="10" fill="#ef3b2d" {S}/><path d="M190 200 L300 110 L410 200 Z" fill="#ffd23f" {S}/>'
  + f'<circle cx="300" cy="245" r="30" fill="#5a3a1e" {S}/><rect x="285" y="290" width="30" height="12" rx="6" fill="#8b5a2b" {S}/>'
  + f'<g transform="translate(450 250)"><path d="M-40 -6 l-26 -14 l6 24 z" fill="#2f9be1" {S}/><ellipse rx="42" ry="32" fill="#2f9be1" {S}/><circle cx="28" cy="-30" r="24" fill="#2f9be1" {S}/>'
  + f'<path d="M50 -34 l20 6 l-20 8 z" fill="#ffb627" {S}/><circle cx="34" cy="-36" r="5" fill="{K}"/><path d="M-20 -4 q20 -36 38 -4 q-18 12 -38 4z" fill="#fff" opacity=".45"/></g>')
# p4: a little dog — tiny puppy beside a big boot
pages["p4"] = svg("#fff1e6", '<rect x="0" y="470" width="600" height="130" fill="#d7b98c"/>'
  + f'<path d="M330 120 H470 V400 Q560 400 570 460 V500 H330 Z" fill="#2f9be1" {S}/><rect x="320" y="100" width="160" height="40" rx="12" fill="#1f6fb5" {S}/><path d="M330 480 H570" stroke="{K}" stroke-width="6"/>'
  + f'<g transform="translate(190 500)">'
    f'<path d="M-50 -40 q-30 -10 -24 -44" fill="none" stroke="{K}" stroke-width="18" stroke-linecap="round"/><path d="M-50 -40 q-30 -10 -24 -44" fill="none" stroke="#fff1d6" stroke-width="8" stroke-linecap="round"/>'
    f'<ellipse cx="0" cy="-40" rx="60" ry="42" fill="#fff1d6" {S}/><ellipse cx="-28" cy="-6" rx="18" ry="10" fill="#fff1d6" {S}/><ellipse cx="28" cy="-6" rx="18" ry="10" fill="#fff1d6" {S}/>'
    f'<path d="M-66 -132 C-100 -120 -96 -80 -74 -66 Z M66 -132 C100 -120 96 -80 74 -66 Z" fill="#c98a4f" {S}/>'
    f'<circle cx="0" cy="-110" r="62" fill="#fff1d6" {S}/><ellipse cx="22" cy="-122" rx="22" ry="20" fill="#e3b178"/>'
    + eye(-22, -118, 10) + eye(24, -118, 10) +
    f'<ellipse cx="0" cy="-94" rx="12" ry="9" fill="{K}"/><path d="M-12 -78 q12 10 24 0" fill="none" stroke="{K}" stroke-width="4" stroke-linecap="round"/>'
    f'<path d="M-40 -58 q40 18 80 0" fill="none" stroke="#ef3b2d" stroke-width="10" stroke-linecap="round"/></g>')
# p5: a little car — toy car on a rug with blocks
blocks = "".join(f'<g><rect x="{x}" y="{y}" width="70" height="70" rx="10" fill="{c}" {S}/><text x="{x+35}" y="{y+50}" text-anchor="middle" font-family="Verdana, Arial, sans-serif" font-weight="700" font-size="42" fill="#fff">{t}</text></g>'
                 for x, y, c, t in [(400, 330, "#3fae49", "A"), (470, 330, "#2f9be1", "B"), (435, 260, "#ef3b2d", "C")])
pages["p5"] = svg("#fff4e0", '<rect x="0" y="400" width="600" height="200" fill="#c9a36b"/>'
  + f'<ellipse cx="270" cy="480" rx="250" ry="80" fill="#7c4dff" {S}/><ellipse cx="270" cy="480" rx="200" ry="56" fill="none" stroke="#a98bff" stroke-width="8"/>'
  + blocks
  + f'<g transform="translate(220 470)"><path d="M-120 0 V-40 Q-120 -60 -100 -62 L-60 -66 L-30 -110 H50 L90 -66 L120 -60 Q140 -56 140 -30 V0 Z" fill="#ff9f1c" {S}/>'
    f'<path d="M-24 -102 L-48 -68 H6 V-102 Z M18 -102 V-68 H76 L52 -102 Z" fill="#cfeaff" {S}/>'
    f'<circle cx="-62" cy="2" r="28" fill="{K}"/><circle cx="-62" cy="2" r="12" fill="#d9dde3"/><circle cx="84" cy="2" r="28" fill="{K}"/><circle cx="84" cy="2" r="12" fill="#d9dde3"/>'
    f'<rect x="124" y="-48" width="16" height="14" rx="4" fill="#ffe58a" stroke="{K}" stroke-width="4"/></g>')
# p6: a little plane — paper plane gliding past
pages["p6"] = svg("#dff2ff", SUN + CLOUD(60, 120) + CLOUD(380, 420) + CLOUD(80, 470)
  + f'<g transform="rotate(-14 300 280)"><path d="M120 280 L500 200 L250 330 Z" fill="#ffffff" {S}/><path d="M250 330 L500 200 L280 380 Z" fill="#e3edf7" {S}/>'
    f'<path d="M250 330 L270 300 L500 200" fill="none" stroke="{K}" stroke-width="4"/></g>'
  + '<path d="M40 330 q40 -30 80 -20 M30 380 q50 -20 90 -10" fill="none" stroke="#2f9be1" stroke-width="6" stroke-linecap="round" stroke-dasharray="4 14"/>')
# p7: a little tree — a seedling with a snail beside it
pages["p7"] = svg("#e9f6ff", SUN + CLOUD(50, 90) + '<path d="M0 420 h600 v180 h-600 z" fill="#8b5e34"/><path d="M0 420 h600" stroke="#2b2118" stroke-width="6"/>'
  + f'<path d="M300 430 C300 380 296 330 300 290" fill="none" stroke="{K}" stroke-width="16" stroke-linecap="round"/><path d="M300 430 C300 380 296 330 300 290" fill="none" stroke="#3fae49" stroke-width="8" stroke-linecap="round"/>'
  + f'<path d="M300 300 C250 250 190 260 180 300 C230 320 270 320 300 300 Z" fill="#5bbd5e" {S}/><path d="M300 300 C350 250 410 260 420 300 C370 320 330 320 300 300 Z" fill="#3fae49" {S}/>'
  + f'<path d="M300 300 C290 250 300 210 320 190 C330 230 320 270 300 300 Z" fill="#8bd46a" {S}/>'
  + f'<g transform="translate(430 420)"><path d="M-40 0 H50 Q70 0 70 -16 Q70 -30 58 -30" fill="#c8d96b" {S}/><path d="M58 -30 l6 -24 M66 -30 l14 -20" stroke="{K}" stroke-width="5" stroke-linecap="round"/>'
    f'<circle cx="0" cy="-28" r="34" fill="#c98a4f" {S}/><path d="M0 -28 m-18 0 a18 18 0 1 1 18 18 a10 10 0 1 1 -8 -12" fill="none" stroke="{K}" stroke-width="5"/>'
    f'<circle cx="62" cy="-20" r="4" fill="{K}"/></g>'
  + '<g fill="#6b4422"><circle cx="120" cy="480" r="8"/><circle cx="200" cy="530" r="6"/><circle cx="480" cy="520" r="7"/></g>')
# p8: a little bug — ladybug on a big leaf
pages["p8"] = svg("#eaf7ff",
  f'<path d="M80 520 C120 300 320 140 540 120 C520 340 360 500 80 520 Z" fill="#5bbd5e" {S}/><path d="M80 520 C220 380 380 240 540 120" fill="none" stroke="#2f8a3b" stroke-width="8"/>'
  + '<path d="M200 420 l70 -10 M260 360 l70 0 M330 300 l60 6 M200 420 l-10 -60 M260 360 l-6 -70 M330 300 l-6 -60" stroke="#2f8a3b" stroke-width="5" stroke-linecap="round"/>'
  + f'<use href="#lb" xlink:href="#lb" transform="translate(330 330) rotate(40) scale(.85)"/>'
  + '<g fill="#5ec8ef" stroke="#2b2118" stroke-width="3"><path d="M150 200 q10 -20 20 0 a10 10 0 1 1 -20 0z"/><path d="M460 420 q8 -16 16 0 a8 8 0 1 1 -16 0z"/></g>', B.DEFS)
# p9: a little mouse — beside a big wedge of cheese
pages["p9"] = svg("#fff4e0", '<rect x="0" y="460" width="600" height="140" fill="#d7b98c"/>'
  + f'<path d="M300 480 L560 480 L560 300 Z" fill="#ffd23f" {S}/><path d="M300 480 L560 300 L580 316 L580 470 L560 480 Z" fill="#f2b92f" {S}/>'
  + '<g fill="#e0a800"><circle cx="470" cy="420" r="18"/><circle cx="520" cy="380" r="12"/><circle cx="410" cy="455" r="10"/><circle cx="535" cy="450" r="14"/></g>'
  + f'<g transform="translate(200 470)"><path d="M-60 -10 C-120 0 -150 -40 -130 -80" fill="none" stroke="{K}" stroke-width="12" stroke-linecap="round"/><path d="M-60 -10 C-120 0 -150 -40 -130 -80" fill="none" stroke="#ff9fb3" stroke-width="5" stroke-linecap="round"/>'
    f'<ellipse cx="0" cy="-40" rx="70" ry="45" fill="#b9c2cc" {S}/><ellipse cx="-24" cy="-2" rx="16" ry="8" fill="#ff9fb3" {S}/><ellipse cx="28" cy="-2" rx="16" ry="8" fill="#ff9fb3" {S}/>'
    f'<circle cx="38" cy="-118" r="30" fill="#b9c2cc" {S}/><circle cx="38" cy="-118" r="16" fill="#ff9fb3"/><circle cx="96" cy="-112" r="30" fill="#b9c2cc" {S}/><circle cx="96" cy="-112" r="16" fill="#ff9fb3"/>'
    f'<path d="M30 -80 C40 -120 110 -110 130 -60 C110 -40 50 -40 30 -80 Z" fill="#b9c2cc" {S}/>'
    + eye(80, -82, 8) + f'<circle cx="132" cy="-60" r="9" fill="#ff7d9f" stroke="{K}" stroke-width="3"/><path d="M120 -56 l30 -6 M120 -50 l30 6" stroke="{K}" stroke-width="3" stroke-linecap="round"/></g>')
# p10: a little baby — sitting with a rattle
pages["p10"] = svg("#fde8f1", '<rect x="0" y="470" width="600" height="130" fill="#f6c6d9"/>'
  + "".join(f'<path transform="translate({x} {y}) scale(.5)" d="M0 -14 L4 -4 L14 -4 L6 3 L9 13 L0 7 L-9 13 L-6 3 L-14 -4 L-4 -4 Z" fill="#ffd23f"/>' for x, y in [(80, 90), (520, 120), (470, 60), (120, 200), (500, 260)])
  + f'<ellipse cx="240" cy="480" rx="44" ry="26" fill="#f6c9a0" {S}/><ellipse cx="360" cy="480" rx="44" ry="26" fill="#f6c9a0" {S}/>'
  + f'<path d="M190 470 C180 360 230 330 300 330 C370 330 420 360 410 470 Z" fill="#7fc3ee" {S}/>'
  + '<circle cx="300" cy="420" r="10" fill="#fff"/><circle cx="300" cy="380" r="8" fill="#fff"/>'
  + f'<path d="M200 380 Q160 400 170 440" fill="none" stroke="{K}" stroke-width="34" stroke-linecap="round"/><path d="M200 380 Q160 400 170 440" fill="none" stroke="#f6c9a0" stroke-width="22" stroke-linecap="round"/>'
  + f'<path d="M400 380 Q440 360 450 320" fill="none" stroke="{K}" stroke-width="34" stroke-linecap="round"/><path d="M400 380 Q440 360 450 320" fill="none" stroke="#f6c9a0" stroke-width="22" stroke-linecap="round"/>'
  + f'<path d="M452 320 L470 230" stroke="{K}" stroke-width="10" stroke-linecap="round"/><circle cx="474" cy="210" r="30" fill="#ffd23f" {S}/><circle cx="474" cy="210" r="12" fill="#ef3b2d"/>'
  + f'<circle cx="300" cy="235" r="105" fill="#f6c9a0" {S}/><circle cx="198" cy="240" r="18" fill="#f6c9a0" {S}/><circle cx="402" cy="240" r="18" fill="#f6c9a0" {S}/>'
  + f'<path d="M280 132 q20 -30 40 -10 q-20 -4 -20 14" fill="none" stroke="#c0632d" stroke-width="8" stroke-linecap="round"/>'
  + eye(262, 235, 12) + eye(338, 235, 12)
  + f'<path d="M270 285 q30 26 60 0" fill="#ff8f9f" stroke="{K}" stroke-width="5" stroke-linejoin="round"/>'
  + '<circle cx="232" cy="275" r="16" fill="#ff8fa3" opacity=".5"/><circle cx="368" cy="275" r="16" fill="#ff8fa3" opacity=".5"/>')

for n, s in pages.items():
    open(f"{OUT}/{n}.svg", "w").write(s)
print("ok")
