import os
OUT = "/home/claude/site/books/one-insect"
os.makedirs(OUT, exist_ok=True)
K = "#2b2118"
CH, NEW = "#f4f1e6", "#ffe066"

def svg(bg, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600">\n'
            f'<defs><clipPath id="card"><rect width="600" height="600" rx="40"/></clipPath></defs>\n'
            f'<g clip-path="url(#card)" stroke-linejoin="round" stroke-linecap="round">\n'
            f'<rect width="600" height="600" fill="{bg}"/>\n{body}\n</g>\n</svg>\n')

BOARD = (f'<rect x="26" y="26" width="548" height="500" rx="18" fill="#a86b3c" stroke="{K}" stroke-width="6"/>'
         f'<rect x="50" y="50" width="500" height="452" rx="8" fill="#2f5d46" stroke="{K}" stroke-width="5"/>'
         '<path d="M80 470 q60 -14 120 0 M400 80 q50 -10 110 4" stroke="#4a7a62" stroke-width="10" opacity=".6" fill="none"/>'
         f'<rect x="60" y="524" width="480" height="24" rx="8" fill="#8a5a2b" stroke="{K}" stroke-width="5"/>'
         f'<rect x="120" y="508" width="50" height="16" rx="5" fill="#fff" stroke="{K}" stroke-width="4"/>'
         f'<rect x="190" y="510" width="44" height="14" rx="5" fill="#ff8fb1" stroke="{K}" stroke-width="4"/>'
         f'<rect x="440" y="502" width="74" height="22" rx="6" fill="#ffd23f" stroke="{K}" stroke-width="4"/>'
         f'<rect x="440" y="502" width="30" height="22" rx="4" fill="#8a5a2b" stroke="{K}" stroke-width="4"/>')

HEAD = ('<circle cx="300" cy="148" r="48"/>'
        '<path d="M284 104 Q270 70 236 62 M316 104 Q330 70 364 62"/>'
        '<circle cx="282" cy="140" r="7" fill="C"/><circle cx="318" cy="140" r="7" fill="C"/>'
        '<path d="M282 166 Q300 180 318 166"/>')
BODY = '<ellipse cx="300" cy="236" rx="46" ry="38"/><ellipse cx="300" cy="364" rx="70" ry="98"/><path d="M262 340 Q300 352 338 340 M250 380 Q300 394 350 380 M258 420 Q300 432 342 420"/>'
LEGS = ["M262 222 L196 188 L168 136", "M338 222 L404 188 L432 136",
        "M256 240 L180 250 L132 286", "M344 240 L420 250 L468 286",
        "M264 260 L206 320 L178 400", "M336 260 L394 320 L422 400"]
FEET = [(168, 136), (432, 136), (132, 286), (468, 286), (178, 400), (422, 400)]

def chalk(parts_old, part_new, tip):
    g = lambda c, d: f'<g fill="none" stroke="{c}" stroke-width="8">{d.replace("fill=\"C\"", f"fill=\"{c}\"")}</g>'
    s = g(CH, "".join(parts_old)) + g(NEW, part_new)
    x, y = tip
    s += (f'<g transform="translate({x+14} {y+14}) rotate(40)"><rect x="-10" y="0" width="20" height="56" rx="6" fill="{NEW}" stroke="{K}" stroke-width="4"/></g>'
          f'<g stroke="{NEW}" stroke-width="5"><path d="M{x-24} {y-8} l-12 -6 M{x-8} {y-26} l-4 -12 M{x+16} {y-24} l8 -10"/></g>')
    return s

pages = {}
pages["p3"] = svg("#fff3d6", BOARD + chalk([], HEAD, (350, 180)))
pages["p4"] = svg("#fff3d6", BOARD + chalk([HEAD], BODY, (360, 440)))
for i in range(6):
    old = [HEAD, BODY] + [f'<path d="{d}"/>' for d in LEGS[:i]]
    x, y = FEET[i]
    pages[f"p{5+i}" if i < 6 else ""] = svg("#fff3d6", BOARD + chalk(old, f'<path d="{LEGS[i]}"/>', (x, y)))

# real insect, colourful (used on p10 and the cover)
def bug(tx, ty, s=1, rot=0):
    legs = "".join(f'<path d="{d}" fill="none" stroke="{K}" stroke-width="16"/><path d="{d}" fill="none" stroke="#3f8f3a" stroke-width="8"/>' for d in LEGS)
    return (f'<g transform="translate({tx} {ty}) rotate({rot}) scale({s}) translate(-300 -280)">' + legs
            + f'<path d="M284 104 Q270 70 236 62 M316 104 Q330 70 364 62" fill="none" stroke="{K}" stroke-width="7"/>'
            + f'<circle cx="236" cy="62" r="9" fill="#ff5fa2" stroke="{K}" stroke-width="4"/><circle cx="364" cy="62" r="9" fill="#ff5fa2" stroke="{K}" stroke-width="4"/>'
            + f'<ellipse cx="300" cy="364" rx="70" ry="98" fill="#7ed957" stroke="{K}" stroke-width="6"/>'
            + f'<path d="M248 350 Q300 366 352 350 M240 392 Q300 410 360 392 M250 432 Q300 446 350 432" fill="none" stroke="#3f8f3a" stroke-width="6"/>'
            + f'<ellipse cx="300" cy="236" rx="46" ry="38" fill="#4cb85c" stroke="{K}" stroke-width="6"/>'
            + f'<circle cx="300" cy="148" r="48" fill="#4cb85c" stroke="{K}" stroke-width="6"/>'
            + f'<circle cx="282" cy="138" r="12" fill="#fff" stroke="{K}" stroke-width="4"/><circle cx="318" cy="138" r="12" fill="#fff" stroke="{K}" stroke-width="4"/>'
            + f'<circle cx="284" cy="140" r="6" fill="{K}"/><circle cx="320" cy="140" r="6" fill="{K}"/>'
            + f'<path d="M280 166 Q300 184 320 166" fill="none" stroke="{K}" stroke-width="5"/>'
            + '<ellipse cx="270" cy="160" rx="7" ry="4" fill="#ff8fa3"/><ellipse cx="330" cy="160" rx="7" ry="4" fill="#ff8fa3"/>'
            + '</g>')

ghost = f'<g fill="none" stroke="{CH}" stroke-width="8" stroke-dasharray="2 18" opacity=".7">{HEAD.replace("fill=\"C\"", "")}{BODY}' + "".join(f'<path d="{d}"/>' for d in LEGS) + '</g>'
nums = "".join(f'<g transform="translate({x} {y})"><circle r="22" fill="#ffd23f" stroke="{K}" stroke-width="4"/><text y="9" text-anchor="middle" font-family="Verdana, Arial, sans-serif" font-weight="700" font-size="26" fill="{K}">{n}</text></g>'
               for n, (x, y) in enumerate([(130, 560), (194, 560), (258, 560), (342, 560), (406, 560), (470, 560)], 1))
pages["p10"] = svg("#fff3d6", BOARD + ghost + bug(360, 300, .72, 18)
  + f'<path d="M500 170 q20 10 26 30 M508 300 q20 6 24 24" fill="none" stroke="{K}" stroke-width="6"/>')
pages["cover"] = svg("#fff3d6", BOARD
  + f'<g fill="none" stroke="{CH}" stroke-width="6" opacity=".85"><path d="M90 90 q20 -20 40 0 t40 0 M440 450 q20 -20 40 0 t40 0"/></g>'
  + '<g fill="#ffe066"><circle cx="110" cy="420" r="8"/><circle cx="490" cy="120" r="8"/><circle cx="90" cy="250" r="6"/><circle cx="510" cy="300" r="6"/></g>'
  + bug(300, 290, .82))
for n, s in pages.items():
    open(f"{OUT}/{n}.svg", "w").write(s)
print("ok")
