import os
OUT = "/home/claude/site/books/my-family"
os.makedirs(OUT, exist_ok=True)
K = "#2b2118"
SKIN = "#f3cfa8"
W = 5  # outline width (local units)

def svg(bg, body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600">\n'
            f'<defs><clipPath id="card"><rect width="600" height="600" rx="40"/></clipPath>{defs}</defs>\n'
            f'<g clip-path="url(#card)" stroke-linejoin="round" stroke-linecap="round">\n'
            f'<rect width="600" height="600" fill="{bg}"/>\n{body}\n</g>\n'
            f"</svg>\n")

PEOPLE = {
  "mom": dict(hair="#5a2f1b", style="long",   shirt="#ffc93c", neck="round"),
  "dad": dict(hair="#2b2118", style="short",  shirt="#2f9be1", neck="collar", beard=True),
  "bro": dict(hair="#2b2118", style="cap",    shirt="#3fae49", neck="round", cap="#ef4b3c"),
  "sis": dict(hair="#3b2414", style="braids", shirt="#9b6bff", neck="round", bow="#ff5fa2"),
  "gpa": dict(hair="#e9e9e9", style="bald",   shirt="#a8673f", neck="cardigan", inner="#bfe3ff", glasses=True, moustache=True, lines=True),
  "gma": dict(hair="#e4e4e4", style="bun",    shirt="#ff8fb1", neck="cardigan", inner="#ffffff", glasses=True, lines=True),
  "me":  dict(hair="#1f1a17", style="messy",  shirt="#ff9f1c", neck="round", star=True, open=True),
}

def back_hair(p):
    h, s = p["hair"], p["style"]
    o = f'fill="{h}" stroke="{K}" stroke-width="{W}"'
    if s == "long":
        return f'<path d="M-108 10 Q-122 -118 0 -118 Q122 -118 108 10 L120 150 Q84 172 62 122 L-62 122 Q-84 172 -120 150 Z" {o}/>'
    if s == "bun":
        return f'<circle cx="0" cy="-118" r="40" {o}/><path d="M-20 -128 q20 -14 40 0" fill="none" stroke="{K}" stroke-width="4"/>'
    if s == "braids":
        out = ""
        for sx in (-1, 1):
            for i in range(4):
                out += f'<ellipse cx="{sx*(104 + i*5)}" cy="{20 + i*34}" rx="22" ry="24" {o}/>'
            out += (f'<path d="M{sx*112} 150 l{sx*-26} -14 v32 z M{sx*112} 150 l{sx*26} -14 v32 z" fill="{p["bow"]}" stroke="{K}" stroke-width="4"/>'
                    f'<circle cx="{sx*112}" cy="150" r="9" fill="{p["bow"]}" stroke="{K}" stroke-width="4"/>')
        return out
    return ""

def front_hair(p):
    h, s = p["hair"], p["style"]
    o = f'fill="{h}" stroke="{K}" stroke-width="{W}"'
    if s == "long":
        return f'<path d="M-98 4 Q-104 -104 0 -108 Q104 -104 98 4 Q88 -58 30 -70 Q4 -40 -34 -58 Q-74 -50 -98 4 Z" {o}/>'
    if s == "short":
        return f'<path d="M-97 -2 Q-104 -98 -8 -106 Q92 -110 98 -8 Q86 -50 50 -58 Q12 -42 -28 -62 Q-70 -50 -97 -2 Z" {o}/>'
    if s == "messy":
        return (f'<path d="M-97 2 Q-110 -70 -72 -94 L-66 -128 L-38 -102 L-12 -138 L10 -104 L44 -130 L52 -96 Q102 -80 98 -4 '
                f'Q86 -46 56 -54 Q26 -36 -4 -58 Q-44 -38 -70 -56 Q-90 -36 -97 2 Z" {o}/>')
    if s == "braids":
        return (f'<path d="M-98 6 Q-104 -102 0 -108 Q104 -102 98 6 Q90 -50 56 -60 Q44 -40 20 -50 L0 -74 L-20 -50 Q-44 -40 -56 -60 Q-90 -50 -98 6 Z" {o}/>'
                f'<path d="M0 -104 V-74" stroke="{K}" stroke-width="4"/>')
    if s == "cap":
        c = p["cap"]
        return (f'<path d="M-97 0 Q-100 -40 -86 -50 L86 -50 Q100 -40 97 0 Q86 -30 60 -34 L-60 -34 Q-86 -30 -97 0 Z" fill="{h}" stroke="{K}" stroke-width="{W}"/>'
                f'<path d="M-102 -40 Q-104 -124 0 -126 Q104 -124 102 -40 Z" fill="{c}" stroke="{K}" stroke-width="{W}"/>'
                f'<path d="M0 -126 V-42 M-52 -116 Q-40 -80 -46 -42 M52 -116 Q40 -80 46 -42" fill="none" stroke="{K}" stroke-width="3" opacity=".5"/>'
                f'<circle cx="0" cy="-126" r="9" fill="{c}" stroke="{K}" stroke-width="4"/>'
                f'<path d="M30 -44 Q120 -58 168 -36 Q150 -18 30 -30 Z" fill="{c}" stroke="{K}" stroke-width="{W}"/>'
                f'<path d="M-102 -40 H102" stroke="{K}" stroke-width="{W}"/>')
    if s == "bun":
        return (f'<path d="M-97 -2 Q-104 -100 0 -104 Q104 -100 97 -2 Q92 -30 78 -36 Q70 -62 40 -58 Q20 -76 0 -62 Q-20 -76 -40 -58 Q-70 -62 -78 -36 Q-92 -30 -97 -2 Z" {o}/>'
                f'<path d="M-60 -78 q10 -10 22 0 M16 -86 q12 -10 24 0" fill="none" stroke="{K}" stroke-width="3" opacity=".45"/>')
    if s == "bald":
        return (f'<path d="M-99 14 Q-114 -40 -78 -74 Q-70 -34 -86 -6 Q-90 6 -99 14 Z" {o}/>'
                f'<path d="M99 14 Q114 -40 78 -74 Q70 -34 86 -6 Q90 6 99 14 Z" {o}/>'
                f'<path d="M-14 -94 q8 -22 26 -18 M4 -94 q14 -16 30 -6" fill="none" stroke="{K}" stroke-width="5"/>'
                f'<path d="M-14 -94 q8 -22 26 -18 M4 -94 q14 -16 30 -6" fill="none" stroke="{h}" stroke-width="2"/>')
    return ""

def face(p):
    s = ""
    # ears
    for sx in (-1, 1):
        s += f'<circle cx="{sx*96}" cy="12" r="20" fill="{SKIN}" stroke="{K}" stroke-width="{W}"/>'
    s += f'<circle cx="0" cy="0" r="98" fill="{SKIN}" stroke="{K}" stroke-width="{W}"/>'
    if p.get("beard"):
        s += f'<path d="M-96 8 Q-96 116 0 118 Q96 116 96 8 Q84 58 44 52 Q0 66 -44 52 Q-84 58 -96 8 Z" fill="{p["hair"]}" stroke="{K}" stroke-width="{W}"/>'
    # cheeks
    s += '<ellipse cx="-58" cy="30" rx="16" ry="10" fill="#ff8fa3" opacity=".55"/><ellipse cx="58" cy="30" rx="16" ry="10" fill="#ff8fa3" opacity=".55"/>'
    # brows
    bc = K if p["style"] not in ("bald", "bun") else "#9a9a9a"
    s += f'<path d="M-54 -32 Q-36 -44 -18 -34 M18 -34 Q36 -44 54 -32" fill="none" stroke="{bc}" stroke-width="7"/>'
    # eyes
    for sx in (-1, 1):
        s += f'<circle cx="{sx*36}" cy="-6" r="10" fill="{K}"/><circle cx="{sx*36+3}" cy="-9" r="3.5" fill="#fff"/>'
    if p.get("glasses"):
        s += (f'<g fill="#fff" fill-opacity=".25" stroke="{K}" stroke-width="5"><circle cx="-36" cy="-6" r="24"/><circle cx="36" cy="-6" r="24"/></g>'
              f'<path d="M-12 -8 Q0 -16 12 -8 M-60 -10 L-92 -18 M60 -10 L92 -18" fill="none" stroke="{K}" stroke-width="5"/>')
    if p.get("lines"):
        s += f'<path d="M-72 4 l-10 -4 M-72 12 l-10 2 M72 4 l10 -4 M72 12 l10 2" stroke="{K}" stroke-width="3" opacity=".5"/>'
    # nose
    s += f'<path d="M-8 16 Q0 26 8 16" fill="none" stroke="{K}" stroke-width="5"/>'
    # mouth
    if p.get("open"):
        s += (f'<path d="M-36 38 Q0 92 36 38 Z" fill="#b3261e" stroke="{K}" stroke-width="{W}"/>'
              f'<path d="M-18 62 Q0 52 18 62 Q0 76 -18 62 Z" fill="#ff8fa3"/>')
    elif p.get("beard"):
        s += f'<path d="M-24 54 Q0 74 24 54 Z" fill="#b3261e" stroke="{K}" stroke-width="4"/>'
    else:
        s += f'<path d="M-30 40 Q0 66 30 40" fill="none" stroke="{K}" stroke-width="6"/>'
    if p.get("moustache"):
        s += f'<path d="M-44 40 Q-24 18 0 30 Q24 18 44 40 Q22 48 0 38 Q-22 48 -44 40 Z" fill="{p["hair"]}" stroke="{K}" stroke-width="4"/>'
    return s

def head(p):
    return back_hair(p) + face(p) + front_hair(p)

def body(p):
    c = p["shirt"]
    s = f'<rect x="-28" y="60" width="56" height="60" fill="{SKIN}" stroke="{K}" stroke-width="{W}"/>'
    s += f'<path d="M-172 900 V192 Q-170 112 -68 104 H68 Q170 112 172 192 V900 Z" fill="{c}" stroke="{K}" stroke-width="{W}"/>'
    n = p["neck"]
    if n == "round":
        s += f'<path d="M-36 104 Q0 150 36 104 Z" fill="{SKIN}" stroke="{K}" stroke-width="{W}"/>'
    elif n == "collar":
        s += (f'<path d="M-30 104 L0 150 L30 104 Z" fill="{SKIN}" stroke="{K}" stroke-width="{W}"/>'
              f'<path d="M-34 100 L-70 112 L-44 156 L0 150 Z M34 100 L70 112 L44 156 L0 150 Z" fill="#fff" stroke="{K}" stroke-width="{W}"/>'
              f'<circle cx="0" cy="190" r="6" fill="{K}"/><circle cx="0" cy="235" r="6" fill="{K}"/>')
    elif n == "cardigan":
        s += (f'<path d="M-44 104 L0 250 L44 104 Z" fill="{p["inner"]}" stroke="{K}" stroke-width="{W}"/>'
              f'<path d="M-30 104 Q0 132 30 104 Z" fill="{SKIN}" stroke="{K}" stroke-width="4"/>'
              f'<path d="M0 250 V900" stroke="{K}" stroke-width="{W}"/>'
              f'<g fill="#fff" stroke="{K}" stroke-width="4"><circle cx="-14" cy="282" r="8"/><circle cx="-14" cy="330" r="8"/><circle cx="-14" cy="378" r="8"/></g>')
    if p.get("star"):
        s += '<path transform="translate(0 270) scale(2.2)" d="M0 -22 L6 -7 L22 -7 L9 3 L14 19 L0 9 L-14 19 L-9 3 L-22 -7 L-6 -7 Z" fill="#fff36b" stroke="#2b2118" stroke-width="2.4"/>'
    return s

def bust(who, x, y, sc=1, extra_under="", extra_over=""):
    p = PEOPLE[who]
    return (f'<g transform="translate({x} {y}) scale({sc})">' + body(p) + extra_under + head(p) + extra_over + '</g>')

def sleeve(d, color):
    return (f'<path d="{d}" fill="none" stroke="{K}" stroke-width="56"/>'
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="44"/>')

def hand(x, y, r=27):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{SKIN}" stroke="{K}" stroke-width="{W}"/>'

def dots(c, pts, r=10):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y in pts)

def motion(x, y, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot})" fill="none" stroke="{K}" stroke-width="6">'
            '<path d="M0 0 q14 -16 4 -36"/><path d="M18 6 q18 -22 6 -48"/></g>')

pages = {}

# ---------- p3 mother: holding a birthday cake ----------
p = PEOPLE["mom"]
cake = (f'<path d="M-118 300 H118 V372 Q0 392 -118 372 Z" fill="#ff8fb1" stroke="{K}" stroke-width="{W}"/>'
        f'<path d="M-118 300 H118 Q118 328 96 322 Q80 344 60 322 Q40 344 20 322 Q0 344 -20 322 Q-40 344 -60 322 Q-80 344 -96 322 Q-118 328 -118 300 Z" fill="#fff" stroke="{K}" stroke-width="4"/>'
        f'<path d="M-140 372 Q0 404 140 372 Q150 392 130 396 Q0 422 -130 396 Q-150 392 -140 372 Z" fill="#cfe9ff" stroke="{K}" stroke-width="{W}"/>'
        + "".join(f'<rect x="{cx-7}" y="250" width="14" height="50" rx="5" fill="{cc}" stroke="{K}" stroke-width="4"/>'
                  f'<path d="M{cx} 216 Q{cx+14} 234 {cx} 246 Q{cx-14} 234 {cx} 216 Z" fill="#ffb627" stroke="{K}" stroke-width="3"/>'
                  for cx, cc in ((-60, "#2f9be1"), (0, "#3fae49"), (60, "#ff5fa2")))
        + dots("#ef4b3c", [(-80, 352), (-30, 356), (30, 356), (80, 352)], 7))
arms = sleeve("M-150 190 Q-176 290 -122 308", p["shirt"]) + sleeve("M150 190 Q176 290 122 308", p["shirt"])
pages["p3"] = svg("#ffe3ec",
  '<g opacity=".7">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in
     ((70, 90, 26, "#ffc2d4"), (530, 120, 32, "#ffd9a8"), (90, 300, 18, "#c9e6ff"), (520, 330, 22, "#ffc2d4"))) + '</g>'
  + bust("mom", 300, 222, 1,)
  + f'<g transform="translate(300 222)">{arms}<g transform="translate(0 -70)">{cake}</g>{hand(-124, 314)}{hand(124, 314)}</g>')

# ---------- p4 father: playing the guitar ----------
p = PEOPLE["dad"]
guitar = (f'<g transform="translate(-30 300) rotate(55)">'
          f'<rect x="-15" y="-250" width="30" height="220" rx="6" fill="#8a5a2b" stroke="{K}" stroke-width="{W}"/>'
          f'<rect x="-24" y="-300" width="48" height="60" rx="10" fill="#5b3a1a" stroke="{K}" stroke-width="{W}"/>'
          f'<circle cx="0" cy="100" r="88" fill="#ff7a3d" stroke="{K}" stroke-width="{W}"/>'
          f'<circle cx="0" cy="0" r="68" fill="#ff7a3d" stroke="{K}" stroke-width="{W}"/>'
          f'<path d="M-62 30 Q0 50 62 30" fill="none" stroke="#ff7a3d" stroke-width="14"/>'
          f'<circle cx="0" cy="44" r="26" fill="{K}"/>'
          f'<rect x="-30" y="118" width="60" height="14" rx="5" fill="{K}"/>'
          f'<path d="M-7 -290 V125 M0 -290 V125 M7 -290 V125" stroke="#fff6d8" stroke-width="2"/>'
          + "".join(f'<path d="M-15 {y} H15" stroke="#d9c49a" stroke-width="3"/>' for y in (-215, -180, -145, -110, -75))
          + '</g>')
arms = sleeve("M-150 190 Q-190 330 -60 330", p["shirt"]) + sleeve("M150 190 Q200 300 150 236", p["shirt"])
notes = (f'<g fill="{K}"><circle cx="472" cy="150" r="13"/><rect x="480" y="92" width="7" height="60"/><path d="M480 92 q22 6 22 30 q-6 -16 -22 -16 z"/>'
         f'<circle cx="96" cy="190" r="12"/><circle cx="136" cy="178" r="12"/><rect x="102" y="130" width="6" height="60"/><rect x="142" y="118" width="6" height="60"/><path d="M102 130 L148 118 V132 L102 144 Z"/></g>')
pages["p4"] = svg("#e3f1ff",
  notes + bust("dad", 300, 222) + f'<g transform="translate(300 222)">{arms}{guitar}{hand(-58, 330)}{hand(150, 232)}</g>')

# ---------- p5 brother: spinning a basketball ----------
p = PEOPLE["bro"]
ball = (f'<g transform="translate(214 -128)"><circle r="60" fill="#ff8a1f" stroke="{K}" stroke-width="{W}"/>'
        f'<path d="M-60 0 H60 M0 -60 V60 M-42 -42 Q-10 0 -42 42 M42 -42 Q10 0 42 42" fill="none" stroke="{K}" stroke-width="4"/></g>')
arms = sleeve("M150 190 Q230 120 214 -26", p["shirt"])
pages["p5"] = svg("#fff3d6",
  '<path d="M0 470 H600" stroke="#f0d9a8" stroke-width="40"/>'
  + bust("bro", 250, 236, 1, extra_under=f'<text x="0" y="300" text-anchor="middle" font-family="Verdana, Arial, sans-serif" font-weight="700" font-size="110" fill="#fff" stroke="{K}" stroke-width="4">7</text>')
  + f'<g transform="translate(250 236)">{arms}{hand(214, -40)}{ball}'
    f'<path d="M138 -190 q-20 20 -14 60" fill="none" stroke="{K}" stroke-width="6"/><path d="M290 -182 q24 26 14 66" fill="none" stroke="{K}" stroke-width="6"/></g>')

# ---------- p6 sister: hugging a teddy bear ----------
p = PEOPLE["sis"]
teddy = (f'<g transform="translate(0 300)">'
         f'<ellipse cx="0" cy="70" rx="80" ry="72" fill="#c98a4b" stroke="{K}" stroke-width="{W}"/>'
         f'<ellipse cx="0" cy="80" rx="42" ry="38" fill="#f1d3a8" stroke="{K}" stroke-width="4"/>'
         f'<circle cx="-50" cy="-62" r="24" fill="#c98a4b" stroke="{K}" stroke-width="{W}"/><circle cx="50" cy="-62" r="24" fill="#c98a4b" stroke="{K}" stroke-width="{W}"/>'
         f'<circle cx="-50" cy="-62" r="11" fill="#f1d3a8"/><circle cx="50" cy="-62" r="11" fill="#f1d3a8"/>'
         f'<circle cx="0" cy="-16" r="62" fill="#c98a4b" stroke="{K}" stroke-width="{W}"/>'
         f'<ellipse cx="0" cy="6" rx="26" ry="20" fill="#f1d3a8" stroke="{K}" stroke-width="4"/>'
         f'<ellipse cx="0" cy="-2" rx="9" ry="7" fill="{K}"/><path d="M0 4 V14 M-10 18 Q0 24 10 18" fill="none" stroke="{K}" stroke-width="4"/>'
         f'<circle cx="-22" cy="-28" r="7" fill="{K}"/><circle cx="22" cy="-28" r="7" fill="{K}"/>'
         f'<path d="M-30 44 L0 56 L30 44 L30 70 L0 58 L-30 70 Z" fill="#ef4b3c" stroke="{K}" stroke-width="4"/>'
         '</g>')
arms = sleeve("M-150 190 Q-170 330 -60 350", p["shirt"]) + sleeve("M150 190 Q170 330 60 350", p["shirt"])
hearts = "".join(f'<path transform="translate({x} {y}) scale({s})" d="M0 18 C-30 -4 -26 -28 -10 -28 C-3 -28 0 -22 0 -18 C0 -22 3 -28 10 -28 C26 -28 30 -4 0 18 Z" fill="#ff5fa2" stroke="{K}" stroke-width="3"/>'
                 for x, y, s in ((90, 110, 1.3), (510, 90, 1.1), (520, 250, .9), (80, 270, .8)))
pages["p6"] = svg("#f1e6ff", hearts + bust("sis", 300, 216)
  + f'<g transform="translate(300 216)">{teddy}{arms}{hand(-58, 352)}{hand(58, 352)}</g>')

# ---------- p7 grandfather: fishing ----------
p = PEOPLE["gpa"]
fish = (f'<g transform="translate(520 330) rotate(80)">'
        f'<ellipse cx="0" cy="0" rx="46" ry="26" fill="#5ec8ef" stroke="{K}" stroke-width="5"/>'
        f'<path d="M40 0 L72 -22 L72 22 Z" fill="#5ec8ef" stroke="{K}" stroke-width="5"/>'
        f'<circle cx="-24" cy="-6" r="5" fill="{K}"/><path d="M0 -16 Q8 0 0 16" fill="none" stroke="{K}" stroke-width="3"/></g>')
rod_tip = (575, 52)
gx, gy = 300, 222
pages["p7"] = svg("#e6f7e9",
  '<path d="M0 520 Q150 490 300 520 T600 520 V600 H0 Z" fill="#7cc6ee"/>'
  + bust("gpa", gx, gy)
  + f'<line x1="{rod_tip[0]}" y1="{rod_tip[1]}" x2="520" y2="290" stroke="{K}" stroke-width="3"/>' + fish
  + f'<g transform="translate({gx} {gy})">'
  + sleeve("M150 190 Q190 300 116 300", p["shirt"]) + sleeve("M-150 190 Q-150 330 60 346", p["shirt"])
  + f'<path d="M30 372 L{rod_tip[0]-gx} {rod_tip[1]-gy}" stroke="{K}" stroke-width="14"/><path d="M30 372 L{rod_tip[0]-gx} {rod_tip[1]-gy}" stroke="#d4a14a" stroke-width="7"/>'
  + f'<circle cx="78" cy="330" r="16" fill="#9aa3ad" stroke="{K}" stroke-width="4"/>'
  + hand(116, 300) + hand(58, 346) + '</g>')

# ---------- p8 grandmother: knitting ----------
p = PEOPLE["gma"]
knit = (f'<path d="M-70 300 H70 V400 H-70 Z" fill="#ef4b3c" stroke="{K}" stroke-width="{W}"/>'
        + "".join(f'<path d="M{x} 306 l10 14 l10 -14 M{x} 330 l10 14 l10 -14 M{x} 354 l10 14 l10 -14 M{x} 378 l10 14 l10 -14" fill="none" stroke="#b3261e" stroke-width="3"/>' for x in range(-62, 62, 22))
        + f'<path d="M-150 250 L60 310 M150 250 L-60 310" stroke="{K}" stroke-width="12"/><path d="M-150 250 L60 310 M150 250 L-60 310" stroke="#ffd23f" stroke-width="6"/>'
        + f'<circle cx="-150" cy="250" r="10" fill="#ffd23f" stroke="{K}" stroke-width="4"/><circle cx="150" cy="250" r="10" fill="#ffd23f" stroke="{K}" stroke-width="4"/>')
yarn = (f'<g transform="translate(110 500)"><circle r="56" fill="#ef4b3c" stroke="{K}" stroke-width="6"/>'
        f'<path d="M-50 -20 Q0 -40 50 -20 M-54 6 Q0 -16 54 6 M-44 32 Q0 12 44 32 M-20 -52 Q-36 0 -14 54" fill="none" stroke="#b3261e" stroke-width="4"/></g>'
        f'<path d="M140 456 Q170 400 230 470" fill="none" stroke="#ef4b3c" stroke-width="5"/>')
pages["p8"] = svg("#fff0e0",
  bust("gma", 300, 216)
  + f'<g transform="translate(300 216)">'
  + sleeve("M-150 190 Q-170 260 -92 250", p["shirt"]) + sleeve("M150 190 Q170 260 92 250", p["shirt"])
  + '<g transform="translate(0 -50)">' + knit + '</g>' + hand(-92, 246) + hand(92, 246) + '</g>' + yarn)

# ---------- p9 me: cheering ----------
p = PEOPLE["me"]
rays = "".join(f'<path d="M300 300 L{300+700*__import__("math").cos(a/100):.0f} {300+700*__import__("math").sin(a/100):.0f} L{300+700*__import__("math").cos(a/100+.22):.0f} {300+700*__import__("math").sin(a/100+.22):.0f} Z" fill="#ffe98a"/>' for a in range(0, 628, 44))
sparkles = "".join(f'<path transform="translate({x} {y}) scale({s})" d="M0 -22 L6 -7 L22 -7 L9 3 L14 19 L0 9 L-14 19 L-9 3 L-22 -7 L-6 -7 Z" fill="{c}" stroke="{K}" stroke-width="3"/>'
                   for x, y, s, c in ((80, 330, 1.2, "#ff5fa2"), (520, 340, 1.1, "#2f9be1"), (300, 60, 1.0, "#3fae49"), (60, 520, .9, "#7c4dff"), (540, 520, .9, "#ef4b3c")))
pages["p9"] = svg("#fff6c2", rays + sparkles + bust("me", 300, 250, .95)
  + f'<g transform="translate(300 250) scale(.95)">'
  + sleeve("M-150 190 Q-224 120 -200 -10", p["shirt"]) + sleeve("M150 190 Q224 120 200 -10", p["shirt"])
  + hand(-200, -24, 30) + hand(200, -24, 30) + '</g>')

# ---------- p10 family and me ----------
house = (f'<path d="M150 230 L300 110 L450 230 Z" fill="#ef4b3c" stroke="{K}" stroke-width="6"/>'
         f'<rect x="170" y="225" width="260" height="200" fill="#ffe3a3" stroke="{K}" stroke-width="6"/>')
grp = (bust("gpa", 82, 196, .5) + bust("gma", 518, 196, .5) + bust("dad", 222, 176, .54) + bust("mom", 378, 176, .54)
       + bust("bro", 130, 352, .46) + bust("sis", 470, 352, .44) + bust("me", 300, 362, .48))
bunting = "".join(f'<path d="M{x} {38 + (x-30)*(570-x)/2600:.0f} l22 0 l-11 30 z" fill="{c}" stroke="{K}" stroke-width="3"/>'
                  for x, c in zip(range(30, 570, 36), ["#ef4b3c", "#ffd23f", "#2f9be1", "#3fae49", "#ff5fa2"] * 4))
pages["p10"] = svg("#dff1ff",
  '<path d="M20 36 Q300 160 580 36" fill="none" stroke="#2b2118" stroke-width="3"/>' + bunting
  + '<rect x="0" y="420" width="600" height="180" fill="#8bd46a"/>' + grp)

# ---------- cover: family tree ----------
def medal(who, x, y, r=56, sc=.43, ring="#ffd23f"):
    cid = f"m{who}"
    return (f'<circle cx="{x}" cy="{y}" r="{r+8}" fill="{ring}" stroke="{K}" stroke-width="6"/>'
            f'<clipPath id="{cid}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff8e8"/>'
            f'<g clip-path="url(#{cid})"><g transform="translate({x} {y+12}) scale({sc})">{body(PEOPLE[who])}{head(PEOPLE[who])}</g></g>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{K}" stroke-width="5"/>')
leaves = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#4cb85c" stroke="{K}" stroke-width="6"/>' for x, y, r in
                 ((300, 150, 130), (160, 220, 110), (440, 220, 110), (200, 330, 100), (400, 330, 100), (300, 300, 120)))
leaves_fill = "".join(f'<circle cx="{x}" cy="{y}" r="{r-3}" fill="#4cb85c"/>' for x, y, r in
                 ((300, 150, 130), (160, 220, 110), (440, 220, 110), (200, 330, 100), (400, 330, 100), (300, 300, 120)))
pages["cover"] = svg("#e9f6ff",
  '<rect x="0" y="500" width="600" height="100" fill="#8bd46a"/><path d="M0 500 H600" stroke="#2b2118" stroke-width="6"/>'
  + f'<path d="M262 520 Q270 430 250 380 L350 380 Q330 430 338 520 Q300 530 262 520 Z" fill="#a86b3c" stroke="{K}" stroke-width="6"/>'
  + leaves + leaves_fill
  + medal("gpa", 225, 110) + medal("gma", 375, 110)
  + medal("dad", 135, 235) + medal("me", 300, 232, 62, .47, "#ff9f1c") + medal("mom", 465, 235)
  + medal("bro", 205, 360) + medal("sis", 395, 360))

for name, s in pages.items():
    open(f"{OUT}/{name}.svg", "w").write(s)
print("ok", list(pages))
