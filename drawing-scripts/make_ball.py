import os, math
OUT = "/home/claude/site/books/play-ball"
os.makedirs(OUT, exist_ok=True)
K = "#2b2118"
S = f'stroke="{K}" stroke-width="6"'

def svg(bg, body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600">\n'
            f'<defs><clipPath id="card"><rect width="600" height="600" rx="40"/></clipPath>{defs}</defs>\n'
            f'<g clip-path="url(#card)" stroke-linejoin="round" stroke-linecap="round">\n'
            f'<rect width="600" height="600" fill="{bg}"/>\n{body}\n</g>\n</svg>\n')

def clip(id_, cx, cy, r):
    return f'<clipPath id="{id_}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>'
def shadow(cx, cy, rx):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{rx*.18:.0f}" fill="{K}" opacity=".15"/>'

def beach(cx, cy, r, id_="bb"):
    cols = ["#ef4b3c", "#fff", "#2f9be1", "#ffd23f", "#fff", "#3fae49"]
    segs = "".join(f'<path d="M{cx} {cy-r} Q{cx + (i-2.5)*r*.75:.0f} {cy} {cx} {cy+r} Q{cx + (i-1.5)*r*.75:.0f} {cy} {cx} {cy-r} Z" fill="{c}"/>' for i, c in enumerate(cols))
    return (f'<g clip-path="url(#{id_})"><circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff"/>'
            f'<rect x="{cx-r}" y="{cy-r}" width="{r*.42:.0f}" height="{2*r}" fill="#ef4b3c"/><rect x="{cx-r*.58:.0f}" y="{cy-r}" width="{r*.36:.0f}" height="{2*r}" fill="#fff"/>'
            f'<rect x="{cx-r*.22:.0f}" y="{cy-r}" width="{r*.44:.0f}" height="{2*r}" fill="#2f9be1"/><rect x="{cx+r*.22:.0f}" y="{cy-r}" width="{r*.36:.0f}" height="{2*r}" fill="#ffd23f"/>'
            f'<rect x="{cx+r*.58:.0f}" y="{cy-r}" width="{r*.42:.0f}" height="{2*r}" fill="#3fae49"/></g>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" {S}/><circle cx="{cx}" cy="{cy-r+18}" r="14" fill="#fff" {S}/>'
            f'<path d="M{cx-r*.55:.0f} {cy-r*.5:.0f} q20 -30 60 -36" fill="none" stroke="#fff" stroke-width="12" opacity=".6"/>')

def baseball(cx, cy, r):
    st = "".join(f'<path d="M{cx-r*.62+math.sin(t)*14:.0f} {cy+math.cos(t)*0:.0f}" />' for t in [0])
    seam = lambda sx: f'<path d="M{cx+sx*r*.55:.0f} {cy-r*.8:.0f} Q{cx+sx*r*.2:.0f} {cy} {cx+sx*r*.55:.0f} {cy+r*.8:.0f}" fill="none" stroke="#ef4b3c" stroke-width="6"/>'
    stitches = "".join(f'<path d="M{cx+sx*(r*.42+ (abs(k)*r*.012)):.0f} {cy+k*r*.13:.0f} l{sx*-16} -8 M{cx+sx*(r*.42+(abs(k)*r*.012)):.0f} {cy+k*r*.13:.0f} l{sx*16} -8" stroke="#ef4b3c" stroke-width="4"/>' for sx in (-1, 1) for k in range(-5, 6))
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fffaf0" {S}/>' + seam(-1) + seam(1) + stitches

def basket(cx, cy, r):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ff8a1f" {S}/>'
            f'<path d="M{cx-r} {cy} H{cx+r} M{cx} {cy-r} V{cy+r} M{cx-r*.7:.0f} {cy-r*.7:.0f} Q{cx-r*.2:.0f} {cy} {cx-r*.7:.0f} {cy+r*.7:.0f} M{cx+r*.7:.0f} {cy-r*.7:.0f} Q{cx+r*.2:.0f} {cy} {cx+r*.7:.0f} {cy+r*.7:.0f}" fill="none" stroke="{K}" stroke-width="5"/>')

def football(cx, cy, rx, ry, rot=-20):
    shape = f"M{cx-rx} {cy} C{cx-rx*.55:.0f} {cy-ry*1.3:.0f} {cx+rx*.55:.0f} {cy-ry*1.3:.0f} {cx+rx} {cy} C{cx+rx*.55:.0f} {cy+ry*1.3:.0f} {cx-rx*.55:.0f} {cy+ry*1.3:.0f} {cx-rx} {cy} Z"
    return (f'<g transform="rotate({rot} {cx} {cy})"><path d="{shape}" fill="#8a4a24" {S}/>'
            f'<path d="M{cx-rx*.6:.0f} {cy-ry*.6:.0f} Q{cx-rx*.68:.0f} {cy} {cx-rx*.6:.0f} {cy+ry*.6:.0f} M{cx+rx*.6:.0f} {cy-ry*.6:.0f} Q{cx+rx*.68:.0f} {cy} {cx+rx*.6:.0f} {cy+ry*.6:.0f}" fill="none" stroke="#fff" stroke-width="10"/>'
            f'<path d="M{cx-rx*.28:.0f} {cy-ry*.3:.0f} H{cx+rx*.28:.0f}" stroke="#fff" stroke-width="8"/>'
            + "".join(f'<path d="M{cx+k*rx*.09:.0f} {cy-ry*.48:.0f} v{ry*.36:.0f}" stroke="#fff" stroke-width="7"/>' for k in range(-2, 3)) + '</g>')

def tennis(cx, cy, r):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#d7ef3a" {S}/>'
            f'<path d="M{cx-r*.85:.0f} {cy-r*.5:.0f} Q{cx-r*.1:.0f} {cy} {cx-r*.85:.0f} {cy+r*.5:.0f} M{cx+r*.85:.0f} {cy-r*.5:.0f} Q{cx+r*.1:.0f} {cy} {cx+r*.85:.0f} {cy+r*.5:.0f}" fill="none" stroke="#fff" stroke-width="8"/>')

def golf(cx, cy, r):
    dim = "".join(f'<circle cx="{cx+x:.0f}" cy="{cy+y:.0f}" r="5" fill="#dfe6ec"/>' for x in range(-r+16, r-10, 24) for y in range(-r+16, r-10, 24) if x*x+y*y < (r-14)**2)
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" {S}/>' + dim + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" {S}/>'

def soccer(cx, cy, r, id_="sc"):
    pent = lambda x, y, s: "M" + " L".join(f"{x+s*math.cos(a-math.pi/2):.0f} {y+s*math.sin(a-math.pi/2):.0f}" for a in [i*2*math.pi/5 for i in range(5)]) + " Z"
    spots = [(cx, cy, r*.3)] + [(cx + r*.78*math.cos(a-math.pi/2), cy + r*.78*math.sin(a-math.pi/2), r*.26) for a in [i*2*math.pi/5 for i in range(5)]]
    lines = "".join(f'<path d="M{cx + r*.3*math.cos(a-math.pi/2):.0f} {cy + r*.3*math.sin(a-math.pi/2):.0f} L{cx + r*.55*math.cos(a-math.pi/2):.0f} {cy + r*.55*math.sin(a-math.pi/2):.0f}" stroke="{K}" stroke-width="4"/>' for a in [i*2*math.pi/5 for i in range(5)])
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" {S}/><g clip-path="url(#{id_})">'
            + "".join(f'<path d="{pent(x, y, s)}" fill="{K}"/>' for x, y, s in spots) + lines + '</g>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" {S}/>')

def volley(cx, cy, r, id_="vb"):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" {S}/><g clip-path="url(#{id_})" fill="none" stroke="{K}" stroke-width="5">'
            f'<path d="M{cx} {cy} Q{cx-r*.2:.0f} {cy-r*.7:.0f} {cx-r*.6:.0f} {cy-r*.9:.0f}"/><path d="M{cx} {cy} Q{cx+r*.7:.0f} {cy-r*.1:.0f} {cx+r*.9:.0f} {cy+r*.5:.0f}"/>'
            f'<path d="M{cx} {cy} Q{cx-r*.4:.0f} {cy+r*.6:.0f} {cx-r*.95:.0f} {cy+r*.3:.0f}"/>'
            f'<path d="M{cx-r*.25:.0f} {cy-r*.3:.0f} Q{cx-r*.6:.0f} {cy-r*.5:.0f} {cx-r*.95:.0f} {cy-r*.2:.0f}"/><path d="M{cx+r*.3:.0f} {cy+r*.05:.0f} Q{cx+r*.5:.0f} {cy-r*.4:.0f} {cx+r*.3:.0f} {cy-r*.95:.0f}"/>'
            f'<path d="M{cx-r*.15:.0f} {cy+r*.35:.0f} Q{cx+r*.2:.0f} {cy+r*.8:.0f} {cx+r*.6:.0f} {cy+r*.8:.0f}"/></g>'
            f'<path d="M{cx} {cy} Q{cx-r*.4:.0f} {cy+r*.6:.0f} {cx-r*.95:.0f} {cy+r*.3:.0f} L{cx-r*.8:.0f} {cy+r*.6:.0f} Q{cx-r*.3:.0f} {cy+r*.95:.0f} {cx+r*.1:.0f} {cy+r*.6:.0f} Z" fill="#2f9be1" opacity=".55" clip-path="url(#{id_})"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" {S}/>')

def cloud(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="#fff"><circle cx="-30" cy="0" r="24"/><circle cx="0" cy="-12" r="30"/>'
            '<circle cx="32" cy="0" r="24"/><rect x="-54" y="0" width="110" height="24" rx="12"/></g>')
def motion(x, y):
    return f'<path d="M{x} {y} q-20 24 0 48 M{x-22} {y-8} q-24 32 0 64" fill="none" stroke="{K}" stroke-width="6"/>'

pages = {}
# cover: a toy box full of balls
pages["cover"] = svg("#fff3d6",
  basket(180, 250, 70) + soccer(310, 230, 66, "c1") + tennis(420, 260, 50) + beach(250, 150, 60, "c2") + golf(470, 190, 30)
  + f'<path d="M80 300 H520 L490 540 H110 Z" fill="#ef4b3c" {S}/><path d="M80 300 H520" stroke="{K}" stroke-width="10"/>'
  + '<g fill="#ffd23f" stroke="#2b2118" stroke-width="4">' + "".join(f'<path transform="translate({x} 420) scale(1.2)" d="M0 -22 L6 -7 L22 -7 L9 3 L14 19 L0 9 L-14 19 L-9 3 L-22 -7 L-6 -7 Z"/>' for x in (200, 300, 400)) + '</g>',
  clip("c1", 310, 230, 66) + clip("c2", 250, 150, 60))
pages["p3"] = svg("#bfe6ff",
  '<rect x="0" y="380" width="600" height="220" fill="#f6dba0"/><path d="M0 380 q50 -20 100 0 t100 0 t100 0 t100 0 t100 0 t100 0" fill="#5ec8ef"/>'
  + cloud(110, 90) + '<circle cx="510" cy="90" r="40" fill="#ffd23f"/>' + shadow(300, 500, 140) + beach(300, 330, 160), clip("bb", 300, 330, 160))
pages["p4"] = svg("#e3f7e0", '<path d="M0 460 Q300 430 600 460 V600 H0 Z" fill="#8bd46a"/>'
  + f'<g transform="rotate(30 470 360)"><path d="M460 120 L480 120 L496 520 Q470 540 444 520 Z" fill="#e0a868" {S}/></g>'
  + shadow(270, 500, 130) + baseball(270, 320, 160))
pages["p5"] = svg("#e9f6ff",
  f'<rect x="380" y="60" width="200" height="130" rx="8" fill="#fff" {S}/><rect x="440" y="110" width="80" height="60" fill="none" stroke="#ef4b3c" stroke-width="6"/>'
  f'<path d="M430 190 H530" stroke="#ff8a1f" stroke-width="12"/><path d="M440 196 L456 260 L504 260 L520 196 M456 196 L470 260 M488 196 L480 260 M504 196 L490 260" fill="none" stroke="#9aa3ad" stroke-width="4"/>'
  + '<rect x="0" y="470" width="600" height="130" fill="#e0a868"/>' + shadow(260, 520, 130) + basket(260, 340, 160) + motion(80, 300))
pages["p6"] = svg("#d9f2ff", '<rect x="0" y="380" width="600" height="220" fill="#6cc04a"/>'
  + '<path d="M0 450 H600 M0 530 H600" stroke="#fff" stroke-width="8"/>' + cloud(120, 100) + shadow(300, 500, 150)
  + football(300, 320, 200, 105))
racket = (f'<g transform="rotate(-20 300 330)"><rect x="285" y="470" width="30" height="140" rx="12" fill="#3a2a20" {S}/>'
          f'<path d="M300 470 L270 430 M300 470 L330 430" stroke="#7c4dff" stroke-width="16"/>'
          f'<ellipse cx="300" cy="300" rx="150" ry="170" fill="#fff" fill-opacity=".5" stroke="#7c4dff" stroke-width="22"/>'
          + "".join(f'<path d="M{x} {300 - 170*math.sqrt(max(0, 1-((x-300)/150)**2)):.0f} V{300 + 170*math.sqrt(max(0, 1-((x-300)/150)**2)):.0f}" stroke="#9aa3ad" stroke-width="3"/>' for x in range(170, 431, 26))
          + "".join(f'<path d="M{300 - 150*math.sqrt(max(0, 1-((y-300)/170)**2)):.0f} {y} H{300 + 150*math.sqrt(max(0, 1-((y-300)/170)**2)):.0f}" stroke="#9aa3ad" stroke-width="3"/>' for y in range(150, 451, 26))
          + '</g>')
pages["p7"] = svg("#e8f3ff", racket + tennis(310, 250, 90) + motion(170, 140))
pages["p8"] = svg("#d9f2ff", '<path d="M0 360 Q300 320 600 360 V600 H0 Z" fill="#7cc65a"/>' + cloud(140, 100)
  + f'<ellipse cx="440" cy="420" rx="60" ry="18" fill="#2b2118"/><path d="M440 420 V160" stroke="{K}" stroke-width="8"/><path d="M440 160 L530 190 L440 220 Z" fill="#ef4b3c" {S}/>'
  + f'<path d="M200 530 L220 466 H240 L260 530 Z" fill="#ff5fa2" {S}/>' + golf(230, 380, 90))
net = "".join(f'<path d="M{x} 360 V560" stroke="#fff" stroke-width="3"/>' for x in range(0, 601, 30)) + "".join(f'<path d="M0 {y} H600" stroke="#fff" stroke-width="3"/>' for y in range(360, 561, 30))
pages["p9"] = svg("#d9f2ff", '<rect x="0" y="300" width="600" height="300" fill="#6cc04a"/>'
  + f'<rect x="60" y="160" width="480" height="200" fill="none" stroke="#fff" stroke-width="16"/><rect x="60" y="160" width="480" height="200" fill="none" stroke="{K}" stroke-width="3"/>'
  + "".join(f'<path d="M{x} 170 V350" stroke="#fff" stroke-width="2" opacity=".7"/>' for x in range(80, 540, 26))
  + shadow(300, 540, 130) + soccer(300, 420, 120), clip("sc", 300, 420, 120))
pages["p10"] = svg("#d9f2ff", '<rect x="0" y="500" width="600" height="100" fill="#f6dba0"/>' + cloud(470, 90)
  + f'<rect x="0" y="380" width="600" height="20" fill="#fff" {S}/>'
  + "".join(f'<path d="M{x} 400 V500" stroke="#fff" stroke-width="3"/>' for x in range(0, 601, 25)) + "".join(f'<path d="M0 {y} H600" stroke="#fff" stroke-width="3"/>' for y in range(425, 501, 25))
  + f'<rect x="20" y="360" width="16" height="240" fill="#9aa3ad" {S}/><rect x="564" y="360" width="16" height="240" fill="#9aa3ad" {S}/>'
  + volley(300, 220, 130) + motion(130, 140), clip("vb", 300, 220, 130))

for n, s in pages.items():
    open(f"{OUT}/{n}.svg", "w").write(s)
print("ok")
