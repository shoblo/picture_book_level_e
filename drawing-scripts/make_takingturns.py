"""Taking Turns — new pictures for Picture books 4th.
Sam waits for his turn all day: the teacher reads, then May; Mikel slides, then Don; Louisa drinks at the fountain,
then Meg; Grandma cuts out cookies, then Sam does. At last, at a board game, it is his turn to go first.
New kids May, Mikel, Don, Louisa and Meg use the kids.py faces with make_family hair styles.
Moving parts: eyes blink, a waving hand, water drops bob, the dice twinkle."""
from b4lib import *

KIDS = {
    "may":    (KD.P(style="long", hair="#2b2118", shirt="#ff8fb1"), SKINS["tan"], dict(shirt="#ff8fb1", pants="#7c4dff", shoes="#ef4b3c")),
    "mikel":  (KD.P(style="short", hair="#e0b25a", shirt="#3fbf7f"), SKINS["light"], dict(shirt="#3fbf7f", pants="#3f6fb5", shoes="#ffd23f")),
    "don":    (KD.P(style="messy", hair="#2b2118", shirt="#ff9f1c"), SKINS["dark"], dict(shirt="#ff9f1c", pants="#3f6fb5", shoes="#2f9be1")),
    "louisa": (KD.P(style="braids", hair="#c0601e", bow="#2f9be1", shirt="#7cc7ff"), SKINS["light"], dict(shirt="#7cc7ff", pants="#ff5fa2", shoes="#7c4dff")),
    "meg":    (KD.P(style="bun", hair="#5a2f1b", shirt="#ffd23f"), SKINS["brown"], dict(shirt="#ffd23f", pants="#3fbf7f", shoes="#ef4b3c")),
}
def kk(who, x, y=590, s=.46, expr="happy", **k):
    if who in KIDS:
        p, sk, c = KIDS[who]
        return KD.fullkid(x, y, s, p, sk, wear=("shirt", "pants", "shoes"), expr=expr, colors=c, **k)
    return kid(who, x, y, s, expr, **k)
def kb(who, x, y, s=.45, expr="happy", **k):
    if who in KIDS:
        p, sk, _ = KIDS[who]
        return KD.kid(p, sk, expr, x, y, s, **k)
    return bust(who, x, y, s, expr, **k)

def slide(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-200 -300 H-120 V0 M-200 -300 V0" stroke="{K}" stroke-width="12"/>'
            + "".join(f'<path d="M-200 {-60-i*60} H-120" stroke="{K}" stroke-width="8"/>' for i in range(4))
            + f'<path d="M-120 -300 Q60 -260 120 -20 L170 0 L150 20 L100 0 Q40 -220 -120 -260 Z" fill="#ffd23f" {O}/>'
            + f'<rect x="-210" y="-320" width="100" height="24" rx="8" fill="#ef4b3c" {O4}/></g>')

def fountain(x, y, s=1, water=True):
    w = part("bob", f'<path d="M{x+10*s:.0f} {y-170*s:.0f} q40 -60 70 0" fill="none" stroke="#5ac8f5" stroke-width="{8*s:.0f}"/>') if water else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-30" y="-150" width="60" height="150" fill="#9aa3ad" {O}/>'
            f'<path d="M-70 -150 H70 L50 -190 H-50 Z" fill="#c9d1d9" {O}/></g>' + w)

def dough(x, y, w=360):
    return (f'<rect x="{x-w/2-20}" y="{y-10}" width="{w+40}" height="30" fill="#e8b468" {O}/><ellipse cx="{x}" cy="{y-14}" rx="{w/2-20}" ry="30" fill="#f6dcae" {O4}/>'
            + "".join(f'<path transform="translate({cx} {y-16})" d="M0 -14 L4 -4 L14 -4 L6 2 L9 12 L0 6 L-9 12 L-6 2 L-14 -4 L-4 -4 Z" fill="#e8b468" {O4}/>' for cx in (x - 90, x - 30, x + 40)))

P = {}
# cover: a line of kids waiting at the slide; Sam at the end of the line
P["cover"] = svg("#dff3ff", yard("#dff3ff", 450) + slide(380, 560, .9) + kk("mikel", 160, 560, .38) + kk("may", 240, 570, .38) + kk("sam", 80, 580, .4, "lookup"))

# p3 When is it my turn?  Kids crowd round the snack table, Sam at the back
P["p3"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 470) + cut_below(kb("may", 230, 300, .4, "happy") + kb("don", 360, 300, .4, "excited") + kb("meg", 480, 320, .38, "happy"), 450, "q3")
    + table(350, 600, 460, 140, "#e8b468") + plate(350, 455, 90, food("chips", 350, 440, .8)) + kk("sam", 90, 590, .48, "sorry"))

# p4 The teacher is the first to read.
P["p4"] = svg("#e8f0ff", room("#e8f0ff", "#c9a77a", 470) + kid("teacher", 300, 480, .52, "smile") + bigbook(300, 340, .5)
    + rug(300, 560, 290, 50, "#ffb627") + kb("sam", 120, 480, .36, "lookup") + kb("may", 240, 510, .34, "lookup") + kb("mikel", 370, 510, .34, "lookup") + kb("louisa", 490, 480, .36, "lookup")
    + f'<rect y="560" width="600" height="40" fill="#c9a77a"/>')

# p5 Then it is May's turn to read.
P["p5"] = svg("#e8f0ff", room("#e8f0ff", "#c9a77a", 470) + kk("may", 300, 520, .5, "excited") + bigbook(300, 400, .45, "#3fbf7f")
    + rug(300, 560, 290, 50, "#ffb627") + kb("sam", 120, 490, .36, "lookup") + kb("don", 480, 490, .36, "lookup") + f'<rect y="560" width="600" height="40" fill="#c9a77a"/>')

# p6 Mikel is the first to slide.  He waves from the top
P["p6"] = svg("#dff3ff", yard("#dff3ff", 450) + slide(330, 580, 1.0) + kk("mikel", 170, 270, .34, "excited", wave=True) + kk("don", 60, 580, .4, "happy"))

# p7 Then it is Don's turn to slide.  Whee, down he goes
whee = part("twinkle", f'<path d="M300 380 l-30 -20 M320 360 l-10 -30" stroke="{K}" stroke-width="6"/>')
P["p7"] = svg("#dff3ff", yard("#dff3ff", 450) + slide(330, 580, 1.0) + f'<g transform="rotate(35 400 470)">' + kk("don", 400, 470, .3, "excited", wave="both") + '</g>' + whee + kk("sam", 60, 580, .4, "lookup"))

# p8 It is Louisa's turn to drink.
P["p8"] = svg("#e9f7ef", yard("#e9f7ef", 450) + fountain(320, 580, 1.0) + kk("louisa", 432, 590, .4, "happy") + kk("meg", 150, 590, .48, "smile"))

# p9 Then it is Meg's turn to drink.
P["p9"] = svg("#e9f7ef", yard("#e9f7ef", 450) + fountain(320, 580, 1.0) + kk("meg", 432, 590, .4, "excited") + kk("louisa", 150, 590, .48, "smile"))

# p10 Grandma is first to cut out cookies.
P["p10"] = svg("#fff4e0", room("#fff4e0", "#d9a066", 470) + cut_below(grandma(200, 582, .6, "smile") + kb("sam", 450, 330, .42, "lookdown"), 440, "gc") + dough(300, 450))

# p11 Then I cut out cookies.
P["p11"] = svg("#fff4e0", room("#fff4e0", "#d9a066", 470) + cut_below(kb("sam", 260, 300, .5, "excited") + grandma(480, 582, .6, "smile"), 440, "sc") + dough(300, 450))

# p12 We all play a game. Now it is my turn to go first!
boardg = (f'<rect x="170" y="440" width="260" height="110" rx="10" fill="#fff" {O}/>' + "".join(f'<rect x="{190+i*44}" y="460" width="34" height="34" rx="4" fill="{("#ef4b3c", "#ffd23f", "#2f9be1", "#3fbf7f", "#7c4dff")[i]}" {O4}/>' for i in range(5))
          + part("twinkle", f'<rect x="250" y="505" width="34" height="34" rx="6" fill="#fff" {O4}/><circle cx="260" cy="515" r="4" fill="{K}"/><circle cx="274" cy="529" r="4" fill="{K}"/>'))
P["p12"] = svg("#e8f0ff", room("#e8f0ff", "#c9a77a", 470) + cut_below(kb("may", 120, 330, .38) + kb("don", 480, 330, .38) + kb("sam", 300, 300, .42, "excited"), 470, "gm")
    + table(300, 600, 600, 130, "#e8b468") + boardg)

save("taking-turns", P)
