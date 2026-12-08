"""The Sky Is Falling — new pictures for Picture books 5th.
An acorn drops on Rabbit's head; Rabbit runs to Fox, Fox to Bear, Bear to Squirrel, Squirrel to Deer, Deer to Mouse,
and Mouse to Wise Old Owl, who explains it was only a nut.  Each "runs to tell" page shows the runner (with speed
lines) arriving at the next animal, each in a different part of the wood.
Moving parts: eyes blink, tails wag, the acorn bobs, speech bubbles bob, leaves drift, stars twinkle."""
from b5lib import *

def acorn(x, y, s=1, rot=0):
    return part("bob", f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><ellipse cx="0" cy="14" rx="20" ry="26" fill="#c98a4b" {O4}/>'
                f'<path d="M-24 -2 Q-24 -24 0 -24 Q24 -24 24 -2 Z" fill="#8a5a33" {O4}/><path d="M0 -24 q4 -12 12 -14" fill="none" stroke="{K}" stroke-width="5"/></g>')

def wood(sky="#dff3ff", ground="#9fd46a", gy=440, trees=((70, .9), (530, .8))):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + "".join(tree(tx, gy + 10, s) for tx, s in trees)
            + f'<path d="M-10 {gy} Q300 {gy - 30} 610 {gy} V610 H-10 Z" fill="{ground}" {O}/>'
            + part("drift", "".join(f'<path d="M{lx} {ly} q10 -12 20 0 q-10 12 -20 0 Z" fill="#ffb627" {O4}/>' for lx, ly in ((180, 120), (420, 90), (300, 200)))))

def speed(x, y, n=3):
    return part("drift", "".join(f'<path d="M{x} {y + i * 26} h-{60 + i * 14}" stroke="{K}" stroke-width="6" stroke-linecap="round"/>' for i in range(n)))

def falling(x, y, tail="left", size=26):
    return bubble(x, y, "The sky is falling!", size, tail)

P = {}
# cover: Rabbit looks up in alarm as the acorn falls
P["cover"] = svg("#dff3ff", wood() + tree(300, 300, 1.3) + acorn(420, 150, 1.4, 20) + A.rabbit(260, 540, 1.0, "#c9a27a", "#f2e2cc", pose="tall")
    + part("twinkle", text(400, 440, "!", 80, "#ef4b3c")))

# p3 A nut falls from a tree. The nut hits Rabbit.  Bonk! the acorn bounces off Rabbit's head
P["p3"] = svg("#e8f6ff", wood("#e8f6ff", trees=((520, .9),)) + f'<path d="M-10 60 Q120 40 260 90" fill="none" stroke="#8a5a33" stroke-width="26"/><path d="M-10 60 Q120 40 260 90" fill="none" stroke="{K}" stroke-width="6" opacity=".3"/>'
    + f'<ellipse cx="200" cy="80" rx="90" ry="40" fill="#5bbf4a" {O}/>' + acorn(360, 190, 1.2, 30) + stars([(170, 330, .8), (380, 330, .7)])
    + A.rabbit(270, 540, 1.0, "#c9a27a", "#f2e2cc") + soundword(480, 330, "BONK!", 50))

# p4 Rabbit runs to tell Fox.  Rabbit dashes in from the left; Fox sits by a rock
P["p4"] = svg("#dff3ff", wood("#dff3ff", "#a7da74", trees=((300, .7),)) + rock(480, 560, 1.4) + fox(470, 520, .75, flip=True, sit=True)
    + speed(80, 420) + A.rabbit(170, 540, .8, "#c9a27a", "#f2e2cc", pose="run") + falling(230, 260))

# p5 Fox runs to tell Bear.  Fox runs toward Bear by a stream
P["p5"] = svg("#e4f4ff", wood("#e4f4ff", "#9fd46a", trees=((80, .8),)) + f'<path d="M380 600 Q420 520 520 460 L610 450 V600 Z" fill="#7fd0e0" {O}/>'
    + A.sitter(470, 470, .65, "bear") + speed(60, 470) + fox(200, 540, .75) + falling(230, 250))

# p6 Bear runs to tell Squirrel.  Squirrel on a stump; Bear lumbers over
P["p6"] = svg("#dff3ff", wood("#dff3ff", "#a7da74", trees=((540, .9),)) + f'<rect x="400" y="430" width="110" height="90" rx="10" fill="#a8743f" {O}/><ellipse cx="455" cy="430" rx="55" ry="16" fill="#e0b07a" {O}/>'
    + squirrel(455, 425, .75, True) + speed(60, 400) + A.sitter(190, 560, .6, "bear") + falling(250, 200))

# p7 Squirrel runs to tell Deer.  Squirrel scampers to a deer in a meadow of flowers
P["p7"] = svg("#e8f6ff", wood("#e8f6ff", "#b2e27e", trees=()) + flower(80, 560, .7) + flower(560, 580, .6, "#ffd23f")
    + deer(420, 540, .85, True) + speed(70, 470) + squirrel(170, 540, .8) + falling(220, 240))

# p8 Deer runs to tell Mouse.  Deer leaps toward a tiny mouse by its hole in a bank
P["p8"] = svg("#dff3ff", wood("#dff3ff", "#9fd46a", trees=((60, .8),)) + f'<path d="M400 600 Q420 420 610 400 V600 Z" fill="#a8743f" {O}/><ellipse cx="500" cy="530" rx="34" ry="40" fill="#3b2a20"/>'
    + mouse(470, 560, .8) + speed(90, 400) + deer(220, 560, .7) + falling(220, 120))

# p9 Mouse runs to tell Wise Old Owl. ... "No, it is not," says Wise Old Owl.  Night-blue dusk, Owl on a branch, Mouse below
P["p9"] = svg("#c9dcff", f'<rect width="600" height="600" fill="#c9dcff"/>' + stars([(80, 60, .8), (500, 50, .7), (300, 40, .6)])
    + f'<path d="M610 220 Q440 210 300 250" fill="none" stroke="{K}" stroke-width="30" stroke-linecap="round"/><path d="M610 220 Q440 210 300 250" fill="none" stroke="#8a5a33" stroke-width="20" stroke-linecap="round"/>'
    + f'<rect x="530" y="200" width="80" height="400" fill="#8a5a33" {O}/>' + owl(420, 220, .9) + grass(500, "#8bc46a")
    + speed(80, 520, 2) + mouse(180, 560, .9) + bubble(180, 380, "The sky is falling!", 24, "left") + bubble(200, 110, "No, it is not.", 28, "right"))

# p10 "A nut fell," ... "It hit Rabbit on the head."  Owl holds up the acorn; the animals gather, Rabbit rubs his head
P["p10"] = svg("#fff4d6", wood("#fff4d6", "#a7da74", 430, trees=()) + f'<rect x="250" y="250" width="100" height="200" fill="#8a5a33" {O}/>' + owl(300, 260, .7)
    + acorn(380, 160, 1.3) + A.rabbit(110, 560, .7, "#c9a27a", "#f2e2cc") + stars([(90, 330, .6), (140, 320, .5)])
    + mouse(230, 570, .55) + fox(440, 560, .5, True, sit=True) + squirrel(530, 570, .45, True))

save("the-sky-is-falling", P)
