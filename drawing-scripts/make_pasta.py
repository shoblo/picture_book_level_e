import os, math, random, sys
sys.path.insert(0, "/home/claude")
import make_family as F
OUT = "/home/claude/site/books/pasta"
os.makedirs(OUT, exist_ok=True)
K = "#2b2118"
S = f'stroke="{K}" stroke-width="6"'
Y, YD = "#ffd66b", "#e0a83a"
random.seed(7)

def svg(bg, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600">\n'
            f'<defs><clipPath id="card"><rect width="600" height="600" rx="40"/></clipPath></defs>\n'
            f'<g clip-path="url(#card)" stroke-linejoin="round" stroke-linecap="round">\n'
            f'<rect width="600" height="600" fill="{bg}"/>\n{body}\n</g>\n</svg>\n')

def strands(paths, c, w=9):
    return (f'<g fill="none" stroke="{K}" stroke-width="{w+6}">' + "".join(f'<path d="{d}"/>' for d in paths) + '</g>'
            f'<g fill="none" stroke="{c}" stroke-width="{w}">' + "".join(f'<path d="{d}"/>' for d in paths) + '</g>')

def nest(cx, cy, rx, ry, c, n=16, w=9):
    es = []
    for i in range(n):
        dx, dy = random.uniform(-.35, .35)*rx, random.uniform(-.35, .35)*ry
        a, b = random.uniform(.45, .7)*rx, random.uniform(.45, .7)*ry
        es.append(f'<ellipse cx="{cx+dx:.0f}" cy="{cy+dy:.0f}" rx="{a:.0f}" ry="{b:.0f}" transform="rotate({random.randint(-25,25)} {cx+dx:.0f} {cy+dy:.0f})"/>')
    return (f'<g fill="none" stroke="{K}" stroke-width="{w+5}">' + "".join(es) + '</g>'
            f'<g fill="none" stroke="{c}" stroke-width="{w}">' + "".join(es) + '</g>')

def penne(x, y, rot, s=1, c=Y):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M-60 -26 L50 -26 L70 26 L-40 26 Z" fill="{c}" {S}/>'
            + "".join(f'<path d="M{-50+i*16} -24 L{-30+i*16} 24" stroke="{YD}" stroke-width="3"/>' for i in range(7))
            + f'<ellipse cx="60" cy="0" rx="12" ry="26" fill="{YD}" {S}/><ellipse cx="60" cy="0" rx="5" ry="13" fill="#b07a20"/></g>')

def fusilli(x, y, rot, c, s=1):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<rect x="-50" y="-20" width="100" height="40" rx="18" fill="{c}" {S}/>'
            + "".join(f'<path d="M{-40+i*20} -20 Q{-24+i*20} 0 {-40+i*20} 20" fill="none" stroke="{K}" stroke-width="4"/>' for i in range(5))
            + '</g>')

def bowl(cx, cy, w=200, c="#2f9be1"):
    return (f'<path d="M{cx-w} {cy} H{cx+w} Q{cx+w-20} {cy+120} {cx} {cy+124} Q{cx-w+20} {cy+120} {cx-w} {cy} Z" fill="{c}" {S}/>'
            f'<path d="M{cx-w+40} {cy+40} H{cx+w-40}" stroke="#fff" stroke-width="6" opacity=".5"/>')

def plate(cx, cy, rx=200, ry=50):
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#fff" {S}/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{rx-40}" ry="{ry-14}" fill="none" stroke="#cfe3f2" stroke-width="5"/>')

pages = {}

# cover: shelf of jars
def jar(x, y, fill):
    return (f'<rect x="{x}" y="{y}" width="120" height="150" rx="22" fill="#e9f6ff" {S}/>'
            f'<rect x="{x+16}" y="{y-24}" width="88" height="30" rx="8" fill="#ef4b3c" {S}/>'
            f'<g clip-path="url(#card)">{fill}</g>'
            f'<path d="M{x+16} {y+20} v100" stroke="#fff" stroke-width="8" opacity=".7"/>')
cover_body = (f'<rect x="20" y="300" width="560" height="22" fill="#a86b3c" {S}/><rect x="20" y="540" width="560" height="22" fill="#a86b3c" {S}/>'
  + jar(60, 150, "".join(penne(120, 200 + i*30, 20 - i*25, .45) for i in range(4)))
  + jar(240, 150, "".join(fusilli(300, 190 + i*32, (i*40) % 90 - 30, ["#ffd66b", "#ef4b3c", "#6cc04a"][i % 3], .45) for i in range(4)))
  + jar(420, 150, strands([f"M{440+i*10} 290 L{440+i*10} 180" for i in range(9)], Y, 5))
  + jar(150, 390, nest(210, 460, 40, 50, "#ef4b3c", 10, 6))
  + jar(330, 390, nest(390, 460, 40, 50, "#6cc04a", 10, 6))
  + '<g fill="#ffd23f"><circle cx="40" cy="60" r="6"/><circle cx="560" cy="80" r="8"/></g>')
pages["cover"] = svg("#fff3d6", cover_body)

# p3: long pasta (a fork lifting one very long noodle out of a bowl)
long_n = strands(["M300 80 C340 160 250 220 300 300 C350 380 260 400 300 430",
                  "M310 84 C360 170 280 240 320 320 C360 400 300 410 320 430",
                  "M292 84 C240 160 330 230 280 310 C240 380 290 410 270 430"], Y, 10)
fork = (f'<rect x="292" y="20" width="16" height="70" rx="6" fill="#9aa3ad" {S}/>'
        + "".join(f'<rect x="{x}" y="80" width="8" height="40" rx="4" fill="#9aa3ad" stroke="{K}" stroke-width="4"/>' for x in (280, 296, 312)))
pages["p3"] = svg("#eaf6ff", bowl(300, 420) + nest(300, 430, 150, 26, Y, 14, 9) + long_n + fork
  + f'<path d="M120 120 V40 M100 60 l20 -20 20 20 M480 120 V40 M460 60 l20 -20 20 20" fill="none" stroke="{K}" stroke-width="6"/>')

# p4: short pasta (a pile of penne)
pile = [(180, 420, 10), (300, 440, -20), (420, 420, 30), (240, 360, -40), (370, 360, 15), (300, 290, -10), (160, 330, 60), (450, 330, -60), (300, 500, 5), (180, 500, -15), (430, 500, 20)]
pages["p4"] = svg("#fff3d6", plate(300, 500, 260, 70) + "".join(penne(x, y, r, 1.05) for x, y, r in pile))

# p5: red pasta
random.seed(11)
pages["p5"] = svg("#fff0f6", plate(300, 400, 240, 80) + nest(300, 330, 170, 120, "#ef4b3c", 26, 9)
  + nest(300, 320, 110, 70, "#ff6b4a", 12, 9))

# p6: green pasta on a wooden spoon
random.seed(5)
spoon = (f'<g transform="rotate(-30 300 300)"><rect x="285" y="380" width="30" height="260" rx="14" fill="#a86b3c" {S}/>'
         f'<ellipse cx="300" cy="260" rx="150" ry="170" fill="#c0563a" {S}/><ellipse cx="300" cy="260" rx="120" ry="140" fill="#9a3f28"/></g>')
pages["p6"] = svg("#e3f7e0", spoon + nest(290, 250, 100, 100, "#8fd16a", 20, 10))

# p7: wide pasta (lasagna sheets)
def sheet(x, y, rot, w=150, h=400):
    wav = "".join(f" q8 -10 16 0" for _ in range(int(w/16)))
    return (f'<g transform="translate({x} {y}) rotate({rot})">'
            f'<path d="M0 0{wav} V{h} H0 Z" fill="{Y}" {S}/>'
            f'<path d="M20 30 V{h-30} M{w-20} 30 V{h-30}" stroke="{YD}" stroke-width="4"/></g>')
pages["p7"] = svg("#eaf6ff", sheet(110, 110, -8) + sheet(230, 90, 4) + sheet(350, 110, 10)
  + f'<path d="M60 300 H20 M30 290 l-10 10 10 10 M540 300 H580 M570 290 l10 10 -10 10" fill="none" stroke="{K}" stroke-width="6"/>')

# p8: thin pasta (a bundle tied with a ribbon)
thin = strands([f"M{230+i*10} 80 Q{235+i*10} 300 {225+i*10} 530" for i in range(15)], Y, 4)
pages["p8"] = svg("#fff8e6", thin
  + f'<rect x="210" y="280" width="190" height="40" rx="10" fill="#ef4b3c" {S}/>'
  + f'<path d="M300 300 L250 250 L240 300 Z M300 300 L360 250 L370 300 Z" fill="#ef4b3c" {S}/><circle cx="305" cy="300" r="14" fill="#ff6b4a" {S}/>')

# p9: curly pasta spilling from a jar
random.seed(3)
spill = "".join(fusilli(random.randint(170, 560), random.randint(380, 560), random.randint(-60, 60), random.choice(["#ffd66b", "#ef4b3c", "#6cc04a", "#ff9f1c"]), .8) for _ in range(14))
pages["p9"] = svg("#f1e6ff",
  f'<g transform="rotate(-60 160 300)"><rect x="80" y="180" width="170" height="230" rx="30" fill="#e9f6ff" {S}/><rect x="104" y="150" width="122" height="40" rx="10" fill="#ef4b3c" {S}/></g>'
  + fusilli(170, 320, 30, "#6cc04a", .8) + fusilli(140, 380, -20, "#ffd66b", .8) + spill)

# p10: yummy pasta (a happy kid with spaghetti and red sauce)
random.seed(9)
yum = (plate(300, 520, 250, 60) + nest(300, 488, 170, 40, Y, 16, 8)
       + f'<path d="M230 470 Q300 420 370 470 Q330 500 300 490 Q260 500 230 470 Z" fill="#d63a2a" {S}/>'
       + '<g fill="#7a2a1a"><circle cx="280" cy="462" r="12"/><circle cx="320" cy="466" r="10"/></g>')
pages["p10"] = svg("#fff3d6",
  '<g fill="#ffd23f"><circle cx="80" cy="90" r="10"/><circle cx="520" cy="110" r="12"/><circle cx="500" cy="300" r="8"/></g>'
  + F.bust("me", 300, 200, .9) + yum
  + f'<path d="M120 200 q-20 20 0 40 M480 200 q20 20 0 40" fill="none" stroke="{K}" stroke-width="6"/>')

for n, s in pages.items():
    open(f"{OUT}/{n}.svg", "w").write(s)
print("ok")
