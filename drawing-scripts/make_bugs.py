import math, random, os
OUT = "/home/claude/site/books/counting-bugs"
os.makedirs(OUT, exist_ok=True)
K = "#2b2118"

DEFS = f'''<defs>
<g id="lb">
  <path d="M-38 -14 l-20 -10 M-44 8 l-22 2 M-38 28 l-18 14 M38 -14 l20 -10 M44 8 l22 2 M38 28 l18 14" stroke="{K}" stroke-width="6" stroke-linecap="round"/>
  <path d="M-8 -58 q-6 -18 -20 -20 M8 -58 q6 -18 20 -20" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round"/>
  <circle cy="-40" r="22" fill="{K}"/>
  <circle r="44" fill="#ef3b2d" stroke="{K}" stroke-width="6"/>
  <path d="M0 -44 v88" stroke="{K}" stroke-width="5"/>
  <g fill="{K}"><circle cx="-21" cy="-10" r="9"/><circle cx="21" cy="-12" r="9"/><circle cx="-22" cy="20" r="8"/><circle cx="21" cy="22" r="8"/></g>
  <circle cx="-9" cy="-46" r="6" fill="#fff"/><circle cx="9" cy="-46" r="6" fill="#fff"/>
  <ellipse cx="-14" cy="-24" rx="8" ry="4" fill="#fff" opacity=".5"/>
</g>
<g id="bf">
  <path d="M-4 -40 q-8 -22 -22 -26 M4 -40 q8 -22 22 -26" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round"/>
  <g fill="currentColor" stroke="{K}" stroke-width="5" stroke-linejoin="round">
    <path d="M0 -6 C-18 -62 -78 -60 -68 -14 C-62 14 -22 10 0 0 Z"/>
    <path d="M0 -6 C18 -62 78 -60 68 -14 C62 14 22 10 0 0 Z"/>
    <path d="M0 2 C-30 10 -56 44 -32 56 C-12 64 0 32 0 6 Z"/>
    <path d="M0 2 C30 10 56 44 32 56 C12 64 0 32 0 6 Z"/>
  </g>
  <g fill="#fff" opacity=".85"><circle cx="-40" cy="-22" r="9"/><circle cx="40" cy="-22" r="9"/><circle cx="-26" cy="36" r="6"/><circle cx="26" cy="36" r="6"/></g>
  <ellipse cy="4" rx="9" ry="36" fill="{K}"/>
</g>
<g id="bee">
  <ellipse cx="-8" cy="-34" rx="18" ry="24" fill="#d9f1ff" stroke="{K}" stroke-width="5"/>
  <ellipse cx="14" cy="-30" rx="14" ry="20" fill="#d9f1ff" stroke="{K}" stroke-width="5"/>
  <path d="M-40 -7 L-58 0 L-40 7 Z" fill="{K}"/>
  <ellipse rx="42" ry="30" fill="#ffd23f" stroke="{K}" stroke-width="6"/>
  <path d="M-14 -27 v54 M8 -28.5 v57" stroke="{K}" stroke-width="10"/>
  <circle cx="26" cy="-6" r="5" fill="{K}"/>
  <path d="M22 9 q7 6 13 0" fill="none" stroke="{K}" stroke-width="4" stroke-linecap="round"/>
  <path d="M30 -26 q6 -16 16 -18" fill="none" stroke="{K}" stroke-width="4" stroke-linecap="round"/>
</g>
<g id="cat">
  <g stroke="{K}" stroke-width="5" stroke-linecap="round"><path d="M-80 20 v12 M-50 20 v12 M-20 20 v12 M10 20 v12"/></g>
  <g fill="currentColor" stroke="{K}" stroke-width="5">
    <circle cx="-80" cy="0" r="23"/><circle cx="-50" cy="-6" r="24"/><circle cx="-20" cy="0" r="24"/><circle cx="10" cy="-6" r="24"/>
  </g>
  <path d="M40 -44 q-4 -18 -14 -22 M56 -42 q6 -18 16 -20" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round"/>
  <circle cx="46" cy="-14" r="30" fill="currentColor" stroke="{K}" stroke-width="5"/>
  <circle cx="56" cy="-22" r="6" fill="{K}"/><circle cx="58" cy="-24" r="2.5" fill="#fff"/>
  <path d="M50 -4 q8 8 18 0" fill="none" stroke="{K}" stroke-width="4" stroke-linecap="round"/>
  <g fill="#fff" opacity=".45"><circle cx="-80" cy="-6" r="6"/><circle cx="-50" cy="-12" r="6"/><circle cx="-20" cy="-6" r="6"/><circle cx="10" cy="-12" r="6"/></g>
</g>
<g id="bt">
  <path d="M-30 -20 l-22 -14 M-34 4 l-26 0 M-30 26 l-20 16 M30 -20 l22 -14 M34 4 l26 0 M30 26 l20 16" stroke="{K}" stroke-width="6" stroke-linecap="round"/>
  <path d="M-8 -54 q-8 -14 -18 -16 M8 -54 q8 -14 18 -16" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round"/>
  <path d="M-22 -36 a22 18 0 0 1 44 0 z" fill="{K}"/>
  <ellipse cy="8" rx="36" ry="46" fill="currentColor" stroke="{K}" stroke-width="6"/>
  <path d="M0 -38 v92" stroke="{K}" stroke-width="5"/>
  <ellipse cx="-14" cy="-10" rx="7" ry="14" fill="#fff" opacity=".45"/>
</g>
<g id="ant">
  <g stroke="{K}" stroke-width="5" stroke-linecap="round" fill="none">
    <path d="M-6 6 l-14 22 M-2 8 l0 26 M4 6 l16 22"/>
    <path d="M30 -18 q4 -18 16 -20 M34 -16 q12 -14 22 -10"/>
  </g>
  <g fill="currentColor" stroke="{K}" stroke-width="5">
    <ellipse cx="-38" cy="-2" rx="24" ry="19"/><circle cx="-2" cy="0" r="13"/><circle cx="28" cy="-4" r="17"/>
  </g>
  <circle cx="34" cy="-8" r="5" fill="#fff"/><circle cx="35" cy="-8" r="2.5" fill="{K}"/>
</g>
</defs>'''

def svg(bg, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 600 600">\n{DEFS}\n<rect width="600" height="600" rx="40" fill="{bg}"/>\n{body}\n</svg>\n'

def use(i, x, y, s=1, r=0, color=None):
    c = f' color="{color}"' if color else ""
    return f'<use href="#{i}" xlink:href="#{i}" transform="translate({x} {y}) rotate({r}) scale({s})"{c}/>'

LEAF = lambda tr, c="#6cc551": f'<g transform="{tr}"><path d="M0 0 C60 -160 300 -200 420 -120 C360 40 140 120 0 0 Z" fill="{c}" stroke="{K}" stroke-width="7" stroke-linejoin="round"/><path d="M0 0 C120 -60 260 -100 420 -120" fill="none" stroke="#3f9a37" stroke-width="6" stroke-linecap="round"/></g>'

pages = {}

# cover: a big flower with a ladybug, a bee and a butterfly
petals = "".join(f'<ellipse cx="300" cy="245" rx="38" ry="80" transform="rotate({a} 300 330)" fill="#ff9ec4" stroke="{K}" stroke-width="6"/>' for a in range(0, 360, 40))
pages["cover"] = svg("#e9f7ff",
  '<path d="M0 500 q300 -40 600 0 v100 h-600 z" fill="#8bd46a"/>'
  f'<path d="M300 400 C300 450 290 500 300 560" stroke="#3f9a37" stroke-width="16" fill="none" stroke-linecap="round"/>'
  f'<path d="M300 480 C250 440 200 460 190 480 C230 500 270 500 300 480 Z" fill="#6cc551" stroke="{K}" stroke-width="6"/>'
  + petals + f'<circle cx="300" cy="330" r="62" fill="#ffd23f" stroke="{K}" stroke-width="6"/>'
  '<g fill="#e0a800"><circle cx="280" cy="315" r="6"/><circle cx="315" cy="320" r="6"/><circle cx="298" cy="345" r="6"/></g>'
  + use("lb", 300, 330, .7, -15) + use("bee", 470, 150, 1.05, -8) + use("bf", 120, 160, 1.0, -12, "#ff8a3d"))

# p3: one bug
pages["p3"] = svg("#eaf7ff", LEAF("translate(70 470) rotate(-20) scale(1.15)") + use("lb", 300, 290, 2.1, 20))

# p4: two butterflies
pages["p4"] = svg("#fff0f6",
  f'<path d="M300 600 C300 520 310 470 300 420" stroke="#3f9a37" stroke-width="14" fill="none" stroke-linecap="round"/>'
  + "".join(f'<ellipse cx="300" cy="400" rx="22" ry="48" transform="rotate({a} 300 420)" fill="#c58cff" stroke="{K}" stroke-width="5"/>' for a in range(0, 360, 60))
  + f'<circle cx="300" cy="420" r="28" fill="#ffd23f" stroke="{K}" stroke-width="5"/>'
  + use("bf", 175, 210, 1.55, -14, "#ff8a3d") + use("bf", 430, 260, 1.4, 16, "#ff5fa2"))

# p5: three caterpillars on two branches
pages["p5"] = svg("#f3ffe6",
  f'<path d="M100 250 C220 230 400 240 540 250" stroke="#8b5a2b" stroke-width="22" fill="none" stroke-linecap="round"/>'
  f'<path d="M-10 460 C150 440 420 470 610 445" stroke="#8b5a2b" stroke-width="28" fill="none" stroke-linecap="round"/>'
  f'<path d="M520 250 C540 215 580 215 590 235 C565 245 545 250 520 250 Z" fill="#6cc551" stroke="{K}" stroke-width="5"/>'
  + use("cat", 300, 200, 1.3, 0, "#5ec8ef") + use("cat", 165, 405, 1.25, 0, "#7ed957") + use("cat", 445, 410, 1.25, 0, "#ffb627"))

# p6: four beetles on a leaf
pages["p6"] = svg("#fff7e0",
  f'<path d="M300 40 C470 120 520 330 300 560 C80 330 130 120 300 40 Z" fill="#6cc551" stroke="{K}" stroke-width="7" stroke-linejoin="round"/>'
  '<path d="M300 70 V540" stroke="#3f9a37" stroke-width="7" stroke-linecap="round"/>'
  + use("bt", 215, 200, 1.05, -20, "#5b6cff") + use("bt", 390, 205, 1.05, 18, "#22b8a8")
  + use("bt", 225, 390, 1.05, -8, "#9b5de5") + use("bt", 380, 390, 1.05, 12, "#ff7a59"))

# p7: five butterflies in the sky
pages["p7"] = svg("#e6f4ff",
  '<g fill="#fff"><circle cx="90" cy="520" r="40"/><circle cx="140" cy="505" r="52"/><circle cx="200" cy="525" r="36"/><circle cx="430" cy="530" r="44"/><circle cx="490" cy="510" r="56"/><circle cx="550" cy="530" r="38"/></g>'
  + use("bf", 140, 130, .95, -15, "#ff8a3d") + use("bf", 440, 120, .95, 12, "#ff5fa2")
  + use("bf", 300, 280, 1.05, 0, "#ffd23f") + use("bf", 130, 410, .95, 10, "#5ec8ef") + use("bf", 460, 400, .95, -10, "#9b5de5"))

# p8: six bees around a hive
hive = "".join(f'<rect x="{230 - k*8}" y="{280 + k*48}" width="{140 + k*16}" height="48" rx="24" fill="#f6b73c" stroke="{K}" stroke-width="6"/>' for k in range(4))
pages["p8"] = svg("#fff4cc",
  f'<path d="M300 200 v80" stroke="#8b5a2b" stroke-width="14"/><path d="M80 200 H520" stroke="#8b5a2b" stroke-width="22" stroke-linecap="round"/>'
  + hive + f'<ellipse cx="300" cy="420" rx="20" ry="16" fill="{K}"/>'
  + use("bee", 110, 110, .9, -10) + use("bee", 300, 110, .9, 6) + use("bee", 490, 120, .9, 10)
  + use("bee", 110, 380, .9, -6) + use("bee", 500, 360, .9, 8) + use("bee", 300, 530, .9, 0))

# p9: seven ants marching along a winding trail
row1 = "".join(use("ant", 90 + k*135, 250, 1.0, 0, "#c0532d") for k in range(4))
row2 = "".join(f'<g transform="translate({500 - k*150} 450) scale(-1 1)">' + use("ant", 0, 0, 1.0, 0, "#c0532d") + '</g>' for k in range(3))
pages["p9"] = svg("#a6dd7c",
  '<path d="M20 262 H520 C600 262 600 462 520 462 H180" stroke="#d9b57a" stroke-width="80" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
  '<g fill="#3f9a37"><path d="M60 120 l10 -40 l10 40z M300 360 l10 -40 l10 40z M420 130 l8 -30 l8 30z M120 560 l10 -36 l10 36z"/></g>'
  + row1 + row2)

# p10: so many ladybugs
random.seed(7)
spots = []
for gy in range(70, 560, 62):
    for gx in range(60, 560, 66):
        x, y = gx + random.randint(-14, 14) + (33 if (gy // 62) % 2 else 0), gy + random.randint(-12, 12)
        if 30 < x < 570:
            spots.append(use("lb", x, y, .42, random.randint(-60, 60)))
pages["p10"] = svg("#dff3d0", "".join(spots))

for name, s in pages.items():
    open(f"{OUT}/{name}.svg", "w").write(s)
print(len(spots), "ladybugs on p10")
