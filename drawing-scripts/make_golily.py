"""Go Away, Lily — new pictures for Picture books 4th.
Jack (brown messy hair, orange top) and Lily, a grey cat with a blue collar (b4lib.sitcat / sidecat / curlcat),
who copies everything he does: sitting on the sofa, lying on his book, jumping on his blocks, eating from his
plate and racing him round the garden — until they both fall asleep and Mom whispers "Shhh".
Moving parts: eyes blink, Lily's tail wags, her head tilts, speech bubbles bob, Zs drift."""
from b4lib import *

def jack(x, y, s=.5, expr="happy", **k): return kid("jack", x, y, s, expr, **k)
def jackb(x, y, s=.5, expr="happy", **k): return bust("jack", x, y, s, expr, **k)
def lily(x, y, s=.6, **k): return sitcat(x, y, s, **k)
def lily_side(x, y, s=.6, pose="walk", flip=False): return sidecat(x, y, s, pose=pose, flip=flip)
def lily_curl(x, y, s=.6, sleep=True): return curlcat(x, y, s, sleep=sleep)

def go_away(x, y, tail="left", size=36): return bubble(x, y, "Go away!", size, tail)

def bedscene(wall="#d9e4ff"):
    return (room(wall, "#b9864e", 470) + f'<rect x="60" y="200" width="480" height="270" rx="40" fill="#5a8fd8" {O}/>'
            f'<rect x="110" y="290" width="200" height="80" rx="34" fill="#fff" {O}/>')

def blanket(y=380):
    return (f'<path d="M40 {y} Q300 {y-30} 560 {y} L570 600 H30 Z" fill="#ffb627" {O}/>'
            + "".join(f'<path d="M{x} {y+20} V600" stroke="#ff9f1c" stroke-width="14"/>' for x in range(90, 560, 70)))

P = {}
# cover: Lily sits right in front of Jack, on the table where he wants to draw
paper = f'<rect x="150" y="380" width="160" height="110" rx="6" fill="#fff" {O4}/><path d="M170 420 q30 -30 60 0 t60 0" fill="none" stroke="#2f9be1" stroke-width="6"/>'
P["cover"] = svg("#fff3e0", room("#fff3e0", "#d9a066", 470, window=(410, 60)) + cut_below(jackb(240, 300, .55, "sorry"), 470, "jk") + table(300, 600, 560, 110, "#e8b468") + paper + lily(400, 492, .55))

# p3 Lily upset Jack: she tipped his juice over his drawing and walks off
spill = (f'<g transform="translate(330 470) rotate(80)"><path d="M-22 -40 h44 l-6 70 h-32 Z" fill="#cfeaff" {O4}/></g>'
         f'<path d="M300 486 Q240 470 180 486 Q220 500 300 494 Z" fill="#ff9f1c" {O4}/>')
P["p3"] = svg("#fff3e0", room("#fff3e0", "#d9a066", 470) + cut_below(jackb(170, 290, .55, "mad"), 470, "jk") + table(300, 600, 560, 110, "#e8b468") + paper.replace("150", "120").replace("170", "140") + spill
    + lily_side(470, 492, .45, flip=False))

# p4 When Jack sat down, Lily sat down. Go away, Lily! Go away.  Side by side on the sofa
P["p4"] = svg("#e9f7ef", room("#e9f7ef", "#c9a77a", 480) + sofa(300, 560, 480, "#7c4dff", "#6239d6")
    + cut_below(jackb(200, 330, .48, "sorry"), 470, "jk") + f'<rect x="80" y="440" width="440" height="70" rx="20" fill="#7c4dff" {O}/>' + lily(400, 470, .6) + go_away(170, 120))

# p5 When Jack read, Lily read. Go away, Lily! Go away.  She lies down right on his book
book = (f'<path d="M150 470 Q240 450 300 470 Q360 450 450 470 L450 540 Q360 520 300 540 Q240 520 150 540 Z" fill="#fff" {O}/>'
        f'<path d="M300 470 V540" stroke="{K}" stroke-width="4"/>')
P["p5"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 470) + jackb(300, 300, .55, "sorry") + rug(300, 560, 300, 50, "#ff8fb1")
    + f'<rect y="470" width="600" height="20" fill="#c9a77a"/>' + book + lily_curl(330, 520, .55, sleep=False) + go_away(140, 110))

# p6 When Jack played, Lily played. Go away, Lily! Go away.  She jumps onto his block tower
tower = block(340, 470, 70, "#ef4b3c", "J") + block(420, 470, 70, "#2f9be1", "A") + block(380, 392, 70, "#3fbf7f", "C")
P["p6"] = svg("#e8f0ff", room("#e8f0ff", "#c9a77a", 470) + jack(170, 590, .5, "mad") + tower + lily(420, 392, .5) + go_away(170, 130))

# p7 When Jack ate, Lily ate. Go away, Lily! Go away.  Lily eats from his plate
food = plate(380, 470, 90, f'<path d="M340 464 h40 M352 474 h44 M330 470 h30" stroke="#e8a65a" stroke-width="12"/>')
P["p7"] = svg("#fff4e0", room("#fff4e0", "#d9a066", 470) + cut_below(jackb(170, 300, .55, "mad"), 470, "jk") + table(300, 600, 560, 110, "#e8b468") + food
    + lily_side(470, 488, .42, pose="crouch", flip=True) + go_away(150, 110))

# p8 When Jack ran, Lily ran. Go away, Lily! Go away.  Lily races him across the garden
P["p8"] = svg("#e6f7e0", yard("#e6f7e0", 430) + bush(520, 450, 1.0) + runkid("jack", 320, 470, .5) + lily_side(150, 560, .5, pose="run")
    + part("drift", f'<path d="M40 500 h40 M30 530 h50" stroke="{K}" stroke-width="6"/>') + go_away(420, 110, "left"))

# p9 When Jack slept, Lily slept, too.  Both fast asleep in bed
P["p9"] = svg("#c9c4f0", bedscene("#c9c4f0") + jackb(210, 330, .5, "sleepy") + blanket(390) + lily_curl(420, 420, .55) + zzz(280, 200, .7) + zzz(470, 300, .5))

# p10 Shhh. Stay, Lily. Stay.  Mom peeks in with a finger to her lips; Lily stays curled up beside Jack
door = f'<rect x="440" y="60" width="150" height="410" fill="#fff" {O}/><rect x="450" y="70" width="130" height="400" fill="#6a5a8a"/>'
finger = arm("mom", "M60 200 Q90 120 30 70", 30, 60)
P["p10"] = svg("#c9c4f0", room("#c9c4f0", "#b9864e", 470) + door + bust("mom", 515, 230, .4, "smile", arms=finger)
    + f'<rect x="20" y="230" width="400" height="240" rx="40" fill="#5a8fd8" {O}/><rect x="50" y="300" width="170" height="70" rx="30" fill="#fff" {O}/>'
    + jackb(140, 340, .44, "sleepy") + f'<path d="M10 400 Q220 370 430 400 L440 600 H0 Z" fill="#ffb627" {O}/>'
    + "".join(f'<path d="M{x} 420 V600" stroke="#ff9f1c" stroke-width="14"/>' for x in range(60, 420, 70))
    + lily_curl(330, 430, .5, sleep=False) + f'<rect x="440" y="470" width="160" height="130" fill="#b9864e"/>')

save("go-away-lily", P)
