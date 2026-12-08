"""Lucy Did It — new pictures for Picture books 4th.
Lucy, a ginger cat, leaves a trail of noise round the house — a torn shopping bag, a falling book, spilt paint,
a dropped pan, a ringing bell, a barking dog and a whoosh out of the room — each with a big comic sound word.
On the last page the dog has paint on its paws... or did she?
Moving parts: sound bursts twinkle, eyes blink, tails wag, apples and the bell bob."""
from b4lib import *

GINGER = [("#ff9f43", "#ffb26b"), ("#ffe0bd", "#fff1de"), ("#d9782a", "#e88a3a")]
def lucy(x, y, s=.6, **k): return sitcat(x, y, s, GINGER, "#7c4dff", **k)
def lucy_side(x, y, s=.55, pose="walk", flip=False): return sidecat(x, y, s, "#ffb26b", "#fff1de", "#e88a3a", "#7c4dff", pose, flip)
def rex(x, y, s=.7, flip=False, head_dy=0): return sniffer(x, y, s, flip, c="#c98a4b", patch="#7a4f2a", head_dy=head_dy)

def kitchen(wall="#fff1d6"):
    return (room(wall, "#c9a77a", 470) + f'<rect x="0" y="330" width="600" height="30" fill="#e8b468" {O}/><rect x="0" y="360" width="600" height="110" fill="#d99a52" {O}/>'
            + "".join(f'<rect x="{x}" y="372" width="120" height="86" rx="6" fill="#e8b468" {O4}/><circle cx="{x+60}" cy="390" r="6" fill="{K}"/>' for x in (20, 160, 300, 440)))

P = {}
# cover: Lucy sits proudly among the mess: torn bag, a tipped paint pot, a pan
def paintspill(x, y):
    """a paint pot tipped over at x,y with a red puddle running to the right"""
    return (f'<path d="M{x-10} {y+20} Q{x+70} {y-20} {x+170} {y+16} Q{x+110} {y+60} {x} {y+50} Z" fill="#ef4b3c" {O4}/>'
            f'<g transform="translate({x} {y}) rotate(-70)"><rect x="-40" y="-50" width="80" height="90" rx="8" fill="#c9d1d9" {O}/><path d="M-40 -30 H40" stroke="#ef4b3c" stroke-width="12"/></g>')
paint = paintspill(90, 540)
P["cover"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 470) + paint + lucy(330, 580, .7) + food("tomato", 480, 540, .5) + food("lemon", 540, 570, .4) + soundword(430, 150, "OOPS!", 60))

# p3 Rip went the bag. Lucy did it!  The shopping bag tears and fruit tumbles out
bag = f'<path d="M150 470 L130 300 H310 L290 470 Z" fill="#d9b47a" {O}/><path d="M250 300 L270 360 L240 400 L280 470" fill="none" stroke="{K}" stroke-width="6"/>'
fruit = part("bob", food("tomato", 360, 520, .5) + food("lemon", 440, 545, .45) + food("pepper", 330, 440, .5) + food("onion", 520, 520, .45))
P["p3"] = svg("#fff1d6", kitchen() + bag + fruit + lucy_side(200, 580, .55) + soundword(430, 150, "RIP!", 80))

# p4 Crash went the book. Lucy did it!  She knocks a book off the shelf
shelf = f'<rect x="60" y="200" width="300" height="20" fill="#a0683a" {O}/>' + "".join(f'<rect x="{x}" y="{130 if i % 2 else 120}" width="34" height="{80 if i % 2 else 80}" rx="4" fill="{c}" {O4}/>' for i, (x, c) in enumerate(((80, "#ef4b3c"), (118, "#2f9be1"), (156, "#3fbf7f"), (194, "#ffd23f"))))
falling = f'<g transform="translate(300 400) rotate(30)"><rect x="-60" y="-44" width="120" height="88" rx="6" fill="#7c4dff" {O}/><rect x="-50" y="-34" width="100" height="68" fill="#fff" {O4}/></g>'
P["p4"] = svg("#e8f0ff", room("#e8f0ff", "#c9a77a", 470) + shelf + lucy(290, 200, .45) + falling + soundword(430, 400, "CRASH!", 56))

# p5 Plop went the paint. Lucy did it!
P["p5"] = svg("#e9f7ef", room("#e9f7ef", "#c9a77a", 470) + paintspill(360, 530)
    + "".join(f'<ellipse cx="{px}" cy="{py}" rx="16" ry="9" fill="#ef4b3c"/>' for px, py in ((120, 560), (160, 520), (90, 500)))
    + lucy_side(150, 600, .5, flip=True) + soundword(430, 160, "PLOP!", 76, "#fff", burst="#ef4b3c"))

# p6 Clang went the pan. Lucy did it!
pan = f'<g transform="translate(330 540) rotate(-15)"><ellipse rx="100" ry="34" fill="#9aa3ad" {O}/><ellipse rx="80" ry="24" fill="#c9d1d9"/><rect x="96" y="-10" width="130" height="20" rx="8" fill="{K}"/></g>'
P["p6"] = svg("#fff1d6", kitchen() + lucy(150, 330, .5) + pan + soundword(420, 170, "CLANG!", 56))

# p7 Ding went the bell. Lucy did it!  She bats the little bell by the door
bell = part("wag", f'<path d="M420 120 V170" stroke="{K}" stroke-width="5"/><path d="M380 250 Q380 170 420 170 Q460 170 460 250 Z" fill="#ffd23f" {O}/><circle cx="420" cy="258" r="12" fill="#c9a24a" {O4}/>', "50% 0%")
P["p7"] = svg("#ffefe6", room("#ffefe6", "#c9a77a", 470) + f'<rect x="460" y="100" width="130" height="370" fill="#a0683a" {O}/>' + bell
    + sidecat(300, 470, .55, "#ffb26b", "#fff1de", "#e88a3a", "#7c4dff") + soundword(150, 160, "DING!", 70, "#2f9be1", burst="#ffe066"))

# p8 Woof went the dog. Lucy did it!  She sneaks up on the sleeping dog and makes him jump
P["p8"] = svg("#e8f0ff", room("#e8f0ff", "#c9a77a", 470) + rug(250, 550, 220, 46, "#3fbf7f") + rex(250, 560, .7, head_dy=-30) + lucy(500, 580, .55)
    + soundword(160, 160, "WOOF!", 70))

# p9 Whoosh went the cat. Lucy did it!  She dashes out of the room
P["p9"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 470) + lucy_side(380, 560, .6, "run") + part("drift", f'<path d="M40 460 h120 M20 500 h150 M60 540 h110" stroke="{K}" stroke-width="7"/>')
    + soundword(260, 180, "WHOOSH!", 52, "#fff", burst="#7cc7ff"))

# p10 Or did she?  The dog has red paint on his paws and nose...
paws = "".join(f'<ellipse cx="{px}" cy="{py}" rx="16" ry="10" fill="#ef4b3c"/>' for px, py in ((90, 590), (150, 570), (210, 590)))
P["p10"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 470) + paws + rex(300, 590, .75) + f'<ellipse cx="368" cy="590" rx="22" ry="9" fill="#ef4b3c"/><ellipse cx="300" cy="590" rx="22" ry="9" fill="#ef4b3c"/>'
    + f'<rect x="30" y="420" width="170" height="18" fill="#a0683a" {O}/>' + lucy(110, 422, .4) + text(500, 160, "?", 110, "#7c4dff", extra=f'stroke="{K}" stroke-width="3"'))

save("lucy-did-it", P)
