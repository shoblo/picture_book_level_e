"""Shoes Women Wear — new pictures for Picture books 6th.
Eight pairs of women's shoes, each shown big in the front of its own place with a woman wearing them
behind: flip-flops at the beach, sneakers in the park, cleats on the soccer field, hiking boots in the
woods, work boots on a building site, winter boots in the snow, pumps on the dance floor and fluffy
slippers at home.  Different women, colours and props from the men's book; same b6lib shoe helpers.
Moving parts: eyes blink, waves drift, the ball bobs, snow and stars twinkle."""
from b6lib import *

snowman = borrow6("make_winter.py", ["snowman"])["snowman"]

def page(place, kind, who, c, c2="#ffffff", x=170, s=.6, extra="", wave=False, shoes=None, hat=""):
    return svg("#ffffff", shoe_scene(place) + person(who, x, 560, s, wave=wave, hat=hat, colors=dict(shoes=shoes or c)) + extra + shoepair(kind, 420, 580, 1.05, c, c2))

P = {}
# cover: four pairs of women's shoes on a pink shelf
shelf = "".join(f'<rect x="40" y="{y}" width="520" height="20" rx="6" fill="#ff8fb1" {O4}/>' for y in (300, 540))
P["cover"] = svg("#ffeef5", f'<rect width="600" height="600" fill="#ffeef5"/>' + shelf + shoe("pump", 160, 300, .9, "#ef4b3c") + shoe("winter", 420, 300, .75, "#3d2a24")
    + shoe("flipflop", 160, 540, .9, "#ff5fa2", "#ffd23f") + shoe("hiking", 420, 540, .75, "#7cc7ff"))
P["p3"] = page("beach", "flipflop", "mom", "#ff5fa2", "#ffd23f", wave=True, hat=strawhat("#ffe08a", "#ff5fa2"), extra=f'<path d="M260 430 L330 330 L400 430 Z" fill="#ef4b3c" {O4}/>')
P["p4"] = page("park", "sneaker", "nina", "#7c4dff", "#ffffff", extra=V.bike(340, 440, .4, "#3fbf7f"), x=150)
P["p5"] = page("soccer", "cleats", "aunt", "#2f9be1", "#ffffff", extra=part("bob", f'<circle cx="300" cy="350" r="34" fill="#fff" {O}/><path d="M286 338 l14 -10 l14 10 l-4 16 h-20 Z" fill="{K}"/>'), wave=True)
P["p6"] = page("woods", "hiking", "teacher", "#7cc7ff", "#ffffff", extra=A.bird(300, 240, .3, "#2f9be1", "#cfeaff", "#1f6fb5", flapping=True))
P["p7"] = page("work", "work", "aunt", "#c9a25a", "#5a3a20", hat=hardhat("#ff8a1f"))
P["p8"] = page("snow", "winter", "mom", "#3d2a24", "#2b2b3b", hat=f'<path d="M-104 -30 Q-108 -150 0 -152 Q108 -150 104 -30 Z" fill="#7c4dff" {O}/><circle cx="0" cy="-160" r="24" fill="#fff" {O4}/>', extra=snowman(530, 400, .3))
P["p9"] = page("dance", "pump", "nina", "#ef4b3c", "#ffffff", extra=person("uncle", 290, 560, .58), x=160)
P["p10"] = svg("#ffffff", shoe_scene("home") + cut_below(bust("mom", 470, 320, .5, expr="sleepy"), 400, "restfeet") + zzz(540, 210, .6) + shoepair("slipper", 230, 580, 1.2, "#ffd0e0", "#ffffff"))
save("shoes-women-wear", P)
