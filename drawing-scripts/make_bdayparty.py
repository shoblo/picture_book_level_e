"""Birthday Party — new pictures for Picture books 4th.
Mia (braids, pink top) and Leo (yellow cap) go round the shops on their street with a red wagon,
picking up a card, balloons, a cake, ice cream and a toy, then have the party with Sam and Zoe.
Moving parts: eyes blink, balloons bob, candle flames and confetti twinkle, party-hat pompoms twinkle,
the wagon wheels spin, music notes twinkle."""
from b4lib import *

def mia(x, y=580, s=.5, **k): return kid("mia", x, y, s, **k)
def leo(x, y=580, s=.5, **k): return kid("leo", x, y, s, **k)

def calendar(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-70" y="-80" width="140" height="150" rx="10" fill="#fff" {O}/>'
            f'<rect x="-70" y="-80" width="140" height="40" rx="10" fill="#ef4b3c" {O}/><circle cx="-34" cy="-80" r="8" fill="{K}"/><circle cx="34" cy="-80" r="8" fill="{K}"/>'
            + "".join(f'<rect x="{-56+i*28}" y="{-28+j*24}" width="18" height="14" rx="3" fill="#cfd8e3"/>' for i in range(5) for j in range(4) if not (i == 3 and j == 2))
            + part("twinkle", f'<path transform="translate(37 27) scale(.9)" d="M0 -16 L4 -5 L16 -5 L6 2 L10 14 L0 7 L-10 14 L-6 2 L-16 -5 L-4 -5 Z" fill="#ffd23f" stroke="{K}" stroke-width="2.5"/>')
            + '</g>')

def wagon_(x, y, s=.6, load=""):
    """the borrowed wagon with spinning wheels; load is drawn sitting in the tray"""
    return load + wagon(x, y, s)

def cakebox(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-70" y="-110" width="140" height="110" rx="8" fill="#fff" {O}/>'
            f'<rect x="-40" y="-90" width="80" height="50" rx="6" fill="#ffd6e4" {O4}/><path d="M-30 -48 h60 v-14 q-30 -20 -60 0 Z" fill="#ff8fb1"/>'
            f'<path d="M0 -110 V0" stroke="#ef4b3c" stroke-width="8"/><path d="M0 -110 q-30 -30 -26 -2 Z M0 -110 q30 -30 26 -2 Z" fill="#ef4b3c" {O4}/></g>')

def toybox_(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-60" y="-120" width="120" height="120" rx="8" fill="#ffd23f" {O}/><rect x="-44" y="-104" width="88" height="70" rx="6" fill="#cfeaff" {O4}/></g>'

def ringtoss(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="80" ry="20" fill="#3fbf7f" {O}/><rect x="-8" y="-120" width="16" height="120" rx="6" fill="#ffd23f" {O4}/>'
            f'<ellipse cx="0" cy="-40" rx="40" ry="12" fill="none" stroke="{K}" stroke-width="16"/><ellipse cx="0" cy="-40" rx="40" ry="12" fill="none" stroke="#ef4b3c" stroke-width="8"/></g>')

def ring(x, y, c="#2f9be1"):
    return part("bob", f'<ellipse cx="{x}" cy="{y}" rx="38" ry="14" fill="none" stroke="{K}" stroke-width="16"/><ellipse cx="{x}" cy="{y}" rx="38" ry="14" fill="none" stroke="{c}" stroke-width="8"/>')

def bunting(y=30):
    cols = ("#ef4b3c", "#ffd23f", "#2f9be1", "#3fbf7f", "#ff5fa2", "#7c4dff")
    return (f'<path d="M-10 {y} Q300 {y+70} 610 {y}" fill="none" stroke="{K}" stroke-width="4"/>'
            + "".join(f'<path d="M{x} {y+35*(1-((x-300)/310)**2):.0f} l26 0 l-13 36 Z" fill="{cols[i % 6]}" {O4}/>' for i, x in enumerate(range(16, 600, 52))))

P = {}
# cover: Mia and Leo with a bunch of balloons and a present, confetti everywhere
P["cover"] = svg("#e3f6ff", f'<rect y="470" width="600" height="130" fill="#ffd27a"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>'
    + balloons([(250, 110, "#ef4b3c"), (320, 80, "#ffd23f"), (390, 120, "#2f9be1"), (300, 170, "#3fbf7f"), (360, 190, "#7c4dff")], (330, 340))
    + mia(200, 580, .5) + leo(420, 580, .5, wave=True) + gift(300, 560, .8, "#ff5fa2") + confetti(18, 5, 30, 300))

# p3 We go shopping. It is birthday party time.  A star on the calendar; off they go with the wagon
P["p3"] = svg("#e3f6ff", street("#e3f6ff") + f'<rect x="40" y="120" width="220" height="350" fill="#ffe3c4" {O}/><rect x="70" y="150" width="70" height="80" rx="6" fill="#cfeaff" {O4}/><rect x="160" y="150" width="70" height="80" rx="6" fill="#cfeaff" {O4}/>'
    + f'<rect x="110" y="320" width="80" height="150" rx="8" fill="#ef4b3c" {O}/>' + calendar(420, 180, 1.0)
    + wagon_(200, 560, .55) + mia(340, 580, .5) + leo(480, 580, .5, wave=True))

# p4 We go to the card shop. We get a card.
cards = card(90, 390, .5, "#ff5fa2", -8) + card(160, 400, .5, "#2f9be1", 6)
P["p4"] = svg("#fff4d6", street("#fff4d6") + shop(20, 500, 300, wall="#a8d8ff", awn="#ff5fa2", sign="CARDS", window=cards, door="#7c4dff")
    + mia(410, 580, .5) + card(458, 445, .33, "#ffd23f", 10) + leo(540, 590, .45))

# p5 We go to the balloon shop. We get balloons.
win = "".join(part("bob", balloon(bx, 380, bc, None, .55, string=False)) for bx, bc in ((80, "#ef4b3c"), (130, "#3fbf7f"), (180, "#ffd23f")))
P["p5"] = svg("#e8f0ff", street("#e8f0ff") + shop(20, 500, 300, wall="#ffe08a", awn="#2f9be1", sign="BALLOONS", window=win, door="#ef4b3c")
    + balloons([(420, 110, "#ff5fa2"), (490, 80, "#ffd23f"), (550, 130, "#7c4dff"), (470, 170, "#3fbf7f")], (534, 341))
    + leo(470, 580, .5, wave=True) + mia(370, 590, .45))

# p6 We go to the bakery. We get a cake.
buns = "".join(f'<ellipse cx="{bx}" cy="440" rx="26" ry="16" fill="#e8a65a" {O4}/>' for bx in (70, 125, 180)) + cake(120, 410, .35, candles=0)
P["p6"] = svg("#fff1e6", street("#fff1e6") + shop(20, 500, 300, wall="#ffd6e4", awn="#a0683a", sign="BAKERY", window=buns, door="#3fbf7f")
    + mia(470, 580, .5) + cakebox(470, 505, .7) + leo(370, 590, .45))

# p7 We go to the ice cream shop. We get ice cream.
cones = "".join(icecream(bx, 420, .7) for bx in (80, 130, 180))
bigcone = f'<g transform="translate(170 140)">' + icecream(0, 0, 1.2) + '</g>'
P["p7"] = svg("#e6fff4", street("#e6fff4") + shop(20, 500, 300, wall="#c9f2e0", awn="#ff8fb1", sign="ICE CREAM", window=cones, door="#2f9be1")
    + mia(400, 580, .5) + icecream(456, 411, .8) + leo(520, 590, .45) + icecream(561, 439, .7))

# p8 We go to the toy store. We get a toy.
toys = teddy(90, 420, .35) + robot(170, 400, .32)
P["p8"] = svg("#fff4d6", street("#fff4d6") + shop(20, 500, 300, wall="#d9c8ff", awn="#ffd23f", sign="TOYS", window=toys, door="#ef4b3c")
    + mia(365, 590, .44) + leo(470, 580, .5) + teddy(518, 468, .38))

# p9 We go to the birthday party. We play games.  Ring toss with party hats on
P["p9"] = svg("#fff0f6", room("#fff0f6", "#c9a77a", 450) + bunting(30) + ringtoss(300, 520, 1.1)
    + kid("sam", 90, 580, .46, hat=partyhat("#2f9be1")) + mia(200, 590, .44, hat=partyhat("#ff5fa2"), wave=True)
    + leo(410, 590, .44, hat=partyhat("#3fbf7f")) + kid("zoe", 520, 580, .46, hat=partyhat("#ffd23f", "#ef4b3c"))
    + ring(330, 260, "#2f9be1") + ring(250, 330, "#ffd23f") + confetti(12, 9, 80, 200))

# p10 We sing happy birthday. We have fun.  Round the table with the cake and its candles
P["p10"] = svg("#2b3a67", room("#3d4b8a", "#6a5a8a", 470) + bunting(30)
    + bust("mia", 80, 330, .36, "excited", hat=partyhat("#ff5fa2")) + bust("leo", 520, 330, .36, "happy", hat=partyhat("#3fbf7f"))
    + bust("sam", 188, 320, .36, "excited", hat=partyhat("#2f9be1")) + bust("zoe", 412, 320, .36, "happy", hat=partyhat("#ffd23f", "#ef4b3c"))
    + f'<rect y="480" width="600" height="120" fill="#6a5a8a"/>' + table(300, 600, 600, 130, cloth="#ffd23f") + cake(300, 470, .72) + notes([(90, 170, 1), (510, 160, 1), (300, 120, .8)], "#ffd23f"))

save("birthday-party", P)
