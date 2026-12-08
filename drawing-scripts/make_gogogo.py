import os, sys
sys.path.insert(0, "/home/claude")
import make_farm as F          # reuse my own farm animal drawings (dog, pig, goat, cow, duck)
OUT = "/home/claude/site/books/go-go-go"
os.makedirs(OUT, exist_ok=True)
K = F.K
S = f'stroke="{K}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'

CAT = f'''<g id="cat">
  <path d="M40 -30 q50 -10 40 -70" fill="none" stroke="{K}" stroke-width="22" stroke-linecap="round"/>
  <path d="M40 -30 q50 -10 40 -70" fill="none" stroke="currentColor" stroke-width="12" stroke-linecap="round"/>
  <ellipse cx="0" cy="-55" rx="55" ry="58" fill="currentColor" {S}/>
  <ellipse cx="-22" cy="-4" rx="18" ry="10" fill="#fff" {S}/><ellipse cx="22" cy="-4" rx="18" ry="10" fill="#fff" {S}/>
  <path d="M-48 -150 l6 -50 l34 30 z M48 -150 l-6 -50 l-34 30 z" fill="currentColor" {S}/>
  <circle cx="0" cy="-140" r="52" fill="currentColor" {S}/>
  <path d="M-38 -186 l4 -24 l18 16 z M38 -186 l-4 -24 l-18 16 z" fill="#ff9fb3"/>
  <ellipse cx="-18" cy="-146" rx="7" ry="10" fill="{K}"/><ellipse cx="18" cy="-146" rx="7" ry="10" fill="{K}"/>
  <path d="M-7 -126 h14 l-7 8 z" fill="#ff7d9f" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>
  <path d="M0 -118 q-8 10 -16 4 M0 -118 q8 10 16 4 M-22 -124 h-36 M-22 -116 l-34 8 M22 -124 h36 M22 -116 l34 8" fill="none" stroke="{K}" stroke-width="3" stroke-linecap="round"/>
</g>'''
BIRD = f'''<g id="bird">
  <path d="M-44 -6 l-26 -14 l6 24 z" fill="currentColor" {S}/>
  <ellipse cx="0" cy="0" rx="46" ry="36" fill="currentColor" {S}/>
  <path d="M-20 -6 q20 -40 40 -6 q-20 14 -40 6z" fill="#fff" opacity=".45"/>
  <circle cx="30" cy="-34" r="26" fill="currentColor" {S}/>
  <path d="M52 -38 l22 6 l-22 8 z" fill="#ffb627" {S}/>
  <circle cx="36" cy="-40" r="6" fill="{K}"/>
  <path d="M-6 34 v14 M10 34 v14" stroke="#ffb627" stroke-width="5" stroke-linecap="round"/>
</g>'''

DEFS = "<defs>" + "".join(F.A.values()) + CAT + BIRD + "</defs>"
def use(i, x, y, s=1, flip=False, color=None, rot=0):
    c = f' color="{color}"' if color else ""
    return f'<use href="#{i}" xlink:href="#{i}" transform="translate({x} {y}) rotate({rot}) scale({-s if flip else s} {s})"{c}/>'

def wheel(cx, cy, r):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{K}"/><circle cx="{cx}" cy="{cy}" r="{r*.55:.0f}" fill="#ffd23f" stroke="{K}" stroke-width="4"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*.18:.0f}" fill="{K}"/>')
TRAILER_BACK = f'<rect x="215" y="395" width="345" height="22" rx="6" fill="#d97f12" {S}/>'
def trailer_front():
    return (f'<rect x="215" y="400" width="345" height="72" rx="10" fill="#ff9f1c" {S}/>'
            '<path d="M230 425 H545 M230 448 H545" stroke="#d97f12" stroke-width="5"/>'
            f'<path d="M200 470 H222" stroke="{K}" stroke-width="10" stroke-linecap="round"/>'
            + wheel(300, 482, 30) + wheel(480, 482, 30))
def tractor():
    return (f'<g {S}>'
            '<path d="M60 470 V410 Q60 390 80 390 H140 V330 Q140 310 160 310 H215 V470 Z" fill="#3fae49"/>'
            '<rect x="155" y="325" width="46" height="52" rx="8" fill="#cfeaff"/>'
            '<rect x="92" y="345" width="14" height="48" rx="4" fill="#7f8893"/>'
            '<path d="M60 420 h30" stroke="#ffd23f" stroke-width="8"/>'
            '</g>' + wheel(180, 470, 52) + wheel(85, 485, 34)
            + '<circle cx="62" cy="402" r="8" fill="#ffe58a" stroke="#2b2118" stroke-width="4"/>')

# every animal slot, in back-to-front drawing order, tagged with the page that brings it
SLOTS = [
  ("cow",  "cows",  use("cow", 315, 402, .55)),
  ("cow",  "cows",  use("cow", 430, 398, .5)),
  ("goat", "goats", use("goat", 250, 396, .45)),
  ("goat", "goats", use("goat", 535, 396, .45, flip=True)),
  ("dog",  "dogs",  use("dog", 275, 416, .42)),
  ("dog",  "dogs",  use("dog", 372, 416, .42)),
  ("pig",  "pigs",  use("pig", 445, 416, .4)),
  ("pig",  "pigs",  use("pig", 520, 416, .37)),
]
TOP = [  # drawn after the trailer front: on the tractor, in the air, on a cow's back
  ("cat",  "cats",  use("cat", 100, 392, .42, color="#ff9f43")),
  ("cat",  "cats",  use("cat", 186, 312, .4, color="#9aa3ad")),
  ("bird", "birds", use("bird", 300, 170, .6, color="#2f9be1", rot=-8)),
  ("bird", "birds", use("bird", 150, 140, .55, color="#ef3b2d", rot=-14)),
  ("duck", "ducks", use("duck", 430, 298, .38)),
  ("duck", "ducks", use("duck", 535, 552, .34, flip=True)),
]
ORDER = ["dogs", "pigs", "birds", "cats", "goats", "cows", "ducks"]

def scene(upto, hop=False):
    have = set(ORDER[:upto])
    back = "".join(s for _, g, s in SLOTS if g in have)
    top = "".join(s for _, g, s in TOP if g in have)
    truck = TRAILER_BACK + back + trailer_front() + tractor() + top
    if hop:
        truck = f'<g transform="translate(0 -70) rotate(-5 300 450)">{truck}</g>'
    return truck

def svg(body, hill=False):
    ground = ('<path d="M0 470 q300 -50 600 0 v130 h-600 z" fill="#8bd46a"/><rect x="0" y="505" width="600" height="60" fill="#c9b28f"/>'
              if not hill else
              f'<path d="M0 520 q300 -120 600 0 v80 h-600 z" fill="#8bd46a"/><path d="M140 560 q160 -130 320 0" fill="#c9b28f" stroke="{K}" stroke-width="5"/>')
    sky = ('<circle cx="520" cy="80" r="42" fill="#ffd23f"/>'
           '<g fill="#fff"><circle cx="70" cy="90" r="24"/><circle cx="98" cy="80" r="30"/><circle cx="128" cy="92" r="22"/>'
           '<circle cx="330" cy="60" r="20"/><circle cx="356" cy="52" r="26"/><circle cx="384" cy="62" r="18"/></g>')
    lines = '<g stroke="#2b2118" stroke-width="5" stroke-linecap="round" opacity=".5"><path d="M10 380 h30 M0 420 h40 M20 460 h26"/></g>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 600 600">\n{DEFS}\n'
            f'<rect width="600" height="600" rx="40" fill="#bfe6ff"/>{sky}{ground}{lines}\n{body}\n</svg>\n')

pages = {"cover": svg(scene(0))}
for i in range(1, 8):
    pages[f"p{i+2}"] = svg(scene(i))
pages["p10"] = svg(scene(7, hop=True), hill=True)
for n, s in pages.items():
    open(f"{OUT}/{n}.svg", "w").write(s)
print("ok")
