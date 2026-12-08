"""Doctor Jen — new pictures for Picture books 6th.
Doctor Jen (white coat, stethoscope) sees the whole family in her bright clinic, one at a time: Zoe with a
fever, Jack with a tummy ache, Dad's cough, Mom's sore throat, Grandpa's stiff knees, Grandma's earache, the
whole family waving goodbye, and finally Bowser the dog with a sore paw on his way to the vet.
Moving parts: eyes blink, Bowser's tail wags, cough puffs and hearts bob, the clinic plant sways."""
from b6lib import *

def jen(x, y, s=.6, wave=False, held="", expr="happy"):
    return person("aunt", x, y, s, expr=expr, wave=wave, over=coat() + stethoscope() + held)

def clinic(wall="#e6f7f0", fy=470):
    chart = (f'<rect x="40" y="60" width="110" height="150" rx="6" fill="#fff" {O4}/>' + text(95, 108, "E", 40) + text(95, 146, "F P", 26) + text(95, 176, "T O Z", 18) + text(95, 198, "L P E D", 12))
    return (f'<rect width="600" height="600" fill="{wall}"/><rect y="{fy}" width="600" height="{600 - fy}" fill="#b8d8e8"/><path d="M0 {fy} H600" stroke="{K}" stroke-width="6"/>'
            + chart + f'<rect x="440" y="70" width="120" height="110" rx="8" fill="#fff" {O4}/><path d="M500 70 V180" stroke="{K}" stroke-width="4"/>'
            + f'<path d="M500 95 v40 M480 115 h40" stroke="#ef3b2c" stroke-width="12"/>')

def exambed(x, y, w=300):
    return (f'<rect x="{x - w / 2}" y="{y - 150}" width="{w}" height="40" rx="12" fill="#7cc7ff" {O}/><rect x="{x - w / 2 + 10}" y="{y - 160}" width="{w - 20}" height="14" rx="6" fill="#fff" {O4}/>'
            f'<rect x="{x - w / 2 + 20}" y="{y - 110}" width="20" height="110" fill="#9aa3ad" {O4}/><rect x="{x + w / 2 - 40}" y="{y - 110}" width="20" height="110" fill="#9aa3ad" {O4}/>')

def thermometer(x, y, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot})"><rect x="-6" y="-60" width="12" height="60" rx="6" fill="#fff" {O4}/><circle cx="0" cy="0" r="9" fill="#ef3b2c" {O4}/><path d="M0 -6 V-40" stroke="#ef3b2c" stroke-width="5"/></g>'

def heat(x, y):
    return part("bob", f'<path d="M{x - 30} {y} q-10 -20 0 -40 M{x} {y - 10} q-10 -20 0 -40 M{x + 30} {y} q-10 -20 0 -40" fill="none" stroke="#ef3b2c" stroke-width="6"/>')

def puffs(x, y):
    return part("bob", "".join(f'<circle cx="{x + dx}" cy="{y + dy}" r="{r}" fill="#fff" {O4}/>' for dx, dy, r in ((0, 0, 16), (34, -10, 12), (60, -24, 9))))

def stick(hx, hy):
    """a tongue depressor held at hx, hy"""
    return f'<rect x="{hx - 70}" y="{hy - 8}" width="80" height="14" rx="7" fill="#f2d79a" {O4}/>'

def otoscope(hx, hy):
    return f'<g transform="translate({hx} {hy})"><rect x="-8" y="0" width="16" height="50" rx="6" fill="#3d4b5c" {O4}/><path d="M-4 0 L-30 -24 H-14 L4 -4 Z" fill="#d7dde3" {O4}/></g>'

def sorepaw(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-26" y="-14" width="52" height="28" rx="10" fill="#fff" {O4}/><path d="M-14 -14 V14 M0 -14 V14 M14 -14 V14" stroke="#ef8fa3" stroke-width="4"/></g>'

P = {}
# cover: Doctor Jen waves from her clinic door, stethoscope ready
P["cover"] = svg("#e6f7f0", clinic() + exambed(430, 590, 260) + jen(210, 590, .74, wave=True) + potplant(540, 470, .7))

# p3 fever: Zoe sits on the bed with a thermometer; Doctor Jen reads it, heat lines rise
P["p3"] = svg("#e6f7f0", clinic() + exambed(380, 590, 300) + person("zoe", 380, 430, .5, expr="sad") + thermometer(392, 214, 70) + heat(380, 160)
    + jen(150, 590, .66, held=f'<rect x="80" y="-250" width="50" height="64" rx="6" fill="#fff" {O4}/>'))

# p4 tummy ache: Jack holds his tummy; Doctor Jen listens with her stethoscope
P["p4"] = svg("#fff4e0", clinic("#fff4e0") + exambed(390, 590, 300) + person("jack", 390, 430, .5, expr="sad", over=f'<ellipse cx="0" cy="-250" rx="40" ry="26" fill="#ff8fa3" opacity=".5"/>')
    + jen(170, 590, .66) + f'<path d="M226 440 Q300 420 360 330" fill="none" stroke="{K}" stroke-width="5"/><circle cx="360" cy="330" r="12" fill="#9aa3ad" {O4}/>')

# p5 cough: Dad coughs into his elbow, puffs flying; Doctor Jen hands him a cup of warm tea
P["p5"] = svg("#eaf2ff", clinic("#eaf2ff") + person("dad", 380, 590, .7, expr="sorry") + puffs(310, 200) + soundword(300, 90, "COUGH!", 34, "#fff", -6, "#7cc7ff")
    + jen(150, 590, .62, held=f'<rect x="76" y="-262" width="40" height="44" rx="6" fill="#ff8a1f" {O4}/>'))

# p6 sore throat: Mom says "Ahh" while Doctor Jen looks with a wooden stick
P["p6"] = svg("#f3ecff", clinic("#f3ecff") + cut_below(bust("mom", 400, 300, .95, expr="excited"), 600, "momthroat")
    + jen(150, 640, .74, held=stick(110, -250)) + bubble(470, 110, "Ahh!", 40))

# p7 stiff knees: Grandpa leans on his cane; Doctor Jen checks his knee
cane = f'<path d="M92 -226 V0" stroke="{K}" stroke-width="14"/><path d="M92 -226 V0" stroke="#a0683a" stroke-width="7"/><path d="M92 -226 q0 -30 -30 -30" fill="none" stroke="{K}" stroke-width="14"/>'
P["p7"] = svg("#e6f7f0", clinic() + person("grandpa", 380, 590, .7, expr="sorry", over=cane)
    + part("twinkle", f'<path d="M340 500 l-20 -10 M340 520 l-24 0 M420 500 l20 -10 M420 520 l24 0" stroke="#ef3b2c" stroke-width="6"/>')
    + jen(150, 590, .66))

# p8 earache: Grandma cups her ear; Doctor Jen peeks in with a little ear light
P["p8"] = svg("#fff1f8", clinic("#fff1f8") + grandma(400, 590, .7, expr="sad") + jen(160, 590, .7, held=otoscope(128, -250))
    + part("bob", text(510, 230, "?", 60, "#7c4dff")))

# p9 the whole family waves goodbye; Doctor Jen smiles in the middle and hearts float up
P["p9"] = svg("#e6f7f0", clinic() + grandma(60, 590, .5) + person("grandpa", 140, 590, .5) + person("dad", 230, 590, .52, wave=True)
    + jen(320, 590, .55, wave=True) + person("mom", 410, 590, .5) + person("zoe", 480, 590, .4, wave=True) + person("jack", 550, 590, .38)
    + heart(150, 120, .6) + heart(470, 110, .5) + heart(300, 60, .4))

# p10 Bowser's sore paw: the dog lies on his cushion with a bandaged paw; Zoe points to the vet's paw-print sign
sign = f'<rect x="390" y="90" width="170" height="90" rx="12" fill="#fff" {O}/>' + "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#3fbf7f"/>' for cx, cy, r in ((475, 145, 18), (452, 118, 8), (468, 110, 8), (486, 110, 8), (500, 118, 8)))
P["p10"] = svg("#fff4e0", room("#fff4e0", "#d9a066", 470, None) + sign + f'<ellipse cx="250" cy="540" rx="190" ry="44" fill="#ff8fb1" {O}/>'
    + standdog(250, 540, .8, head_dy=20) + sorepaw(190, 530, 1.0) + person("zoe", 520, 590, .5, wave=True, expr="sad")
    + text(110, 140, "Oh, no!", 52, "#ef3b2c", extra=f'stroke="{K}" stroke-width="2"'))

save("doctor-jen", P)
