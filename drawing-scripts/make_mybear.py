"""This Is My Bear — new pictures for Picture books 2nd.
A boy shows off his round brown teddy around his bedroom: on the bed, a soft pillow pile,
being brushed, a big round tummy, his colour, a magnifying glass on the ears, the feet, and a big hug.
Moving parts: the boy blinks, hearts twinkle, the brush wags, the teddy bobs."""
import common
from pb2 import K, svg, save, part, stars, cloud
from kids import P, kid, fullkid, arm
from make_toys import teddy

O = f'stroke="{K}" stroke-width="6"'
o4 = f'stroke="{K}" stroke-width="4"'
BR = "#a8693a"
boy = P(style="messy", hair="#7a3b1a", shirt="#3fbf7f")
SK = "#f2c8a0"

def heart(x, y, s=1, c="#ff5c8a"):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0 30 C-60 -10 -30 -60 0 -30 C30 -60 60 -10 0 30 Z" fill="{c}" stroke="{K}" stroke-width="5"/>'

def bedroom(c="#dff0ff"):
    return (f'<rect width="600" height="600" fill="{c}"/><rect x="-10" y="470" width="620" height="140" fill="#e6b77a" {O}/>'
            f'<rect x="420" y="70" width="120" height="110" rx="10" fill="#bfe6ff" {O}/><path d="M480 70 V180 M420 125 H540" stroke="{K}" stroke-width="4"/>')

pages = {}
pages["cover"] = svg("#ffe9d6", f'<rect width="600" height="600" fill="#ffe9d6"/>' + part("twinkle", heart(110, 110, .8) + heart(500, 140, .6) + heart(480, 470, .7)) + part("bob", teddy(300, 380, 1.05, BR)))
pages["p3"] = svg("#dff0ff", bedroom() + fullkid(170, 560, .8, boy, SK, ("shirt", "pants", "socks"), wave=True, colors={"shirt": "#3fbf7f", "pants": "#2f5fa8"})
    + part("bob", teddy(420, 410, .6, BR)) + f'<rect x="330" y="430" width="180" height="40" rx="10" fill="#ff9f1c" {O}/>')
pillows = (f'<ellipse cx="200" cy="470" rx="150" ry="60" fill="#fff" {O}/><ellipse cx="420" cy="480" rx="140" ry="55" fill="#ffd3e2" {O}/>'
           f'<ellipse cx="300" cy="420" rx="120" ry="50" fill="#cfeaff" {O}/>')
pages["p4"] = svg("#f2e6ff", f'<rect width="600" height="600" fill="#f2e6ff"/>' + cloud(110, 100, .9) + cloud(480, 130, .7) + pillows + part("bob", teddy(300, 340, .75, BR)))
brush = part("wag", f'<g transform="translate(470 260) rotate(30)"><rect x="-14" y="0" width="28" height="140" rx="12" fill="#ff8fb1" {O}/><rect x="-46" y="-50" width="92" height="56" rx="16" fill="#ffd23f" {O}/>'
             + "".join(f'<path d="M{x} -50 V-74" stroke="{K}" stroke-width="5"/>' for x in range(-36, 40, 12)) + '</g>', o="50% 90%")
pages["p5"] = svg("#e9fbe9", f'<rect width="600" height="600" fill="#e9fbe9"/><rect x="-10" y="490" width="620" height="120" fill="#9edc76" {O}/>' + teddy(260, 400, .85, BR) + brush
    + "".join(f'<path d="M{x} {y} q6 -12 12 0" fill="none" stroke="#7a4a20" stroke-width="4"/>' for x, y in ((200, 290), (230, 270), (300, 280), (320, 330), (190, 340))))
pages["p6"] = svg("#fff3d6", f'<rect width="600" height="600" fill="#fff3d6"/><rect x="-10" y="470" width="620" height="140" fill="#c98a4b" {O}/>'
    + f'<rect x="130" y="460" width="340" height="40" rx="12" fill="#ffd23f" {O}/>' + part("bob", teddy(300, 360, 1.25, BR))
    + f'<path d="M200 360 q100 40 200 0" fill="none" stroke="#7a4a20" stroke-width="5" opacity=".0"/>')
paints = "".join(f'<circle cx="{x}" cy="520" r="26" fill="{c}" {O}/>' for x, c in ((90, "#ef4b3c"), (170, "#2f9be1"), (430, "#ffd23f"), (510, BR)))
pages["p7"] = svg("#fff", f'<rect width="600" height="600" fill="#fdf6ec"/>' + paints + teddy(300, 340, .9, BR)
    + part("wag", f'<g transform="translate(470 330) rotate(-30)"><rect x="-8" y="0" width="16" height="150" rx="6" fill="#ffd23f" {o4}/><path d="M-12 0 Q0 -50 12 0 Z" fill="{BR}" {o4}/></g>', o="50% 100%"))
lens = part("drift", f'<g transform="translate(372 250)"><circle r="62" fill="#dff1ff" fill-opacity=".5" stroke="{K}" stroke-width="10"/><path d="M42 42 L100 100" stroke="#7c4dff" stroke-width="22" stroke-linecap="round"/><path d="M42 42 L100 100" fill="none" stroke="{K}" stroke-width="4" opacity=".4"/></g>')
pages["p8"] = svg("#e6f2ff", f'<rect width="600" height="600" fill="#e6f2ff"/>' + teddy(300, 470, 1.15, BR) + lens)
pages["p9"] = svg("#ffefe6", f'<rect width="600" height="600" fill="#ffefe6"/><rect x="-10" y="420" width="620" height="190" fill="#bfe3ff" {O}/>'
    + teddy(300, 330, .95, BR)
    + part("bob", f'<ellipse cx="224" cy="372" rx="42" ry="36" fill="#ff5c8a" {o4}/><ellipse cx="376" cy="372" rx="42" ry="36" fill="#ff5c8a" {o4}/><path d="M196 352 h56 M348 352 h56" stroke="#fff" stroke-width="8"/>')
    + "".join(f'<g transform="translate({x} {y})"><ellipse rx="26" ry="20" fill="#ff5c8a" opacity=".55"/><circle cx="-16" cy="-24" r="7" fill="#ff5c8a" opacity=".55"/><circle cx="0" cy="-28" r="7" fill="#ff5c8a" opacity=".55"/><circle cx="16" cy="-24" r="7" fill="#ff5c8a" opacity=".55"/></g>' for x, y in ((120, 520), (220, 480), (380, 500), (480, 540)))
    + stars([(90, 100, 1), (510, 90, .9)], "#ffd23f"))
hugarms = (teddy(0, 290, .7, BR) + arm("M-150 240 Q-150 330 -40 330", boy["shirt"], -30, 328, SK) + arm("M150 240 Q150 330 40 330", boy["shirt"], 30, 328, SK))
pages["p10"] = svg("#ffe3ec", f'<rect width="600" height="600" fill="#ffe3ec"/>' + kid(boy, SK, "happy", 300, 190, 1.0, over=hugarms)
    + part("twinkle", heart(90, 120, .8) + heart(510, 110, .9) + heart(530, 330, .6) + heart(70, 360, .6)))

save("this-is-my-bear", pages)
