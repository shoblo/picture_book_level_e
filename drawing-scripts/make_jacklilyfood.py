"""Jack and Lily's Favorite Food — new pictures for Picture books 4th.
The same Jack and Lily (grey cat, blue collar) as in "Go Away, Lily". At dinner Jack eats chicken, beef, tuna,
pork and turkey; each time Lily turns up her nose at her bowl. Then salmon: they both love it.
Moving parts: eyes blink, Lily's tail wags and head tilts, "no" lines and hearts bob, steam twinkles."""
from b4lib import *

def jackb(x, y, s=.5, expr="happy", **k): return bust("jack", x, y, s, expr, **k)

def nope(x, y):
    return part("twinkle", f'<path d="M{x-40} {y} l-20 -14 M{x-44} {y+20} h-24 M{x+40} {y} l20 -14 M{x+44} {y+20} h24" stroke="{K}" stroke-width="5"/>')

def dinner(dish, lily, wall="#fff4e0"):
    """Jack at the table eating 'dish'; Lily on the floor with the same food in her bowl (drawn by 'lily')"""
    plate_ = plate(170, 400, 80, food(dish, 170, 382, .6))
    return svg(wall, room(wall, "#d9a066", 470, window=(410, 50)) + cut_below(jackb(170, 270, .5, "happy"), 380, "jk")
               + table(170, 600, 300, 200, "#e8b468") + plate_ + f'<rect y="510" width="600" height="90" fill="#d9a066"/>' + lily)

def bowl_with(x, y, dish):
    return bowlfood(x, y, 1.0, "#2f9be1", "#c9783a") + food(dish, x, y - 44, .5)

P = {}
# cover: Jack and Lily share a plate of salmon, hearts above them
P["cover"] = svg("#ffe9f0", room("#ffe9f0", "#d9a066", 470) + jackb(200, 330, .55, "happy") + f'<rect y="470" width="600" height="130" fill="#d9a066"/>'
    + plate(300, 520, 120, food("salmon", 300, 500, .9)) + sitcat(450, 560, .62) + heart(300, 120, 1.0) + heart(220, 160, .6, "#ff5fa2") + heart(390, 150, .7, "#ef4b3c"))

# p3 In some ways, Jack and Lily are different.  A boy and a cat, back to back on the rug
P["p3"] = svg("#e8f0ff", room("#e8f0ff", "#c9a77a", 470) + rug(300, 550, 260, 46, "#7cc7ff") + kid("jack", 210, 580, .5, "smile") + sitcat(410, 575, .6, flip=True)
    + text(300, 130, "?", 90, "#7c4dff", extra=f'stroke="{K}" stroke-width="3"'))

# p4..p8: Jack likes it; Lily doesn't (a different way of saying no each time)
P["p4"] = dinner("chicken", bowl_with(400, 590, "chicken") + sitcat(520, 590, .58, flip=True) + nope(520, 420))
P["p5"] = dinner("beef", bowl_with(380, 590, "beef") + sidecat(500, 590, .48) + nope(560, 470))
P["p6"] = dinner("tuna", bowl_with(390, 590, "tuna") + curlcat(510, 590, .55) + nope(510, 500))
P["p7"] = dinner("pork", bowl_with(380, 590, "pork") + sitcat(510, 590, .56) + nope(510, 420))
P["p8"] = dinner("turkey", bowl_with(380, 590, "turkey") + sidecat(510, 590, .46) + nope(570, 470))

# p9 Jack loves salmon. Lily does, too!  She eats it up
P["p9"] = dinner("salmon", bowl_with(390, 590, "salmon") + sidecat(530, 590, .5, pose="crouch", flip=True) + heart(470, 430, .7))

# p10 In this way, Jack and Lily are the same.  Both full and happy, licking their lips
P["p10"] = svg("#e9f7ef", room("#e9f7ef", "#c9a77a", 470) + sofa(300, 560, 460, "#3fbf7f", "#2f9f68") + cut_below(jackb(210, 330, .48, "happy"), 470, "jk")
    + f'<rect x="80" y="440" width="440" height="70" rx="20" fill="#3fbf7f" {O}/>' + sitcat(400, 470, .55) + heart(300, 150, 1.1) + food("salmon", 300, 250, .6))

save("jack-and-lilys-favorite-food", P)
