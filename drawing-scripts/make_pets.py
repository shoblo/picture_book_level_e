import os, math
OUT = "/home/claude/site/books/pets"
os.makedirs(OUT, exist_ok=True)
K = "#2b2118"
S = f'stroke="{K}" stroke-width="6"'

def svg(bg, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600">\n'
            f'<defs><clipPath id="card"><rect width="600" height="600" rx="40"/></clipPath></defs>\n'
            f'<g clip-path="url(#card)" stroke-linejoin="round" stroke-linecap="round">\n'
            f'<rect width="600" height="600" fill="{bg}"/>\n{body}\n</g>\n</svg>\n')

FLOOR = lambda c: f'<path d="M0 480 Q300 450 600 480 V600 H0 Z" fill="{c}"/>'

def critter(x, y, s, kind):
    c, belly = {"cat": ("#ff9f43", "#ffe0bd"), "dog": ("#c98a4b", "#f3dcb8"), "bunny": ("#e9e3dc", "#fff"),
                "mouse": ("#a7a2a9", "#e6e1e8"), "hamster": ("#f0a35e", "#fff2de")}[kind]
    o = f'stroke="{K}" stroke-width="6"'
    g = []
    # tail (behind)
    if kind == "cat":   g.append(f'<path d="M60 -40 Q140 -40 130 -130" fill="none" stroke="{K}" stroke-width="30"/><path d="M60 -40 Q140 -40 130 -130" fill="none" stroke="{c}" stroke-width="18"/>')
    if kind == "dog":   g.append(f'<path d="M60 -50 Q120 -70 120 -120" fill="none" stroke="{K}" stroke-width="28"/><path d="M60 -50 Q120 -70 120 -120" fill="none" stroke="{c}" stroke-width="16"/>')
    if kind == "mouse": g.append(f'<path d="M60 -20 Q160 0 170 -80 Q176 -120 150 -130" fill="none" stroke="{K}" stroke-width="14"/><path d="M60 -20 Q160 0 170 -80 Q176 -120 150 -130" fill="none" stroke="#ff9fb0" stroke-width="6"/>')
    # body
    g.append(f'<ellipse cx="0" cy="-70" rx="78" ry="72" fill="{c}" {o}/><ellipse cx="0" cy="-58" rx="48" ry="50" fill="{belly}"/>')
    g.append(f'<ellipse cx="-40" cy="-4" rx="30" ry="14" fill="{c}" {o}/><ellipse cx="40" cy="-4" rx="30" ry="14" fill="{c}" {o}/>')
    # ears (behind head)
    if kind == "cat":
        g.append(f'<path d="M-66 -200 L-60 -276 L-10 -232 Z M66 -200 L60 -276 L10 -232 Z" fill="{c}" {o}/><path d="M-54 -214 L-52 -252 L-28 -230 Z M54 -214 L52 -252 L28 -230 Z" fill="#ff9fb0"/>')
    if kind == "bunny":
        g.append(f'<ellipse cx="-34" cy="-290" rx="26" ry="74" transform="rotate(-10 -34 -290)" fill="{c}" {o}/><ellipse cx="34" cy="-290" rx="26" ry="74" transform="rotate(10 34 -290)" fill="{c}" {o}/>'
                 '<ellipse cx="-34" cy="-286" rx="12" ry="54" transform="rotate(-10 -34 -286)" fill="#ffc2d4"/><ellipse cx="34" cy="-286" rx="12" ry="54" transform="rotate(10 34 -286)" fill="#ffc2d4"/>')
    if kind == "mouse":
        g.append(f'<circle cx="-62" cy="-232" r="40" fill="{c}" {o}/><circle cx="62" cy="-232" r="40" fill="{c}" {o}/><circle cx="-62" cy="-232" r="24" fill="#ffc2d4"/><circle cx="62" cy="-232" r="24" fill="#ffc2d4"/>')
    if kind == "hamster":
        g.append(f'<circle cx="-50" cy="-226" r="20" fill="{c}" {o}/><circle cx="50" cy="-226" r="20" fill="{c}" {o}/><circle cx="-50" cy="-226" r="10" fill="#ffc2d4"/><circle cx="50" cy="-226" r="10" fill="#ffc2d4"/>')
    # head
    g.append(f'<ellipse cx="0" cy="-180" rx="72" ry="64" fill="{c}" {o}/>')
    if kind == "hamster":
        g.append(f'<ellipse cx="0" cy="-160" rx="60" ry="40" fill="{belly}"/>')
    if kind == "dog":
        g.append(f'<ellipse cx="34" cy="-196" rx="22" ry="20" fill="#7a4f2a"/>')
        g.append(f'<path d="M-62 -224 Q-104 -210 -92 -140 Q-70 -150 -58 -190 Z M62 -224 Q104 -210 92 -140 Q70 -150 58 -190 Z" fill="#7a4f2a" {o}/>')
        g.append(f'<ellipse cx="0" cy="-150" rx="34" ry="24" fill="{belly}"/>')
    # face
    for sx in (-1, 1):
        g.append(f'<circle cx="{sx*28}" cy="-188" r="10" fill="{K}"/><circle cx="{sx*28+3}" cy="-192" r="3.5" fill="#fff"/>')
    nose = "#ff7a9a" if kind in ("cat", "bunny", "mouse", "hamster") else K
    g.append(f'<ellipse cx="0" cy="-164" rx="9" ry="7" fill="{nose}" stroke="{K}" stroke-width="3"/>')
    g.append(f'<path d="M-14 -148 Q-7 -140 0 -150 Q7 -140 14 -148" fill="none" stroke="{K}" stroke-width="4"/>')
    if kind == "dog":
        g.append(f'<path d="M-6 -144 Q0 -122 8 -144 Z" fill="#ff7a9a" stroke="{K}" stroke-width="3"/>')
    if kind == "bunny":
        g.append(f'<rect x="-8" y="-146" width="16" height="12" rx="3" fill="#fff" stroke="{K}" stroke-width="3"/>')
    if kind in ("cat", "bunny", "mouse", "hamster"):
        g.append(f'<path d="M-30 -160 H-76 M-30 -152 L-72 -140 M30 -160 H76 M30 -152 L72 -140" stroke="{K}" stroke-width="3"/>')
    g.append('<ellipse cx="-46" cy="-162" rx="11" ry="7" fill="#ff8fa3" opacity=".6"/><ellipse cx="46" cy="-162" rx="11" ry="7" fill="#ff8fa3" opacity=".6"/>')
    # paws in front
    g.append(f'<ellipse cx="-26" cy="-34" rx="16" ry="20" fill="{c}" {o}/><ellipse cx="26" cy="-34" rx="16" ry="20" fill="{c}" {o}/>')
    if kind == "cat":
        g.append(f'<path d="M-20 -224 l8 14 M0 -226 v16 M20 -224 l-8 14" stroke="#d9782a" stroke-width="5"/>')
    return f'<g transform="translate({x} {y}) scale({s})">' + "".join(g) + '</g>'

def bird(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-40 40 L-100 150 L-60 150 L-10 60 Z" fill="#38b6c9" {S}/>'
            f'<ellipse cx="0" cy="0" rx="72" ry="84" fill="#5ad1e0" {S}/><ellipse cx="10" cy="30" rx="44" ry="50" fill="#d6f6fa"/>'
            f'<path d="M-60 -10 Q-110 40 -60 80 Q-30 40 -60 -10 Z" fill="#38b6c9" {S}/>'
            f'<circle cx="20" cy="-42" r="11" fill="{K}"/><circle cx="23" cy="-46" r="4" fill="#fff"/>'
            f'<path d="M50 -40 L90 -26 L50 -12 Z" fill="#ff9f1c" {S}/>'
            f'<path d="M-6 -82 q4 -30 22 -36 M8 -80 q14 -22 34 -20" fill="none" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-20 80 v20 M20 80 v20" stroke="{K}" stroke-width="7"/>'
            '<ellipse cx="44" cy="-14" rx="10" ry="6" fill="#ff8fa3" opacity=".7"/></g>')

def goldfish(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M-50 0 L-100 -40 Q-90 0 -100 40 Z" fill="#ff7a1a" {S}/>'
            f'<ellipse cx="0" cy="0" rx="62" ry="40" fill="#ff9f1c" {S}/>'
            f'<path d="M-10 -38 Q10 -70 30 -36 Z" fill="#ff7a1a" {S}/>'
            f'<circle cx="34" cy="-8" r="9" fill="{K}"/><circle cx="36" cy="-11" r="3" fill="#fff"/>'
            f'<path d="M50 12 q6 -2 8 -8" fill="none" stroke="{K}" stroke-width="4"/>'
            f'<path d="M-6 -20 q-14 20 0 40" fill="none" stroke="#ff7a1a" stroke-width="5"/></g>')

def turtle(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M110 -40 Q170 -80 190 -40 Q200 -10 150 -10 Z" fill="#8fd16a" {S}/>'
            f'<circle cx="168" cy="-50" r="8" fill="{K}"/><path d="M176 -28 q8 0 12 -6" fill="none" stroke="{K}" stroke-width="4"/>'
            + "".join(f'<ellipse cx="{lx}" cy="0" rx="22" ry="26" fill="#8fd16a" {S}/>' for lx in (-80, 80))
            + f'<path d="M-120 -20 L-150 -6 L-118 4 Z" fill="#8fd16a" {S}/>'
            f'<path d="M-130 -10 Q-130 -130 0 -130 Q130 -130 130 -10 Z" fill="#3f8f3a" {S}/>'
            f'<path d="M-130 -10 H130" stroke="{K}" stroke-width="6"/><path d="M-120 -10 H120 V4 H-120 Z" fill="#e6c25a" {S}/>'
            f'<path d="M-40 -110 L-60 -60 L-20 -20 L20 -20 L60 -60 L40 -110 Z M-60 -60 L-120 -50 M60 -60 L120 -50 M-20 -20 L-40 -10 M20 -20 L40 -10" fill="#5aa84a" stroke="{K}" stroke-width="5"/></g>')

def cloud(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="#fff"><circle cx="-30" cy="0" r="24"/><circle cx="0" cy="-12" r="30"/>'
            '<circle cx="32" cy="0" r="24"/><rect x="-54" y="0" width="110" height="24" rx="12"/></g>')
def heart(x, y, s=1, c="#ff5fa2"):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0 18 C-30 -4 -26 -28 -10 -28 C-3 -28 0 -22 0 -18 C0 -22 3 -28 10 -28 C26 -28 30 -4 0 18 Z" fill="{c}" stroke="{K}" stroke-width="3"/>'

pages = {}
pages["cover"] = svg("#fff3d6", FLOOR("#ffd9a8") + heart(300, 70, 1.4) + heart(90, 140) + heart(510, 150)
  + critter(150, 480, .75, "cat") + critter(450, 480, .75, "dog") + critter(300, 520, .85, "bunny"))
yarn = (f'<circle cx="460" cy="470" r="46" fill="#7c4dff" {S}/><path d="M420 450 Q460 430 500 450 M416 476 Q460 456 504 476 M428 500 Q460 486 492 500" fill="none" stroke="#5a2fd6" stroke-width="4"/>'
        '<path d="M420 490 Q380 520 350 500" fill="none" stroke="#7c4dff" stroke-width="5"/>')
pages["p3"] = svg("#e9f6ff", FLOOR("#cfe3f2") + critter(260, 500, 1.05, "cat") + yarn)
bone = f'<g transform="translate(470 500) rotate(-20)"><rect x="-50" y="-12" width="100" height="24" fill="#fff" {S}/>' + "".join(f'<circle cx="{sx*50}" cy="{sy*14}" r="16" fill="#fff" {S}/>' for sx in (-1, 1) for sy in (-1, 1)) + '<rect x="-48" y="-10" width="96" height="20" fill="#fff"/></g>'
pages["p4"] = svg("#e3f7e0", FLOOR("#8bd46a") + cloud(480, 90) + critter(260, 500, 1.05, "dog") + bone)
carrot = (f'<g transform="translate(470 470) rotate(30)"><path d="M-20 -60 L20 -60 L0 70 Z" fill="#ff8a1f" {S}/>'
          f'<path d="M-10 -60 Q-30 -100 -16 -110 M0 -60 V-110 M10 -60 Q30 -100 16 -110" fill="none" stroke="#3f8f3a" stroke-width="10"/></g>')
pages["p5"] = svg("#fff0f6", FLOOR("#8bd46a") + critter(260, 520, 1.0, "bunny") + carrot)
pages["p6"] = svg("#fff8d6",
  f'<rect x="80" y="400" width="440" height="22" rx="10" fill="#a86b3c" {S}/><path d="M80 410 L40 600 M520 410 L560 600" stroke="{K}" stroke-width="10"/>'
  + bird(300, 290, 1.25) + '<g fill="#ffd23f">' + "".join(f'<circle cx="{x}" cy="{y}" r="7"/>' for x, y in ((100, 120), (500, 110), (520, 300), (90, 320))) + '</g>')
bowl = (f'<path d="M140 220 Q60 340 140 480 Q300 560 460 480 Q540 340 460 220 Z" fill="#bfe6ff" fill-opacity=".85" {S}/>'
        f'<path d="M150 250 H450" stroke="{K}" stroke-width="6"/><path d="M140 470 Q300 530 460 470 Q300 500 140 470 Z" fill="#e6c79a"/>'
        f'<path d="M210 470 Q200 400 230 340 M230 470 Q250 400 236 360 M380 470 Q370 420 400 370" fill="none" stroke="#3f8f3a" stroke-width="10"/>'
        + goldfish(310, 360, 1.1) + '<g fill="#fff" stroke="#9cc9e6" stroke-width="3"><circle cx="380" cy="300" r="9"/><circle cx="396" cy="270" r="6"/></g>'
        f'<path d="M180 300 q-10 40 6 80" fill="none" stroke="#fff" stroke-width="10" opacity=".7"/>')
pages["p7"] = svg("#fff3d6", '<rect x="0" y="500" width="600" height="100" fill="#c98a4b"/>' + bowl)
cheese = f'<path d="M400 500 L540 500 L540 420 Z" fill="#ffd23f" {S}/><circle cx="500" cy="470" r="10" fill="#e0a83a"/><circle cx="520" cy="445" r="7" fill="#e0a83a"/>'
pages["p8"] = svg("#f1e6ff", FLOOR("#e6c79a") + critter(250, 510, .95, "mouse") + cheese)
lettuce = f'<path d="M430 500 Q420 440 470 440 Q500 410 530 450 Q570 460 550 500 Z" fill="#8fd16a" {S}/><path d="M480 500 V450" stroke="#3f8f3a" stroke-width="4"/>'
pages["p9"] = svg("#e3f7e0", FLOOR("#8bd46a") + cloud(120, 100) + turtle(250, 430, 1.1) + lettuce)
seeds = "".join(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="14" transform="rotate({r} {x} {y})" fill="#3a2a20" stroke="#fff" stroke-width="2"/>' for (x, y), r in zip(((460, 500), (490, 510), (520, 495), (475, 525), (505, 535)), (30, -20, 40, -40, 10)))
pages["p10"] = svg("#fff3d6", FLOOR("#ffd9a8")
  + f'<circle cx="300" cy="300" r="200" fill="none" stroke="#9aa3ad" stroke-width="14" opacity=".5"/>'
  + critter(270, 500, 1.0, "hamster") + seeds)

for n, s in pages.items():
    open(f"{OUT}/{n}.svg", "w").write(s)
print("ok")
