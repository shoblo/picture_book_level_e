"""Get In — new pictures for Picture books 4th.
A hot day and a blue-and-yellow paddling pool in the garden (b4lib.pool). Sam gets in, then Mia, Dad, Mom,
a duck, a dog and a pig (b3lib.ahead heads) — until an elephant (animals.sitter) wants a turn too.
Moving parts: eyes blink, the water ripples drift, splashes twinkle, the rubber duck bobs, the dog's tongue talks,
the elephant's ear wags."""
from b4lib import *

CX, CY, RX, RY, H = 300, 380, 280, 92, 100
def garden(sky="#cfeeff"):
    hedge = "".join(f'<circle cx="{x}" cy="290" r="50" fill="#4fae4a" {O}/>' for x in range(-20, 660, 80))
    return (f'<rect width="600" height="600" fill="{sky}"/>' + sun(90, 80, 40, face=True) + cloud(470, 70, .8)
            + hedge + f'<rect y="290" width="600" height="310" fill="#8bd46a"/><path d="M0 290 H600" stroke="{K}" stroke-width="6"/>')

# the bathers, in the order they get in: grown-ups at the back, kids at the sides, animals in front
def sam(e="happy"): return bust("sam", 130, 340, .38, e)
def mia(e="happy"): return bust("mia", 470, 340, .38, e)
def dad(e="smile"): return bust("dad", 235, 300, .44, e)
def mom(e="smile"): return bust("mom", 365, 300, .44, e)
def duck(): return ahead("duck", 205, 362, .5)
def dog(): return ahead("dog", 300, 360, .52)
def pig(): return ahead("pig", 395, 364, .5)

def scene(bathers, extra_back="", extra_front=""):
    return svg("#cfeeff", garden() + extra_back + pool(CX, CY, bathers, RX, RY, H) + extra_front)

P = {}
# cover: the empty pool waiting, a rubber duck and a float ring on the water
P["cover"] = scene(float_ring(230, 390, 1.0) + rubber_duck(390, 400, .9))

# p3 Can the boy get in? Yes, he can.  Sam jumps in with a splash
P["p3"] = scene(sam("excited") + splash(130, 370, 1.0) + rubber_duck(380, 410, .8))

# p4 Can the girl get in? Yes, she can.
P["p4"] = scene(sam() + mia("excited") + splash(470, 370, .9) + rubber_duck(300, 410, .7))

# p5 Can the man get in? Yes, he can.
P["p5"] = scene(dad("happy") + sam() + mia() + splash(235, 330, .8))

# p6 Can the woman get in? Yes, she can.
P["p6"] = scene(dad() + mom("happy") + sam() + mia() + splash(365, 330, .8))

# p7 Can the duck get in? Yes, it can.
P["p7"] = scene(dad() + mom() + sam() + mia() + duck() + splash(205, 384, .5))

# p8 Can the dog get in? Yes, it can.
P["p8"] = scene(dad() + mom() + sam("excited") + mia() + duck() + dog() + splash(300, 384, .5))

# p9 Can the pig get in? Yes, it can.  Very full now!
P["p9"] = scene(dad("happy") + mom("happy") + sam("excited") + mia("excited") + duck() + dog() + pig() + splash(395, 386, .5))

# p10 Can the elephant get in? No, it cannot.  The elephant is far too big; everyone looks surprised
ele = A.sitter(0, 0, 1, "elephant")
elephant = f'<g transform="translate(500 590) scale(1.05)">{ele}</g>'
crowd = (bust("dad", 175, 316, .4, "scared") + bust("mom", 295, 316, .4, "scared") + bust("sam", 80, 352, .34, "scared") + bust("mia", 380, 352, .34, "scared")
         + ahead("duck", 145, 376, .44) + ahead("dog", 230, 374, .46) + ahead("pig", 315, 378, .44))
P["p10"] = svg("#cfeeff", garden() + pool(230, CY + 10, crowd, 220, 84, 100, cid="poolp10") + elephant
    + text(470, 140, "?", 90, "#7c4dff", extra=f'stroke="{K}" stroke-width="3"'))

save("get-in", P)
