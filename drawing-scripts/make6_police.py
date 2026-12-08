"""Police Officers — new pictures for Picture books 6th.
Friendly officers at work: a police car with flashing lights, a detective with a magnifying glass and a
notepad, a training classroom with a big book of laws and a safety poster, officers in blue, tan and green
uniforms, a hat rack of caps and helmets, officers wearing them, a car and officers on foot, a horse, a
bicycle, a helicopter and a boat, an officer stopping traffic, and an officer helping a lost girl find Mom.
Moving parts: eyes blink, the car lights twinkle, the rotor spins, the horse's tail wags, waves drift."""
from b6lib import *

BLUE, TAN, GREEN = "#2f4f9a", "#c9a77a", "#4f7a3a"

def campaignhat(c="#8a5a33"):
    return f'<ellipse cx="0" cy="-60" rx="150" ry="28" fill="{c}" {O}/><path d="M-70 -60 L-50 -150 L0 -130 L50 -150 L70 -60 Z" fill="{c}" {O}/><path d="M-70 -76 H70" stroke="{K}" stroke-width="8"/><path d="M0 -112 l10 12 l-4 14 h-12 l-4 -14 Z" fill="#ffd23f" {O4}/>'

def motohelmet(c="#ffffff"):
    return f'<path d="M-110 -20 Q-120 -160 0 -160 Q120 -160 110 -20 Z" fill="{c}" {O}/><path d="M-110 -40 H110" stroke="{BLUE}" stroke-width="14"/><rect x="-80" y="-34" width="160" height="30" rx="10" fill="#7cc7ff" fill-opacity=".5" {O4}/>'

def ballcap(c=GREEN):
    return f'<path d="M-104 -40 Q-108 -140 0 -144 Q108 -140 104 -40 Z" fill="{c}" {O}/><path d="M60 -50 Q140 -50 160 -30 L100 -30 Z" fill="{c}" {O}/><circle cx="0" cy="-100" r="16" fill="#ffd23f" {O4}/>'

def officer(who, x, y, s=.6, c=BLUE, hat=None, expr="happy", wave=False, over=""):
    return person(who, x, y, s, expr=expr, wave=wave, hat=policecap() if hat is None else hat, over=badge() + over, colors=uniform(c))

def policecar(x, y, s=1, flip=False):
    f = -1 if flip else 1
    g = (f'<path d="M-200 -40 V-100 Q-196 -120 -170 -124 L-110 -130 L-60 -200 H80 L130 -130 L180 -120 Q206 -112 206 -86 V-40 Z" fill="#fff" {O}/>'
         f'<path d="M-200 -86 H206 V-56 H-200 Z" fill="{BLUE}"/><path d="M-200 -40 V-100 Q-196 -120 -170 -124 L-110 -130 L-60 -200 H80 L130 -130 L180 -120 Q206 -112 206 -86 V-40 Z" fill="none" {O}/>'
         f'<path d="M-46 -186 H-4 V-134 H-90 Z M14 -186 H72 L110 -134 H14 Z" fill="#cfeaff" {O4}/>' + text(0, -62, "POLICE", 28, "#fff")
         + part("twinkle", f'<rect x="-40" y="-224" width="40" height="24" rx="6" fill="#ef3b2c" {O4}/>') + f'<rect x="0" y="-224" width="40" height="24" rx="6" fill="#2f9be1" {O4}/>'
         + "".join(f'<circle cx="{wx}" cy="-36" r="40" fill="#3d4b5c" {O}/><circle cx="{wx}" cy="-36" r="14" fill="#d7dde3"/>' for wx in (-120, 120)))
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{g}</g>'

def magnifier(hx=92, hy=-226):
    return f'<path d="M{hx} {hy} L{hx + 40} {hy - 60}" stroke="{K}" stroke-width="14"/><circle cx="{hx + 66}" cy="{hy - 96}" r="40" fill="#cfeaff" fill-opacity=".6" stroke="{K}" stroke-width="10"/>'

def notepad(hx=-92, hy=-226):
    return f'<rect x="{hx - 30}" y="{hy - 70}" width="60" height="80" rx="6" fill="#fff6c8" {O4}/><path d="M{hx - 18} {hy - 46} h36 M{hx - 18} {hy - 30} h36 M{hx - 18} {hy - 14} h24" stroke="#7d8794" stroke-width="4"/>'

def helicopter(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M60 -40 H200 L220 -70 H240 L230 -20 H60 Z" fill="{BLUE}" {O}/>'
            f'<ellipse cx="0" cy="-40" rx="110" ry="70" fill="{BLUE}" {O}/><path d="M-90 -60 Q-60 -100 0 -100 V-40 H-100 Z" fill="#cfeaff" {O4}/>' + text(20, -20, "POLICE", 22, "#fff")
            + f'<path d="M-60 30 H80 M-40 10 V30 M60 10 V30" stroke="{K}" stroke-width="8"/><path d="M0 -110 V-130" stroke="{K}" stroke-width="10"/>'
            + part("spin", f'<path d="M-170 -134 H170" stroke="{K}" stroke-width="12"/>', "50% 50%") + '</g>')

def policeboat(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-150 -50 H160 L120 10 H-130 Z" fill="#fff" {O}/><path d="M-148 -30 H154" stroke="{BLUE}" stroke-width="14"/>'
            f'<rect x="-60" y="-110" width="110" height="60" rx="10" fill="#fff" {O}/><rect x="-44" y="-98" width="80" height="30" rx="6" fill="#cfeaff" {O4}/>' + part("twinkle", f'<rect x="-20" y="-132" width="40" height="20" rx="6" fill="#ef3b2c" {O4}/>') + '</g>')

def panel(x, y, w, h, bg, inner, cid):
    return (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22"/></clipPath><g clip-path="url(#{cid})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>{inner}</g>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="none" {O}/>')

P = {}
# cover: a smiling officer waves beside her police car
P["cover"] = svg("#dff3ff", street("#dff3ff", 470) + skyline(470, seed=7) + policecar(370, 580, .8) + officer("aunt", 120, 590, .62, wave=True))

# p3 help people, keep us safe: the police car cruises by the school crossing, lights flashing
P["p3"] = svg("#dff3ff", street("#dff3ff", 450) + house(-20, 450, 200, 160, "#ffd27a", "#ef6f6c") + policecar(380, 560, 1.0)
    + person("sam", 120, 590, .45, wave=True) + part("twinkle", f'<path d="M300 300 l-30 -20 M380 290 v-36 M460 300 l30 -20" stroke="#ef3b2c" stroke-width="8"/>'))

# p4 solve crimes: a detective officer studies footprints with a magnifying glass and takes notes
prints = "".join(f'<ellipse cx="{x}" cy="{y}" rx="16" ry="26" fill="#8a5a33" opacity=".6" transform="rotate(20 {x} {y})"/>' for x, y in ((420, 560), (470, 520), (510, 470), (560, 430)))
P["p4"] = svg("#e6f7d8", yard("#e6f7d8", 400) + prints + officer("uncle", 220, 590, .7, over=magnifier() + notepad()) + text(480, 120, "?", 80, "#7c4dff"))

# p5 learn about laws: in a classroom a trainee officer reads a big book of laws under a "Safety first" poster
P["p5"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 470, None) + f'<rect x="330" y="60" width="230" height="120" rx="10" fill="#fff" {O}/>' + text(445, 110, "SAFETY", 36, "#ef3b2c") + text(445, 155, "FIRST", 36, "#2f9be1")
    + table(260, 600, 360, 150, "#e8b468") + cut_below(officer("ben", 260, 640, .66), 450, "trainee") + bigbook(260, 440, .8, "#2f4f9a")
    + officer("teacher", 500, 590, .6, wave=True))

# p6 special clothes: three officers side by side in blue, tan and green
P["p6"] = svg("#eef3ff", f'<rect width="600" height="600" fill="#eef3ff"/><rect y="490" width="600" height="110" fill="#c7cfd8"/>'
    + officer("dad", 130, 590, .66, BLUE) + officer("aunt", 300, 590, .64, TAN, campaignhat()) + officer("uncle", 470, 590, .66, GREEN, ballcap()))

# p7 hats: a cap, a campaign hat, a motorcycle helmet and a green cap on a wall of pegs
pegs = "".join(f'<rect x="{x - 8}" y="{y}" width="16" height="40" rx="6" fill="#a0683a" {O4}/>' for x, y in ((150, 230), (450, 230), (150, 480), (450, 480)))
P["p7"] = svg("#fff1d6", f'<rect width="600" height="600" fill="#fff1d6"/>' + pegs + f'<g transform="translate(150 310) scale(.8)">{policecap()}</g><g transform="translate(450 330) scale(.7)">{campaignhat()}</g>'
    + f'<g transform="translate(150 570) scale(.65)">{motohelmet()}</g><g transform="translate(450 570) scale(.7)">{ballcap()}</g>')

# p8 here are some police hats: four officers' smiling faces, each in a different hat
P["p8"] = svg("#eef3ff", f'<rect width="600" height="600" fill="#eef3ff"/>' + "".join(cut_below(bust(w, x, y, .55, hat=h), y + 140, f"h{i}") for i, (w, x, y, h) in enumerate(
    (("ben", 160, 170, campaignhat()), ("dad", 440, 170, motohelmet()), ("aunt", 160, 420, ballcap()), ("uncle", 440, 420, policecap())))))

# p9 cars or walk: officers patrol on foot past their parked car
P["p9"] = svg("#dff3ff", street("#dff3ff", 470) + skyline(470, seed=8) + policecar(150, 570, .6) + officer("ben", 360, 590, .55) + officer("aunt", 480, 590, .55, wave=True))

# p10 other ways: four panels — a horse, a bicycle, a helicopter and a boat
P["p10"] = svg("#ffffff", panel(15, 15, 280, 280, "#e6f7d8", cut_below(bust("uncle", 150, 120, .3, hat=policecap(), over=badge(-40, -40)), 190, "rider") + horse(150, 280, .45), "q1")
    + panel(305, 15, 280, 280, "#dff3ff", V.bike(445, 270, .7, BLUE, (ROSTER["ben"][0], ROSTER["ben"][1], BLUE)), "q2")
    + panel(15, 305, 280, 280, "#cfe6ff", cloud(80, 360, .5) + helicopter(155, 480, .6), "q3")
    + panel(305, 305, 280, 280, "#5ab8e6", policeboat(445, 520, .75) + part("drift", '<path d="M330 560 q20 -10 40 0 M500 570 q20 -10 40 0" fill="none" stroke="#fff" stroke-width="6"/>'), "q4"))

# p11 direct traffic: an officer at the crossing holds up a hand; a red car stops, a yellow car waits
P["p11"] = svg("#dff3ff", street("#dff3ff", 430) + V.familycar(110, 580, .6, "#ef4b3c") + V.familycar(500, 580, .6, "#ffd23f")
    + officer("dad", 300, 590, .68, wave=True, over=f'<path d="M-70 -380 L70 -260 M70 -380 L-70 -260" stroke="#fff36b" stroke-width="12"/>') + text(300, 90, "STOP", 50, "#ef3b2c", extra=f'stroke="{K}" stroke-width="2"'))

# p12 lost children: an officer kneels by a crying girl and points to her mom running over
P["p12"] = svg("#e6f7d8", yard("#e6f7d8", 430) + tree(80, 460, .6) + person("zoe", 220, 590, .48, expr="sad") + cut_below(officer("aunt", 340, 680, .64), 600, "kneel")
    + person("mom", 520, 590, .62, wave=True, expr="excited") + heart(430, 200, .5) + text(160, 110, "?", 70, "#7c4dff"))

save("police-officers", P)
