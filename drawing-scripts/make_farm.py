import os
OUT = "/home/claude/site/books/farm-animals"
os.makedirs(OUT, exist_ok=True)
K = "#2b2118"
S = f'stroke="{K}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'

def eye(x, y, r=9):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{K}"/><circle cx="{x+3}" cy="{y-3}" r="{r*.35:.1f}" fill="#fff"/>'

# every animal: facing right, feet on y = 0, roughly centred on x = 0
A = {}
A["dog"] = f'''<g id="dog">
  <path d="M-105 -125 q-45 -30 -30 -85" fill="none" stroke="{K}" stroke-width="30" stroke-linecap="round"/>
  <path d="M-105 -125 q-45 -30 -30 -85" fill="none" stroke="#3a3a3a" stroke-width="18" stroke-linecap="round"/>
  <path d="M-136 -205 l-4 -14" stroke="#fff" stroke-width="14" stroke-linecap="round"/>
  <g {S} fill="#3a3a3a"><rect x="-95" y="-90" width="30" height="90" rx="13"/><rect x="-55" y="-90" width="30" height="90" rx="13"/><rect x="35" y="-90" width="30" height="90" rx="13"/><rect x="75" y="-90" width="30" height="90" rx="13"/></g>
  <g fill="#fff" {S}><path d="M-95 -18 h30 v5 a13 13 0 0 1 -30 0z"/><path d="M75 -18 h30 v5 a13 13 0 0 1 -30 0z"/></g>
  <ellipse cx="0" cy="-125" rx="120" ry="55" fill="#3a3a3a" {S}/>
  <path d="M60 -95 c20 -50 70 -60 80 -40 c10 25 -10 60 -40 70 c-20 5 -40 -10 -40 -30z" fill="#fff"/>
  <circle cx="125" cy="-190" r="58" fill="#3a3a3a" {S}/>
  <path d="M125 -248 c-6 30 -4 50 10 70 c12 15 50 20 62 8 c12 -14 6 -40 -12 -52 c-14 -10 -38 -8 -60 -26z" fill="#fff"/>
  <path d="M88 -235 c-30 -10 -48 20 -36 58 c18 4 34 -20 36 -58z" fill="#2b2b2b" {S}/>
  <circle cx="186" cy="-176" r="12" fill="{K}"/>
  {eye(140, -205, 9)}
  <path d="M150 -150 q20 14 36 0" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round"/>
  <path d="M162 -146 q4 26 16 22 q10 -4 4 -24" fill="#ff7d8f" stroke="{K}" stroke-width="4"/>
  <path d="M85 -150 q40 18 80 4" fill="none" stroke="#ef4b3c" stroke-width="12" stroke-linecap="round"/>
</g>'''
A["pig"] = f'''<g id="pig">
  <path d="M-120 -120 c-34 -6 -34 -40 -12 -40 c16 0 12 22 -4 18" fill="none" stroke="{K}" stroke-width="6" stroke-linecap="round"/>
  <g {S} fill="#ff97b5"><rect x="-90" y="-70" width="34" height="70" rx="14"/><rect x="-40" y="-70" width="34" height="70" rx="14"/><rect x="30" y="-70" width="34" height="70" rx="14"/><rect x="75" y="-70" width="34" height="70" rx="14"/></g>
  <ellipse cx="0" cy="-120" rx="125" ry="78" fill="#ffb3c7" {S}/>
  <circle cx="115" cy="-150" r="64" fill="#ffb3c7" {S}/>
  <path d="M80 -200 l-14 -46 l46 26 z M140 -208 l18 -44 l20 48 z" fill="#ff97b5" {S}/>
  <ellipse cx="172" cy="-138" rx="28" ry="32" fill="#ff8fae" {S}/>
  <ellipse cx="165" cy="-146" rx="5" ry="8" fill="{K}"/><ellipse cx="181" cy="-130" rx="5" ry="8" fill="{K}"/>
  {eye(126, -175, 9)}
  <path d="M108 -112 q16 14 34 4" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round"/>
  <circle cx="98" cy="-135" r="11" fill="#ff7d9f" opacity=".6"/>
  <ellipse cx="-30" cy="-160" rx="40" ry="14" fill="#fff" opacity=".35"/>
</g>'''
A["hen"] = f'''<g id="hen">
  <ellipse cx="0" cy="-34" rx="140" ry="42" fill="#c8964f" {S}/>
  <ellipse cx="-50" cy="-62" rx="26" ry="20" fill="#fff8ec" {S}/><ellipse cx="60" cy="-60" rx="24" ry="19" fill="#fff8ec" {S}/>
  <path d="M-150 -40 q20 -20 40 0 M-110 -30 q20 -20 40 0 M60 -30 q20 -20 40 0 M100 -40 q20 -20 40 0" fill="none" stroke="#8b5a2b" stroke-width="5" stroke-linecap="round"/>
  <path d="M-115 -120 l-50 -50 q30 -6 46 10 l-36 -58 q34 6 50 34 l-6 -50 q30 20 30 60 z" fill="#f2f2f2" {S}/>
  <path d="M-110 -60 c-10 -80 40 -130 110 -120 c60 10 90 50 90 110 c0 10 -2 10 -4 10 z" fill="#ffffff" {S}/>
  <path d="M-50 -100 c30 -30 90 -20 100 20 c-40 10 -80 0 -100 -20z" fill="#ececec" {S}/>
  <circle cx="90" cy="-190" r="46" fill="#ffffff" {S}/>
  <path d="M60 -228 q0 -30 18 -28 q6 -24 24 -16 q16 -14 24 8 q8 20 -10 30 z" fill="#ef3b2d" {S}/>
  <path d="M132 -196 l32 10 l-32 12 z" fill="#ffb627" {S}/>
  <path d="M126 -172 q4 26 -10 26 q-12 -2 -6 -24z" fill="#ef3b2d" {S}/>
  {eye(104, -198, 8)}
</g>'''
A["goat"] = f'''<g id="goat">
  <path d="M-110 -150 l-20 -34 l30 12" fill="#f4efe6" {S}/>
  <g {S} fill="#f4efe6"><rect x="-90" y="-110" width="24" height="110" rx="10"/><rect x="-55" y="-110" width="24" height="110" rx="10"/><rect x="45" y="-110" width="24" height="110" rx="10"/><rect x="80" y="-110" width="24" height="110" rx="10"/></g>
  <g fill="#5b4636"><rect x="-90" y="-16" width="24" height="16" rx="5"/><rect x="-55" y="-16" width="24" height="16" rx="5"/><rect x="45" y="-16" width="24" height="16" rx="5"/><rect x="80" y="-16" width="24" height="16" rx="5"/></g>
  <ellipse cx="0" cy="-150" rx="115" ry="58" fill="#f4efe6" {S}/>
  <path d="M70 -170 l30 -60 l50 10 l-20 70 z" fill="#f4efe6" {S}/>
  <path d="M118 -265 c-30 -20 -60 -10 -70 10 M138 -270 c-20 -30 -50 -40 -70 -30" fill="none" stroke="{K}" stroke-width="20" stroke-linecap="round"/>
  <path d="M118 -265 c-30 -20 -60 -10 -70 10 M138 -270 c-20 -30 -50 -40 -70 -30" fill="none" stroke="#b8a894" stroke-width="9" stroke-linecap="round"/>
  <ellipse cx="150" cy="-200" rx="44" ry="40" fill="#f4efe6" {S}/>
  <rect x="150" y="-200" width="44" height="64" rx="22" fill="#f4efe6" {S}/>
  <ellipse cx="150" cy="-200" rx="40" ry="36" fill="#f4efe6"/>
  <path d="M116 -215 c-40 -6 -60 10 -66 22 c26 8 50 4 66 -6z" fill="#f4efe6" {S}/>
  <path d="M160 -140 l10 36 l16 -36 z" fill="#ddd2c0" {S}/>
  <ellipse cx="158" cy="-205" rx="11" ry="9" fill="#ffd23f" stroke="{K}" stroke-width="3"/><rect x="152" y="-207" width="12" height="4" fill="{K}"/>
  <ellipse cx="184" cy="-160" rx="5" ry="4" fill="{K}"/>
  <path d="M168 -146 q12 6 20 -2" fill="none" stroke="{K}" stroke-width="4" stroke-linecap="round"/>
</g>'''
A["cow"] = f'''<g id="cow">
  <path d="M-140 -175 q-30 40 -16 110" fill="none" stroke="{K}" stroke-width="6" stroke-linecap="round"/>
  <path d="M-156 -70 q-14 6 -6 24 q14 -2 18 -18z" fill="#5b3a1e" {S}/>
  <g {S} fill="#c98a4f"><rect x="-120" y="-110" width="36" height="110" rx="14"/><rect x="-70" y="-110" width="36" height="110" rx="14"/><rect x="50" y="-110" width="36" height="110" rx="14"/><rect x="95" y="-110" width="36" height="110" rx="14"/></g>
  <g fill="#5b3a1e"><rect x="-120" y="-16" width="36" height="16" rx="6"/><rect x="-70" y="-16" width="36" height="16" rx="6"/><rect x="50" y="-16" width="36" height="16" rx="6"/><rect x="95" y="-16" width="36" height="16" rx="6"/></g>
  <ellipse cx="-30" cy="-96" rx="36" ry="22" fill="#ffb3c7" {S}/>
  <rect x="-145" y="-230" width="300" height="140" rx="60" fill="#c98a4f" {S}/>
  <path d="M-80 -228 c20 30 0 60 -40 70 c-20 -20 -25 -50 -15 -70z M20 -225 c30 10 40 40 20 70 c-30 -6 -40 -40 -20 -70z" fill="#f3dcc0"/>
  <path d="M150 -255 c-10 -20 -2 -36 12 -40 M210 -255 c10 -20 2 -36 -12 -40" fill="none" stroke="{K}" stroke-width="16" stroke-linecap="round"/>
  <path d="M150 -255 c-10 -20 -2 -36 12 -40 M210 -255 c10 -20 2 -36 -12 -40" fill="none" stroke="#fff4d6" stroke-width="7" stroke-linecap="round"/>
  <path d="M135 -240 c-40 -16 -64 4 -60 16 c20 10 44 6 60 -4z M225 -240 c40 -16 64 4 60 16 c-20 10 -44 6 -60 -4z" fill="#c98a4f" {S}/>
  <rect x="130" y="-262" width="100" height="120" rx="46" fill="#c98a4f" {S}/>
  <ellipse cx="180" cy="-150" rx="56" ry="36" fill="#f7c6b5" {S}/>
  <ellipse cx="162" cy="-150" rx="7" ry="9" fill="{K}"/><ellipse cx="198" cy="-150" rx="7" ry="9" fill="{K}"/>
  {eye(160, -215, 9)}{eye(202, -215, 9)}
  <path d="M168 -126 q12 8 24 0" fill="none" stroke="{K}" stroke-width="4" stroke-linecap="round"/>
</g>'''
A["duck"] = f'''<g id="duck">
  <path d="M-150 -60 c0 -50 60 -80 120 -70 c40 -40 70 -50 110 -30 c-30 10 -30 50 -20 60 c50 10 80 30 90 40 c-20 40 -80 60 -160 60 c-80 0 -140 -20 -140 -60 z" fill="#ffffff" {S}/>
  <path d="M-150 -60 l-30 -30 q26 0 40 14" fill="#ffffff" {S}/>
  <path d="M-80 -70 c30 -30 100 -30 120 10 c-40 20 -100 14 -120 -10z" fill="#eef2f5" {S}/>
  <circle cx="70" cy="-150" r="48" fill="#ffffff" {S}/>
  <path d="M110 -150 c20 -6 44 -4 56 6 c-10 12 -34 16 -56 10 z" fill="#ff9f1c" {S}/>
  {eye(82, -164, 8)}
  <circle cx="60" cy="-135" r="9" fill="#ff9fb3" opacity=".6"/>
</g>'''
A["sheep"] = f'''<g id="sheep">
  <g {S} fill="#3a3a3a"><rect x="-85" y="-80" width="24" height="80" rx="10"/><rect x="-45" y="-80" width="24" height="80" rx="10"/><rect x="40" y="-80" width="24" height="80" rx="10"/><rect x="75" y="-80" width="24" height="80" rx="10"/></g>
  <g fill="#ffffff" stroke="{K}" stroke-width="6">
    <circle cx="-95" cy="-130" r="40"/><circle cx="-55" cy="-170" r="44"/><circle cx="0" cy="-182" r="46"/><circle cx="55" cy="-170" r="44"/><circle cx="95" cy="-130" r="40"/>
    <circle cx="60" cy="-95" r="40"/><circle cx="0" cy="-88" r="44"/><circle cx="-60" cy="-95" r="40"/>
  </g>
  <ellipse cx="0" cy="-135" rx="105" ry="62" fill="#ffffff"/>
  <path d="M95 -170 c-40 -8 -60 10 -60 22 c22 8 44 4 60 -6z" fill="#3a3a3a" {S}/>
  <ellipse cx="135" cy="-150" rx="44" ry="56" fill="#3a3a3a" {S}/>
  <g fill="#fff" stroke="{K}" stroke-width="5"><circle cx="118" cy="-205" r="20"/><circle cx="145" cy="-210" r="20"/></g>
  <circle cx="122" cy="-158" r="9" fill="#fff"/><circle cx="125" cy="-158" r="5" fill="{K}"/>
  <circle cx="152" cy="-158" r="9" fill="#fff"/><circle cx="155" cy="-158" r="5" fill="{K}"/>
  <path d="M128 -118 q10 8 20 0" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/>
</g>'''

DEFS = "<defs>" + "".join(A.values()) + "</defs>"
def svg(bg, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 600 600">\n{DEFS}\n<rect width="600" height="600" rx="40" fill="{bg}"/>\n{body}\n</svg>\n'
def use(i, x, y, s=1, flip=False):
    return f'<use href="#{i}" xlink:href="#{i}" transform="translate({x} {y}) scale({-s if flip else s} {s})"/>'

HILL = '<path d="M0 430 q300 -60 600 0 v170 h-600 z" fill="#8bd46a"/>'
SUN = '<circle cx="520" cy="90" r="42" fill="#ffd23f"/>'
CLOUD = lambda x, y: f'<g fill="#fff"><circle cx="{x}" cy="{y}" r="26"/><circle cx="{x+30}" cy="{y-10}" r="32"/><circle cx="{x+62}" cy="{y}" r="24"/></g>'
FLOWERS = '<g stroke="#2b2118" stroke-width="3"><circle cx="70" cy="520" r="10" fill="#ff5fa2"/><circle cx="540" cy="530" r="10" fill="#ffd23f"/><circle cx="500" cy="560" r="9" fill="#7c4dff"/></g>'
FENCE = "".join(f'<rect x="{x}" y="380" width="18" height="80" rx="4" fill="#fff4e0" stroke="{K}" stroke-width="5"/>' for x in range(20, 600, 70)) + \
        f'<rect x="0" y="398" width="600" height="14" fill="#fff4e0" stroke="{K}" stroke-width="5"/><rect x="0" y="428" width="600" height="14" fill="#fff4e0" stroke="{K}" stroke-width="5"/>'

def barn(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{K}" stroke-width="7" stroke-linejoin="round">'
      '<path d="M-150 0 V-170 L0 -270 L150 -170 V0 Z" fill="#d9412f"/>'
      '<path d="M-170 -160 L0 -285 L170 -160" fill="none" stroke-width="16"/><path d="M-170 -160 L0 -285 L170 -160" fill="none" stroke="#fff4e0" stroke-width="7"/>'
      '<rect x="-60" y="-120" width="120" height="120" fill="#b8321f"/><path d="M-60 -120 L60 0 M60 -120 L-60 0" stroke="#fff4e0" stroke-width="8"/>'
      '<rect x="-60" y="-120" width="120" height="120" fill="none" stroke="#fff4e0" stroke-width="8"/>'
      '<circle cx="0" cy="-195" r="26" fill="#ffe58a"/><path d="M0 -221 V-169 M-26 -195 H26" stroke-width="5"/></g>')

pages = {}
pages["cover"] = svg("#dff2ff", SUN + CLOUD(60, 90) + HILL + barn(230, 470, 1.15)
  + f'<g stroke="{K}" stroke-width="6"><rect x="410" y="400" width="120" height="70" rx="14" fill="#ffd56b"/><path d="M425 420 h90 M425 445 h90" stroke="#c99a2e" stroke-width="5"/></g>'
  + use("hen", 470, 405, .42) + FLOWERS)
pages["p3"] = svg("#e9f6ff", SUN + CLOUD(70, 100) + HILL + FLOWERS + use("dog", 255, 500, 1.3))
pages["p4"] = svg("#fff0e6", CLOUD(400, 100) + '<path d="M0 430 q300 -60 600 0 v170 h-600 z" fill="#8bd46a"/>'
  + '<ellipse cx="300" cy="500" rx="230" ry="50" fill="#9b6b3f"/><ellipse cx="200" cy="495" rx="40" ry="10" fill="#7d5230"/><ellipse cx="380" cy="510" rx="50" ry="12" fill="#7d5230"/>'
  + use("pig", 270, 500, 1.35))
pages["p5"] = svg("#fff7dd", '<rect x="0" y="420" width="600" height="180" fill="#e8c27a"/>'
  + "".join(f'<path d="M{x} 600 l12 -50 l12 50" fill="none" stroke="#c99a2e" stroke-width="5"/>' for x in range(20, 600, 60))
  + use("hen", 290, 500, 1.45))
pages["p6"] = svg("#e6f6ff", CLOUD(60, 90) + SUN + HILL
  + f'<path d="M110 520 c10 -60 60 -90 160 -90 c120 0 170 30 190 90 z" fill="#a9b1bb" stroke="{K}" stroke-width="6" stroke-linejoin="round"/><path d="M200 470 q40 -10 70 6 M360 470 q30 -6 50 10" fill="none" stroke="#7f8893" stroke-width="5"/>'
  + use("goat", 255, 460, 1.2) + FLOWERS)
pages["p7"] = svg("#e9f6ff", SUN + HILL + FENCE + FLOWERS + use("cow", 215, 520, 1.1))
pages["p8"] = svg("#e6f6ff", CLOUD(380, 90) + '<path d="M0 360 q300 -40 600 0 v240 h-600 z" fill="#8bd46a"/>'
  + f'<ellipse cx="300" cy="460" rx="290" ry="110" fill="#5ec8ef" stroke="{K}" stroke-width="6"/>'
  + use("duck", 290, 470, 1.35)
  + '<g fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".8"><path d="M60 470 q20 -12 40 0 t40 0"/><path d="M450 520 q20 -12 40 0 t40 0"/><path d="M120 535 q20 -12 40 0"/></g>'
  + f'<g stroke="{K}" stroke-width="4"><path d="M520 370 v-60 M545 375 v-70" stroke="#3f9a37" stroke-width="7"/><ellipse cx="520" cy="300" rx="9" ry="22" fill="#8b5a2b"/><ellipse cx="545" cy="295" rx="9" ry="22" fill="#8b5a2b"/></g>')
pages["p9"] = svg("#eef9ff", CLOUD(60, 100) + CLOUD(420, 70) + HILL + FLOWERS + use("sheep", 270, 510, 1.35))
pages["p10"] = svg("#dff2ff", SUN + '<path d="M0 300 q300 -50 600 0 v300 h-600 z" fill="#8bd46a"/>' + barn(130, 300, .7)
  + f'<ellipse cx="495" cy="318" rx="80" ry="28" fill="#5ec8ef" stroke="{K}" stroke-width="5"/>'
  + use("duck", 490, 328, .42) + use("cow", 330, 380, .6) + use("hen", 120, 330, .4)
  + use("goat", 525, 505, .5, True) + use("sheep", 95, 560, .6) + use("pig", 285, 565, .55) + use("dog", 420, 585, .4))

for n, s in pages.items():
    open(f"{OUT}/{n}.svg", "w").write(s)
print("ok")
