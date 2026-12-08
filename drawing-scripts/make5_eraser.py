"""I Need an Eraser — new pictures for Picture books 5th.
Sam makes a mistake on his worksheet: his pencil's eraser is worn down, Mom sends him to his pencil box (its
eraser is no good either), then they find a fat pink eraser in her desk drawer — and he rubs so hard the page
tears, so now he needs tape.  Moving parts: eyes blink, crumbs and sparkles twinkle, the pencil wags, the tape bobs."""
from b5lib import *

def paper(x, y, w=200, h=150, rot=0, scribble=True, torn=False, fixed=False):
    lines_ = "".join(f'<path d="M{-w / 2 + 16} {-h / 2 + 24 + i * 22} H{w / 2 - 16}" stroke="#9fc8ef" stroke-width="3"/>' for i in range(int((h - 30) // 22)))
    sc = f'<path d="M-50 0 l20 -16 l10 20 l16 -22 l12 24 l20 -18" fill="none" stroke="#3d4b5c" stroke-width="5"/>' if scribble else ""
    ok = part("twinkle", f'<path d="M-30 -10 l16 18 l34 -40" fill="none" stroke="#3fbf7f" stroke-width="10"/>') if fixed else ""
    body = (f'<path d="M{-w / 2} {-h / 2} H{w / 2} V{h / 2} H{-w / 2} Z" fill="#fff" {O4}/>' if not torn else
            f'<path d="M{-w / 2} {-h / 2} H{-6} L8 -20 L-10 10 L6 {h / 2} H{-w / 2} Z" fill="#fff" {O4}/><path d="M{w / 2} {-h / 2} H6 L20 -20 L2 10 L18 {h / 2} H{w / 2} Z" fill="#fff" {O4} transform="translate(14 6) rotate(6)"/>')
    return f'<g transform="translate({x} {y}) rotate({rot})">{body}{lines_}{sc}{ok}</g>'

def pencil(x, y, s=1, rot=0, stub=False):
    rub = (f'<rect x="-10" y="-112" width="20" height="10" rx="3" fill="#ff8fb1" {O4}/>' if stub else f'<rect x="-10" y="-130" width="20" height="28" rx="4" fill="#ff8fb1" {O4}/>')
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-10" y="-100" width="20" height="120" fill="#ffd23f" {O4}/>'
            f'<rect x="-11" y="-108" width="22" height="12" fill="#c9d1d9" {O4}/>{rub}<path d="M-10 20 L0 46 L10 20 Z" fill="#f2d3a6" {O4}/><path d="M-4 36 L0 46 L4 36 Z" fill="{K}"/></g>')

def eraser(x, y, s=1, rot=0, c="#ff8fb1", worn=False):
    w = 40 if worn else 110
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="{-w / 2}" y="-26" width="{w}" height="52" rx="12" fill="{c}" {O4}/><path d="M{-w / 2 + 10} -12 H{w / 2 - 20}" stroke="#fff" stroke-width="5" opacity=".7"/></g>'

def crumbs(x, y):
    return part("twinkle", "".join(f'<circle cx="{x + dx}" cy="{y + dy}" r="5" fill="#ff8fb1" stroke="{K}" stroke-width="2"/>' for dx, dy in ((-20, 0), (0, 12), (18, -4), (34, 10))))

def pencilbox(x, y, s=1, open_=True, c="#7c4dff"):
    inner = (f'<rect x="-120" y="-40" width="240" height="70" rx="10" fill="#e3d8ff" {O4}/>' + pencil(-60, -8, .5, 90) + pencil(-10, 10, .5, 90)
             + eraser(80, 0, .4, 0, "#ff8fb1", True)) if open_ else ""
    lid = f'<rect x="-130" y="-110" width="260" height="70" rx="12" fill="{c}" {O}/><path d="M-60 -76 l20 -10 l20 10" fill="none" stroke="#ffd23f" stroke-width="6"/>' if open_ else ""
    return f'<g transform="translate({x} {y}) scale({s})">{lid}<rect x="-130" y="-46" width="260" height="90" rx="12" fill="{c}" {O}/>{inner}</g>'

def computer(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-90" y="-150" width="180" height="120" rx="10" fill="#3d4b5c" {O}/><rect x="-76" y="-138" width="152" height="96" fill="#7cc7ff"/>'
            f'<rect x="-10" y="-30" width="20" height="24" fill="#9aa3ad" {O4}/><rect x="-50" y="-8" width="100" height="10" rx="4" fill="#9aa3ad" {O4}/></g>')

def drawer(x, y, w=320, h=110):
    items = (pencil(x - 90, y - 40, .5, 80) + pencil(x - 40, y - 46, .5, 100) + f'<rect x="{x + 10}" y="{y - 70}" width="80" height="50" fill="#ffd23f" {O4}/>'
             + eraser(x + 120, y - 50, .6) + f'<circle cx="{x - 130}" cy="{y - 50}" r="16" fill="#3fbf7f" {O4}/>')
    return (f'<rect x="{x - w / 2 - 20}" y="{y - h - 20}" width="{w + 40}" height="40" fill="#c98a4b" {O}/>' + f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" fill="#e8b468" {O}/>'
            + items + f'<rect x="{x - w / 2}" y="{y - 30}" width="{w}" height="60" fill="#d99a52" {O}/><rect x="{x - 40}" y="{y - 10}" width="80" height="14" rx="6" fill="#9aa3ad" {O4}/>')

def tape(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><circle r="44" fill="#cfeaff" {O}/><circle r="20" fill="#fff" {O4}/><path d="M36 20 L130 30 L128 62 L30 44 Z" fill="#cfeaff" {O4}/><path d="M118 30 l6 8 l-6 8 l6 8 l-6 8" fill="none" stroke="{K}" stroke-width="3"/></g>'

def lamp(x, y, c="#ffd23f"):
    return f'<rect x="{x - 5}" y="{y - 160}" width="10" height="160" fill="#3d4b5c" {O4}/><rect x="{x - 40}" y="{y - 4}" width="80" height="14" rx="6" fill="#3d4b5c" {O4}/><path d="M{x - 50} {y - 160} L{x - 30} {y - 220} H{x + 30} L{x + 50} {y - 160} Z" fill="{c}" {O}/>'

def homeroom(wall="#e3f0ff"):
    return room(wall, "#c9a77a", 470) + f'<rect x="40" y="70" width="110" height="80" fill="#ffd27a" {O4}/><path d="M60 130 l20 -30 l20 20 l14 -14 l20 24" fill="none" stroke="#3fbf7f" stroke-width="5"/>'

P = {}
# cover: Sam frowns at his worksheet, a big pink eraser floating in a thought bubble
P["cover"] = svg("#fff4cc", cut_below(bust("sam", 220, 250, .7, expr="sorry"), 430, "samcov") + desk(260, 590) + paper(240, 410, 170, 70, -6) + pencil(330, 400, .8, 40)
    + thought(460, 150, 200, 150, eraser(460, 150, 1.2, -12), (330, 220)))

# p3 I made a mistake. I need an eraser.  At his desk by the lamp; a big scribble on the sheet
P["p3"] = svg("#e3f0ff", homeroom() + lamp(510, 420) + cut_below(bust("sam", 300, 260, .66, expr="sorry"), 430, "sam3") + desk(300, 590, 1.1)
    + paper(300, 410, 220, 70) + pencil(410, 396, .9, 50))

# p4 I need an eraser. This eraser is no good.  Close-up: the pencil's eraser is worn to a stub, crumbs on the page
P["p4"] = svg("#ffe9f0", cut_below(bust("sam", 150, 230, .6, expr="mad"), 600, "sam4") + paper(330, 470, 420, 240, 0) + crumbs(290, 440)
    + pencil(420, 270, 1.6, -30, stub=True) + text(470, 110, "?", 90, "#7c4dff", extra=f'stroke="{K}" stroke-width="4"'))

# p5 I made a mistake. I need an eraser.  Sam shows his sheet to Mom at her computer
P["p5"] = svg("#f3ecff", room("#f3ecff", "#c9a77a", 470) + table(400, 590, 340, 160, "#e8b468") + computer(480, 404, .9)
    + cut_below(bust("mom", 340, 300, .55), 404, "mom5") + kid("sam", 140, 590, .66, expr="sorry") + paper(222, 420, 110, 80, 10))

# p6 Look in your pencil box. You might find one there.  Mom turns and points at the purple pencil box on the low table
P["p6"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 470, (400, 60)) + table(430, 590, 260, 90, "#7cc7ff") + pencilbox(430, 470, .6, False)
    + person("mom", 170, 590, .74, wave=True) + kid("sam", 300, 590, .5))

# p7 I still need an eraser. This eraser is no good.  Sam kneels by the open pencil box holding a crumbly little eraser
P["p7"] = svg("#e9f7ef", room("#e9f7ef", "#c9a77a", 430) + rug(300, 520, 260, 60, "#7c4dff") + pencilbox(380, 520, .9, True)
    + cut_below(bust("sam", 170, 300, .6, expr="sad"), 520, "sam7") + crumbs(200, 540) + eraser(250, 450, .6, -20, "#ff8fb1", True))

# p8 Look in my pencil drawer. You might find one there.  Mom and Sam peek into her desk drawer full of supplies
P["p8"] = svg("#ffefe2", cut_below(bust("mom", 160, 200, .6), 380, "mom8") + cut_below(bust("sam", 440, 230, .55), 380, "sam8")
    + f'<rect y="360" width="600" height="240" fill="#c98a4b"/>' + drawer(300, 520, 360, 150))

# p9 I found an eraser. I fixed my mistake.  Sam rubs out the mistake with a big pink eraser; the page gets a green tick
P["p9"] = svg("#e3f0ff", homeroom("#e3f0ff") + cut_below(bust("sam", 300, 250, .66, expr="smile"), 430, "sam9") + desk(300, 590, 1.1)
    + paper(300, 410, 220, 70, 0, False, False, True) + eraser(400, 400, .6, -20) + sparkle([(160, 340, 1.4), (470, 300, 1.2)]))

# p10 I made a mistake. I need some tape.  Sam holds up a torn sheet; a roll of tape in his thought bubble
P["p10"] = svg("#fff7d6", room("#fff7d6", "#c9a77a", 470) + sofa(470, 560, 260, "#7cc7ff", "#5aa9e6") + person("sam", 220, 590, .76, expr="sorry")
    + paper(220, 440, 170, 120, -4, True, True) + eraser(110, 570, .5, 20) + thought(450, 140, 190, 130, tape(430, 140, .8), (320, 220)))

save("i-need-an-eraser", P)
