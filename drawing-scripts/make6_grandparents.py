"""Grandparents Day — new pictures for Picture books 6th.
A class celebration, then one grandparent and grandchild at a time doing what they love together: baking,
fishing, cards, bird-watching, bike riding, piano, planting and reading, and finally a girl inviting you
to share your own grandparents.  Grandma (b4lib) and Grandpa (b5lib roster) with our roster kids.
Moving parts: eyes blink, birds flap, fish and hearts bob, notes and stars twinkle, flowers sway (tilt)."""
from b6lib import *

def banner(text_, y=70):
    return f'<path d="M40 {y - 40} H560 L540 {y} L560 {y + 40} H40 L60 {y} Z" fill="#ffd23f" {O}/>' + text(300, y + 14, text_, 40, "#ef3b2c")

def tray(hand=(-92, -226)):
    hx, hy = hand
    cookies = "".join(f'<circle cx="{hx + 40 + k * 44}" cy="{hy - 10}" r="17" fill="#d9a066" {O4}/><circle cx="{hx + 36 + k * 44}" cy="{hy - 14}" r="4" fill="#5a3a24"/>' for k in range(4))
    return f'<rect x="{hx}" y="{hy}" width="190" height="14" rx="6" fill="#9aa3ad" {O4}/>{cookies}'

def mitt(hand):
    hx, hy = hand
    return f'<rect x="{hx - 22}" y="{hy - 24}" width="44" height="50" rx="18" fill="#ef4b3c" {O4}/>'

def rod(hx, hy, tx, ty, line_to=None):
    g = f'<path d="M{hx} {hy} L{tx} {ty}" stroke="{K}" stroke-width="12"/><path d="M{hx} {hy} L{tx} {ty}" stroke="#a0683a" stroke-width="6"/>'
    if line_to:
        g += f'<path d="M{tx} {ty} Q{(tx + line_to[0]) / 2} {ty} {line_to[0]} {line_to[1]}" fill="none" stroke="{K}" stroke-width="3"/>'
    return g

def cards(hx, hy, rot=0):
    return f'<g transform="translate({hx} {hy}) rotate({rot})">' + "".join(f'<g transform="rotate({a})"><rect x="-22" y="-70" width="44" height="64" rx="6" fill="#fff" {O4}/><path d="M0 -50 l8 10 l-8 10 l-8 -10 Z" fill="#ef3b2c"/></g>' for a in (-24, -8, 8, 24)) + '</g>'

def binocs(y=-470):
    return f'<g transform="translate(0 {y})"><circle cx="-28" cy="0" r="26" fill="#3d4b5c" {O}/><circle cx="28" cy="0" r="26" fill="#3d4b5c" {O}/><circle cx="-28" cy="0" r="12" fill="#7cc7ff"/><circle cx="28" cy="0" r="12" fill="#7cc7ff"/></g>'

def piano(x, y, w=420):
    keys = "".join(f'<rect x="{x - w / 2 + 10 + k * (w - 20) / 14:.0f}" y="{y - 150}" width="{(w - 20) / 14:.0f}" height="60" fill="#fff" stroke="{K}" stroke-width="3"/>' for k in range(14))
    blacks = "".join(f'<rect x="{x - w / 2 + 10 + k * (w - 20) / 14 + (w - 20) / 20:.0f}" y="{y - 150}" width="{(w - 20) / 28:.0f}" height="36" fill="{K}"/>' for k in range(13) if k % 7 not in (2, 6))
    return (f'<rect x="{x - w / 2}" y="{y - 300}" width="{w}" height="170" rx="12" fill="#3d2a24" {O}/><rect x="{x - w / 2}" y="{y - 160}" width="{w}" height="80" fill="#3d2a24" {O}/>'
            f'{keys}{blacks}<rect x="{x - w / 2 + 20}" y="{y - 90}" width="30" height="90" fill="#3d2a24" {O4}/><rect x="{x + w / 2 - 50}" y="{y - 90}" width="30" height="90" fill="#3d2a24" {O4}/>')

def trowel(hand):
    hx, hy = hand
    return f'<path d="M{hx} {hy} L{hx + 30} {hy + 50}" stroke="{K}" stroke-width="12"/><path d="M{hx + 20} {hy + 40} L{hx + 50} {hy + 90} L{hx + 66} {hy + 40} Z" fill="#9aa3ad" {O4}/>'

def bookheld(hx, hy, c="#2f9be1"):
    return f'<g transform="translate({hx} {hy})"><path d="M-70 -50 L0 -40 L70 -50 V20 L0 30 L-70 20 Z" fill="#fff" {O4}/><path d="M0 -40 V30" stroke="{K}" stroke-width="4"/><path d="M-70 20 L0 30 L70 20 V30 L0 40 L-70 30 Z" fill="{c}" {O4}/></g>'

P = {}
# cover: Grandma and Grandpa with a grandchild in the middle under hearts
P["cover"] = svg("#ffe9f2", f'<rect width="600" height="600" fill="#ffe9f2"/><rect y="470" width="600" height="130" fill="#ffc9dc"/>'
    + grandma(150, 590, .7, wave=True) + person("grandpa", 450, 590, .72, wave=True) + person("leo", 300, 590, .5, expr="excited") + heart(300, 120, .9) + heart(160, 160, .5) + heart(450, 150, .5))

# p3 Grandparents Day at school: a banner over the board; grandparents meet the class
P["p3"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 470, None) + banner("Grandparents Day!") + f'<rect x="90" y="140" width="420" height="200" rx="10" fill="#3f8f5a" stroke="#a0683a" stroke-width="14"/>'
    + part("twinkle", stars([(160, 200, .8), (300, 240, 1), (440, 200, .8)], "#fff36b"))
    + grandma(110, 590, .52, wave=True) + person("grandpa", 230, 590, .55) + person("teacher", 340, 590, .55, wave=True) + person("mia", 450, 590, .42, wave=True) + person("jack", 540, 590, .4))

# p4 baking cookies: Grandma and Jack in oven mitts lift a tray of fresh cookies
P["p4"] = svg("#fff1d6", kitchen_bg("#fff1d6", 430) + granny(200, 590, .7, over=tray((80, -250)) + mitt((100, -238)))
    + person("jack", 430, 590, .52, expr="excited", over=mitt((-92, -226))) + part("bob", '<path d="M330 260 q-10 -20 0 -40 M360 256 q-10 -20 0 -40" fill="none" stroke="#c9a27a" stroke-width="6"/>'))

# p5 fishing: Grandpa and Zoe in sun hats cast lines off the riverbank
P["p5"] = svg("#cdeeff", f'<rect width="600" height="600" fill="#cdeeff"/>' + hills(330, "#9ad66a", "#7cc25a") + f'<path d="M-10 400 Q300 370 610 400 V610 H-10 Z" fill="#5ab8e6" {O}/>'
    + f'<path d="M-10 470 Q200 440 360 480 Q300 560 -10 600 Z" fill="#9ad66a" {O}/>'
    + person("grandpa", 140, 580, .6, hat=strawhat(), over=rod(92, -226, 330, -420, (330, 40)))
    + person("zoe", 280, 590, .45, hat=strawhat("#ffd23f", "#2f9be1"), over=rod(92, -226, 330, -420, (330, 120)))
    + part("bob", fish(470, 520, .5, "#3fbf7f", "#ffd23f")))

# p6 cards: Grandma and Mia fan out their cards across a little table
P["p6"] = svg("#f1e7ff", room("#f1e7ff", "#c9a77a", 470, None) + granny(170, 590, .66, over=cards(-60, -240, -10))
    + person("mia", 440, 590, .52, over=cards(80, -240, 10)) + table(300, 600, 200, 140, "#e8b468") + cards(300, 450, 0))

# p7 birds: Grandpa and Sam peer through binoculars at a bluebird on a branch
P["p7"] = svg("#dff3ff", yard("#dff3ff", 440) + f'<path d="M380 160 L620 120" stroke="{K}" stroke-width="30"/><path d="M380 160 L620 120" stroke="#a0683a" stroke-width="18"/>'
    + A.bird(460, 140, .4, "#2f9be1", "#cfeaff", "#1f6fb5", flip=True) + A.bird(150, 110, .3, "#ffd23f", "#fff6c8", "#e0b020", flapping=True)
    + person("grandpa", 200, 590, .66, over=binocs()) + person("sam", 380, 590, .5, over=binocs()))

# p8 bikes: Grandma and Nina pedal side by side in helmets
P["p8"] = svg("#e6f7d8", yard("#e6f7d8", 430) + f'<rect y="480" width="600" height="80" fill="#d7dde3"/>'
    + V.bike(180, 560, .75, "#ff5fa2", (ROSTER["nina"][0], ROSTER["nina"][1], "#7cc7ff")) + V.bike(430, 560, .85, "#7c4dff", (KD.P(style="bun", hair="#e0e0e0", shirt="#c9a2e8"), SKINS["light"], "#c9a2e8")))

# p9 piano: Grandpa and Leo play a duet on the piano; notes float up
P["p9"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 490, None) + cut_below(bust("grandpa", 200, 190, .55, expr="smile") + bust("leo", 400, 210, .48), 300, "duet")
    + piano(300, 590, 460) + notes([(120, 120, 1), (300, 90, 1.2), (470, 140, 1)]))

# p10 planting: Grandma and Zoe plant red flowers in the garden bed
P["p10"] = svg("#e9f7e0", yard("#e9f7e0", 440) + soilbed(300, 560, 520, 70)
    + part("tilt", "".join(flower(x, 520, .7, "#ef3b2c", 80) for x in (110, 210, 390, 490)), "50% 100%")
    + granny(200, 560, .6, over=trowel((92, -226))) + person("zoe", 400, 560, .45, expr="excited") + sun(520, 80, 34, True))

# p11 books: Grandpa reads aloud to Mia in his big armchair; a stack of books beside them
stack = "".join(f'<rect x="{460 + (k % 2) * 6}" y="{560 - k * 26}" width="110" height="24" rx="4" fill="{c}" {O4}/>' for k, c in enumerate(("#ef4b3c", "#2f9be1", "#ffd23f", "#3fbf7f", "#7c4dff")))
P["p11"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 470, None) + armchair(260, 600, 1.4, "#3fbf7f", "#2f9f6a")
    + cut_below(bust("grandpa", 230, 290, .55, expr="smile") + bust("mia", 370, 320, .42), 440, "readers") + f'<rect x="150" y="430" width="230" height="56" rx="20" fill="#3fbf7f" {O}/>'
    + bookheld(250, 420) + stack)

# p12 my grandparents aren't around: Nina holds a framed photo of her grandparents and smiles at you
frame = f'<rect x="-110" y="-380" width="150" height="130" rx="8" fill="#fff6c8" stroke="#c98a4b" stroke-width="12"/>' + f'<g transform="translate(-62 -258) scale(.22)">{grandma(0, 0, 1)}</g><g transform="translate(0 -258) scale(.22)">{person("grandpa", 0, 0, 1)}</g>'
P["p12"] = svg("#e8f6ff", f'<rect width="600" height="600" fill="#e8f6ff"/>' + person("nina", 320, 590, .78, over=frame) + heart(110, 140, .7) + heart(500, 160, .6)
    + text(500, 320, "?", 80, "#7c4dff", extra=f'stroke="{K}" stroke-width="3"'))

save("grandparents-day", P)
