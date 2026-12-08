"""Let's Make Lemonade — new pictures for Picture books 6th.
On a hot day Kai and Nina make lemonade with Mom: thirsty in the sun, a dream of a cold glass, the big
pitcher, water and sugar, rolling, cutting and squeezing lemons, fishing out the seeds, stirring, a sticky
near-spill, frosty glasses, and the first big gulp.
Moving parts: eyes blink, the sun and ice twinkle, the spoon stirs (tilt), heat waves and drops bob."""
from b6lib import *
import fruits as FR

def lemon(x, y, s=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><ellipse cx="0" cy="0" rx="34" ry="26" fill="#ffe14a" {O4}/><path d="M34 0 l10 -4 v8 Z M-34 0 l-10 -4 v8 Z" fill="#ffe14a" {O4}/></g>'

def halflemon(x, y, s=1):
    seg = "".join(f'<path d="M0 0 L{24 * math.cos(math.radians(a)):.1f} {24 * math.sin(math.radians(a)):.1f}" stroke="#ffe680" stroke-width="3"/>' for a in range(0, 360, 45))
    return f'<g transform="translate({x} {y}) scale({s})"><circle r="32" fill="#ffe14a" {O4}/><circle r="24" fill="#fff6b0"/>{seg}</g>'

def pitcher(x, y, s=1, fill=.7, color="#fff36b"):
    h = 200
    lvl = -h * fill
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 0 L-80 -{h} L60 -{h} L90 -{h + 20} L70 -{h - 20} L70 0 Z" fill="#e6f4ff" {O}/>'
            f'<path d="M-72 {lvl:.0f} L-77 -6 L66 -6 L68 {lvl:.0f} Z" fill="{color}" opacity=".85"/><path d="M70 -160 Q130 -150 120 -80 Q112 -40 70 -50" fill="none" stroke="{K}" stroke-width="16"/>'
            f'<path d="M-70 0 L-80 -{h} L60 -{h} L90 -{h + 20} L70 -{h - 20} L70 0 Z" fill="none" {O}/><path d="M-50 -150 V-40" stroke="#fff" stroke-width="10" opacity=".7"/>'
            + part("twinkle", "".join(f'<rect x="{ix}" y="{lvl + 8:.0f}" width="26" height="26" rx="5" fill="#fff" fill-opacity=".8" stroke="{K}" stroke-width="3"/>' for ix in (-50, -10, 24))) + '</g>')

def glass(x, y, s=1, fill=.75, straw=True):
    lvl = -130 * fill
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 -130 L-34 0 H34 L40 -130 Z" fill="#e6f4ff" {O}/><path d="M-38 {lvl:.0f} L-34 -6 H34 L38 {lvl:.0f} Z" fill="#fff36b" opacity=".85"/>'
    if straw:
        g += f'<path d="M10 {lvl - 10:.0f} L30 -170 L50 -170" fill="none" stroke="{K}" stroke-width="12"/><path d="M10 {lvl - 10:.0f} L30 -170 L50 -170" fill="none" stroke="#ff5fa2" stroke-width="6"/>'
    return g + halflemon(36, -126, .5) + f'<path d="M-40 -130 L-34 0 H34 L40 -130 Z" fill="none" {O}/></g>'

def sugarbag(x, y, s=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-40 0 V-110 L-30 -130 H30 L40 -110 V0 Z" fill="#fff" {O}/><rect x="-30" y="-80" width="60" height="40" rx="6" fill="#7cc7ff" {O4}/>' + text(0, -52, "SUGAR", 14) + '</g>'

def counter(y=430, c="#a0683a"):
    return f'<rect y="{y}" width="600" height="{600 - y}" fill="{c}" {O}/><path d="M0 {y + 16} H600" stroke="#8a5a33" stroke-width="6"/>'

def kitchen(bg="#ffe4b0"):
    return f'<rect width="600" height="600" fill="{bg}"/>' + "".join(f'<rect x="{x}" y="40" width="110" height="130" rx="10" fill="#fff6dc" {O4}/><circle cx="{x + 90}" cy="105" r="6" fill="{K}"/>' for x in (30, 160, 420))

def heatwaves(pts):
    return part("bob", "".join(f'<path d="M{x} {y} q-10 -16 0 -32 q10 -16 0 -32" fill="none" stroke="#ff8a1f" stroke-width="6"/>' for x, y in pts))

def board(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-110" y="-24" width="220" height="30" rx="10" fill="#e0b07a" {O}/><circle cx="90" cy="-9" r="7" fill="{K}"/></g>'

def knife(hx, hy, rot=-30):
    return f'<g transform="translate({hx} {hy}) rotate({rot})"><rect x="-10" y="-40" width="20" height="50" rx="6" fill="{K}"/><path d="M-8 -40 L-6 -140 Q10 -120 8 -40 Z" fill="#d7dde3" {O4}/></g>'

P = {}
# cover: Kai and Nina hold up two frosty glasses of lemonade beside a full pitcher
P["cover"] = svg("#fff3a8", f'<rect width="600" height="600" fill="#fff3a8"/>' + sun(510, 90, 46, True) + counter(470, "#7cc7ff")
    + person("kai", 140, 590, .62, wave=True) + person("nina", 460, 590, .6, wave=True) + pitcher(300, 470, 1.1, .75)
    + lemon(200, 450, .8) + lemon(410, 455, .8, 20))

# p3 so hot: on the grass after soccer, Kai wipes his brow and Nina flops in the sun
P["p3"] = svg("#c9f0a0", f'<rect width="600" height="600" fill="#8bd46a"/>' + sun(520, 70, 60, True) + heatwaves([(120, 120), (300, 90), (420, 150)])
    + person("kai", 120, 560, .62, expr="sad") + f'<g transform="rotate(90 250 480)">{person("nina", 250, 480, .52, expr="sleepy")}</g>'
    + f'<circle cx="530" cy="420" r="30" fill="#fff" {O4}/><path d="M518 408 l12 -8 l12 8 l-4 14 h-16 Z" fill="{K}"/>')

# p4 a cold, sweet drink: both kids dream of one giant icy glass
P["p4"] = svg("#bfe6ff", yard("#bfe6ff", 470) + thought(300, 190, 300, 270, glass(300, 300, 1.3), (240, 400))
    + person("kai", 140, 590, .5) + person("nina", 470, 590, .48, expr="smile"))

# p5 let's make it in this pitcher: Mom lifts the big pitcher down from the shelf
P["p5"] = svg("#ffe4b0", kitchen() + counter() + person("aunt", 400, 590, .72, over=pitcher(0, -240, .5, 0)) + person("kai", 160, 600, .5, expr="excited") + person("nina", 260, 600, .46, wave=True))

# p6 add water and sugar: water pours from the tap; Nina tips in the sugar
P["p6"] = svg("#ffe4b0", kitchen() + counter() + f'<path d="M140 210 V180 H220 V200" fill="none" stroke="#9aa3ad" stroke-width="16"/>'
    + part("bob", f'<path d="M220 210 V320" stroke="#7cc7ff" stroke-width="12" stroke-dasharray="20 10"/>') + pitcher(220, 440, .8, .4)
    + cut_below(person("nina", 430, 600, .62, over=sugarbag(-130, -400, .9, -110)), 430, "sug") + part("bob", '<path d="M300 320 l10 30 M318 316 l6 28" stroke="#fff" stroke-width="8"/>'))

# p7 roll, cut and squeeze: lemons on the board, a knife and halves, Mom squeezes into a juicer
juicer = f'<path d="M380 430 Q380 470 440 470 Q500 470 500 430 Z" fill="#7cc7ff" {O}/><path d="M410 430 Q440 380 470 430 Z" fill="#e6f4ff" {O4}/>'
P["p7"] = svg("#fff1d6", kitchen("#fff1d6") + cut_below(person("aunt", 300, 640, .7) + person("kai", 110, 620, .55, expr="excited") + person("nina", 510, 620, .55), 430, "squeeze")
    + counter() + board(180, 470) + lemon(130, 440, .7) + halflemon(210, 436, .8) + knife(260, 450) + juicer + halflemon(440, 400, .6))

# p8 spot the seeds: a close-up of a lemon half; Nina's finger points at the seeds
P["p8"] = svg("#fff6c8", f'<rect width="600" height="600" fill="#fff6c8"/>' + halflemon(300, 330, 5)
    + part("twinkle", "".join(f'<ellipse cx="{x}" cy="{y}" rx="12" ry="20" fill="#fff8dc" stroke="{K}" stroke-width="4" transform="rotate({r} {x} {y})"/>' for x, y, r in ((260, 300, 30), (330, 360, -20), (300, 260, 80))))
    + f'<path d="M560 600 L430 400" stroke="{K}" stroke-width="56"/><path d="M560 600 L430 400" stroke="#f2c69a" stroke-width="42"/>' + text(140, 110, "Seeds!", 60, "#3fbf7f", extra=f'stroke="{K}" stroke-width="2"'))

# p9 stir: Kai stirs the pitcher with a long wooden spoon while Nina holds it steady
spoon_ = part("tilt", f'<path d="M300 140 L310 360" stroke="{K}" stroke-width="18"/><path d="M300 140 L310 360" stroke="#e0a85a" stroke-width="10"/>', "50% 100%")
P["p9"] = svg("#ffe4b0", kitchen() + cut_below(person("kai", 200, 660, .7, expr="smile") + person("nina", 430, 660, .66), 450, "stir") + counter(450) + pitcher(300, 560, 1.1, .8) + spoon_)

# p10 don't spill! The pitcher tips, a sticky puddle spreads, Mom catches it just in time
P["p10"] = svg("#ffe4b0", kitchen() + cut_below(person("aunt", 450, 680, .72, expr="scared") + person("kai", 150, 680, .6, expr="scared"), 450, "spill") + counter(450)
    + f'<g transform="rotate(-25 300 560)">{pitcher(300, 560, .9, .6)}</g>' + f'<path d="M180 560 Q260 530 340 556 Q380 580 300 590 H170 Z" fill="#fff36b" {O4}/>'
    + text(140, 120, "Sticky!", 54, "#ff8a1f", extra=f'stroke="{K}" stroke-width="2"'))

# p11 cold and sweet: three frosty glasses with lemon slices and straws in a row
P["p11"] = svg("#c9ecff", f'<rect width="600" height="600" fill="#c9ecff"/>' + counter(470, "#7cc7ff") + glass(160, 520, 1.3) + glass(300, 520, 1.3) + glass(440, 520, 1.3)
    + part("twinkle", stars([(90, 140, .8), (300, 110, 1), (520, 150, .8)], "#fff")) + f'<path d="M110 360 v30 M270 350 v40 M410 360 v30" stroke="#7cc7ff" stroke-width="6"/>')

# p12 so thirsty: Kai and Nina gulp their lemonade while Mom pours more
P["p12"] = svg("#fff3a8", f'<rect width="600" height="600" fill="#fff3a8"/>' + sun(520, 80, 40, True) + counter(500, "#7cc7ff")
    + person("kai", 140, 590, .62, over=glass(-60, -330, .6, .5, False)) + person("nina", 460, 590, .6, over=glass(60, -330, .6, .5, False))
    + person("aunt", 300, 600, .72, over=pitcher(-10, -240, .5, .7)))

save("lets-make-lemonade", P)
