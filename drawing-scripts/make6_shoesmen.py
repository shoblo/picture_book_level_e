"""Shoes Men Wear — new pictures for Picture books 6th.
Eight pairs of men's shoes, each shown big in the front of its own place with a man wearing them behind:
flip-flops at the beach, sneakers in the park, cleats on the soccer field, hiking boots in the woods, work
boots on a building site, winter boots in the snow, wingtips on the dance floor and slippers at home.
Shoes and scenes come from b6lib (shoe, shoepair, shoe_scene).  Moving parts: eyes blink, waves drift,
the ball bobs, snow and stars twinkle."""
from b6lib import *

def page(place, kind, who, c, c2="#ffffff", x=170, s=.62, extra="", wave=False, shoes=None, hat=""):
    return svg("#ffffff", shoe_scene(place) + person(who, x, 560, s, wave=wave, hat=hat, colors=dict(shoes=shoes or c)) + extra + shoepair(kind, 420, 580, 1.05, c, c2))

P = {}
# cover: a row of four different men's shoes on a shelf under the title colours
shelf = "".join(f'<rect x="40" y="{y}" width="520" height="20" rx="6" fill="#a0683a" {O4}/>' for y in (300, 540))
P["cover"] = svg("#fff4e0", f'<rect width="600" height="600" fill="#fff4e0"/>' + shelf + shoe("hiking", 160, 300, .8, "#3d6fb5") + shoe("work", 420, 300, .8, "#c9a25a")
    + shoe("sneaker", 160, 540, .8, "#2f9be1") + shoe("wingtip", 420, 540, .9, "#5a2a1a"))
P["p3"] = page("beach", "flipflop", "dad", "#2f9be1", "#ffd23f", wave=True, extra=f'<ellipse cx="300" cy="430" rx="50" ry="14" fill="#ef4b3c" {O4}/>')
P["p4"] = page("park", "sneaker", "uncle", "#3d6fb5", "#ffffff", extra=standdog(300, 500, .4))
P["p5"] = page("soccer", "cleats", "ben", "#2b2b3b", "#ffffff", extra=part("bob", f'<circle cx="290" cy="330" r="34" fill="#fff" {O}/><path d="M276 318 l14 -10 l14 10 l-4 16 h-20 Z" fill="{K}"/>'), wave=True)
P["p6"] = page("woods", "hiking", "grandpa", "#3d6fb5", "#ffffff", hat=strawhat("#c9a77a", "#3fbf7f"))
P["p7"] = page("work", "work", "uncle", "#c9a25a", "#5a3a20", hat=hardhat())
P["p8"] = page("snow", "winter", "dad", "#5a3a24", "#2b2b3b", hat=f'<path d="M-104 -30 Q-108 -150 0 -152 Q108 -150 104 -30 Z" fill="#ef4b3c" {O}/><circle cx="0" cy="-160" r="24" fill="#fff" {O4}/>')
P["p9"] = page("dance", "wingtip", "ben", "#5a2a1a", "#ffffff", extra=person("aunt", 270, 560, .55), shoes="#2b2b3b", x=150)
P["p10"] = svg("#ffffff", shoe_scene("home") + cut_below(bust("dad", 470, 320, .5, expr="sleepy"), 400, "restfeet") + zzz(540, 210, .6) + shoepair("slipper", 230, 580, 1.2, "#7d8794", "#c7cfd8"))
save("shoes-men-wear", P)
