import os, math, sys
sys.path.insert(0, "/home/claude")
import make_jump as J
OUT = "/home/claude/site/books/over"
os.makedirs(OUT, exist_ok=True)
K = "#2b2118"
S = f'stroke="{K}" stroke-width="6"'

def svg(bg, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600">\n'
            f'<defs><clipPath id="card"><rect width="600" height="600" rx="40"/></clipPath></defs>\n'
            f'<g clip-path="url(#card)" stroke-linejoin="round" stroke-linecap="round">\n'
            f'<rect width="600" height="600" fill="{bg}"/>\n{body}\n</g>\n</svg>\n')

def cloud(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="#fff"><circle cx="-30" cy="0" r="24"/><circle cx="0" cy="-12" r="30"/>'
            '<circle cx="32" cy="0" r="24"/><rect x="-54" y="0" width="110" height="24" rx="12"/></g>')
def flower(x, y, c):
    return (f'<path d="M{x} {y} v36" stroke="#3f8f3a" stroke-width="6"/>'
            + "".join(f'<circle cx="{x+13*math.cos(a):.1f}" cy="{y+13*math.sin(a):.1f}" r="10" fill="{c}" stroke="{K}" stroke-width="3"/>' for a in [i*1.2566 for i in range(5)])
            + f'<circle cx="{x}" cy="{y}" r="8" fill="#ffd23f" stroke="{K}" stroke-width="3"/>')
GRASS = '<path d="M0 450 Q300 420 600 450 V600 H0 Z" fill="#8bd46a"/>'
ARC = f'<path d="M70 470 Q300 -20 530 470" fill="none" stroke="{K}" stroke-width="5" stroke-dasharray="4 16" opacity=".5"/>'
def fox(x=300, y=200, s=.95, rot=-4):
    return J.leaper("fox", x, y, s, rot)
def scene(bg, thing, extra=""):
    return svg(bg, cloud(110, 80) + cloud(480, 110, .8) + GRASS + extra + thing + ARC + fox())

pages = {}
pages["cover"] = scene("#d9f2ff",
  f'<path d="M190 470 Q200 380 300 372 Q400 380 410 470 Z" fill="#9aa3ad" {S}/><path d="M240 420 q30 -20 60 -6" fill="none" stroke="#fff" stroke-width="6" opacity=".6"/>',
  flower(90, 500, "#ff5fa2") + flower(520, 500, "#7c4dff"))

pages["p3"] = scene("#d9f2ff",
  f'<rect x="160" y="400" width="300" height="90" rx="40" fill="#a86b3c" {S}/>'
  f'<ellipse cx="160" cy="445" rx="36" ry="45" fill="#e6c79a" {S}/><ellipse cx="160" cy="445" rx="20" ry="26" fill="none" stroke="#a86b3c" stroke-width="4"/><ellipse cx="160" cy="445" rx="7" ry="9" fill="#a86b3c"/>'
  f'<path d="M230 425 H320 M260 460 H400" stroke="#7a4f2a" stroke-width="5"/>'
  f'<path d="M420 400 q10 -30 30 -36" fill="none" stroke="#3f8f3a" stroke-width="6"/><path d="M450 364 q20 -6 24 10 q-18 6 -24 -10z" fill="#6cc04a" stroke="{K}" stroke-width="3"/>')

pages["p4"] = scene("#fff3d6",
  f'<path d="M230 400 H370 L350 500 H250 Z" fill="#ff7a3d" {S}/><rect x="220" y="384" width="160" height="30" rx="8" fill="#ff9f5a" {S}/>'
  + "".join(f'<path d="M{x} 384 V330" stroke="#3f8f3a" stroke-width="7"/>' + "".join(f'<ellipse cx="{x+13*math.cos(a):.0f}" cy="{316+13*math.sin(a):.0f}" rx="11" ry="11" fill="#ffd23f" stroke="{K}" stroke-width="3"/>' for a in [i*.785 for i in range(8)]) + f'<circle cx="{x}" cy="316" r="11" fill="#7a4f2a" stroke="{K}" stroke-width="3"/>' for x in (260, 340)))

pages["p5"] = scene("#e3f7e0",
  f'<ellipse cx="300" cy="470" rx="110" ry="34" fill="#3a2a20" {S}/><ellipse cx="300" cy="476" rx="80" ry="20" fill="#1f1510"/>'
  f'<path d="M300 470 q-4 -40 16 -50" fill="none" stroke="{K}" stroke-width="18"/><path d="M300 470 q-4 -40 16 -50" fill="none" stroke="#ff9fb0" stroke-width="10"/>'
  f'<circle cx="318" cy="424" r="3" fill="{K}"/>')

wheel = lambda cx: (f'<circle cx="{cx}" cy="460" r="56" fill="none" stroke="{K}" stroke-width="12"/>'
                    + "".join(f'<path d="M{cx} 460 L{cx+50*math.cos(a):.0f} {460+50*math.sin(a):.0f}" stroke="#9aa3ad" stroke-width="3"/>' for a in [i*.785 for i in range(8)]))
pages["p6"] = scene("#d9f2ff",
  '<rect x="0" y="470" width="600" height="130" fill="#cfd6dc"/>' + wheel(200) + wheel(400)
  + f'<path d="M200 460 L290 460 L260 380 Z M290 460 L380 370 L260 380 M380 370 L400 460" fill="none" stroke="{K}" stroke-width="14"/>'
  + '<path d="M200 460 L290 460 L260 380 Z M290 460 L380 370 L260 380 M380 370 L400 460" fill="none" stroke="#7c4dff" stroke-width="7"/>'
  + f'<rect x="228" y="364" width="60" height="16" rx="8" fill="{K}"/><path d="M380 370 L372 336 L400 330" fill="none" stroke="{K}" stroke-width="9"/>')

pages["p7"] = scene("#fff8d6",
  f'<g transform="rotate(-12 300 450)"><path d="M150 450 Q150 438 170 438 L420 428 Q460 428 460 450 Q460 472 420 472 L170 462 Q150 462 150 450 Z" fill="#e0a868" {S}/>'
  f'<rect x="140" y="436" width="30" height="28" rx="6" fill="#ef4b3c" {S}/></g>'
  f'<circle cx="480" cy="480" r="26" fill="#fff" {S}/><path d="M462 466 q18 14 0 30 M498 466 q-18 14 0 30" fill="none" stroke="#ef4b3c" stroke-width="4"/>')

pages["p8"] = scene("#d9f2ff",
  f'<circle cx="300" cy="420" r="80" fill="#fff" {S}/>'
  f'<path d="M300 340 Q240 420 300 500 Q270 420 300 340 Z" fill="#ef4b3c"/><path d="M300 340 Q360 420 300 500 Q330 420 300 340 Z" fill="#2f9be1"/>'
  f'<path d="M222 400 Q300 430 378 400 Q370 380 300 400 Q230 380 222 400 Z" fill="#ffd23f"/>'
  f'<circle cx="300" cy="420" r="80" fill="none" {S}/><circle cx="300" cy="420" r="12" fill="#fff" {S}/>')

doll = (f'<rect x="250" y="410" width="100" height="70" rx="20" fill="#2f9be1" {S}/>'
        f'<path d="M262 480 v20 M338 480 v20" stroke="{K}" stroke-width="16"/><path d="M262 480 v20 M338 480 v20" stroke="#f6c9a0" stroke-width="8"/>'
        f'<circle cx="300" cy="370" r="46" fill="#f6c9a0" {S}/>'
        f'<path d="M254 370 Q250 316 300 318 Q350 316 346 370 Q330 340 300 344 Q270 340 254 370 Z" fill="#ef4b3c" {S}/>'
        f'<path d="M254 360 q-30 30 -14 70 M346 360 q30 30 14 70" fill="none" stroke="#ef4b3c" stroke-width="14"/>'
        f'<circle cx="284" cy="370" r="5" fill="{K}"/><circle cx="316" cy="370" r="5" fill="{K}"/><path d="M286 390 q14 12 28 0" fill="none" stroke="{K}" stroke-width="4"/>'
        '<circle cx="272" cy="384" r="7" fill="#ff8fa3" opacity=".7"/><circle cx="328" cy="384" r="7" fill="#ff8fa3" opacity=".7"/>')
pages["p9"] = scene("#fff0f6", doll)

cat = (f'<path d="M180 480 Q170 400 260 390 Q370 380 410 440 Q430 480 400 490 H190 Q178 490 180 480 Z" fill="#9aa3ad" {S}/>'
       f'<path d="M400 480 Q460 480 450 440" fill="none" stroke="{K}" stroke-width="22"/><path d="M400 480 Q460 480 450 440" fill="none" stroke="#9aa3ad" stroke-width="12"/>'
       f'<circle cx="230" cy="430" r="44" fill="#9aa3ad" {S}/><path d="M196 404 L194 368 L220 392 Z M250 392 L272 366 L268 404 Z" fill="#9aa3ad" {S}/>'
       f'<path d="M206 430 q10 8 20 0 M238 430 q10 8 20 0" fill="none" stroke="{K}" stroke-width="4"/><path d="M226 448 l6 6 l6 -6" fill="none" stroke="{K}" stroke-width="3"/>'
       f'<path d="M290 360 h20 l-20 20 h20 M330 330 h14 l-14 14 h14" fill="none" stroke="{K}" stroke-width="4"/>')
pages["p10"] = scene("#e3f7e0", cat)

for n, s in pages.items():
    open(f"{OUT}/{n}.svg", "w").write(s)
print("ok")
