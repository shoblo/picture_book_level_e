"""The Team — new pictures for Picture books 5th.
A kids' baseball team in blue: nine players, the pitcher (Mia) throwing, the batter (Leo) swinging, the catcher (Sam)
crouched in his mask, the infielder (Zoe) scooping a grounder, the outfielder (Jack) leaping for a fly ball, a huddle,
and the whole team cheering on the field.
Caps and props are drawn in this script: cap() in head coordinates, bat/glove/ball in body coordinates.
Moving parts: eyes blink, the ball spins and bobs, flags flap, stars twinkle, confetti drifts."""
from b5lib import *

TEAM = dict(shirt="#2f6fd0", pants="#ffffff", shoes="#2b2b2b")
CAP = "#2f6fd0"

def cap(c=CAP, back=False):
    """a baseball cap (head coordinates: centre 0,0, radius 98); back=True turns the brim backwards"""
    brim = (f'<path d="M-100 -34 Q-150 -40 -170 -22 Q-130 -10 -96 -18 Z"' if back else f'<path d="M100 -34 Q150 -40 170 -22 Q130 -10 96 -18 Z"') + f' fill="{c}" {O4}/>'
    return brim + f'<path d="M-104 -24 Q-104 -126 0 -126 Q104 -126 104 -24 Z" fill="{c}" {O}/><circle cx="0" cy="-126" r="10" fill="{c}" {O4}/><text x="0" y="-52" text-anchor="middle" {FONT} font-size="54" fill="#fff">S</text>'

def helmet(c="#1f4fa0"):
    return f'<path d="M-108 -10 Q-108 -132 0 -132 Q108 -132 108 -10 L120 -6 Q120 14 96 10 Z" fill="{c}" {O}/><ellipse cx="-80" cy="0" rx="26" ry="30" fill="{c}" {O4}/>'

def ball(x, y, r=16, spin=True):
    g = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" {O4}/><path d="M{x - r * .5:.0f} {y - r * .8:.0f} q{r * .4:.0f} {r * .8:.0f} 0 {r * 1.6:.0f} M{x + r * .5:.0f} {y - r * .8:.0f} q{-r * .4:.0f} {r * .8:.0f} 0 {r * 1.6:.0f}" fill="none" stroke="#ef4b3c" stroke-width="2.5"/>'
    return part("spin", g) if spin else g

def glove(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-40 30 Q-60 -20 -40 -50 Q-30 -70 -10 -60 Q0 -80 20 -66 Q40 -70 44 -46 Q60 -30 50 0 Q40 40 0 44 Q-30 44 -40 30 Z" fill="#b8743a" {O}/>'
            f'<path d="M-20 -40 V10 M0 -50 V10 M20 -40 V10" stroke="#7a4a20" stroke-width="4"/></g>')

def bat(x, y, s=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-8 0 L-14 -200 Q0 -226 14 -200 L8 0 Z" fill="#e0b070" {O}/><rect x="-11" y="-6" width="22" height="20" rx="6" fill="{K}"/></g>'

def player(who, x, y, s=.6, hat=None, over="", wave=False, expr="happy"):
    return person(who, x, y, s, expr=expr, hat=cap() if hat is None else hat, over=over, wave=wave, colors=TEAM)

def field(sky="#cfeaff", gy=300, dirt=True):
    g = f'<rect width="600" height="{gy}" fill="{sky}"/><path d="M0 {gy - 40} H600 V{gy} H0 Z" fill="#2f8f4a"/><path d="M0 {gy - 40} H600" stroke="{K}" stroke-width="5"/>'
    g += "".join(f'<path d="M{fx} {gy - 40} V{gy - 140}" stroke="{K}" stroke-width="5"/>' for fx in (60, 540)) + part("flap", f'<path d="M60 {gy - 140} l50 14 l-50 14 Z M540 {gy - 140} l50 14 l-50 14 Z" fill="#ffd23f" {O4}/>', "0% 50%")
    g += f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#7fcf5a"/>' + "".join(f'<rect x="{i * 100}" y="{gy}" width="50" height="{600 - gy}" fill="#8fd96a"/>' for i in range(6))
    if dirt:
        g += f'<path d="M300 {gy + 40} L560 {gy + 170} L300 620 L40 {gy + 170} Z" fill="#d9a066" {O}/>'
    return g

def base(x, y, c="#fff"):
    return f'<path d="M{x - 26} {y} L{x} {y - 12} L{x + 26} {y} L{x} {y + 12} Z" fill="{c}" {O4}/>'

P = {}
# cover: pitcher, batter and catcher lined up on the diamond
P["cover"] = svg("#cfeaff", field(gy=260) + base(300, 560) + player("leo", 300, 560, .55, helmet(), over=bat(92, -230, 1, 35))
    + player("mia", 140, 460, .42, over=glove(-92, -226, 1.6)) + player("sam", 470, 470, .42, over=glove(92, -226, 1.6)) + part("bob", ball(220, 260, 14)))

# p3 Teams have players. A baseball team has nine players. Each player is important.  Nine players in two rows, the number 9 on a flag
row1 = [("mia", 90), ("leo", 230), ("zoe", 370), ("sam", 510)]
row2 = [("jack", 60), ("nina", 180), ("leo", 300), ("mia", 420), ("zoe", 540)]
P["p3"] = svg("#cfeaff", field(gy=220, dirt=False) + "".join(player(w, x, 420, .32) for w, x in row1)
    + "".join(player(w, x, 585, .33, wave=(i % 2 == 0)) for i, (w, x) in enumerate(row2)) + text(300, 110, "9", 90, "#fff", extra='stroke="#1f3f80" stroke-width="5" paint-order="stroke"'))

# p4 The pitcher is very important. She pitches the ball to the batter.  Mia winds up on the mound, the ball flying off
P["p4"] = svg("#d6efff", field(gy=280, dirt=False) + f'<ellipse cx="260" cy="560" rx="200" ry="40" fill="#d9a066" {O}/>' + player("mia", 260, 560, .6, wave=True, over=glove(-92, -226, 1.4))
    + lines(440, 230, 3, 0, 40) + part("bob", ball(520, 230, 20)))

# p5 The batter is very important. He hits the ball the pitcher pitches.  Leo swings; CRACK! the ball flies away
P["p5"] = svg("#cfeaff", field(gy=300) + base(250, 570) + player("leo", 250, 570, .6, helmet(), over=bat(92, -230, 1.1, 75)) + soundword(470, 150, "CRACK!", 50, "#fff", burst="#ffb627")
    + part("bob", ball(540, 260, 18)))

# p6 The catcher is very important. He catches the ball the pitcher pitches.  Sam in his mask, glove up, ball smacking in
P["p6"] = svg("#d6efff", field(gy=260) + f'<rect x="0" y="420" width="600" height="180" fill="#d9a066"/><path d="M0 420 H600" stroke="{K}" stroke-width="5"/>' + base(300, 580)
    + cut_below(bust("sam", 300, 420, .9, hat=cap(back=True) + '<g transform="translate(0 6)">' + f'<rect x="-70" y="-50" width="140" height="110" rx="34" fill="none" stroke="#4a4a4a" stroke-width="10"/><path d="M-70 0 H70 M-70 30 H70 M0 -50 V60" stroke="#4a4a4a" stroke-width="7"/></g>'), 600, "catch")
    + f'<path d="M380 600 Q420 480 450 400" fill="none" stroke="{K}" stroke-width="62" stroke-linecap="round"/><path d="M380 600 Q420 480 450 400" fill="none" stroke="#2f9be1" stroke-width="48" stroke-linecap="round"/>'
    + glove(455, 360, 1.6, 10) + ball(455, 330, 20, spin=False) + stars([(520, 290, .7), (390, 280, .6)]))

# p7 The infielder is very important. She catches the ball the batter hits.  Zoe bends low by second base to scoop a grounder
P["p7"] = svg("#cfeaff", field(gy=260) + base(440, 520) + player("zoe", 300, 560, .58, over=glove(92, -150, 1.5)) + part("bob", ball(140, 540, 16))
    + part("drift", f'<path d="M80 556 q-20 -6 -40 0 M90 530 q-20 -6 -40 0" fill="none" stroke="#a07040" stroke-width="5"/>'))

# p8 The outfielder is very important. He catches the ball the batter hits.  Jack reaches up by the fence for a fly ball
P["p8"] = svg("#cfeaff", f'<rect width="600" height="600" fill="#cfeaff"/>' + smallcloud(110, 90) + f'<path d="M0 380 H600 V430 H0 Z" fill="#2f8f4a" {O4}/>'
    + f'<rect y="430" width="600" height="170" fill="#7fcf5a"/>' + player("jack", 330, 580, .62, wave=True, over=glove(128, -478, 1.4)) + part("bob", ball(420, 120, 18))
    + f'<path d="M420 140 q-30 60 -40 110" fill="none" stroke="{K}" stroke-width="4" stroke-dasharray="10 10"/>')

# p9 All the players are important. To win, a team needs each player.  A huddle seen from above: arms around, caps together
huddle = "".join(f'<g transform="rotate({a} 300 330)"><ellipse cx="300" cy="170" rx="70" ry="44" fill="#2f6fd0" {O}/><circle cx="300" cy="210" r="56" fill="{CAP}" {O}/><text x="300" y="228" text-anchor="middle" {FONT} font-size="44" fill="#fff">S</text></g>' for a in range(0, 360, 40))
P["p9"] = svg("#8fd96a", f'<rect width="600" height="600" fill="#8fd96a"/>' + "".join(f'<rect x="{i * 100}" width="50" height="600" fill="#7fcf5a"/>' for i in range(6))
    + f'<circle cx="300" cy="330" r="190" fill="#d9a066" opacity=".5"/>' + huddle + f'<circle cx="300" cy="330" r="34" fill="#fff" {O4}/>' + ball(300, 330, 20))

# p10 Baseball is a team sport. Players play together to win.  The team jumps and cheers with a trophy
P["p10"] = svg("#fff4c9", field("#fff4c9", 260, False) + confetti(30)
    + player("zoe", 100, 560, .42, wave=True) + player("jack", 220, 540, .44, wave=True) + player("mia", 360, 540, .44, wave=True) + player("sam", 490, 560, .42, wave=True)
    + f'<g transform="translate(300 240)"><path d="M-50 -90 H50 Q50 -10 0 0 Q-50 -10 -50 -90 Z" fill="#ffd23f" {O}/><path d="M-50 -76 q-40 0 -30 30 q8 16 34 16 M50 -76 q40 0 30 30 q-8 16 -34 16" fill="none" stroke="{K}" stroke-width="8"/>'
      f'<rect x="-10" y="0" width="20" height="30" fill="#ffd23f" {O4}/><rect x="-40" y="30" width="80" height="24" rx="6" fill="#c98a4b" {O4}/></g>')

save("the-team", P)
