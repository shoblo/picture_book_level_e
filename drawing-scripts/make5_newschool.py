"""My New School — new pictures for Picture books 5th.
Mia compares her little preschool in the country with the big new school she will go to in the city:
car versus bus, mornings versus all day, story time versus learning to read, and friends in both places.
Country pages are green and open, city pages are brick and blue, so the two schools never look alike.
Moving parts: eyes blink, wheels spin, clock hands and the flag swing, leaves sway, stars twinkle."""
from b5lib import *

MIA = "mia"

def clock(x, y, r=40, h=9):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#7c4dff" stroke-width="8"/>'
            f'<path d="M{x} {y} L{x + r * .5 * math.sin(math.radians(h * 30)):.0f} {y - r * .5 * math.cos(math.radians(h * 30)):.0f}" stroke="{K}" stroke-width="6"/>'
            + part("wag", f'<path d="M{x} {y} V{y - r * .8:.0f}" stroke="{K}" stroke-width="4"/>', "50% 100%") + f'<circle cx="{x}" cy="{y}" r="5" fill="{K}"/>')

def preschool(x, y, w=300, h=170):
    """a little wooden country preschool with a slide, bottom-left x,y"""
    return (f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="#e8b468" {O}/>' + "".join(f'<path d="M{x} {y - k * 28} H{x + w}" stroke="#c98a4b" stroke-width="4"/>' for k in range(1, int(h // 28)))
            + f'<path d="M{x - 20} {y - h} L{x + w / 2} {y - h - 90} L{x + w + 20} {y - h} Z" fill="#3fae49" {O}/>'
            + f'<rect x="{x + 30}" y="{y - h + 40}" width="80" height="60" fill="#cfeaff" {O4}/><rect x="{x + w - 110}" y="{y - 100}" width="70" height="100" fill="#ef6f6c" {O4}/>'
            + f'<circle cx="{x + w / 2}" cy="{y - h - 40}" r="20" fill="#ffd23f" {O4}/>')

def cityschool(x, y, w=360, h=300):
    return (building(x, y, w, h, "#c96b5b", rows=3) + f'<rect x="{x + w / 2 - 50}" y="{y - 110}" width="100" height="110" fill="#ffd27a" {O}/>'
            + f'<path d="M{x + w / 2} {y - 110} V{y}" stroke="{K}" stroke-width="4"/><rect x="{x + w / 2 - 100}" y="{y - h - 46}" width="200" height="50" rx="10" fill="#fff" {O}/>' + text(x + w / 2, y - h - 12, "SCHOOL", 30))

def slide(x, y, s=1, c="#ffd23f"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-180 M50 0 V-180" stroke="{K}" stroke-width="10"/>'
            + "".join(f'<path d="M0 {-k * 36} H50" stroke="{K}" stroke-width="6"/>' for k in range(1, 5))
            + f'<path d="M50 -180 Q140 -160 180 0" fill="none" stroke="{K}" stroke-width="28"/><path d="M50 -180 Q140 -160 180 0" fill="none" stroke="{c}" stroke-width="18"/></g>')

def whiteboard(x, y, w=300, h=200, inner=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff" stroke="#9aa3ad" stroke-width="12"/>{inner}'

def desks_row(y, xs, who):
    g = ""
    for x, k in zip(xs, who):
        g += cut_below(bust(k, x, y - 130, .38), y - 60, f"d{x}") + desk(x, y, .45)
    return g

def rainbowrug(cx, cy, rx=260, ry=80):
    cols = ("#ef4b3c", "#ff8a1f", "#ffd23f", "#3fbf7f", "#2f9be1", "#7c4dff")
    return "".join(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx - k * 36}" ry="{ry - k * 11}" fill="{c}"/>' for k, c in enumerate(cols)) + f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" {O}/>'

def snack(x, y):
    return (f'<rect x="{x - 14}" y="{y - 40}" width="28" height="40" rx="4" fill="#ff8fb1" {O4}/>' + f'<ellipse cx="{x + 50}" cy="{y - 6}" rx="34" ry="10" fill="#fff" {O4}/>'
            + apple(x + 50, y - 22, 12))

P = {}
# cover: Mia jumps for joy beside the slide, school bell and green hills behind
P["cover"] = svg("#cfeaff", smallcloud(110, 90) + hills(380) + preschool(280, 420, 260, 150) + slide(60, 560, .9, "#ef4b3c")
    + part("bob", kid(MIA, 330, 580, .62, wave="both")))

# p3 I go to preschool now. Soon I will go to a new school.  Mia waves under a big tree while friends play
P["p3"] = svg("#dff3ff", smallcloud(460, 80) + hills(400, "#9ccf5a", "#7cc95a") + tree(500, 470, 1.0)
    + runkid("leo", 120, 560, .32) + runkid("zoe", 220, 540, .3) + kid(MIA, 320, 590, .66, wave=True))

# p4 My preschool is in the country.  The wooden preschool among fields, a cow by the fence
P["p4"] = svg("#cfeaff", sun(500, 80, 36) + hills(360, "#8bd46a", "#6cc04a") + preschool(120, 470, 320, 180)
    + f'<rect y="470" width="600" height="130" fill="#9ccf5a"/>' + "".join(f'<rect x="{fx}" y="490" width="14" height="70" fill="#fff" {O4}/>' for fx in range(10, 600, 60))
    + f'<path d="M0 510 H600 M0 540 H600" stroke="#fff" stroke-width="8"/>' + A.baby(470, 600, .55, "calf", True))

# p5 My new school is in the city.  The tall brick school between flats, Mom and Mia meet the teacher at the steps
P["p5"] = svg("#e3f0ff", building(0, 460, 110, 320, "#9bb7d4") + building(490, 460, 110, 340, "#a9c1dd") + cityschool(115, 460, 370, 300)
    + sidewalk(460, 140) + person("mom", 150, 590, .52) + kid(MIA, 230, 590, .38) + person("teacher", 440, 590, .52, wave=True))

# p6 I ride in a car to preschool.  The family car on a winding country lane
P["p6"] = svg("#e9f7ef", hills(330, "#8bd46a", "#6cc04a") + f'<path d="M600 380 Q300 420 360 600 H180 Q140 420 600 330 Z" fill="#9aa3ad" {O}/>'
    + tree(80, 420, .6) + tree(520, 300, .4) + V.familycar(300, 540, .7, "#2f9be1", faces=[(ROSTER[MIA][0], ROSTER[MIA][1], .3)]))

# p7 I will ride the bus to my new school.  The yellow school bus stops on a city street; Mia waits with a friend
P["p7"] = svg("#dff3ff", building(0, 420, 160, 300, "#c96b5b") + building(170, 420, 130, 240, "#f2a07b") + building(310, 420, 290, 280, "#9bb7d4")
    + sidewalk(420, 60) + road(480, "#6d7682", "#fff", 120) + V.schoolbus(390, 590, .75) + kid(MIA, 110, 590, .5) + kid("nina", 190, 590, .48))

# p8 I am at preschool in the morning.  Snack time at the little table; the clock says nine
P["p8"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 440, (380, 60)) + clock(120, 120, 42, 9) + table(300, 590, 480, 120, "#7cc7ff")
    + cut_below(bust(MIA, 300, 300, .5), 450, "m8") + cut_below(bust("leo", 140, 330, .42), 450, "l8") + cut_below(bust("zoe", 460, 330, .42), 450, "z8")
    + snack(220, 470) + snack(380, 470))

# p9 I will be at my new school all day.  At the computer desk; the clock says three
P["p9"] = svg("#e3f0ff", room("#e3f0ff", "#9fc7a0", 460) + clock(500, 100, 42, 3) + whiteboard(40, 60, 260, 150, text(170, 150, "A B C", 50, "#2f9be1"))
    + cut_below(bust(MIA, 200, 300, .55), 440, "m9") + table(330, 600, 520, 160, "#e8b468")
    + f'<rect x="330" y="290" width="200" height="140" rx="10" fill="#3d4b5c" {O}/><rect x="344" y="304" width="172" height="112" fill="#7cc7ff"/><rect x="410" y="430" width="40" height="20" fill="#9aa3ad" {O4}/>')

# p10 My teacher reads stories at preschool.  Children sit round the rainbow rug as the teacher reads
P["p10"] = svg("#ffe9f0", room("#ffe9f0", "#c9a77a", 360) + rainbowrug(300, 470, 270, 100) + person("teacher", 300, 470, .5, over=f'<g transform="translate(0 -240)">{bigbook(0, 0, .5)}</g>')
    + cut_below(bust(MIA, 110, 470, .34), 560, "m10") + cut_below(bust("leo", 220, 520, .34), 600, "l10") + cut_below(bust("sam", 390, 520, .34), 600, "s10") + cut_below(bust("zoe", 490, 470, .34), 560, "z10"))

# p11 I will learn to read at my new school.  The teacher points to words on the board; desks in a row
P["p11"] = svg("#e8f0ff", room("#e8f0ff", "#b9c3cf", 380) + whiteboard(160, 50, 320, 190, text(320, 130, "The cat", 46, "#ef4b3c") + text(320, 196, "can read!", 46, "#2f9be1"))
    + person("uncle", 90, 400, .5, wave=True) + desks_row(600, (110, 300, 490), (MIA, "sam", "zoe")))

# p12 I have friends at my preschool. I will have friends at my new school, too!  Mia and friends cheer on the playground
P["p12"] = svg("#dff3ff", smallcloud(470, 80) + yard("#dff3ff", 440, "#8bd46a", clouds=False) + slide(440, 470, .7, "#ef4b3c")
    + kid("leo", 90, 590, .48, wave=True) + kid(MIA, 220, 590, .56, wave="both") + kid("zoe", 350, 590, .48, wave=True) + kid("sam", 470, 590, .44) + stars([(300, 120, 1.4), (120, 200, 1)]))

save("my-new-school", P)
