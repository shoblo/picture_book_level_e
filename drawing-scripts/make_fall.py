import os, math, random
OUT = "/home/claude/site/books/it-is-fall"
os.makedirs(OUT, exist_ok=True)
K = "#2b2118"
S = f'stroke="{K}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
random.seed(11)

# simple 5-point maple-style leaf, centred, ~100 tall
LEAF = "M0 -50 L12 -22 L34 -34 L28 -6 L50 -4 L30 12 L36 30 L10 22 L4 40 L0 34 L-4 40 L-10 22 L-36 30 L-30 12 L-50 -4 L-28 -6 L-34 -34 L-12 -22 Z"
def leaf(x, y, s=1, rot=0, c="#ef4b3c", sw=5):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="{LEAF}" fill="{c}" stroke="{K}" stroke-width="{sw/s:.1f}" stroke-linejoin="round"/>'
            f'<path d="M0 34 V58 M0 20 V-36 M0 6 L-30 -2 M0 6 L30 -2 M0 18 L-24 24 M0 18 L24 24" fill="none" stroke="{K}" stroke-width="{2.5/s:.1f}" stroke-linecap="round" opacity=".6"/></g>')
LC = ["#ef4b3c", "#ff9f1c", "#ffd23f", "#c0632d"]
def falling(n, y=(40, 420)):
    return "".join(leaf(random.randint(40, 560), random.randint(*y), random.uniform(.28, .42), random.randint(-60, 60), random.choice(LC), 3) for _ in range(n))

def svg(bg, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600">\n<rect width="600" height="600" rx="40" fill="{bg}"/>\n{body}\n</svg>\n'
GROUND = lambda c="#e8b36a": f'<path d="M0 480 q300 -30 600 0 v120 h-600 z" fill="{c}"/>'

def pumpkin(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-8 -118 q-6 -40 18 -52" fill="none" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="M-8 -118 q-6 -40 18 -52" fill="none" stroke="#6b8e23" stroke-width="12" stroke-linecap="round"/>'
            f'<ellipse cx="-70" cy="-55" rx="70" ry="62" fill="#f78c1f" {S}/><ellipse cx="70" cy="-55" rx="70" ry="62" fill="#f78c1f" {S}/>'
            f'<ellipse cx="0" cy="-58" rx="62" ry="66" fill="#ff9f2e" {S}/>'
            f'<path d="M20 -170 q50 -10 60 20 q-30 10 -60 -20z" fill="#3fae49" {S}/>'
            '<path d="M-90 -80 q-10 30 4 50 M28 -95 q6 30 -4 60" fill="none" stroke="#ffc477" stroke-width="7" stroke-linecap="round"/></g>')

pages = {}
# cover: a tree dropping leaves onto a pumpkin
crown = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{K}" stroke-width="5"/>' for x, y, r, c in
                [(190, 170, 80, "#ff9f1c"), (300, 120, 95, "#ef4b3c"), (410, 170, 80, "#ffd23f"), (250, 220, 70, "#c0632d"), (360, 220, 70, "#ff9f1c")])
pages["cover"] = svg("#ffe9c7", GROUND() + f'<path d="M275 470 C285 380 280 300 290 240 H315 C320 300 315 380 330 470 Z" fill="#8b5a2b" {S}/>' + crown
  + falling(7, (300, 440)) + pumpkin(460, 510, .55) + leaf(130, 500, .45, 20, "#ef4b3c", 3) + leaf(200, 520, .4, -30, "#ffd23f", 3))
# p3: the leaf — one big leaf drifting, little leaves around
pages["p3"] = svg("#fff1d6", falling(6) + leaf(300, 290, 3.6, -12, "#ef4b3c", 6)
  + '<g fill="none" stroke="#2b2118" stroke-width="4" stroke-linecap="round" opacity=".4"><path d="M90 150 q20 -20 40 0"/><path d="M470 460 q20 -20 40 0"/></g>')
# p4: the apple — green apple hanging from a branch
pages["p4"] = svg("#eaf7e4", f'<path d="M-10 120 C150 90 330 110 610 70" fill="none" stroke="{K}" stroke-width="34" stroke-linecap="round"/><path d="M-10 120 C150 90 330 110 610 70" fill="none" stroke="#8b5a2b" stroke-width="22" stroke-linecap="round"/>'
  + f'<path d="M300 110 V200" stroke="{K}" stroke-width="12" stroke-linecap="round"/><path d="M300 110 V200" stroke="#6b4a2b" stroke-width="5"/>'
  + f'<path d="M305 150 q80 -40 120 10 q-70 30 -120 -10z" fill="#3fae49" {S}/><path d="M310 150 q55 -10 110 8" fill="none" stroke="#2f8a3b" stroke-width="4"/>'
  + f'<path d="M300 215 C250 180 150 190 140 300 C130 420 230 500 300 470 C370 500 470 420 460 300 C450 190 350 180 300 215 Z" fill="#8bd346" {S}/>'
  + '<ellipse cx="220" cy="280" rx="22" ry="42" fill="#fff" opacity=".45" transform="rotate(20 220 280)"/>'
  + '<g fill="#c7ec92"><circle cx="350" cy="300" r="5"/><circle cx="380" cy="360" r="5"/><circle cx="330" cy="400" r="5"/><circle cx="260" cy="420" r="5"/></g>'
  + leaf(110, 160, .35, 30, "#ffd23f", 3) + leaf(500, 200, .32, -20, "#ff9f1c", 3))
# p5: the acorn — two acorns in the grass
def acorn(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M-62 -40 C-62 40 -30 90 0 100 C30 90 62 40 62 -40 Z" fill="#c98a4f" {S}/>'
            '<ellipse cx="-24" cy="10" rx="10" ry="30" fill="#fff" opacity=".35"/>'
            f'<path d="M-78 -40 C-80 -100 80 -100 78 -40 C40 -28 -40 -28 -78 -40 Z" fill="#8b5a2b" {S}/>'
            '<path d="M-60 -60 h120 M-50 -78 h100" stroke="#6b4422" stroke-width="5" stroke-dasharray="10 8"/>'
            f'<path d="M0 -88 q4 -26 20 -30" fill="none" stroke="{K}" stroke-width="14" stroke-linecap="round"/><path d="M0 -88 q4 -26 20 -30" fill="none" stroke="#6b4422" stroke-width="6" stroke-linecap="round"/></g>')
pages["p5"] = svg("#fff4dc", '<path d="M0 420 q300 -40 600 0 v180 h-600 z" fill="#a6d672"/>'
  + "".join(f'<path d="M{x} 600 l8 -50 l8 50" fill="#8bc35a"/>' for x in range(10, 600, 34))
  + leaf(470, 160, .9, 20, "#ffd23f", 4) + leaf(130, 170, .6, -30, "#ff9f1c", 3)
  + acorn(230, 380, 1.5, -12) + acorn(410, 430, 1.1, 14))
# p6: the corn — a cob in green husks
kernels = "".join(f'<ellipse cx="{x}" cy="{y}" rx="13" ry="11" fill="#ffd23f" stroke="#e0a800" stroke-width="3"/>' for y in range(150, 470, 22) for x in range(250 + (y // 22) % 2 * 13, 352, 26) if abs(x - 300) < 60 - max(0, (y - 400)) * .5 and not (y < 170 and abs(x - 300) > 30))
pages["p6"] = svg("#e6f4ff", '<path d="M0 500 h600 v100 h-600 z" fill="#c9a36b"/>'
  + f'<path d="M300 90 C380 100 380 300 360 470 H240 C220 300 220 100 300 90 Z" fill="#ffd23f" {S}/>' + kernels
  + f'<path d="M300 90 q-10 -40 -40 -50 M300 90 q4 -44 26 -56 M300 90 q20 -30 50 -30" fill="none" stroke="#e6b85c" stroke-width="7" stroke-linecap="round"/>'
  + f'<path d="M300 540 C180 520 160 380 200 240 C230 330 240 440 300 480 Z" fill="#3fae49" {S}/>'
  + f'<path d="M300 540 C420 520 440 380 400 240 C370 330 360 440 300 480 Z" fill="#5bbd5e" {S}/>'
  + f'<path d="M300 540 C260 500 250 460 260 430 C280 460 300 470 300 480 Z" fill="#2f8a3b" {S}/>')
# p7: the pumpkin — on a hay bale
pages["p7"] = svg("#ffe9c7", '<circle cx="490" cy="110" r="44" fill="#ffd23f"/>' + GROUND("#e8b36a")
  + f'<rect x="120" y="390" width="360" height="130" rx="16" fill="#f2cf6b" {S}/><path d="M140 425 H460 M140 460 H460 M140 495 H460" stroke="#d4ad4a" stroke-width="5"/>'
  + "".join(f'<path d="M{x} 390 l-6 -12 M{x+8} 390 l4 -14" stroke="#d4ad4a" stroke-width="4" stroke-linecap="round"/>' for x in range(140, 470, 30))
  + pumpkin(300, 395, 1.25)
  + f'<path d="M370 270 C430 230 480 280 450 320 C430 345 400 320 420 300" fill="none" stroke="#3fae49" stroke-width="6" stroke-linecap="round"/>' + falling(3, (40, 200)))
# p8: the rake — wooden rake beside a leaf pile
pile = "".join(leaf(random.randint(330, 530), random.randint(430, 520), random.uniform(.4, .6), random.randint(-90, 90), random.choice(LC), 3) for _ in range(22))
pages["p8"] = svg("#eaf6ff", '<path d="M0 470 q300 -30 600 0 v130 h-600 z" fill="#8bd46a"/>'
  + f'<path d="M110 60 L300 450" stroke="{K}" stroke-width="24" stroke-linecap="round"/><path d="M110 60 L300 450" stroke="#c98a4f" stroke-width="13" stroke-linecap="round"/>'
  + f'<g transform="rotate(-26 300 455)"><rect x="200" y="440" width="200" height="30" rx="10" fill="#3fae49" {S}/>'
  + "".join(f'<path d="M{x} 468 V520" stroke="{K}" stroke-width="12" stroke-linecap="round"/><path d="M{x} 468 V520" stroke="#3fae49" stroke-width="5" stroke-linecap="round"/>' for x in range(212, 400, 22)) + '</g>'
  + pile + falling(4, (60, 260)))
# p9: the moon — big harvest moon at night
stars = "".join(f'<path transform="translate({random.randint(30,570)} {random.randint(30,420)}) scale({random.uniform(.4,.8):.2f})" d="M0 -14 L4 -4 L14 -4 L6 3 L9 13 L0 7 L-9 13 L-6 3 L-14 -4 L-4 -4 Z" fill="#fff6b0"/>' for _ in range(16))
pages["p9"] = svg("#1f2a5c", stars + f'<circle cx="300" cy="250" r="165" fill="#ffe58a" {S}/>'
  + '<g fill="#f2cf5b"><circle cx="240" cy="200" r="30"/><circle cx="360" cy="300" r="40"/><circle cx="330" cy="170" r="16"/><circle cx="230" cy="320" r="18"/></g>'
  + '<path d="M0 470 q150 -80 300 -20 t300 -10 v160 h-600 z" fill="#2b3a2a"/>'
  + '<path d="M90 470 V380 M90 400 l-30 -30 M90 420 l30 -30" stroke="#1a2419" stroke-width="10" stroke-linecap="round"/>'
  + '<path d="M500 470 V360 M500 390 l-34 -30 M500 410 l30 -26" stroke="#1a2419" stroke-width="10" stroke-linecap="round"/>')
# p10: the jacket — red jacket on a hanger
pages["p10"] = svg("#fff1d6", falling(5, (40, 560))
  + f'<path d="M300 60 q-24 0 -24 22 q0 18 24 30" fill="none" stroke="{K}" stroke-width="7" stroke-linecap="round"/><path d="M300 112 L170 160 H430 Z" fill="none" stroke="{K}" stroke-width="7" stroke-linejoin="round"/>'
  + f'<path d="M240 140 L150 175 L90 420 L150 430 L180 300 V500 H420 V300 L450 430 L510 420 L450 175 L360 140 Q300 175 240 140 Z" fill="#e8402f" {S}/>'
  + f'<path d="M300 162 V500" stroke="{K}" stroke-width="5"/><path d="M296 165 V500" stroke="#ffd23f" stroke-width="3" stroke-dasharray="6 6"/>'
  + f'<path d="M240 140 Q300 120 360 140 Q300 175 240 140 Z" fill="#b8321f" {S}/>'
  + f'<rect x="200" y="380" width="70" height="60" rx="10" fill="#c8331f" {S}/><rect x="330" y="380" width="70" height="60" rx="10" fill="#c8331f" {S}/>'
  + f'<rect x="88" y="410" width="64" height="26" rx="8" fill="#2f9be1" {S}/><rect x="448" y="410" width="64" height="26" rx="8" fill="#2f9be1" {S}/>'
  + f'<rect x="178" y="478" width="244" height="26" rx="8" fill="#2f9be1" {S}/>'
  + '<path d="M210 230 q20 -30 50 -40 M390 230 q-20 -30 -50 -40" fill="none" stroke="#ff8f7d" stroke-width="6" stroke-linecap="round"/>')

for n, s in pages.items():
    open(f"{OUT}/{n}.svg", "w").write(s)
print("ok")
