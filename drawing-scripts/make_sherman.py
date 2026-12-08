"""Sherman Sure Is Shy — new pictures for Picture books 4th.
In a sunny park the peacocks show off their fans: Wally (blue-green, wonderful), Preston (purple, proud, a gold crown),
Fred (orange-teal, fancy, with a bow tie) and Greg (gold, grand and huge). Sherman keeps his tail down and hides
behind a bush, a tree, a rock. Then Shirley the peahen likes him — and she is shy too.
Moving parts: fans tilt, tails wag, heads tilt, eyes blink, sparkles and hearts twinkle and bob."""
from b4lib import *

def park(sky="#e6f7d6"):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + cloud(100, 70, .7) + cloud(480, 90, .6)
            + f'<path d="M-10 430 Q300 400 610 430 V610 H-10 Z" fill="#9fd47a" {O}/>' + "".join(flower(fx, 560, .35, fc, 30) for fx, fc in ((60, "#ff5fa2"), (540, "#ffd23f"))))

def sherman(x, y=560, s=.7, flip=False):
    return peafowl(x, y, s, "#2f5bd9", "#3f9fd8", "#2f5bd9", open_=False, flip=flip, blush=True, bow=True)

def shirley(x, y=560, s=.6, flip=True, blush=False):
    return peafowl(x, y, s, hen=True, open_=False, flip=flip, blush=blush, bow=blush)

crown = f'<path d="M-8 -296 L-4 -316 L6 -302 L14 -318 L20 -300 Z" fill="#ffd23f" {O4}/>'
bowtie = f'<g transform="translate(14 -230)"><path d="M0 0 L-18 -10 V10 Z M0 0 L18 -10 V10 Z" fill="#ef4b3c" {O4}/><circle r="5" fill="#ef4b3c" {O4}/></g>'

P = {}
# cover: Sherman with his tail down, peeking out from behind a bush with rosy cheeks
P["cover"] = svg("#e6f7d6", park() + sherman(330, 560, .85) + bush(200, 590, 1.6, "#5bbf4a"))

# p3 Wally sure is wonderful.  A big blue-green fan, sparkles all round; Sherman watches from the side
P["p3"] = svg("#e6f7d6", park() + peafowl(250, 560, .95, "#2f5bd9", "#2f9f8a") + stars([(90, 140, .8), (420, 120, .7), (480, 260, .6)]) + sherman(520, 570, .45, flip=True))

# p4 Sherman sure is shy.  He hides behind a bush
P["p4"] = svg("#e6f7d6", park() + sherman(330, 560, .7) + bush(300, 600, 1.5, "#5bbf4a"))

# p5 Preston sure is proud.  A purple fan, chest out, a little gold crown
P["p5"] = svg("#f2ecff", park("#f2ecff") + peafowl(260, 560, .95, "#6a3fd8", "#9b78ff", "#2f5bd9", extra=crown) + sherman(530, 570, .45, flip=True))

# p6 Sherman sure is shy.  He peeks out from behind a tree
P["p6"] = svg("#e6f7d6", park() + sherman(480, 560, .65, flip=True) + tree(320, 600, 1.15))

# p7 Fred sure is fancy.  An orange-and-teal fan and a red bow tie
P["p7"] = svg("#fff1d6", park("#fff1d6") + peafowl(260, 560, .95, "#2fbfb0", "#ff9f1c", "#ef4b3c", extra=bowtie) + sherman(530, 570, .45, flip=True))

# p8 Sherman sure is shy.  He tucks his head down behind a big rock
P["p8"] = svg("#e6f7d6", park() + sherman(410, 560, .65) + rock(290, 600, 1.9, "#b8b0a6"))

# p9 Greg sure is grand.  A huge golden fan that fills the sky
P["p9"] = svg("#fff4c9", park("#fff4c9") + peafowl(300, 580, 1.25, "#2f5bd9", "#e8b42a", "#ef4b3c") + stars([(80, 100, .9), (520, 90, .8)]))

# p10 Sherman sure is shy.  All alone, looking at his feet
P["p10"] = svg("#e8f0ff", park("#e8f0ff") + sherman(360, 570, .8))

# p11 Shirley sure likes Sherman.  The peahen walks up to him, a heart above her
P["p11"] = svg("#ffeef4", park("#ffeef4") + sherman(260, 570, .7) + shirley(450, 570, .7) + heart(430, 280, .8))

# p12 Shirley is shy, too.  Both blushing, side by side, hearts floating up
P["p12"] = svg("#ffeef4", park("#ffeef4") + sherman(270, 570, .7) + shirley(420, 570, .7, blush=True) + heart(300, 180, .9) + heart(240, 240, .5, "#ff5fa2") + heart(370, 230, .5, "#ef4b3c"))

save("sherman-sure-is-shy", P)
