"""Fruit — new pictures for Picture books 2nd.
One big smiling fruit per page (fruits.py), each with its own little scene.
Moving parts: eyes blink, leaves wag, a worm and sparkles bob."""
import common
from pb2 import K, svg, save, part, stars, cloud, sun, shadow
from fruits import fruit, bowl, leaf

def table(y=470, c="#e6b77a"):
    return f'<rect x="-10" y="{y}" width="620" height="200" fill="{c}" stroke="{K}" stroke-width="6"/><path d="M-10 {y+30} H610" stroke="{K}" stroke-width="3" opacity=".25"/>'

def plate(x, y, rx=200):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx*.22:.0f}" fill="#fff" stroke="{K}" stroke-width="6"/><ellipse cx="{x}" cy="{y-4}" rx="{rx*.7:.0f}" ry="{rx*.13:.0f}" fill="#eef4f8"/>'

pages = {}
pages["cover"] = svg("#fff3d6", table(430, "#f2c48d")
    + fruit("pineapple", 300, 250, 1.4) + fruit("banana", 165, 330, 1.2, rot=-20) + fruit("apple", 430, 330, 1.15)
    + fruit("purple grapes", 380, 370, .95, False) + fruit("orange", 220, 370, 1.1) + bowl(300, 420, 1.3, "#7cc7ff"))

pages["p3"] = svg("#ffe6ef", stars([(110, 120, 1), (480, 110, 1.2), (500, 420, .8), (90, 400, .7)], "#ff8fb1")
    + shadow(300, 520, 150) + fruit("cherry", 300, 330, 3.0))
pages["p4"] = svg("#fff6cc", table(470) + plate(300, 480, 210) + fruit("pear", 300, 320, 2.5))
pages["p5"] = svg("#dff1ff", cloud(110, 100) + cloud(470, 500, 1.2) + part("bob", fruit("banana", 300, 300, 3.3, rot=-15), "50% 50%"))
vine = f'<path d="M-10 90 Q200 140 300 100 T610 110" fill="none" stroke="#3f8f3a" stroke-width="12"/>' + leaf(120, 118, 20, 1.3) + leaf(420, 110, -30, 1.3)
pages["p6"] = svg("#e8f7e0", vine + f'<path d="M300 104 V150" stroke="#3f8f3a" stroke-width="10"/>' + shadow(300, 540, 160) + fruit("tomato", 300, 320, 3.0))
worm = part("bob", f'<g transform="translate(410 250)"><path d="M0 0 q20 -40 50 -30" fill="none" stroke="{K}" stroke-width="30"/><path d="M0 0 q20 -40 50 -30" fill="none" stroke="#ff9fb0" stroke-width="20"/>'
            f'<circle cx="54" cy="-30" r="20" fill="#ff9fb0" stroke="{K}" stroke-width="5"/><circle cx="60" cy="-34" r="4" fill="{K}"/><path d="M58 -22 q6 4 12 0" fill="none" stroke="{K}" stroke-width="3"/></g>')
pages["p7"] = svg("#e9f6ff", '<path d="M0 470 Q300 440 600 470 V600 H0 Z" fill="#8bd46a"/>' + shadow(300, 540, 160) + fruit("apple", 300, 330, 3.0) + worm)
pages["p8"] = svg("#fff0e0", table(470, "#c8e6a8") + fruit("orange slice", 480, 470, 1.0) + fruit("orange", 280, 320, 2.7))
glass = (f'<path d="M430 300 L450 520 H530 L550 300 Z" fill="#fff8b0" stroke="{K}" stroke-width="6"/><path d="M436 340 H544" stroke="#ffe14d" stroke-width="8"/>'
         f'<path d="M520 300 L560 200" stroke="#ef4b3c" stroke-width="12"/>')
pages["p9"] = svg("#e6fbf4", sun(90, 90, 36) + table(500, "#9ad7ff") + glass + fruit("lemon", 225, 330, 2.5))
pile = (fruit("whole watermelon", 300, 300, 1.4) + fruit("pineapple", 140, 290, 1.1) + fruit("green apple", 460, 300, 1.0)
        + fruit("orange", 200, 380, 1.0) + fruit("apple", 400, 380, 1.0) + fruit("grapefruit", 300, 410, .9) + fruit("banana", 100, 420, 1.0, rot=10)
        + fruit("strawberry", 510, 420, .9) + fruit("cherry", 300, 210, .8) + fruit("lemon", 480, 200, .8, rot=-20) + fruit("kiwi", 120, 180, .8))
pages["p10"] = svg("#fff1cc", stars([(60, 60, .9), (540, 70, 1), (540, 540, .8), (60, 540, .8)], "#ff9f1c") + pile)

save("fruit", pages)
