import os
OUT = "/home/claude/site/books/counting-letters"
os.makedirs(OUT, exist_ok=True)
K = "#2b2118"
TILE_COLORS = ["#ef4b3c", "#ff9f1c", "#ffd23f", "#3fae49", "#2f9be1", "#7c4dff", "#ff5fa2"]
FONT = "Verdana, 'Trebuchet MS', Arial, sans-serif"

def svg(bg, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600">\n<rect width="600" height="600" rx="40" fill="{bg}"/>\n{body}\n</svg>\n'

def tiles(word, cy, max_size=110, width=540, start_color=0, tilt=True):
    n = len(word); gap = 10
    s = min(max_size, (width - gap * (n - 1)) / n)
    x0 = 300 - (n * s + (n - 1) * gap) / 2
    out = []
    for i, ch in enumerate(word):
        x = x0 + i * (s + gap); c = TILE_COLORS[(i + start_color) % len(TILE_COLORS)]
        rot = ((i % 3) - 1) * 4 if tilt else 0
        ink = K if c == "#ffd23f" else "#ffffff"
        out.append(
          f'<g transform="rotate({rot} {x + s/2:.1f} {cy:.1f})">'
          f'<rect x="{x:.1f}" y="{cy - s/2 + 6:.1f}" width="{s:.1f}" height="{s:.1f}" rx="{s*.18:.1f}" fill="{K}" opacity=".25"/>'
          f'<rect x="{x:.1f}" y="{cy - s/2:.1f}" width="{s:.1f}" height="{s:.1f}" rx="{s*.18:.1f}" fill="{c}" stroke="{K}" stroke-width="5"/>'
          f'<text x="{x + s/2:.1f}" y="{cy + s*.24:.1f}" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="{s*.66:.1f}" fill="{ink}">{ch}</text></g>')
    return "".join(out)

def kid(x, y, sc=1, shirt="#2f9be1", pants="#3b4a8f", hair="#5a3a1e", skin="#f6c9a0", pose="down", hairstyle="short", flip=False):
    """Simple cartoon child; (x, y) = point between the feet."""
    L = lambda d: f'<path d="{d}" fill="none" stroke="{K}" stroke-width="26" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{skin}" stroke-width="15" stroke-linecap="round"/>'
    arms = {
        "down":  ("M-42 -170 L-72 -100", "M42 -170 L72 -100"),
        "wave":  ("M-42 -170 L-72 -100", "M42 -170 Q90 -220 96 -285"),
        "up":    ("M-42 -170 Q-90 -220 -96 -285", "M42 -170 Q90 -220 96 -285"),
        "hold":  ("M-42 -170 Q-40 -120 -8 -125", "M42 -170 Q40 -120 8 -125"),
        "reach": ("M-42 -170 L-72 -100", "M42 -170 Q90 -160 120 -150"),
    }[pose]
    back_hair = ""
    if hairstyle == "long":
        back_hair = f'<path d="M-58 -250 Q-66 -170 -40 -160 H40 Q66 -170 58 -250 Z" fill="{hair}" stroke="{K}" stroke-width="5"/>'
    elif hairstyle == "buns":
        back_hair = f'<circle cx="-52" cy="-290" r="20" fill="{hair}" stroke="{K}" stroke-width="5"/><circle cx="52" cy="-290" r="20" fill="{hair}" stroke="{K}" stroke-width="5"/>'
    t = f"translate({x} {y}) scale({-sc if flip else sc} {sc})"
    return (f'<g transform="{t}" stroke-linejoin="round">'
      f'<rect x="-38" y="-95" width="32" height="95" rx="14" fill="{pants}" stroke="{K}" stroke-width="5"/>'
      f'<rect x="6" y="-95" width="32" height="95" rx="14" fill="{pants}" stroke="{K}" stroke-width="5"/>'
      f'<ellipse cx="-24" cy="-2" rx="22" ry="11" fill="{K}"/><ellipse cx="24" cy="-2" rx="22" ry="11" fill="{K}"/>'
      + L(arms[0]) +
      f'<rect x="-50" y="-190" width="100" height="105" rx="28" fill="{shirt}" stroke="{K}" stroke-width="5"/>'
      + L(arms[1]) + back_hair +
      f'<circle cx="0" cy="-245" r="55" fill="{skin}" stroke="{K}" stroke-width="5"/>'
      f'<path d="M-56 -250 Q-58 -305 0 -306 Q58 -305 56 -250 Q40 -282 8 -276 Q-30 -290 -56 -250 Z" fill="{hair}" stroke="{K}" stroke-width="5"/>'
      f'<circle cx="-19" cy="-240" r="6" fill="{K}"/><circle cx="19" cy="-240" r="6" fill="{K}"/>'
      f'<path d="M-18 -218 Q0 -200 18 -218" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round"/>'
      f'<circle cx="-33" cy="-222" r="8" fill="#ff8fa3" opacity=".6"/><circle cx="33" cy="-222" r="8" fill="#ff8fa3" opacity=".6"/>'
      '</g>')

GRASS = '<path d="M0 470 q300 -40 600 0 v130 h-600 z" fill="#8bd46a"/>'
SUN = lambda x, y: f'<circle cx="{x}" cy="{y}" r="38" fill="#ffd23f"/>'
STAR = lambda x, y, s=1, c="#ffd23f": f'<path transform="translate({x} {y}) scale({s})" d="M0 -22 L6 -7 L22 -7 L9 3 L14 19 L0 9 L-14 19 L-9 3 L-22 -7 L-6 -7 Z" fill="{c}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>'
HEART = lambda x, y, s=1: f'<path transform="translate({x} {y}) scale({s})" d="M0 18 C-30 -4 -26 -28 -10 -28 C-3 -28 0 -22 0 -18 C0 -22 3 -28 10 -28 C26 -28 30 -4 0 18 Z" fill="#ef4b3c" stroke="{K}" stroke-width="3"/>'

pages = {}

# cover: stacked alphabet blocks and a pencil
def block(x, y, s, c, ch, rot=0):
    ink = K if c == "#ffd23f" else "#fff"
    return (f'<g transform="rotate({rot} {x+s/2} {y+s/2})"><rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{s*.16}" fill="{c}" stroke="{K}" stroke-width="6"/>'
            f'<rect x="{x+12}" y="{y+12}" width="{s-24}" height="{s-24}" rx="{s*.1}" fill="none" stroke="#fff" stroke-width="4" opacity=".55"/>'
            f'<text x="{x+s/2}" y="{y+s*.72}" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="{s*.62}" fill="{ink}">{ch}</text></g>')
pages["cover"] = svg("#fff3d6",
  '<path d="M0 480 h600 v120 h-600 z" fill="#f1c27d"/><path d="M0 480 h600" stroke="#2b2118" stroke-width="6"/>'
  + block(120, 330, 150, "#ef4b3c", "A") + block(290, 330, 150, "#2f9be1", "B") + block(205, 175, 150, "#3fae49", "C", -6)
  + f'<g transform="rotate(-35 470 220)"><rect x="440" y="80" width="56" height="230" rx="8" fill="#ffd23f" stroke="{K}" stroke-width="6"/>'
    f'<path d="M440 310 L468 370 L496 310 Z" fill="#f6c9a0" stroke="{K}" stroke-width="6" stroke-linejoin="round"/><path d="M459 350 L468 370 L477 350 Z" fill="{K}"/>'
    f'<rect x="440" y="70" width="56" height="34" rx="8" fill="#ff8fa3" stroke="{K}" stroke-width="6"/></g>'
  + STAR(90, 110, 1.4) + STAR(530, 430, 1.1, "#ff9f1c") + STAR(80, 290, .9, "#7c4dff"))

# p3: I — one kid waving, one block
pages["p3"] = svg("#e9f6ff", GRASS + SUN(520, 90) + tiles("I", 130, 140) + kid(300, 545, .95, shirt="#7c4dff", pose="wave", hairstyle="long", hair="#3b2414"))

# p4: am — kid jumping with stars
pages["p4"] = svg("#fff0f6", GRASS + tiles("am", 110, 130)
  + '<ellipse cx="300" cy="560" rx="70" ry="12" fill="#2b2118" opacity=".18"/>'
  + kid(300, 520, .9, shirt="#ff9f1c", pants="#2f9be1", pose="up", hair="#1f1a17", skin="#e8b58c")
  + STAR(150, 260) + STAR(460, 250, 1.1, "#ff5fa2") + STAR(470, 380, .8, "#3fae49") + STAR(130, 390, .8, "#2f9be1"))

# p5: fun — kid flying a kite
pages["p5"] = svg("#e6f4ff", GRASS + tiles("fun", 100, 120)
  + '<path d="M292 428 C330 360 400 320 470 270" fill="none" stroke="#2b2118" stroke-width="3"/>'
  + f'<g transform="rotate(12 470 220)"><path d="M470 160 L515 220 L470 290 L425 220 Z" fill="#ef4b3c" stroke="{K}" stroke-width="6" stroke-linejoin="round"/>'
    f'<path d="M470 160 V290 M425 220 H515" stroke="{K}" stroke-width="4"/><path d="M470 290 q-14 20 0 34 q14 14 0 34" fill="none" stroke="{K}" stroke-width="4"/>'
    '<path d="M462 316 l16 6 l-16 6z M462 350 l16 6 l-16 6z" fill="#ffd23f"/></g>'
  + kid(190, 555, .85, shirt="#3fae49", pants="#7a4b2a", pose="reach", hairstyle="buns", hair="#c0632d"))

# p6: kind — two kids sharing, hearts
pages["p6"] = svg("#fff4e0", GRASS + tiles("kind", 100, 110)
  + kid(180, 555, .82, shirt="#2f9be1", pose="reach", hair="#1f1a17", skin="#a86a43")
  + kid(420, 555, .82, shirt="#ff5fa2", pose="reach", hairstyle="long", hair="#e0a040", flip=True)
  + f'<circle cx="300" cy="420" r="26" fill="#ef4b3c" stroke="{K}" stroke-width="5"/><path d="M300 394 q4 -14 14 -16" fill="none" stroke="#5a3a1e" stroke-width="5" stroke-linecap="round"/><path d="M302 386 q14 -14 24 -4 q-12 10 -24 4z" fill="#3fae49" stroke="{K}" stroke-width="3"/>'
  + HEART(300, 255, 1.6) + HEART(230, 215, .9) + HEART(370, 215, .9))

# p7: smart — kid with a book and a lightbulb idea
pages["p7"] = svg("#eef0ff", '<path d="M0 470 h600 v130 h-600 z" fill="#c9b28f"/>' + tiles("smart", 95, 100)
  + kid(300, 560, .82, shirt="#ef4b3c", pants="#2b2f4a", pose="hold", hair="#1f1a17", skin="#8d5a3b", hairstyle="buns")
  + f'<g transform="translate(300 455)"><path d="M0 0 L-62 -14 V22 L0 36 Z" fill="#fff" stroke="{K}" stroke-width="5" stroke-linejoin="round"/><path d="M0 0 L62 -14 V22 L0 36 Z" fill="#fff" stroke="{K}" stroke-width="5" stroke-linejoin="round"/><path d="M-50 -4 l38 9 M-50 8 l38 9 M50 -4 l-38 9 M50 8 l-38 9" stroke="#9aa3ad" stroke-width="3"/></g>'
  + f'<g transform="translate(430 230)"><circle r="40" fill="#ffe066" stroke="{K}" stroke-width="6"/><rect x="-18" y="36" width="36" height="26" rx="6" fill="#9aa3ad" stroke="{K}" stroke-width="5"/>'
    f'<path d="M-10 10 q10 -20 20 0" fill="none" stroke="#ff9f1c" stroke-width="5"/>'
    f'<path d="M0 -58 v-18 M-50 -30 l-14 -10 M50 -30 l14 -10 M-58 8 h-18 M58 8 h18" stroke="#ff9f1c" stroke-width="6" stroke-linecap="round"/></g>')

# p8: polite — kid offering a cupcake to a friend
pages["p8"] = svg("#f0fff0", GRASS + tiles("polite", 95, 92)
  + kid(200, 555, .82, shirt="#ffd23f", pants="#3fae49", pose="reach", hairstyle="long", hair="#5a3a1e", skin="#e8b58c")
  + kid(450, 555, .82, shirt="#2f9be1", pose="down", hair="#c0632d", flip=True)
  + f'<g transform="translate(305 410)"><ellipse cx="0" cy="18" rx="44" ry="10" fill="#fff" stroke="{K}" stroke-width="5"/>'
    f'<path d="M-24 14 L-30 -12 H30 L24 14 Z" fill="#ff9fb3" stroke="{K}" stroke-width="5" stroke-linejoin="round"/>'
    f'<path d="M-34 -12 Q-34 -46 0 -48 Q34 -46 34 -12 Z" fill="#fff4e0" stroke="{K}" stroke-width="5"/><circle cy="-52" r="9" fill="#ef4b3c" stroke="{K}" stroke-width="4"/></g>'
  + STAR(330, 250, .8, "#ff9f1c") + STAR(270, 300, .6))

# p9: helpful — kid watering flowers
flowers = "".join(f'<g transform="translate({x} 520)"><path d="M0 0 V-60" stroke="#3fae49" stroke-width="7"/>'
                  + "".join(f'<circle cx="{14*__import__("math").cos(a*1.2566):.1f}" cy="{-70+14*__import__("math").sin(a*1.2566):.1f}" r="11" fill="{c}" stroke="{K}" stroke-width="3"/>' for a in range(5))
                  + f'<circle cy="-70" r="9" fill="#ffd23f" stroke="{K}" stroke-width="3"/></g>' for x, c in [(400, "#ff5fa2"), (465, "#7c4dff"), (530, "#ef4b3c")])
pages["p9"] = svg("#e9f6ff", GRASS + SUN(80, 230) + tiles("helpful", 95, 80)
  + kid(210, 555, .85, shirt="#3fae49", pants="#2f9be1", pose="reach", hair="#e0a040")
  + f'<g transform="translate(345 400) rotate(18)"><path d="M-30 -30 H30 L24 34 H-24 Z" fill="#2f9be1" stroke="{K}" stroke-width="6" stroke-linejoin="round"/>'
    f'<path d="M30 -16 L80 -40" stroke="{K}" stroke-width="14" stroke-linecap="round"/><path d="M30 -16 L80 -40" stroke="#2f9be1" stroke-width="6" stroke-linecap="round"/>'
    f'<path d="M-30 -24 q-26 10 -6 40" fill="none" stroke="{K}" stroke-width="7"/></g>'
  + '<g fill="#5ec8ef"><circle cx="430" cy="380" r="6"/><circle cx="445" cy="405" r="6"/><circle cx="460" cy="428" r="5"/><circle cx="425" cy="420" r="5"/><circle cx="480" cy="410" r="5"/></g>'
  + flowers)

# p10: all seven words
words = ["I", "am", "fun", "kind", "smart", "polite", "helpful"]
rows = "".join(tiles(w, 62 + i * 79, 66, 520, start_color=i, tilt=False) for i, w in enumerate(words))
pages["p10"] = svg("#ffe9d6",
  '<g opacity=".55"><circle cx="70" cy="80" r="60" fill="#ffd0e0"/><circle cx="540" cy="520" r="80" fill="#d6ecff"/><circle cx="520" cy="110" r="50" fill="#e3ffd6"/></g>' + rows)

for name, s in pages.items():
    open(f"{OUT}/{name}.svg", "w").write(s)
print("ok")
