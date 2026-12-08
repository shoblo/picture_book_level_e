"""Busy at School — new pictures for Picture books 4th.
One busy day in Ms Bell's class (the site-4 kids Sam, Mia, Zoe and Leo, drawn in cartoon style instead of photos):
singing, painting, a ball game, story time, snacks, sharing blocks, counting and writing the ABCs.
Moving parts: eyes blink, music notes and stars twinkle, mouths talk while singing, the ball bobs, a hand waves."""
from b4lib import *
import fruits as FR

open_book_small = borrow("make_school.py", ["open_book_small"])["open_book_small"]

def classroom(wall="#fff1d6", floor="#c9a77a", fy=470, clock_=True):
    g = room(wall, floor, fy)
    if clock_:
        g += f'<circle cx="530" cy="70" r="34" fill="#fff" {O}/><path d="M530 70 V48 M530 70 L546 76" stroke="{K}" stroke-width="5"/>'
    return g

def school(x, y, s=1):
    win = "".join(f'<rect x="{wx}" y="{wy}" width="60" height="60" rx="6" fill="#cfeaff" {O4}/><path d="M{wx+30} {wy} V{wy+60} M{wx} {wy+30} H{wx+60}" stroke="{K}" stroke-width="3"/>'
                  for wx in (-170, -90, 30, 110) for wy in (-250, -150))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-200" y="-300" width="400" height="300" fill="#e86f4f" {O}/>'
            f'<path d="M-220 -290 L0 -400 L220 -290 Z" fill="#3d5a80" {O}/><circle cx="0" cy="-330" r="30" fill="#fff" {O4}/>'
            + part("wag", f'<path d="M-14 -352 q14 -14 28 0 v18 h-28 Z" fill="#ffd23f" {O4}/>', "50% 0%")
            + win + f'<rect x="-40" y="-110" width="80" height="110" rx="8" fill="#ffd23f" {O}/><path d="M0 -110 V0" stroke="{K}" stroke-width="4"/>'
            + f'<rect x="-120" y="-296" width="240" height="40" rx="8" fill="#fff" {O4}/>' + text(0, -264, "SCHOOL", 30) + '</g>')

def deskkid(who, x, y, s=.42, expr="happy", items=""):
    """a child sitting behind a desk; (x, y) = floor point under the desk. The body is clipped at the desk top."""
    cid = f"dk{who}"
    clip = f'<clipPath id="{cid}"><rect x="{x-150}" y="0" width="300" height="{y-100}"/></clipPath>'
    return clip + f'<g clip-path="url(#{cid})">' + bust(who, x, y - 190, s, expr) + '</g>' + desk(x, y, .55, items)

def numcard(x, y, n, c):
    return f'<rect x="{x-34}" y="{y-40}" width="68" height="80" rx="10" fill="{c}" {O}/>' + text(x, y + 18, str(n), 52, "#fff", extra=f'stroke="{K}" stroke-width="2"')

P = {}
# cover: Sam and Mia wave in front of the school
P["cover"] = svg("#dff3ff", yard("#dff3ff", 470) + school(300, 470, .95) + kid("sam", 110, 580, .45, wave=True) + kid("mia", 490, 580, .45, wave=True))

# p3 The children are busy at school: a classroom with everyone working at their desks
P["p3"] = svg("#fff1d6", classroom() + board(150, 70, 300, 150, "A B C")
    + deskkid("zoe", 150, 560, .4, "smile", open_book_small(0, -210, 1.2)) + deskkid("leo", 450, 560, .4, "happy", f'<rect x="-50" y="-240" width="100" height="40" rx="4" fill="#fff" {O4}/>'))

# p4 They sing a song: four kids in a row, mouths open, notes floating up
P["p4"] = svg("#e8f0ff", classroom("#e8f0ff", "#b9a3e0") + kid("sam", 90, 580, .44, "excited") + kid("mia", 230, 580, .44, "excited", wave="both")
    + kid("zoe", 370, 580, .44, "excited") + kid("leo", 510, 580, .44, "excited", wave=True) + notes([(120, 180, 1), (270, 130, .9), (430, 170, 1.1), (540, 120, .8)]))

# p5 They paint a picture: Zoe at the easel painting a rainbow, paint pots on a stool
art = (f'<path d="M-90 -170 A90 90 0 0 1 90 -170" fill="none" stroke="#ef4b3c" stroke-width="16"/><path d="M-70 -170 A70 70 0 0 1 70 -170" fill="none" stroke="#ffd23f" stroke-width="16"/>'
       f'<path d="M-50 -170 A50 50 0 0 1 50 -170" fill="none" stroke="#2f9be1" stroke-width="16"/>' + sun(70, -300, 20))
pots = "".join(f'<rect x="{px}" y="430" width="36" height="36" rx="6" fill="#fff" {O4}/><rect x="{px+4}" y="434" width="28" height="14" rx="3" fill="{c}"/>' for px, c in ((460, "#ef4b3c"), (500, "#ffd23f"), (540, "#2f9be1")))
brush = part("wag", f'<g transform="translate(186 338) rotate(50)"><rect x="-6" y="0" width="12" height="90" rx="5" fill="#c98a4a" {O4}/><path d="M-8 0 Q0 -30 8 0 Z" fill="#2f9be1" {O4}/></g>', "50% 100%")
P["p5"] = svg("#fff4e0", classroom("#fff4e0") + easel(330, 580, 1.0, art) + f'<rect x="450" y="466" width="140" height="20" rx="6" fill="#c98a4a" {O4}/><path d="M470 486 L460 580 M570 486 L580 580" stroke="{K}" stroke-width="8"/>' + pots
    + kid("zoe", 120, 580, .5, "smile", wave=True) + brush)

# p6 They play a game: kicking a ball across the playground, hopscotch chalked on the ground
hop = "".join(f'<rect x="{hx}" y="{hy}" width="70" height="50" fill="none" stroke="#fff" stroke-width="6" transform="skewX(-20)"/>' for hx, hy in ((250, 500), (320, 500), (285, 450), (285, 400)))
P["p6"] = svg("#dff3ff", yard("#dff3ff", 380, "#c9ced6") + hop + kid("leo", 140, 580, .48, wave=True) + runkid("mia", 380, 470, .45)
    + part("bob", f'<circle cx="260" cy="430" r="34" fill="#ef4b3c" {O}/><path d="M232 420 q28 18 56 0" fill="none" stroke="#fff" stroke-width="5"/>') + tree(540, 380, .6))

# p7 They listen to a story: Ms Bell reads a big book, the children sit on the rug
P["p7"] = svg("#fff1d6", classroom() + kid("teacher", 300, 470, .55, "smile") + bigbook(300, 335, .55)
    + rug(300, 560, 290, 50, "#ff8fb1") + bust("sam", 110, 470, .38, "lookup") + bust("mia", 240, 500, .36, "lookup") + bust("leo", 370, 500, .36, "lookup") + bust("zoe", 500, 470, .38, "lookup")
    + f'<rect y="560" width="600" height="40" fill="#c9a77a"/>')

# p8 They eat snacks: apple, banana and orange on the table
P["p8"] = svg("#fff4e0", classroom("#fff4e0") + bust("mia", 160, 330, .45, "happy") + bust("sam", 440, 330, .45, "excited")
    + f'<rect y="470" width="600" height="130" fill="#c9a77a"/>' + table(300, 600, 600, 120, "#e8b468")
    + plate(160, 470, 80, FR.fruit("apple", 160, 450, .4, False)) + plate(440, 470, 80, FR.fruit("banana", 440, 450, .5, False)) + FR.fruit("orange", 300, 450, .4))

# p9 They share toys: Sam hands Zoe a block for their tower
blocks = block(240, 470, 70, "#ef4b3c", "A") + block(320, 470, 70, "#2f9be1", "B") + block(280, 392, 70, "#ffd23f", "C")
P["p9"] = svg("#e9f7ef", classroom("#e9f7ef", "#c9a77a") + rug(300, 540, 260, 50, "#7cc7ff") + kid("sam", 120, 590, .48, wave=True) + kid("zoe", 470, 590, .48, "smile")
    + blocks + part("bob", block(158, 312, 52, "#3fbf7f", "D")))

# p10 They count numbers: number cards 1 to 5 on the wall, Leo counts on his fingers
cards = "".join(numcard(90 + i * 105, 140, i + 1, c) for i, c in enumerate(("#ef4b3c", "#ff9f1c", "#3fbf7f", "#2f9be1", "#7c4dff")))
dots = "".join(f'<circle cx="{90+i*105+dx}" cy="{215}" r="7" fill="{K}"/>' for i in range(5) for dx in [(-12 * (i) + 24 * k) for k in range(i + 1)][:i + 1])
P["p10"] = svg("#fff1d6", classroom("#fff1d6", "#c9a77a", 470, False) + cards + kid("leo", 220, 590, .5, "excited", wave="both") + kid("mia", 420, 590, .5, "smile", wave=True))

# p11 They write the ABCs: Mia writes on the chalkboard
P["p11"] = svg("#e8f0ff", classroom("#e8f0ff", "#c9a77a", 470, False) + board(60, 60, 420, 240, "A B C")
    + kid("mia", 470, 590, .55, "smile", wave=True) + part("bob", f'<rect x="528" y="312" width="30" height="14" rx="4" fill="#fff" {O4}/>'))

# p12 The children are busy at school. What other things do they do?  Ideas float above the kids
idea = lambda x, y, inner: part("bob", f'<circle cx="{x}" cy="{y}" r="62" fill="#fff" {O}/>' + inner)
P["p12"] = svg("#fff0f6", classroom("#fff0f6", "#c9a77a", 470, False)
    + idea(110, 120, open_book_small(110, 125, 1.1)) + idea(300, 90, text(300, 112, "?", 80, "#7c4dff")) + idea(490, 120, f'<circle cx="490" cy="120" r="30" fill="#ef4b3c" {O4}/>')
    + idea(200, 250, FR.fruit("apple", 200, 255, .32, False)) + idea(400, 250, notes([(395, 275, .8)]))
    + kid("sam", 110, 590, .42, "lookup") + kid("zoe", 240, 590, .42, "lookup") + kid("leo", 370, 590, .42, "lookup") + kid("mia", 500, 590, .42, "lookup"))

save("busy-at-school", P)
