"""Mash the Potatoes — new pictures for Picture books 4th.
A family dinner: Dad's turkey, Mom's pie and Leo's favourite, potatoes. Leo counts them, Dad peels them,
they boil them on the stove and mash them together, then everyone eats.
Moving parts: eyes blink, steam twinkles, the masher wags, potatoes bob."""
from b4lib import *

def kitchen(wall="#fff1e0"):
    return (room(wall, "#c9a77a", 470) + f'<rect x="20" y="60" width="160" height="130" rx="8" fill="#bfe6ff" {O}/><path d="M100 60 V190 M20 125 H180" stroke="{K}" stroke-width="6"/>'
            + f'<rect x="330" y="110" width="250" height="14" fill="#a0683a" {O4}/>' + "".join(f'<circle cx="{px}" cy="96" r="14" fill="{pc}" {O4}/>' for px, pc in ((360, "#ef4b3c"), (400, "#ffd23f"), (440, "#3fbf7f"))))

def counter(y=420):
    return f'<rect y="{y}" width="600" height="26" fill="#e8b468" {O}/><rect y="{y+26}" width="600" height="{600-y-26}" fill="#c98a4b" {O}/>'

def who(name, x, y, s=.5, expr="happy", **k): return bust(name, x, y, s, expr, **k)

P = {}
# cover: Leo with a big bowl of mashed potatoes and a spoon
mash = (f'<ellipse cx="300" cy="420" rx="160" ry="30" fill="#ffffff" {O}/><path d="M160 410 Q200 330 300 340 Q400 330 440 410 Z" fill="#fff6dc" {O}/>'
        f'<path d="M290 340 l10 -20 l10 20 Z" fill="#ffd23f" {O4}/>')
P["cover"] = svg("#fff1e0", kitchen() + cut_below(who("leo", 300, 230, .55, "excited"), 420, "lc") + counter(420) + mash
    + part("twinkle", f'<path d="M150 360 q-10 -20 0 -40 M450 360 q10 -20 0 -40" fill="none" stroke="#c9d1d9" stroke-width="6"/>'))

# p3 Dad loves the turkey.
P["p3"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 470) + cut_below(who("dad", 300, 260, .56, "happy"), 470, "dd") + table(300, 600, 600, 130, "#e8b468", "#fff")
    + plate(300, 470, 150, food("turkey", 300, 440, 1.3)) + part("twinkle", f'<path d="M150 400 q-10 -20 0 -40 M450 400 q10 -20 0 -40" fill="none" stroke="#c9d1d9" stroke-width="6"/>'))

# p4 Mom loves the pie.
P["p4"] = svg("#ffe9f0", room("#ffe9f0", "#c9a77a", 470) + cut_below(who("mom", 300, 260, .56, "happy"), 470, "mm") + table(300, 600, 600, 130, "#e8b468", "#fff")
    + plate(300, 470, 140, food("pie", 300, 465, 1.2)) + heart(450, 230, .7))

# p5 I love the potatoes.
spuds = "".join(food("potato", px, py, .55) for px, py in ((240, 450), (300, 440), (360, 452), (270, 425), (330, 422)))
P["p5"] = svg("#e9f7ef", room("#e9f7ef", "#c9a77a", 470) + cut_below(who("leo", 300, 260, .56, "excited"), 470, "ll") + table(300, 600, 600, 130, "#e8b468", "#fff")
    + plate(300, 470, 150, spuds) + heart(150, 200, .7) + heart(450, 190, .6, "#ff5fa2"))

# p6 I count out the potatoes.  Five potatoes in a row, numbered
row = "".join(food("potato", 100 + i * 100, 370, .7) + text(100 + i * 100, 320, str(i + 1), 44, "#7c4dff", extra=f'stroke="{K}" stroke-width="2"') for i in range(5))
P["p6"] = svg("#fff1e0", kitchen() + cut_below(who("leo", 300, 200, .45, "smile"), 390, "lc6") + counter(390) + part("bob", row))

# p7 Dad peels the potatoes in the sink
sink = f'<rect x="300" y="400" width="250" height="40" rx="10" fill="#c9d1d9" {O}/><path d="M500 400 V330 Q500 310 470 310 H440" fill="none" stroke="{K}" stroke-width="16"/><path d="M500 400 V330 Q500 310 470 310 H440" fill="none" stroke="#c9d1d9" stroke-width="8"/>'
peel = part("wag", f'<path d="M380 360 q20 20 0 40 q-20 20 0 40" fill="none" stroke="#c9a06a" stroke-width="8"/>', "50% 0%")
P["p7"] = svg("#fff1e0", kitchen() + cut_below(who("dad", 400, 240, .5, "smile") + who("leo", 140, 300, .42, "lookup"), 420, "dc") + counter(420) + sink
    + food("potato", 400, 350, .6) + peel)

# p8 We boil the potatoes to make them soft
P["p8"] = svg("#fff1e0", kitchen() + cut_below(who("dad", 95, 240, .46, "smile") + who("leo", 525, 222, .4, "lookup"), 420, "bc") + B3.stove(420)
    + B3.pot(300, 400, 1.1, "#3d4b5c", "#fff6dc"))

# p9 We mash the potatoes
P["p9"] = svg("#fff1e0", kitchen() + cut_below(who("dad", 450, 240, .48, "happy") + who("leo", 150, 280, .45, "excited"), 420, "mc") + counter(420)
    + B3.bowl(300, 410, 1.1, "#4fc3f7", "#fff6dc") + part("wag", B3.masher(300, 300, 1.0, 0), "50% 100%"))

# p10 We eat the mashed potatoes!  The family round the table
P["p10"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 470) + cut_below(who("dad", 120, 300, .44, "happy") + who("leo", 300, 320, .4, "excited") + who("mom", 480, 300, .44, "happy"), 470, "fam")
    + table(300, 600, 600, 130, "#e8b468", "#fff") + plate(120, 470, 70, food("potato", 120, 460, .5)) + plate(300, 470, 70, f'<ellipse cx="300" cy="458" rx="40" ry="16" fill="#fff6dc" {O4}/>')
    + plate(480, 470, 70, food("turkey", 480, 460, .4)))

save("mash-the-potatoes", P)
