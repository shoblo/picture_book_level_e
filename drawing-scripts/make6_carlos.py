"""Carlos's First Halloween — new pictures for Picture books 6th.
Carlos (a red-lined vampire cape), Selena (crown and star wand) and Mateo (doctor's coat and head mirror)
trick-or-treat along the hallway of their apartment building: Maria's candy bowl, Mrs. Florio's ghost
and cookies, Ms. White's paper pirate and juice boxes, a black cat on their own door, and Mama and Papa
jumping out in monster and mummy costumes.  (The page about Abuela's treats has no matching sound clip,
so it is left out.)  Moving parts: eyes blink, the ghost drifts, candles and stars twinkle, the cat's tail wags."""
from b6lib import *

CARLOS, SELENA, MATEO = "sam", "mia", "jack"

def cape_back(c="#d0222f", lining="#ff5f6d"):
    return (f'<path d="M-70 -380 Q-150 -200 -130 -40 L130 -40 Q150 -200 70 -380 Z" fill="{c}" {O}/>'
            f'<path d="M-60 -360 Q-120 -200 -104 -60 L-40 -60 Q-60 -200 -30 -360 Z M60 -360 Q120 -200 104 -60 L40 -60 Q60 -200 30 -360 Z" fill="{lining}"/>')

def cape_collar(c="#d0222f"):
    return f'<path d="M-80 -388 L-110 -460 L-40 -400 Z M80 -388 L110 -460 L40 -400 Z" fill="{c}" {O4}/><path d="M-16 -380 L0 -360 L16 -380 Z" fill="#fff" {O4}/>'

def crown(c="#ffd23f"):
    return (f'<path d="M-80 -70 L-90 -150 L-46 -110 L0 -170 L46 -110 L90 -150 L80 -70 Z" fill="{c}" {O}/>'
            f'<circle cx="0" cy="-118" r="12" fill="#ff5fa2" {O4}/><circle cx="-50" cy="-90" r="8" fill="#2f9be1" {O4}/><circle cx="50" cy="-90" r="8" fill="#2f9be1" {O4}/>')

def wand(hand=(92, -226)):
    hx, hy = hand
    return (f'<path d="M{hx} {hy} L{hx + 40} {hy - 150}" stroke="{K}" stroke-width="12"/><path d="M{hx} {hy} L{hx + 40} {hy - 150}" stroke="#fff" stroke-width="5"/>'
            + part("twinkle", f'<path d="M{hx + 40} {hy - 196} l12 28 30 2 -24 18 9 30 -27 -17 -27 17 9 -30 -24 -18 30 -2 Z" fill="#ffd23f" {O4}/>'))

def gown(c="#a77bf0"):
    return f'<path d="M-70 -280 L-120 -40 Q0 -10 120 -40 L70 -280 Z" fill="{c}" {O}/><path d="M-90 -120 Q0 -96 90 -120" fill="none" stroke="#fff" stroke-width="6"/>'

def headmirror():
    return f'<path d="M-100 -60 Q0 -110 100 -60" fill="none" stroke="{K}" stroke-width="12"/><circle cx="0" cy="-90" r="30" fill="#d7dde3" {O4}/><circle cx="0" cy="-90" r="12" fill="#fff" {O4}/>'

def treatbag(hand=(-92, -226), c="#ff8a1f"):
    hx, hy = hand
    return f'<path d="M{hx - 34} {hy + 10} H{hx + 34} L{hx + 28} {hy + 90} H{hx - 28} Z" fill="{c}" {O4}/><path d="M{hx - 20} {hy + 12} Q{hx} {hy - 30} {hx + 20} {hy + 12}" fill="none" stroke="{K}" stroke-width="5"/>'

def carlos(x, y, s=.62, wave=False, expr="happy"):
    return person(CARLOS, x, y, s, expr=expr, wave=wave, under=cape_back(), over=cape_collar() + treatbag())

def selena(x, y, s=.58, expr="happy"):
    return person(SELENA, x, y, s, expr=expr, hat=crown(), over=gown() + wand() + treatbag((-92, -226), "#ff5fa2"))

def mateo(x, y, s=.6, wave=False, expr="happy"):
    return person(MATEO, x, y, s, expr=expr, wave=wave, hat=headmirror(), over=coat() + stethoscope() + treatbag((-92, -226), "#3fbf7f"))

def hallway(wall="#ffe0b8", fy=480):
    return (f'<rect width="600" height="600" fill="{wall}"/><rect y="{fy}" width="600" height="{600 - fy}" fill="#a87a5a"/><path d="M0 {fy} H600" stroke="{K}" stroke-width="6"/>'
            + "".join(f'<rect x="{x}" y="{fy}" width="60" height="{600 - fy}" fill="#b98a6a"/>' for x in range(0, 600, 120)))

def door(x, y=480, w=170, h=320, c="#8a5a33", num="", open_=False, deco=""):
    """an apartment door, bottom-centre x,y; deco is drawn on the door"""
    g = f'<rect x="{x - w / 2 - 12}" y="{y - h - 12}" width="{w + 24}" height="{h + 12}" fill="#f2f2f2" {O}/>'
    if open_:
        g += f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" fill="#ffe9a8" {O4}/><path d="M{x - w / 2} {y - h} L{x - w / 2 - 50} {y - h + 20} V{y + 10} L{x - w / 2} {y} Z" fill="{c}" {O}/>'
    else:
        g += f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" fill="{c}" {O}/><circle cx="{x + w / 2 - 26}" cy="{y - h / 2}" r="10" fill="#ffd23f" {O4}/>'
        g += f'<rect x="{x - w / 2 + 20}" y="{y - h + 24}" width="{w - 40}" height="{h * .35:.0f}" rx="8" fill="none" stroke="{K}" stroke-width="4" opacity=".4"/>'
    if num:
        g += f'<rect x="{x - 36}" y="{y - h - 64}" width="72" height="40" rx="8" fill="#fff" {O4}/>' + text(x, y - h - 32, num, 30)
    return g + deco

def candybowl(x, y, s=1):
    c = "".join(f'<g transform="translate({cx} {cy}) rotate({r})"><path d="M-14 -8 H14 V8 H-14 Z M-14 0 L-28 -10 V10 Z M14 0 L28 -10 V10 Z" fill="{col}" stroke="{K}" stroke-width="3"/></g>'
                for cx, cy, r, col in ((-40, -46, 20, "#ff5fa2"), (0, -56, -10, "#ffd23f"), (40, -46, 30, "#3fbf7f"), (-18, -66, 0, "#2f9be1"), (22, -70, 40, "#ef4b3c")))
    return f'<g transform="translate({x} {y}) scale({s})">{c}<path d="M-80 -40 Q-74 10 0 10 Q74 10 80 -40 Z" fill="#ff8a1f" {O}/></g>'

def cookieplate(x, y, s=1):
    c = "".join(f'<circle cx="{cx}" cy="{cy}" r="26" fill="#d9a066" {O4}/><circle cx="{cx - 8}" cy="{cy - 6}" r="5" fill="#5a3a24"/><circle cx="{cx + 9}" cy="{cy + 6}" r="5" fill="#5a3a24"/>' for cx, cy in ((-50, -24), (0, -30), (50, -24), (-24, -50), (24, -52)))
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-10" rx="100" ry="26" fill="#fff" {O}/>{c}</g>'

def juicebox(x, y, s=1, c="#ff8a1f"):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-26" y="-70" width="52" height="70" rx="6" fill="{c}" {O4}/><circle cx="0" cy="-34" r="14" fill="#ffd23f" {O4}/>'
            f'<path d="M12 -70 L22 -104" stroke="{K}" stroke-width="8"/><path d="M12 -70 L22 -104" stroke="#fff" stroke-width="4"/></g>')

def paperpirate(x, y, s=1):
    """a cut-out paper pirate taped to a door"""
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-60" y="-10" width="120" height="120" rx="20" fill="#ef4b3c" {O}/><path d="M-60 30 H60 M-60 70 H60" stroke="#fff" stroke-width="14"/>'
            f'<circle cx="0" cy="-60" r="56" fill="#f2c69a" {O}/><path d="M-70 -84 Q0 -170 70 -84 Z" fill="{K}"/><circle cx="0" cy="-118" r="10" fill="#fff"/>'
            f'<ellipse cx="22" cy="-60" rx="16" ry="14" fill="{K}"/><path d="M-60 -76 L60 -50" stroke="{K}" stroke-width="5"/>' + part("blink", f'<circle cx="-22" cy="-60" r="7" fill="{K}"/>')
            + f'<path d="M-20 -30 Q0 -16 20 -30" fill="none" stroke="{K}" stroke-width="5"/><rect x="-80" y="-180" width="30" height="16" fill="#fff6c8" transform="rotate(-20)" opacity=".8"/></g>')

def blackcat(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("wag", f'<path d="M50 -20 Q110 -40 100 -120" fill="none" stroke="#2b2b3b" stroke-width="22"/>', "0% 100%")
            + f'<path d="M-60 0 Q-70 -110 0 -110 Q70 -110 60 0 Z" fill="#2b2b3b" {O}/><circle cx="0" cy="-140" r="50" fill="#2b2b3b" {O}/>'
            f'<path d="M-44 -170 L-40 -214 L-12 -184 Z M44 -170 L40 -214 L12 -184 Z" fill="#2b2b3b" {O4}/>'
            + part("blink", f'<ellipse cx="-18" cy="-146" rx="11" ry="13" fill="#ffd23f"/><ellipse cx="18" cy="-146" rx="11" ry="13" fill="#ffd23f"/><path d="M-18 -156 V-136 M18 -156 V-136" stroke="{K}" stroke-width="5"/>')
            + f'<path d="M-6 -126 L6 -126 L0 -118 Z" fill="#ff9fc0"/><path d="M-40 -124 H-70 M40 -124 H70" stroke="#fff" stroke-width="3"/></g>')

def mummy():
    """bandage wraps for a whole roster person (body coordinates)"""
    return "".join(f'<path d="M-70 {yy} L70 {yy - 20}" stroke="#f2ead8" stroke-width="22"/><path d="M-70 {yy} L70 {yy - 20}" stroke="{K}" stroke-width="2" opacity=".3"/>' for yy in range(-360, -20, 40))

def mummyhead():
    return "".join(f'<path d="M-100 {yy} L100 {yy + 16}" stroke="#f2ead8" stroke-width="28"/>' for yy in (-110, -70, 40, 80)) + f'<path d="M-100 -30 L100 -14" stroke="#f2ead8" stroke-width="22" opacity=".5"/>'

P = {}
# cover: the three costumed kids under a big moon, a jack-o'-lantern lighting the way
P["cover"] = svg("#3b2f6b", nightsky() + moon(500, 90, 50) + f'<rect y="470" width="600" height="130" fill="#5a4a8a" {O}/>'
    + carlos(130, 580, .62, wave=True) + selena(300, 580, .58) + mateo(470, 580, .6) + jackolantern(560, 590, .4))

# p3 costumes on: in the bedroom, Carlos fastens his cape while Selena and Mateo admire their outfits in a tall mirror
P["p3"] = svg("#e9f0ff", room("#e9f0ff", "#c9a77a", 480, None)
    + f'<rect x="420" y="110" width="140" height="370" rx="70" fill="#cfeaff" stroke="#c98a4b" stroke-width="14"/><rect x="420" y="110" width="140" height="370" rx="70" fill="none" {O}/>'
    + f'<path d="M450 180 l40 -40 M460 240 l60 -60" stroke="#fff" stroke-width="10"/>'
    + carlos(130, 580, .66, expr="excited") + selena(290, 580, .58) + mateo(460, 590, .6, wave=True))

# p4 visiting: in the building's hallway Maria opens door 2B; "Trick or treat!"
P["p4"] = svg("#ffe0b8", hallway() + door(470, 480, 170, 320, "#8a5a33", "2B", True) + person("aunt", 480, 480, .55, wave=True)
    + door(110, 480, 150, 300, "#3f6fb5", "2A") + carlos(200, 590, .55) + selena(300, 590, .5) + mateo(390, 600, .52)
    + bubble(300, 52, "Trick or treat!", 36))

# p5 do you like our costumes?  The kids strike poses; Maria laughs and offers her candy bowl
P["p5"] = svg("#fff1d6", hallway("#fff1d6") + door(500, 480, 170, 320, "#8a5a33", "2B", True)
    + carlos(110, 590, .62, wave=True, expr="excited") + selena(240, 590, .56, expr="excited") + mateo(360, 590, .58, wave=True, expr="excited")
    + person("aunt", 500, 590, .66, over=f'<g transform="translate(-92 -236)">{candybowl(0, 0, 1)}</g>'))

# p6 Mrs. Florio's ghost: a friendly paper ghost hangs on door 3A; Mateo points at it
P["p6"] = svg("#e8f6ff", hallway("#e8f6ff") + door(300, 480, 190, 340, "#d97a3a", "3A", deco=ghost(300, 300, .9))
    + mateo(110, 590, .62, wave=True, expr="excited") + selena(410, 600, .5) + carlos(520, 590, .6))

# p7 cookies: Mrs. Florio holds out a plate of chocolate-chip cookies
P["p7"] = svg("#fff4e0", hallway("#fff4e0") + door(470, 480, 170, 320, "#d97a3a", "3A", True) + grandma(470, 590, .62)
    + cookieplate(360, 390, .9) + carlos(110, 590, .6, expr="excited") + selena(230, 590, .54, expr="excited"))

# p8 Ms. White's pirate: a paper pirate is taped to door 4C; Selena salutes it with her wand
P["p8"] = svg("#eaffea", hallway("#eaffea") + door(330, 480, 190, 340, "#3fbf7f", "4C", deco=paperpirate(330, 300, .9))
    + selena(130, 590, .6, expr="excited") + mateo(520, 590, .58))

# p9 juice: Ms. White hands out juice boxes from a tray
tray = f'<rect x="-190" y="-250" width="170" height="20" rx="8" fill="#9aa3ad" {O4}/>' + juicebox(-160, -250, .8) + juicebox(-105, -250, .8, "#7c4dff") + juicebox(-50, -250, .8, "#3fbf7f")
P["p9"] = svg("#eaffea", hallway("#eaffea") + door(470, 480, 170, 320, "#3fbf7f", "4C", True) + person("nina", 470, 590, .66, over=tray)
    + carlos(100, 590, .58, expr="excited") + mateo(220, 590, .56, expr="excited"))

# p10 their own door: Mama and Papa put up a big black cat and a pumpkin
P["p10"] = svg("#ffe0b8", hallway() + door(300, 480, 210, 360, "#ef6f6c", "5D", deco=blackcat(300, 400, .9))
    + jackolantern(300, 560, .7) + carlos(90, 590, .62, expr="excited") + selena(520, 590, .56, expr="excited"))

# p11 Mama and Papa jump out — a green monster and a mummy — and the kids leap back laughing
P["p11"] = svg("#3b2f6b", f'<rect width="600" height="600" fill="#3b2f6b"/>' + door(300, 480, 260, 380, "#ef6f6c", "5D", True)
    + f'<rect y="480" width="600" height="120" fill="#5a4a8a"/>' + person("dad", 230, 520, .7, hat=monster_mask(), wave=True)
    + person("mom", 380, 520, .66, hat=mummyhead(), over=mummy(), wave=True) + soundword(300, 90, "BOO!", 64, "#fff", -6, "#ff8a1f")
    + carlos(80, 600, .5, expr="scared") + selena(520, 600, .46, expr="excited"))

save("carloss-first-halloween", P)
