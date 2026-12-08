"""Who, Who, Who? — new pictures for Picture books 4th.
A little owl (make_birdcolors.py owl) wants a friend to fly, hunt, play, read, sing and eat with. Nobody answers —
until a big alligator says "I do!" and the little owl says no way.
Moving parts: eyes blink, notes and question marks twinkle and bob, the alligator's jaw talks, the swing sways."""
from b4lib import *

def woods(sky="#e0eaff"):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + pine(80, 470, 1.0) + pine(540, 470, .8)
            + f'<path d="M-10 460 Q300 430 610 460 V610 H-10 Z" fill="#9fd47a" {O}/>')

def q(x, y, s=1):
    return part("bob", text(x, y, "?", 70 * s, "#7c4dff", extra=f'stroke="{K}" stroke-width="3"'))

def alligator(x, y, s=1):
    teeth = "".join(f'<path d="M{tx} -40 l8 14 l8 -14 Z" fill="#fff" stroke="{K}" stroke-width="2"/>' for tx in range(60, 230, 22))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-260 -20 Q-200 -40 -120 -40 L-120 0 Q-200 0 -260 -20 Z" fill="#3f9f4a" {O}/>'
            f'<ellipse cx="-20" cy="-30" rx="120" ry="44" fill="#4fae4a" {O}/>' + "".join(f'<path d="M{bx} -70 l14 -18 l14 18 Z" fill="#3f8f3a" {O4}/>' for bx in range(-120, 80, 36))
            + f'<path d="M60 -40 H250 Q270 -30 250 -16 H60 Z" fill="#4fae4a" {O}/>'
            + part("talk", f'<path d="M60 -50 H240 Q260 -70 240 -90 Q150 -100 60 -80 Z" fill="#4fae4a" {O}/>' + teeth, "0% 100%")
            + f'<circle cx="80" cy="-96" r="18" fill="#4fae4a" {O}/>' + part("blink", f'<circle cx="84" cy="-100" r="8" fill="{K}"/>')
            + f'<path d="M-80 0 v26 M20 0 v26" stroke="#3f8f3a" stroke-width="16"/></g>')

P = {}
# cover: the little owl on a branch, wings out, asking
def limb(y=380):
    d = f"M-10 {y} Q300 {y - 30} 610 {y + 10}"
    return f'<path d="{d}" fill="none" stroke="{K}" stroke-width="34"/><path d="{d}" fill="none" stroke="#8a5a33" stroke-width="22"/>'
branch = limb()
P["cover"] = svg("#d9d4ff", f'<rect width="600" height="600" fill="#d9d4ff"/>' + branch + owl(300, 380, 1.0) + q(150, 200) + q(450, 180, .8) + q(500, 300, .6))

# p3 "Who?" said the little owl.
P["p3"] = svg("#e0eaff", woods() + branch + owl(250, 380, .8) + bubble(430, 180, "Who?", 46, "left"))

# p4 "Who wants to fly with me?"  The owl flies over the trees
P["p4"] = svg("#cfe8ff", f'<rect width="600" height="600" fill="#cfe8ff"/>' + cloud(130, 110, .8) + "".join(pine(px, 600, .9) for px in (80, 230, 380, 530))
    + part("bob", f'<g transform="translate(300 260) rotate(-10)">' + owl(0, 0, .7) + '</g>') + part("flap", f'<path d="M260 180 Q190 130 150 200 Q210 190 260 220 Z" fill="#a8743a" {O}/>', "100% 50%")
    + part("flapR", f'<path d="M340 180 Q410 130 450 200 Q390 190 340 220 Z" fill="#a8743a" {O}/>', "0% 50%"))

# p5 "Who wants to hunt with me?"  A mouse scurries away into the grass
P["p5"] = svg("#e0eaff", woods() + bush(470, 520, 1.3) + owl(220, 470, .8) + part("drift", mouse(430, 560, .5)))

# p6 "Who wants to play with me?"  An empty swing
swing = (f'<path d="M150 600 L230 160 L310 600 M290 600 L370 160 L450 600" fill="none" stroke="#ef4b3c" stroke-width="18"/><path d="M220 160 H380" stroke="#ef4b3c" stroke-width="18"/>'
         + part("tilt", f'<path d="M270 160 V420 M330 160 V420" stroke="{K}" stroke-width="5"/><rect x="250" y="420" width="100" height="18" rx="6" fill="#a0683a" {O4}/>', "50% 0%"))
P["p6"] = svg("#e6f7e0", woods("#e6f7e0") + swing + owl(300, 418, .5) + q(470, 240))

# p7 "Who wants to read with me?"
P["p7"] = svg("#fff1d6", f'<rect width="600" height="600" fill="#fff1d6"/><rect y="470" width="600" height="130" fill="#d9b07a"/>' + owl(230, 480, .8) + bigbook(420, 470, .6, "#ffd23f") + q(470, 260))

# p8 "Who wants to sing with me?"
P["p8"] = svg("#f2ecff", f'<rect width="600" height="600" fill="#f2ecff"/>' + branch + owl(300, 380, .9) + notes([(130, 200, 1), (460, 150, .9), (500, 260, .7)]))

# p9 "Who wants to eat with me?"  A picnic of fruit on a leaf
fruitpile = food("lemon", 420, 520, .5) + food("tomato", 480, 500, .5) + food("pepper", 380, 480, .45)
P["p9"] = svg("#e6f7e0", woods("#e6f7e0") + f'<ellipse cx="420" cy="530" rx="140" ry="30" fill="#5bbf4a" {O}/>' + fruitpile + owl(200, 480, .8) + q(300, 220))

# p10 "I do," said the big alligator. "No way," said the little owl.
P["p10"] = svg("#e0eaff", woods() + f'<ellipse cx="320" cy="560" rx="300" ry="40" fill="#5ac8f5" {O}/>' + alligator(330, 560, .9) + limb(250)
    + owl(160, 192, .6) + bubble(430, 120, "I do!", 40, "right") + bubble(180, 90, "No way!", 34, "left"))

save("who-who-who", P)
