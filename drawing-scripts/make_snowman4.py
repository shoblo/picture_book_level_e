"""We Make a Snowman — new pictures for Picture books 4th.
Zoe goes out into the snow, Sam and Mia join her, and together they roll a snowman, give it stick arms,
coal eyes, a carrot nose and a smile, play round it, then go in for Dad's hot soup.
Kids wear winter hats and scarves drawn over the kids.py faces; the snowman is built up page by page.
Moving parts: snow drifts, eyes blink, the snowman's arms wag, steam twinkles."""
import random
from b4lib import *

def beanie(c="#ef4b3c", c2="#fff"):
    """a woolly hat and scarf for a kid (head centre 0,0, radius 98)"""
    return (f'<path d="M-100 -50 Q-100 -150 0 -150 Q100 -150 100 -50 Z" fill="{c}" {O}/><rect x="-106" y="-64" width="212" height="34" rx="16" fill="{c2}" {O}/>'
            f'<circle cx="0" cy="-158" r="24" fill="{c2}" {O}/>'
            f'<path d="M-70 96 Q0 130 70 96 L76 122 Q0 158 -76 122 Z" fill="{c}" {O}/><path d="M34 120 L44 210 L72 206 L58 116 Z" fill="{c}" {O}/>')

def wkid(who, x, y=590, s=.48, expr="happy", coat="#2f9be1", hat="#ef4b3c", **k):
    return kid(who, x, y, s, expr, wear=("shirt", "pants", "shoes", "jacket"), colors=dict(jacket=coat, shirt=coat, shoes="#5a3a24"), hat=beanie(hat), **k)

def snowscene(sky="#cfe6fb", gy=440, house=True):
    r = random.Random(3)
    flakes = part("drift", "".join(f'<circle cx="{r.randint(10, 590)}" cy="{r.randint(10, 420)}" r="{r.choice((4, 5, 6))}" fill="#fff"/>' for _ in range(30)))
    h = (f'<rect x="420" y="250" width="160" height="190" fill="#ef6f6c" {O}/><path d="M400 260 L500 180 L600 260 Z" fill="#fff" {O}/>'
         f'<rect x="450" y="300" width="50" height="50" fill="#fff6b0" {O4}/><rect x="520" y="350" width="40" height="90" fill="#7a4a3a" {O4}/>') if house else ""
    return f'<rect width="600" height="600" fill="{sky}"/>' + h + f'<path d="M-10 {gy} Q300 {gy-30} 610 {gy} V610 H-10 Z" fill="#fff" {O}/>' + flakes

def snowman(x, y, s=1, arms=False, face=False, hat=False):
    g = f'<circle cx="0" cy="-90" r="90" fill="#fff" {O}/><circle cx="0" cy="-230" r="66" fill="#fff" {O}/>'
    if arms:
        g += part("wag", f'<path d="M-60 -240 L-150 -300 M-120 -280 L-140 -320" fill="none" stroke="#7a4a2a" stroke-width="10"/>', "100% 100%")
        g += part("wag", f'<path d="M60 -240 L150 -300 M120 -280 L140 -320" fill="none" stroke="#7a4a2a" stroke-width="10"/>', "0% 100%")
    if face:
        g += part("blink", f'<circle cx="-22" cy="-250" r="9" fill="{K}"/><circle cx="22" cy="-250" r="9" fill="{K}"/>')
        g += f'<path d="M0 -232 L46 -222 L0 -214 Z" fill="#ff9f1c" {O4}/>' + "".join(f'<circle cx="{mx}" cy="{my}" r="5" fill="{K}"/>' for mx, my in ((-24, -204), (-10, -196), (6, -196), (20, -204)))
        g += "".join(f'<circle cx="0" cy="{by}" r="8" fill="{K}"/>' for by in (-130, -95, -60))
    if hat:
        g += f'<rect x="-50" y="-300" width="100" height="16" rx="4" fill="{K}"/><rect x="-34" y="-370" width="68" height="74" fill="{K}"/><rect x="-34" y="-322" width="68" height="12" fill="#ef4b3c"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'

P = {}
# cover: the finished snowman with the three friends
P["cover"] = svg("#cfe6fb", snowscene() + snowman(300, 560, .9, True, True, True) + wkid("zoe", 120, 590, .45, "excited", "#7c4dff", "#ffd23f") + wkid("sam", 480, 590, .45, "happy", "#2f9be1", "#ef4b3c"))

# p3 I go out to play.  Zoe steps out of her front door into the snow
door = f'<rect x="90" y="190" width="150" height="260" fill="#7a4a3a" {O}/><rect x="40" y="140" width="250" height="310" fill="none" {O}/>'
P["p3"] = svg("#cfe6fb", snowscene(house=False) + f'<rect x="20" y="120" width="290" height="330" fill="#ef6f6c" {O}/>' + door + wkid("zoe", 330, 590, .5, "excited", "#7c4dff", "#ffd23f", wave=True))

# p4 My friends go out to play.  Sam and Mia come down their steps
steps = f'<rect x="330" y="420" width="240" height="30" fill="#c9ced6" {O4}/><rect x="360" y="390" width="180" height="30" fill="#c9ced6" {O4}/>'
P["p4"] = svg("#cfe6fb", snowscene() + steps + wkid("sam", 230, 590, .48, "happy", "#2f9be1", "#ef4b3c", wave=True) + wkid("mia", 380, 590, .48, "excited", "#ff5fa2", "#3fbf7f"))

# p5 We play in the snow.  Snowballs and a snow angel
balls = part("bob", "".join(f'<circle cx="{bx}" cy="{by}" r="16" fill="#fff" {O4}/>' for bx, by in ((260, 300), (330, 260))))
P["p5"] = svg("#cfe6fb", snowscene() + wkid("zoe", 130, 590, .46, "excited", "#7c4dff", "#ffd23f", wave=True) + balls + wkid("sam", 470, 590, .46, "scared", "#2f9be1", "#ef4b3c", wave="both"))

# p6 We make a snowman.  Rolling the big snowballs, the body is done
P["p6"] = svg("#cfe6fb", snowscene() + snowman(300, 560, .85) + wkid("mia", 120, 590, .46, "happy", "#ff5fa2", "#3fbf7f") + wkid("zoe", 490, 590, .46, "smile", "#7c4dff", "#ffd23f"))

# p7 We make arms for the snowman.  Two sticks
P["p7"] = svg("#cfe6fb", snowscene() + snowman(300, 560, .85, True) + wkid("sam", 110, 590, .46, "excited", "#2f9be1", "#ef4b3c", wave=True) + wkid("mia", 490, 590, .46, "happy", "#ff5fa2", "#3fbf7f"))

# p8 We make eyes for the snowman. We make a nose and a mouth.
P["p8"] = svg("#cfe6fb", snowscene() + snowman(300, 560, .85, True, True) + wkid("zoe", 110, 590, .46, "excited", "#7c4dff", "#ffd23f", wave=True) + wkid("sam", 490, 590, .46, "happy", "#2f9be1", "#ef4b3c"))

# p9 We play with the snowman.  Hat on, everyone dances round it
P["p9"] = svg("#cfe6fb", snowscene() + snowman(300, 560, .85, True, True, True) + wkid("zoe", 90, 590, .42, "excited", "#7c4dff", "#ffd23f", wave="both")
    + wkid("mia", 200, 600, .4, "happy", "#ff5fa2", "#3fbf7f", wave=True) + wkid("sam", 500, 590, .42, "excited", "#2f9be1", "#ef4b3c", wave="both"))

# p10 We go in the house. Dad makes hot soup. Yum.
soup = lambda x: f'<path d="M{x-50} 440 Q{x-50} 490 {x} 490 Q{x+50} 490 {x+50} 440 Z" fill="#ffffff" {O4}/><ellipse cx="{x}" cy="440" rx="50" ry="12" fill="#ff9f43" {O4}/>' + part("twinkle", f'<path d="M{x-10} 420 q-10 -20 0 -40 M{x+12} 420 q10 -20 0 -40" fill="none" stroke="#c9d1d9" stroke-width="5"/>')
P["p10"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 470, window=(400, 60)) + cut_below(bust("dad", 540, 230, .42, "smile") + bust("zoe", 100, 330, .38) + bust("sam", 250, 330, .38, "excited") + bust("mia", 400, 330, .38), 450, "sp")
    + table(300, 600, 600, 140, "#e8b468", "#ef4b3c") + soup(100) + soup(250) + soup(400))

save("we-make-a-snowman", P)
