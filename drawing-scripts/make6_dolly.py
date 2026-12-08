"""Dolly's Drama Queen Day — new pictures for Picture books 6th.
Dolly (Mia from our roster, with a paper crown) has one big feeling after another: hair that will not sit,
a shirt that shrank, a snapped pencil, Dad busy at the computer, spilled milk, funny toothpaste... and at
bedtime Dad tucks her in and they agree tomorrow will be better.  Her teddy goes everywhere with her.
Moving parts: eyes blink, sound words twinkle, the moon and stars twinkle, tears and milk drops bob."""
from b6lib import *

teddy = borrow6("make_toys.py", ["teddy"])["teddy"]
DOLLY = "mia"

def papercrown(c="#ffd23f"):
    return f'<path d="M-70 -80 L-80 -150 L-40 -112 L0 -160 L40 -112 L80 -150 L70 -80 Z" fill="{c}" {O}/><circle cx="0" cy="-122" r="10" fill="#ff5fa2" {O4}/>'

def dolly(x, y, s=.55, expr="mad", wave=False, crown=True, over="", colors=None):
    return person(DOLLY, x, y, s, expr=expr, wave=wave, hat=papercrown() if crown else "", over=over, colors=colors)

def bear_in_arm():
    return f'<g transform="translate(-70 -250) scale(.32)">{teddy(0, 0, 1)}</g>'

def tears(x, y):
    return part("bob", f'<path d="M{x - 40} {y} q-6 14 0 20 q6 -6 0 -20 Z M{x + 40} {y} q-6 14 0 20 q6 -6 0 -20 Z" fill="#7cc7ff" {O4}/>')

def comb(hx, hy):
    return f'<g transform="translate({hx} {hy}) rotate(-30)"><rect x="-40" y="-10" width="80" height="20" rx="6" fill="#7c4dff" {O4}/>' + "".join(f'<path d="M{k} 10 V24" stroke="#7c4dff" stroke-width="5"/>' for k in range(-34, 40, 10)) + '</g>'

def messyhair():
    return "".join(f'<path d="M{a} -90 q{b} -40 {b * 2} -10" fill="none" stroke="#2b1a10" stroke-width="10"/>' for a, b in ((-60, -14), (-20, 10), (20, -10), (50, 14), (0, 16)))

P = {}
# cover: Dolly in her paper crown, chin up and teddy tight; Dad grins behind her
P["cover"] = svg("#ffe9f2", room("#ffe9f2", "#e0a87a", 480, None) + part("twinkle", stars([(90, 90, 1), (510, 120, .8)], "#ffd23f"))
    + person("dad", 420, 590, .78) + dolly(230, 590, .66, "mad", over=bear_in_arm()))

# p3 drama queen day: walking home past the hedges, Dad says it; Dolly stomps and shouts "I did not!"
P["p3"] = svg("#dff3ff", yard("#dff3ff", 440) + bush(80, 470, 1.1) + bush(540, 470, 1.0) + person("dad", 220, 590, .66)
    + dolly(400, 590, .52, "mad", over=bear_in_arm()) + bubble(430, 110, "I did not!", 40))

# p4 hair: at the mirror Dolly cries over her frizzy hair; Dad holds a comb
mirror = f'<circle cx="400" cy="200" r="130" fill="none" stroke="#c98a4b" stroke-width="16"/><circle cx="400" cy="200" r="130" fill="none" {O}/>'
P["p4"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 480, None) + in_circle(f'<rect width="600" height="600" fill="#cfeaff"/>' + bust(DOLLY, 400, 220, .7, expr="sad", hat=messyhair()), 400, 200, 130, "mir") + mirror
    + dolly(170, 590, .62, "sad", crown=False) + tears(170, 268) + person("dad", 520, 600, .6, over=comb(-92, -240)))

# p5 shirt too small: the shirt rides up above Dolly's tummy; she stomps; "STOMP!"
tiny = f'<rect x="-70" y="-380" width="140" height="70" rx="20" fill="#3fbf7f" {O}/>'
P["p5"] = svg("#f1e7ff", room("#f1e7ff", "#c9a77a", 480, None) + dresser(500, 480, .9, 1) + dolly(250, 590, .62, "mad", over=tiny)
    + soundword(120, 520, "STOMP!", 38, "#fff", -8, "#7c4dff") + "".join(f'<rect x="{x}" y="560" width="60" height="26" rx="8" fill="{c}" {O4}/>' for x, c in ((370, "#ff5fa2"), (440, "#ffd23f"))))

# p6 pencil broke: a snapped pencil on the desk; Dolly's foot thumps the wall
pencil = f'<g transform="translate(140 400) rotate(-20)"><rect x="-80" y="-10" width="70" height="20" fill="#ffd23f" {O4}/><path d="M-10 -10 L4 0 L-10 10 Z" fill="#f2c98a" {O4}/></g><g transform="translate(240 380) rotate(30)"><rect x="0" y="-10" width="70" height="20" fill="#ffd23f" {O4}/><rect x="70" y="-10" width="16" height="20" fill="#ff8fb1" {O4}/></g>'
P["p6"] = svg("#e6f7ff", room("#e6f7ff", "#c9a77a", 480, None) + table(190, 600, 300, 150, "#e8b468") + pencil
    + dolly(430, 590, .6, "mad") + soundword(530, 470, "THUMP!", 30, "#fff", 8, "#ef4b3c"))

# p7 held her breath: Dad types at the computer; Dolly puffs up her red cheeks
puff = f'<ellipse cx="-54" cy="10" rx="34" ry="28" fill="#ff6b6b" opacity=".6"/><ellipse cx="54" cy="10" rx="34" ry="28" fill="#ff6b6b" opacity=".6"/>'
screen = f'<rect x="300" y="200" width="170" height="120" rx="10" fill="#3d4b5c" {O}/><rect x="314" y="212" width="142" height="92" fill="#cfeaff"/><rect x="370" y="320" width="30" height="56" fill="#9aa3ad" {O4}/>'
P["p7"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 480, None) + cut_below(bust("dad", 520, 290, .5), 380, "dadpc") + screen + table(430, 600, 320, 200, "#e8b468")
    + dolly(170, 590, .62, "mad", over=bear_in_arm(), crown=True) + f'<g transform="translate(170 590) scale(.62) translate(0 -470) scale(.62)">{puff}</g>')

# p8 milk spilled: a tipped cup and a white puddle on the table; Dolly yells "Waaah!"
P["p8"] = svg("#fff4e0", kitchen_bg("#fff4e0", 420) + cut_below(dolly(200, 600, .62, "mad"), 470, "milkd") + table(300, 600, 500, 140, "#e8b468")
    + f'<path d="M260 440 Q300 420 360 440 Q420 452 400 470 H250 Q230 456 260 440 Z" fill="#fff" {O4}/><g transform="translate(410 430) rotate(80)"><path d="M-24 -50 L-20 0 H20 L24 -50 Z" fill="#7cc7ff" {O4}/></g>'
    + part("bob", '<circle cx="300" cy="500" r="8" fill="#fff" stroke="#2b2118" stroke-width="3"/><circle cx="350" cy="520" r="6" fill="#fff" stroke="#2b2118" stroke-width="3"/>')
    + soundword(460, 140, "WAAAH!", 40, "#fff", 6, "#ff8a1f"))

# p9 toothpaste: at the bathroom sink, toothbrush in hand, Dolly screams "YUCK!"; Dad holds the tube
sink = f'<rect x="80" y="420" width="440" height="60" rx="20" fill="#fff" {O}/><rect x="270" y="380" width="20" height="50" fill="#9aa3ad" {O4}/><rect x="120" y="480" width="360" height="120" fill="#7cc7ff" {O}/>'
brush = f'<path d="M92 -226 L150 -330" stroke="{K}" stroke-width="14"/><path d="M92 -226 L150 -330" stroke="#ff5fa2" stroke-width="7"/><rect x="138" y="-356" width="30" height="20" rx="4" fill="#fff" {O4} transform="rotate(-60 150 -346)"/>'
tube = f'<rect x="60" y="-300" width="40" height="90" rx="8" fill="#fff" {O4}/><rect x="70" y="-320" width="20" height="24" fill="#2f9be1" {O4}/>'
P["p9"] = svg("#e8f6ff", f'<rect width="600" height="600" fill="#e8f6ff"/>' + "".join(f'<rect x="{x}" y="{y}" width="60" height="60" fill="none" stroke="#cfe3f0" stroke-width="4"/>' for x in range(0, 600, 60) for y in range(0, 420, 60))
    + cut_below(person("dad", 460, 650, .7, over=tube) + dolly(210, 620, .62, "mad", over=brush), 440, "sinkup") + sink + soundword(330, 110, "YUCK!", 46, "#fff", -6, "#3fbf7f"))

# p10 worst day ever: Dolly flops in bed, sad, hugging her teddy under a starry window
win = f'<rect x="380" y="60" width="170" height="150" rx="14" fill="#2c3a6b" {O}/>' + moon(470, 120, 26) + part("twinkle", stars([(410, 90, .5), (520, 170, .5)], "#fff36b"))
P["p10"] = svg("#e9e4ff", room("#e9e4ff", "#c9a77a", 480, None) + win + B3.bed(300, 590, 1.2, "#7c4dff", "#ff9fc0")
    + cut_below(bust(DOLLY, 170, 420, .42, expr="sad", hat=papercrown()), 452, "dbed") + f'<g transform="translate(250 430) scale(.32)">{teddy(0, 0, 1)}</g>'
    + f'<path d="M100 452 Q300 430 500 450 V530 H100 Z" fill="#ff9fc0" {O}/>' + tears(170, 432))

# p11 tomorrow better: Dad sits on the bed edge and tucks Dolly in; both smile
P["p11"] = svg("#e9e4ff", room("#e9e4ff", "#c9a77a", 480, None) + win + B3.bed(300, 590, 1.2, "#7c4dff", "#ff9fc0")
    + cut_below(bust(DOLLY, 170, 420, .42, expr="smile"), 452, "dbed2") + f'<g transform="translate(250 430) scale(.32)">{teddy(0, 0, 1)}</g>'
    + cut_below(bust("dad", 430, 320, .6, expr="smile"), 470, "dadtuck") + f'<path d="M100 452 Q300 430 500 450 V530 H100 Z" fill="#ff9fc0" {O}/>' + heart(310, 300, .6))

save("dollys-drama-queen-day", P)
