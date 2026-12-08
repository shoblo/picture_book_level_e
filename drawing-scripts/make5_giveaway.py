"""We Give Away — new pictures for Picture books 5th.
Jack and Mom sort out old things to give away.  Page by page the pile on the rug grows — bear, puzzle, toy truck,
boots, hat, blanket, book — then they carry the box to the donation drop-off, and Jack happily takes his bear back.
pile(n) draws the first n things in the pile; the newest one is shown in Jack's hands as he adds it.
Moving parts: eyes blink, the toy truck's wheels spin, hearts and stars twinkle."""
from b5lib import *

JACK = "jack"

def puzzle(x, y, s=1):
    cols = ("#ef4b3c", "#2f9be1", "#ffd23f", "#3fbf7f")
    g = "".join(f'<rect x="{-60 + (i % 2) * 60}" y="{-60 + (i // 2) * 60}" width="60" height="60" fill="{cols[i]}" {O4}/>' for i in range(4))
    g += f'<circle cx="0" cy="-30" r="12" fill="{cols[1]}" {O4}/><circle cx="-30" cy="0" r="12" fill="{cols[2]}" {O4}/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'

def truck(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-80" y="-70" width="100" height="50" rx="6" fill="#ffb627" {O}/><rect x="20" y="-60" width="56" height="40" rx="6" fill="#2f9be1" {O}/>'
            f'<rect x="34" y="-54" width="26" height="18" rx="3" fill="#e6f6ff" {O4}/>' + part("spin", f'<circle cx="-50" cy="-12" r="16" fill="#555" {O4}/>') + part("spin", f'<circle cx="46" cy="-12" r="16" fill="#555" {O4}/>') + '</g>')

def boots(x, y, s=1, c="#3fbf7f"):
    one = lambda dx: f'<path d="M{dx - 26} -90 H{dx + 18} V-30 Q{dx + 56} -24 {dx + 60} 0 H{dx - 26} Z" fill="{c}" {O}/><path d="M{dx - 26} -76 H{dx + 18}" stroke="#fff" stroke-width="6"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{one(-40)}{one(30)}</g>'

def woolhat(x, y, s=1, c="#ef4b3c"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 0 Q-60 -80 0 -80 Q60 -80 60 0 Z" fill="{c}" {O}/><rect x="-66" y="-16" width="132" height="26" rx="10" fill="#fff" {O4}/>'
            f'<circle cx="0" cy="-86" r="18" fill="#fff" {O4}/></g>')

def blanket(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-90" y="-50" width="180" height="50" rx="12" fill="#7c4dff" {O}/><rect x="-90" y="-96" width="180" height="50" rx="12" fill="#9f7bff" {O}/>'
            + "".join(f'<path d="M{bx} -96 V0" stroke="#fff" stroke-width="5" opacity=".6"/>' for bx in (-50, 0, 50)) + '</g>')

ITEMS = [lambda x, y, s: teddy(x, y, .5 * s), lambda x, y, s: puzzle(x, y - 60 * s, .8 * s), lambda x, y, s: truck(x, y, .8 * s), lambda x, y, s: boots(x, y, .7 * s),
         lambda x, y, s: woolhat(x, y, .7 * s), lambda x, y, s: blanket(x, y, .8 * s), lambda x, y, s: bigbook(x, y, .45 * s, "#2f9be1")]
SPOTS = [(345, 568), (445, 568), (530, 568), (365, 500), (450, 488), (535, 516), (450, 440)]

def pile(n):
    return f'<ellipse cx="460" cy="560" rx="150" ry="30" fill="#ffb3a7" {O4}/>' + "".join(ITEMS[i](*SPOTS[i], .8) for i in range(n))

def home(wall="#fff1d6"):
    return roomwall(wall, "#d9a066", 500)

def adding(n, wall):
    """page where Jack puts item n (1-based) on the pile: it is in his raised hands"""
    held = ITEMS[n - 1](0, 0, 1.6)
    return svg(wall, home(wall) + pile(n - 1) + person(JACK, 200, 590, .5, over=f'<g transform="translate(130 -280)">{held}</g>'))

P = {}
# cover: Jack and Mom with a big box labelled GIVE
P["cover"] = svg("#e6f4ff", home("#e6f4ff") + person("mom", 140, 590, .5) + f'<rect x="230" y="380" width="230" height="170" rx="10" fill="#d9a066" {O}/><path d="M230 380 l40 -50 h230 l-40 50" fill="#e8b878" {O4}/>'
    + text(345, 480, "GIVE", 54) + teddy(300, 380, .35) + puzzle(400, 340, .5) + person(JACK, 520, 590, .42, wave=True) + part("twinkle", heart(345, 160, .5)))

# p3 Mom and I are giving away old things.  Mom holds an empty box; Jack points at the toy shelf
P["p3"] = svg("#fff1d6", home() + f'<rect x="330" y="140" width="230" height="16" rx="4" fill="#c98a4b" {O4}/><rect x="330" y="270" width="230" height="16" rx="4" fill="#c98a4b" {O4}/>'
    + teddy(380, 140, .3) + truck(490, 140, .5) + puzzle(400, 240, .4) + woolhat(500, 270, .5)
    + person("mom", 150, 590, .5) + person(JACK, 420, 590, .4, wave=True) + f'<rect x="60" y="420" width="190" height="130" rx="10" fill="#d9a066" {O}/>')

P["p4"] = adding(1, "#e9f6ff")
P["p5"] = adding(2, "#fff4e0")
P["p6"] = adding(3, "#f1ffe9")
P["p7"] = adding(4, "#fff0f5")
P["p8"] = adding(5, "#eef0ff")
P["p9"] = adding(6, "#fffbe0")
P["p10"] = adding(7, "#e9fbff")

# p11 It feels good to give away old things.  Jack and Mom bring the full box to a donation drop-off
P["p11"] = svg("#dff3ff", street() + f'<rect x="300" y="200" width="260" height="270" rx="16" fill="#3fbf7f" {O}/><rect x="330" y="230" width="200" height="60" rx="8" fill="#fff" {O4}/>' + text(430, 274, "GIVE", 44)
    + f'<rect x="350" y="320" width="160" height="30" rx="8" fill="#2b2b2b"/>' + heart(430, 400, .6)
    + person("mom", 110, 590, .48) + f'<rect x="150" y="420" width="150" height="110" rx="10" fill="#d9a066" {O}/>' + blanket(225, 430, .5) + person(JACK, 350, 590, .4, wave=True))

# p12 It feels great to keep my old bear.  Jack hugs his bear on the rug, stars around
P["p12"] = svg("#fff1d6", home() + rug(300, 560, 220, 40, "#ffd23f", "#ff9f1c") + part("twinkle", stars([(110, 140, 1), (490, 130, .9), (520, 300, .7)]))
    + cut_below(bust(JACK, 300, 330, 1.0, over=teddy(0, 300, .85)), 600, "jack13"))

save("we-give-away", P)
