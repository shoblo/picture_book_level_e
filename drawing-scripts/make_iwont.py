"""I Won't — new pictures for Picture books 4th.
Leo keeps asking his big sister Zoe for something scary (a book, a mask, a song, a picture, sounds, a story,
a show) — each idea floats in his thought bubble with a silly monster (b4lib.monster) — and she always says no.
In the end they team up and shout BOO at Mom.
Moving parts: eyes blink, the monster's mouth talks and tail wags, thought bubbles bob, the ghost drifts, notes twinkle."""
from b4lib import *

def leo(x, y=590, s=.44, expr="excited", **k): return kid("leo", x, y, s, expr, **k)
def sis(x, y=590, s=.6, expr="sorry", **k): return kid("zoe", x, y, s, expr, **k)

def ghost(x, y, s=1):
    return part("drift", f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 60 V-40 Q-70 -120 0 -120 Q70 -120 70 -40 V60 l-23 -20 l-24 20 l-23 -20 l-23 20 l-24 -20 Z" fill="#fff" {O}/>'
                f'<ellipse cx="-24" cy="-50" rx="10" ry="16" fill="{K}"/><ellipse cx="24" cy="-50" rx="10" ry="16" fill="{K}"/><ellipse cx="0" cy="0" rx="14" ry="18" fill="{K}"/></g>')

def nohead(x, y):
    """little shake lines beside the sister's head: she is saying no"""
    return part("twinkle", f'<path d="M{x-70} {y-10} q-14 14 0 28 M{x-86} {y-20} q-20 24 0 48 M{x+70} {y-10} q14 14 0 28 M{x+86} {y-20} q20 24 0 48" fill="none" stroke="{K}" stroke-width="5"/>')

def scene(bg, inner, extra=""):
    """Leo on the left asks, his thought bubble above, big sister on the right says no"""
    return svg(bg, room(bg, "#c9a77a", 470) + extra + thought(230, 150, 300, 200, inner, (150, 300)) + leo(140, 590) + sis(440, 590) + nohead(440, 590 - 470 * .6))

def book_with(x, y, inner):
    return (f'<path d="M{x-120} {y} L{x} {y+20} L{x+120} {y} L{x+120} {y+50} L{x} {y+70} L{x-120} {y+50} Z" fill="#ef4b3c" {O}/>'
            f'<path d="M{x-110} {y-4} L{x} {y+14} L{x+110} {y-4}" fill="none" stroke="#fff" stroke-width="8"/>' + inner)

P = {}
# cover: Leo grins hopefully up at Zoe, who folds her arms and shakes her head
P["cover"] = svg("#cfe8ff", yard("#cfe8ff", 450) + f'<rect x="420" y="250" width="200" height="200" fill="#ffd27a" {O}/><path d="M400 260 L520 170 L640 260 Z" fill="#ef4b3c" {O}/>'
    + leo(170, 590, .5, "excited") + sis(380, 590, .66, "smile") + nohead(380, 590 - 470 * .66))

# p3 Will you read me a scary book? No, I won't.
P["p3"] = scene("#f2ecff", book_with(230, 200, monster(230, 210, .4)))

# p4 Will you make me a scary mask? No, I won't.
mask = f'<path d="M150 110 Q230 60 310 110 Q320 200 230 220 Q140 200 150 110 Z" fill="#ef4b3c" {O}/><path d="M180 140 l30 10 l-30 10 Z M280 140 l-30 10 l30 10 Z" fill="{K}"/><path d="M190 185 l12 -12 l12 12 l12 -12 l12 12 l12 -12 l12 12" fill="none" stroke="#fff" stroke-width="5"/><path d="M160 100 l-20 -40 l40 26 M300 100 l20 -40 l-40 26" fill="#ffd23f" {O4}/>'
P["p4"] = scene("#fff1d6", mask)

# p5 Will you sing me a scary song? No, I won't.
P["p5"] = scene("#e6f7e0", ghost(230, 170, .7) + notes([(150, 150, .7), (320, 140, .7)], "#7c4dff"))

# p6 Will you draw me a scary picture? No, I won't.
pic = f'<rect x="150" y="80" width="160" height="140" rx="6" fill="#fff" {O}/>' + monster(230, 210, .36, "#ff9f1c", "#e0702a")
P["p6"] = scene("#ffefe6", pic)

# p7 Will you make scary sounds? No, I won't.
P["p7"] = scene("#e8f0ff", text(230, 170, "OOOOH!", 50, "#7c4dff", extra=f'stroke="{K}" stroke-width="2"') + lines(140, 200, 3, 200, 30))

# p8 Will you tell me a scary story? No, I won't.
castle = f'<path d="M160 220 V130 h20 v-20 h20 v20 h30 v-20 h20 v20 h20 V220 Z" fill="#9aa3b8" {O4}/>' + ghost(290, 140, .45) + f'<circle cx="170" cy="90" r="16" fill="#fff3b0" {O4}/>'
P["p8"] = scene("#e9e4f7", f'<rect x="140" y="70" width="180" height="160" rx="12" fill="#3a4466"/>' + castle)

# p9 Will you watch a scary show with me? No, I won't.
tv = f'<rect x="140" y="80" width="180" height="130" rx="12" fill="#3d4b5c" {O}/><rect x="152" y="92" width="156" height="106" rx="6" fill="#bfe6ff"/>' + monster(230, 200, .34, "#6cd36c")
P["p9"] = scene("#fff4e0", tv)

# p10 Will you help me scare Mom? Yes, I will!  Together: BOO!
P["p10"] = svg("#ffe066", f'<rect width="600" height="600" fill="#ffe066"/><rect y="470" width="600" height="130" fill="#e0b85a"/>'
    + text(170, 140, "BOO!", 100, "#ef4b3c", extra=f'stroke="{K}" stroke-width="4"')
    + leo(110, 590, .46, "excited", wave="both") + sis(250, 590, .6, "excited", wave="both") + bust("mom", 470, 330, .55, "scared")
    + part("twinkle", f'<path d="M380 230 l-30 -20 M560 230 l30 -20 M370 290 h-30 M570 290 h30" stroke="{K}" stroke-width="6"/>')
    + f'<rect x="380" y="470" width="220" height="130" fill="#e0b85a"/>')

save("i-wont", P)
