import os, sys
sys.path.insert(0, "/home/claude")
import make_family as F
import make_pets as P
OUT = "/home/claude/site/books/show-some-love"
os.makedirs(OUT, exist_ok=True)
K = "#2b2118"
S = f'stroke="{K}" stroke-width="6"'
SK = F.SKIN

def svg(bg, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600">\n'
            f'<defs><clipPath id="card"><rect width="600" height="600" rx="40"/></clipPath></defs>\n'
            f'<g clip-path="url(#card)" stroke-linejoin="round" stroke-linecap="round">\n'
            f'<rect width="600" height="600" fill="{bg}"/>\n{body}\n</g>\n</svg>\n')
def heart(x, y, s=1, c="#ff5fa2"):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0 18 C-30 -4 -26 -28 -10 -28 C-3 -28 0 -22 0 -18 C0 -22 3 -28 10 -28 C26 -28 30 -4 0 18 Z" fill="{c}" stroke="{K}" stroke-width="3"/>'
def hearts(pts):
    return "".join(heart(x, y, s) for x, y, s in pts)
def arm(d, color, sc=1):
    return (f'<path d="{d}" fill="none" stroke="{K}" stroke-width="{56*sc:.0f}"/>'
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{44*sc:.0f}"/>')
def hand(x, y, r=24):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{SK}" {S}/>'
def closed_eyes(x, y, sc):
    return (f'<g transform="translate({x} {y}) scale({sc})">'
            f'<circle cx="-36" cy="-6" r="15" fill="{SK}"/><circle cx="36" cy="-6" r="15" fill="{SK}"/>'
            f'<path d="M-50 -4 Q-36 -18 -22 -4 M22 -4 Q36 -18 50 -4" fill="none" stroke="{K}" stroke-width="6"/></g>')

pages = {}

# cover: a kid hugging a big heart
pages["cover"] = svg("#ffe3ec", hearts([(90, 100, 1.2), (510, 90, 1), (520, 300, .8), (80, 330, .8)])
  + F.bust("sis", 300, 230, .85)
  + f'<path d="M300 560 C120 440 150 300 230 300 C270 300 300 330 300 360 C300 330 330 300 370 300 C450 300 480 440 300 560 Z" fill="#ef4b3c" {S}/>'
  + f'<path d="M240 340 q-20 20 -14 50" fill="none" stroke="#fff" stroke-width="10" opacity=".6"/>'
  + arm("M175 400 Q150 470 220 470", F.PEOPLE["sis"]["shirt"], .85) + arm("M425 400 Q450 470 380 470", F.PEOPLE["sis"]["shirt"], .85)
  + hand(222, 468) + hand(378, 468))

# p3: the smile (grandpa and the boy smiling at each other)
pages["p3"] = svg("#fff3d6", '<circle cx="300" cy="120" r="70" fill="#ffd23f" opacity=".5"/>'
  + F.bust("gpa", 165, 250, .78) + F.bust("me", 440, 300, .7)
  + hearts([(300, 120, 1.4), (260, 70, .7), (350, 60, .6)]))

# p4: the hug (mum and the brother hugging)
p = F.PEOPLE
pages["p4"] = svg("#ffe3ec", hearts([(90, 90, 1), (510, 80, 1.2), (300, 50, .8)])
  + F.bust("bro", 380, 280, .72) + F.bust("mom", 220, 250, .78)
  + arm("M330 430 Q300 520 200 500", p["bro"]["shirt"], .78) + hand(196, 498)
  + arm("M140 420 Q260 360 380 400", p["mom"]["shirt"], .78) + hand(386, 400)
  + closed_eyes(220, 250, .78))

# p5: the pat (dad patting the brother's head)
pages["p5"] = svg("#e3f7e0", '<path d="M0 470 Q300 440 600 470 V600 H0 Z" fill="#8bd46a"/>'
  + F.bust("bro", 400, 320, .7) + F.bust("dad", 180, 240, .8)
  + arm("M285 340 Q360 170 400 205", p["dad"]["shirt"], .8) + hand(402, 205, 26)
  + f'<path d="M440 160 q16 -10 30 0 M450 140 q16 -10 30 0" fill="none" stroke="{K}" stroke-width="5"/>'
  + hearts([(520, 110, .9), (90, 90, .8)]))

# p6: the card (a card with a heart and crayons)
crayons = "".join(f'<g transform="translate({x} {y}) rotate({r})"><rect x="-10" y="-60" width="20" height="120" rx="5" fill="{c}" {S}/><path d="M-10 -60 L0 -84 L10 -60 Z" fill="{c}" {S}/><rect x="-10" y="-20" width="20" height="40" fill="#fff" opacity=".5"/></g>'
                  for x, y, r, c in ((470, 470, 30, "#ef4b3c"), (520, 440, 10, "#2f9be1"), (430, 520, 60, "#3fae49")))
pages["p6"] = svg("#e9f6ff", '<rect x="0" y="0" width="600" height="600" fill="#c98a4b" opacity=".35"/>'
  + f'<g transform="rotate(-6 280 300)"><rect x="90" y="110" width="380" height="380" rx="10" fill="#ffc2d4" {S}/>'
  + f'<path d="M280 420 C140 330 170 200 230 200 C260 200 280 225 280 250 C280 225 300 200 330 200 C390 200 420 330 280 420 Z" fill="#ef4b3c" {S}/>'
  + f'<path d="M150 450 q40 -20 80 0 t80 0" fill="none" stroke="#7c4dff" stroke-width="6"/></g>' + crayons
  + F.STAR if hasattr(F, "STAR") else "")
pages["p6"] = svg("#f6e3cc",
  f'<g transform="rotate(-6 280 300)"><rect x="90" y="110" width="380" height="380" rx="10" fill="#ffc2d4" {S}/>'
  f'<path d="M280 420 C140 330 170 200 230 200 C260 200 280 225 280 250 C280 225 300 200 330 200 C390 200 420 330 280 420 Z" fill="#ef4b3c" {S}/>'
  f'<path d="M150 455 q40 -20 80 0 t80 0" fill="none" stroke="#7c4dff" stroke-width="6"/>'
  + "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{c}"/>' for x, y, c in ((140, 160, "#ffd23f"), (420, 160, "#2f9be1"), (420, 440, "#3fae49"), (140, 300, "#ff9f1c"))) + '</g>' + crayons)

# p7: the gift (the sister giving grandma a present)
gift = (f'<rect x="250" y="360" width="120" height="100" rx="8" fill="#2f9be1" {S}/><rect x="300" y="360" width="20" height="100" fill="#ffd23f" {S}/>'
        f'<rect x="240" y="340" width="140" height="30" rx="6" fill="#2f9be1" {S}/><rect x="300" y="340" width="20" height="30" fill="#ffd23f" {S}/>'
        f'<path d="M310 340 Q270 290 280 330 Z M310 340 Q350 290 340 330 Z" fill="#ffd23f" {S}/>')
pages["p7"] = svg("#fff0e0", hearts([(300, 80, 1.2), (90, 120, .8), (510, 140, .8)])
  + F.bust("gma", 440, 240, .78) + F.bust("sis", 160, 300, .7)
  + arm("M265 400 Q270 450 260 430", p["sis"]["shirt"], .7) + gift + hand(252, 420) + hand(370, 420))

# p8: the kiss (mum kissing a sleeping baby)
baby = (f'<ellipse cx="330" cy="470" rx="170" ry="110" fill="#fff6c2" {S}/><path d="M180 430 Q330 380 480 430" fill="none" stroke="#ffd23f" stroke-width="8"/>'
        f'<circle cx="330" cy="370" r="80" fill="{SK}" {S}/><path d="M318 292 q8 -24 26 -12 q-14 2 -10 16" fill="#8a5a2b" stroke="{K}" stroke-width="4"/>'
        f'<path d="M290 374 q12 10 24 0 M346 374 q12 10 24 0" fill="none" stroke="{K}" stroke-width="5"/>'
        f'<ellipse cx="290" cy="396" rx="11" ry="7" fill="#ff8fa3" opacity=".6"/><ellipse cx="370" cy="396" rx="11" ry="7" fill="#ff8fa3" opacity=".6"/>'
        f'<path d="M322 410 q8 6 16 0" fill="none" stroke="{K}" stroke-width="4"/>')
pages["p8"] = svg("#ffe3ec", f'<g transform="rotate(25 200 200)">{F.bust("mom", 200, 200, .72)}{closed_eyes(200, 200, .72)}</g>' + baby
  + f'<path d="M262 280 q10 -10 20 0 q-10 10 -20 0" fill="#ef4b3c" stroke="{K}" stroke-width="3"/>'
  + hearts([(470, 120, 1.1), (530, 220, .8), (430, 60, .7)]))

# p9: the wink (the boy winking)
pages["p9"] = svg("#fff6c2", hearts([(100, 120, 1.1), (500, 110, 1.2), (520, 330, .8), (80, 330, .8)])
  + F.bust("me", 300, 260, 1.05)
  + f'<g transform="translate(300 260) scale(1.05)"><circle cx="36" cy="-6" r="16" fill="{SK}"/>'
  + f'<path d="M20 -4 Q36 -20 52 -4" fill="none" stroke="{K}" stroke-width="7"/><path d="M60 -30 l14 -10 M64 -14 l18 -2" stroke="{K}" stroke-width="5"/></g>'
  + f'<path transform="translate(440 140) scale(1.4)" d="M0 -22 L6 -7 L22 -7 L9 3 L14 19 L0 9 L-14 19 L-9 3 L-22 -7 L-6 -7 Z" fill="#ffd23f" stroke="{K}" stroke-width="3"/>')

# p10: the lick (a puppy licking the boy)
pages["p10"] = svg("#e9f6ff", F.bust("bro", 200, 230, .85)
  + closed_eyes(200, 230, .85)
  + f'<path d="M344 330 Q300 300 266 258 Q292 304 334 342 Z" fill="#ff7a9a" {S}/>'
  + f'<g transform="translate(290 440) rotate(25) scale(.85)">{P.critter(0, 0, 1, "dog")}</g>'
  + hearts([(520, 100, 1.1), (330, 70, .8), (90, 90, .8)])
  + f'<path d="M120 170 l-14 -10 M114 190 l-18 -4" stroke="{K}" stroke-width="5"/>')

for n, s in pages.items():
    open(f"{OUT}/{n}.svg", "w").write(s)
print("ok")
