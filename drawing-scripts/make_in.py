import os, math, random
OUT = "/home/claude/site/books/in"
os.makedirs(OUT, exist_ok=True)
K = "#2b2118"
S = f'stroke="{K}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
FUR, FACE = "#8b5a2b", "#f6d2a2"

def monkey(x, y, s=1, arms="up", rot=0):
    """My monkey: brown, cream face, red striped shirt. (x, y) = middle of body."""
    if arms == "up":
        A = ("M-42 -5 Q-100 -40 -112 -150", "M42 -5 Q100 -40 112 -150"); H = ((-112, -156), (112, -156))
    elif arms == "wave":
        A = ("M-42 -5 Q-70 20 -70 50", "M42 -5 Q100 -40 112 -150"); H = ((-70, 54), (112, -156))
    else:
        A = ("M-42 -5 Q-70 20 -70 50", "M42 -5 Q70 20 70 50"); H = ((-70, 54), (70, 54))
    arm = lambda d: f'<path d="{d}" fill="none" stroke="{K}" stroke-width="28" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{FUR}" stroke-width="17" stroke-linecap="round"/>'
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
      f'<path d="M40 45 C110 60 130 -10 100 -40 C85 -55 70 -40 82 -30" fill="none" stroke="{K}" stroke-width="20" stroke-linecap="round"/>'
      f'<path d="M40 45 C110 60 130 -10 100 -40 C85 -55 70 -40 82 -30" fill="none" stroke="{FUR}" stroke-width="10" stroke-linecap="round"/>'
      f'<ellipse cx="-28" cy="72" rx="22" ry="30" fill="{FUR}" {S}/><ellipse cx="28" cy="72" rx="22" ry="30" fill="{FUR}" {S}/>'
      f'<ellipse cx="-32" cy="98" rx="20" ry="11" fill="{FACE}" {S}/><ellipse cx="32" cy="98" rx="20" ry="11" fill="{FACE}" {S}/>'
      + arm(A[0]) + arm(A[1]) +
      f'<circle cx="{H[0][0]}" cy="{H[0][1]}" r="13" fill="{FACE}" {S}/><circle cx="{H[1][0]}" cy="{H[1][1]}" r="13" fill="{FACE}" {S}/>'
      f'<ellipse cx="0" cy="25" rx="54" ry="58" fill="#ef3b2d" {S}/>'
      '<path d="M-50 5 H50 M-54 28 H54 M-50 52 H50" stroke="#fff" stroke-width="8"/>'
      f'<ellipse cx="0" cy="25" rx="54" ry="58" fill="none" {S}/>'
      f'<circle cx="-60" cy="-80" r="22" fill="{FUR}" {S}/><circle cx="60" cy="-80" r="22" fill="{FUR}" {S}/>'
      f'<circle cx="-60" cy="-80" r="11" fill="{FACE}"/><circle cx="60" cy="-80" r="11" fill="{FACE}"/>'
      f'<circle cx="0" cy="-82" r="56" fill="{FUR}" {S}/>'
      f'<path d="M-6 -118 q6 -22 18 -16" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round"/>'
      f'<path d="M0 -102 C-14 -116 -46 -112 -44 -84 C-42 -60 -30 -40 0 -36 C30 -40 42 -60 44 -84 C46 -112 14 -116 0 -102 Z" fill="{FACE}"/>'
      f'<circle cx="-18" cy="-86" r="8" fill="{K}"/><circle cx="18" cy="-86" r="8" fill="{K}"/><circle cx="-15" cy="-89" r="3" fill="#fff"/><circle cx="21" cy="-89" r="3" fill="#fff"/>'
      f'<ellipse cx="-5" cy="-68" rx="3" ry="2.5" fill="{K}"/><ellipse cx="5" cy="-68" rx="3" ry="2.5" fill="{K}"/>'
      f'<path d="M-20 -56 q20 18 40 0" fill="#c2453a" stroke="{K}" stroke-width="4" stroke-linejoin="round"/>'
      '<circle cx="-30" cy="-64" r="7" fill="#ff8fa3" opacity=".5"/><circle cx="30" cy="-64" r="7" fill="#ff8fa3" opacity=".5"/>'
      '</g>')

def svg(bg, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600">\n<rect width="600" height="600" rx="40" fill="{bg}"/>\n{body}\n</svg>\n'
def wheel(cx, cy, r, hub="#d9dde3"):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{K}"/><circle cx="{cx}" cy="{cy}" r="{r*.45:.0f}" fill="{hub}" stroke="{K}" stroke-width="4"/>'
SUN = '<circle cx="520" cy="85" r="40" fill="#ffd23f"/>'
CLOUD = lambda x, y: f'<g fill="#fff"><circle cx="{x}" cy="{y}" r="24"/><circle cx="{x+28}" cy="{y-10}" r="30"/><circle cx="{x+58}" cy="{y}" r="22"/></g>'
random.seed(5)

pages = {}
# cover: monkey popping out of a big box
pages["cover"] = svg("#fff1d6", '<rect x="0" y="470" width="600" height="130" fill="#e9c79a"/>'
  + monkey(300, 250, 1.15, "up")
  + f'<path d="M150 300 H450 V520 H150 Z" fill="#d7a35f" {S}/><path d="M150 300 L110 250 L280 250 L300 300 Z M450 300 L490 250 L320 250 L300 300 Z" fill="#c48a43" {S}/>'
  + '<path d="M300 320 V500" stroke="#b07a35" stroke-width="5"/><rect x="250" y="380" width="100" height="40" rx="6" fill="#fff4e0" stroke="#2b2118" stroke-width="4"/>'
  + '<path d="M268 400 h64" stroke="#ef3b2d" stroke-width="6" stroke-linecap="round"/>')
# p3: in the car — little yellow convertible
pages["p3"] = svg("#dff2ff", SUN + CLOUD(60, 90) + '<rect x="0" y="470" width="600" height="130" fill="#7f8893"/><path d="M0 540 H600" stroke="#fff" stroke-width="8" stroke-dasharray="40 30"/>'
  + monkey(260, 300, .95, "wave")
  + f'<path d="M60 470 V400 Q60 370 95 365 L170 360 L200 330 H330 L360 360 L500 368 Q545 372 545 410 V470 Z" fill="#ffd23f" {S}/>'
  + f'<path d="M200 335 L170 362 H215 Z" fill="#cfeaff" {S}/><path d="M300 360 v100" stroke="{K}" stroke-width="5"/>'
  + f'<rect x="520" y="395" width="24" height="18" rx="4" fill="#fff4e0" stroke="{K}" stroke-width="4"/><rect x="62" y="395" width="16" height="16" rx="4" fill="#ef3b2d" stroke="{K}" stroke-width="4"/>'
  + wheel(150, 470, 44) + wheel(450, 470, 44))
# p4: in the wagon — green toy wagon in the park
leaves = "".join(f'<path transform="translate({random.randint(30,570)} {random.randint(60,300)}) rotate({random.randint(0,360)})" d="M0 -14 C10 -6 10 6 0 14 C-10 6 -10 -6 0 -14 Z" fill="{random.choice(["#ff9f1c","#ef3b2d","#ffd23f"])}" stroke="{K}" stroke-width="3"/>' for _ in range(8))
pages["p4"] = svg("#eaf6ff", '<path d="M0 450 q300 -40 600 0 v150 h-600 z" fill="#8bd46a"/>' + leaves
  + monkey(300, 330, .95, "up")
  + f'<path d="M140 380 H460 L440 470 H160 Z" fill="#3fae49" {S}/><path d="M160 410 H440" stroke="#2f8a3b" stroke-width="6"/>'
  + f'<path d="M140 400 Q90 410 60 470" fill="none" stroke="{K}" stroke-width="10" stroke-linecap="round"/><rect x="40" y="462" width="40" height="16" rx="8" fill="#ffd23f" stroke="{K}" stroke-width="5"/>'
  + wheel(200, 480, 30, "#ffd23f") + wheel(400, 480, 30, "#ffd23f"))
# p5: in the boat — red sailboat on the sea
pages["p5"] = svg("#dff2ff", SUN + CLOUD(50, 100) + '<rect x="0" y="420" width="600" height="180" fill="#2f9be1"/>'
  + f'<path d="M330 80 V380" stroke="{K}" stroke-width="10"/><path d="M340 95 L500 360 H340 Z" fill="#fff" {S}/><path d="M330 70 l40 14 l-40 14 z" fill="#ffd23f" {S}/>'
  + monkey(230, 330, .85, "wave")
  + f'<path d="M80 380 H540 L480 470 H140 Z" fill="#ef3b2d" {S}/><path d="M100 405 H525" stroke="#fff" stroke-width="10"/>'
  + '<g fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".8"><path d="M30 500 q25 -14 50 0 t50 0"/><path d="M420 530 q25 -14 50 0 t50 0"/><path d="M220 560 q25 -14 50 0"/></g>')
# p6: in the house — monkey waving from the window
pages["p6"] = svg("#e9f6ff", CLOUD(420, 80) + '<path d="M0 500 h600 v100 h-600 z" fill="#8bd46a"/>'
  + f'<path d="M110 250 L300 110 L490 250 Z" fill="#7c4dff" {S}/><rect x="130" y="245" width="340" height="260" fill="#ffe0a3" {S}/>'
  + f'<rect x="190" y="290" width="200" height="160" rx="10" fill="#cfeaff" {S}/>'
  + monkey(290, 395, .74, "wave")
  + f'<rect x="130" y="450" width="340" height="55" fill="#ffe0a3" {S}/><rect x="180" y="440" width="220" height="18" rx="6" fill="#fff" {S}/>'
  + f'<path d="M190 290 q30 60 0 150 M390 290 q-30 60 0 150" fill="#ff8fa3" {S}/>'
  + '<g stroke="#2b2118" stroke-width="3"><circle cx="160" cy="480" r="12" fill="#ff5fa2"/><circle cx="440" cy="480" r="12" fill="#ffd23f"/></g>')
# p7: in the water — swimming with a ring
pages["p7"] = svg("#dff2ff", SUN + CLOUD(60, 90) + '<path d="M0 300 q300 -40 600 0 v300 h-600 z" fill="#8bd46a"/>'
  + f'<ellipse cx="300" cy="440" rx="280" ry="130" fill="#5ec8ef" {S}/>'
  + monkey(300, 380, .9, "up")
  + '<path d="M60 440 C160 470 440 470 540 440 C560 520 420 565 300 565 C180 565 40 520 60 440 Z" fill="#5ec8ef"/>'
  + f'<ellipse cx="300" cy="430" rx="95" ry="30" fill="none" stroke="{K}" stroke-width="40"/><ellipse cx="300" cy="430" rx="95" ry="30" fill="none" stroke="#ff9f1c" stroke-width="28"/>'
  + '<path d="M215 425 l-12 16 M300 400 v14 M385 425 l12 16 M260 456 l-6 14 M340 456 l6 14" stroke="#fff" stroke-width="10"/>'
  + '<g fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".85"><path d="M120 470 q25 -14 50 0"/><path d="M430 480 q25 -14 50 0"/><path d="M260 520 q25 -14 50 0 t50 0"/></g>')
# p8: in the grass — peeking out of tall grass
blades = lambda y0, c, n, h: "".join(f'<path d="M{x} {y0} q{random.randint(-20,20)} {-h//2} {random.randint(-30,30)} {-h + random.randint(-30,30)} q{random.randint(5,15)} {h//2} {random.randint(15,25)} {h}" fill="{c}" stroke="{K}" stroke-width="4" stroke-linejoin="round"/>' for x in range(-10, 610, 600 // n))
pages["p8"] = svg("#e9f6ff", SUN + CLOUD(60, 90) + blades(600, "#5bbd5e", 20, 300)
  + monkey(300, 360, .95, "up") + blades(600, "#3fae49", 24, 260)
  + f'<g transform="translate(470 220)"><circle r="22" fill="#ef3b2d" {S}/><path d="M0 -22 V22" stroke="{K}" stroke-width="4"/><circle cx="-8" cy="-4" r="5" fill="{K}"/><circle cx="9" cy="8" r="5" fill="{K}"/><circle cy="-24" r="10" fill="{K}"/></g>')
# p9: in the mud — splashing in a mud puddle
splats = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.8:.0f}" fill="#7a5230"/>' for x, y, r in [(140, 300, 12), (470, 280, 14), (110, 380, 9), (500, 360, 10), (190, 250, 8), (420, 230, 9)])
pages["p9"] = svg("#e9f6ff", SUN + '<path d="M0 420 q300 -40 600 0 v180 h-600 z" fill="#8bd46a"/>'
  + f'<ellipse cx="300" cy="490" rx="250" ry="70" fill="#8b5e34" {S}/>'
  + monkey(300, 440, .95, "up")
  + '<path d="M60 490 C140 520 460 520 540 490 C530 545 420 560 300 560 C180 560 70 545 60 490 Z" fill="#8b5e34"/>'
  + '<path d="M120 470 q-10 -40 20 -50 q-5 30 10 45 z M480 470 q10 -40 -20 -50 q5 30 -10 45 z" fill="#7a5230"/>'
  + splats + '<g fill="#7a5230" opacity=".9"><circle cx="250" cy="345" r="9"/><circle cx="345" cy="330" r="7"/><circle cx="300" cy="420" r="10"/></g>')
# p10: in the bathtub — bubbles and a rubber duck
bubbles = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#bfe3f7" stroke-width="3"/>' for x, y, r in
                  [(130, 360, 30), (180, 340, 34), (240, 352, 26), (370, 350, 28), (430, 340, 34), (480, 360, 28), (520, 250, 14), (100, 260, 12), (460, 200, 10), (160, 190, 9), (300, 290, 12)])
pages["p10"] = svg("#e8f7f2", ''.join(f'<rect x="{x}" y="{y}" width="58" height="58" fill="{c}" stroke="#d7ece6" stroke-width="3"/>' for i, (x, y, c) in enumerate(
                  [(x, y, "#d4f0e8" if (x // 60 + y // 60) % 2 else "#ffffff") for y in range(0, 360, 60) for x in range(0, 600, 60)]))
  + f'<rect x="470" y="160" width="30" height="80" rx="8" fill="#b9c2cc" {S}/><path d="M485 240 v20" stroke="#5ec8ef" stroke-width="6" stroke-linecap="round"/>'
  + '<rect x="0" y="470" width="600" height="130" fill="#ffd9a8"/>'
  + monkey(300, 330, .95, "up")
  + f'<path d="M70 360 H530 Q530 480 440 490 H160 Q70 480 70 360 Z" fill="#ffffff" {S}/><rect x="60" y="350" width="480" height="24" rx="12" fill="#fff" {S}/>'
  + f'<path d="M140 488 l-14 40 M460 488 l14 40" stroke="{K}" stroke-width="12" stroke-linecap="round"/><path d="M140 488 l-14 40 M460 488 l14 40" stroke="#ffd23f" stroke-width="6" stroke-linecap="round"/>'
  + bubbles
  + f'<g transform="translate(430 330)"><ellipse cx="0" cy="0" rx="34" ry="22" fill="#ffd23f" {S}/><circle cx="20" cy="-22" r="17" fill="#ffd23f" {S}/><path d="M34 -24 l16 4 l-16 6 z" fill="#ff9f1c" {S}/><circle cx="24" cy="-26" r="4" fill="{K}"/></g>')

for n, s in pages.items():
    open(f"{OUT}/{n}.svg", "w").write(s)
print("ok")
