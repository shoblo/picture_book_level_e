"""We Can Make Sounds — new pictures for Picture books 2nd.
Three friends make sounds all over the place instead of in a classroom: clapping at a party,
snapping fingers, popping soap bubbles, tapping on a table, rapping on a door, slapping the water
in a pool, stomping in puddles, and playing in a little band. Moving parts: sound bursts twinkle,
bubbles bob, splashes bob, music notes drift, the kids blink."""
import common, math
from pb2 import K, svg, save, part, stars, cloud, sun, grass
from kids import P, kid, fullkid, arm

O = f'stroke="{K}" stroke-width="6"'
o4 = f'stroke="{K}" stroke-width="4"'
BEN = P(style="short", hair="#3a2a1a", shirt="#ef4b3c"); BSK = "#e0ac7e"
ZOE = P(style="long", hair="#1a1a1a", shirt="#2f9be1"); ZSK = "#8d5a3b"
MIA = P(style="braids", hair="#c0602a", shirt="#ffd23f", bow="#ff8fb1"); MSK = "#f6d5b8"

def burst(x, y, s=1, c="#ffe14d"):
    pts = " ".join(f"{math.cos(a*math.pi/8)*(60 if a%2==0 else 30):.0f},{math.sin(a*math.pi/8)*(60 if a%2==0 else 30):.0f}" for a in range(16))
    return part("twinkle", f'<g transform="translate({x} {y}) scale({s})"><polygon points="{pts}" fill="{c}" {o4}/></g>')

def lines(x, y, rot=0, s=1):
    return part("twinkle", f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" stroke="{K}" stroke-width="7" stroke-linecap="round"><path d="M0 -40 V-70"/><path d="M28 -28 L50 -50"/><path d="M-28 -28 L-50 -50"/></g>')

def note(x, y, s=1, c="#7c4dff"):
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="16" ry="12" fill="{c}" {o4}/><path d="M14 -2 V-60 Q30 -50 34 -34" fill="none" stroke="{K}" stroke-width="6"/></g>'

def bubble(x, y, r):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#dff1ff" fill-opacity=".55" stroke="#4fa8e0" stroke-width="4"/><path d="M{x-r*.5} {y-r*.3} q{r*.2} -{r*.3} {r*.5} -{r*.4}" fill="none" stroke="#fff" stroke-width="4"/>'

def party():
    flags = "".join(f'<path d="M{x} 40 l30 0 l-15 40 Z" fill="{c}" {o4}/>' for x, c in zip(range(10, 600, 50), ["#ef4b3c", "#ffd23f", "#3fbf7f", "#2f9be1", "#ff8fb1", "#7c4dff"] * 3))
    return f'<rect width="600" height="600" fill="#fff0d9"/><path d="M0 40 H600" stroke="{K}" stroke-width="4"/>' + flags

pages = {}
pages["cover"] = svg("#e6e0ff", f'<rect width="600" height="600" fill="#e6e0ff"/>'
    + kid(ZOE, ZSK, "excited", 120, 330, .62) + kid(BEN, BSK, "happy", 300, 300, .7) + kid(MIA, MSK, "excited", 480, 330, .62)
    + part("drift", note(90, 120, 1.1) + note(300, 90, 1, "#ef4b3c") + note(500, 130, 1.2, "#3fbf7f")) + burst(220, 170, .6) + burst(410, 190, .5, "#ff8fb1"))
clap = arm("M-150 240 Q-140 330 -20 220", BEN["shirt"], -18, 216, BSK) + arm("M150 240 Q140 330 20 220", BEN["shirt"], 18, 216, BSK)
pages["p3"] = svg("#fff0d9", party() + kid(BEN, BSK, "happy", 300, 260, 1.0, arms=clap) + lines(300, 470, 0, 1.2) + burst(120, 220, .5, "#ff8fb1") + burst(480, 240, .5, "#3fbf7f"))
snap = arm("M150 240 Q240 150 200 40", ZOE["shirt"], 198, 34, ZSK) + arm("M-150 240 Q-240 150 -200 40", ZOE["shirt"], -198, 34, ZSK)
pages["p4"] = svg("#e9f6ff", f'<rect width="600" height="600" fill="#e9f6ff"/>' + cloud(110, 90, .8) + kid(ZOE, ZSK, "smile", 300, 330, .95, arms=snap)
    + stars([(510, 270, .9), (90, 270, .9)], "#ffd23f") + lines(490, 280, 30, .8) + lines(110, 280, -30, .8))
wand = arm("M150 240 Q230 200 230 120", MIA["shirt"], 230, 110, MSK) + f'<path d="M230 110 V0" stroke="#ff8fb1" stroke-width="10"/><circle cx="230" cy="-30" r="30" fill="none" stroke="#ff8fb1" stroke-width="10"/>'
pages["p5"] = svg("#e8fbe9", f'<rect width="600" height="600" fill="#e8fbe9"/>' + grass(500, "#9edc76") + kid(MIA, MSK, "excited", 260, 330, .95, arms=wand)
    + part("bob", bubble(470, 140, 40) + bubble(380, 80, 26) + bubble(540, 250, 24) + bubble(90, 120, 30)) + burst(200, 100, .55, "#7cc7ff"))
table = f'<rect x="20" y="430" width="560" height="60" rx="10" fill="#c98a4b" {O}/><rect x="60" y="490" width="30" height="120" fill="#a0683a" {O}/><rect x="510" y="490" width="30" height="120" fill="#a0683a" {O}/>'
tap = arm("M-150 240 Q-150 300 -110 330", BEN["shirt"], -110, 330, BSK) + arm("M150 240 Q150 300 110 330", BEN["shirt"], 110, 330, BSK)
pages["p6"] = svg("#fff7e0", f'<rect width="600" height="600" fill="#fff7e0"/>' + kid(BEN, BSK, "smile", 300, 160, .95, arms=tap) + table
    + "".join(f'<circle cx="{x}" cy="440" r="22" fill="{BSK}" {o4}/>' for x in (195, 405)) + lines(195, 420, 0, .6) + lines(405, 420, 0, .6)
    + f'<rect x="250" y="410" width="100" height="26" rx="6" fill="#fff" {o4}/>')
door = f'<rect x="360" y="60" width="220" height="560" rx="10" fill="#3f6fb5" {O}/><rect x="390" y="100" width="160" height="160" rx="8" fill="#5a8fd8" {o4}/><rect x="390" y="300" width="160" height="200" rx="8" fill="#5a8fd8" {o4}/><circle cx="390" cy="360" r="14" fill="#ffd23f" {o4}/>'
knock = arm("M150 240 Q260 200 300 120", ZOE["shirt"], 330, 110, ZSK)
pages["p7"] = svg("#fde8d6", f'<rect width="600" height="600" fill="#fde8d6"/><rect y="560" width="600" height="40" fill="#c98a4b"/>' + door
    + kid(ZOE, ZSK, "smile", 180, 300, .9, arms=knock) + burst(360, 200, .45, "#ffe14d") + lines(360, 200, 60, .8))
water = f'<path d="M-10 330 Q150 310 300 330 T610 330 V610 H-10 Z" fill="#4fa8e0" {O}/>'
slap = arm("M-150 240 Q-220 180 -230 70", MIA["shirt"], -230, 60, MSK) + arm("M150 240 Q220 180 230 70", MIA["shirt"], 230, 60, MSK)
pages["p8"] = svg("#e0f6ff", f'<rect width="600" height="600" fill="#e0f6ff"/><rect y="0" width="600" height="40" fill="#fff"/>'
    + kid(MIA, MSK, "excited", 300, 200, .9) + water
    + "".join(f'<ellipse cx="{x}" cy="334" rx="40" ry="14" fill="{MSK}" {o4}/>' for x in (120, 480))
    + part("bob", "".join(f'<path d="M{x} {y} q-12 20 0 28 q12 -8 0 -28 Z" fill="#bfe6ff" stroke="#2f7de1" stroke-width="3"/>' for x, y in ((90, 250), (140, 230), (110, 200), (450, 230), (500, 250), (480, 200))))
    + part("drift", '<path d="M60 420 q30 -10 60 0 M380 470 q30 -10 60 0 M200 520 q30 -10 60 0" fill="none" stroke="#fff" stroke-width="6"/>'))
pages["p9"] = svg("#cfe3f0", f'<rect width="600" height="600" fill="#cfe3f0"/>' + cloud(140, 90, 1, ) + cloud(450, 70, .8)
    + f'<ellipse cx="300" cy="560" rx="260" ry="40" fill="#7cc7ff" {O}/>'
    + fullkid(300, 560, .95, BEN, BSK, ("shirt", "pants", "shoes"), wave="both", colors={"shirt": "#ef4b3c", "pants": "#2f5fa8", "shoes": "#ffd23f"})
    + part("bob", "".join(f'<path d="M{x} {y} q-12 20 0 28 q12 -8 0 -28 Z" fill="#bfe6ff" stroke="#2f7de1" stroke-width="3"/>' for x, y in ((140, 500), (180, 470), (430, 480), (470, 505), (210, 520))))
    + lines(200, 540, -50, .9) + lines(400, 540, 50, .9))
drum = (f'<g transform="translate(300 520)"><ellipse cx="0" cy="-60" rx="70" ry="22" fill="#fff" {O}/><path d="M-70 -60 V30 Q0 60 70 30 V-60" fill="#ef4b3c" {O}/><path d="M-70 -30 L0 30 L70 -30" fill="none" stroke="#ffd23f" stroke-width="6"/>'
        + part("wag", f'<path d="M-30 -64 L-110 -150" stroke="{K}" stroke-width="16" stroke-linecap="round"/><path d="M-30 -64 L-110 -150" stroke="#e8c39a" stroke-width="8" stroke-linecap="round"/><circle cx="-30" cy="-64" r="10" fill="#ef4b3c" {o4}/>', "100% 100%")
        + part("wag", f'<path d="M30 -64 L110 -150" stroke="{K}" stroke-width="16" stroke-linecap="round"/><path d="M30 -64 L110 -150" stroke="#e8c39a" stroke-width="8" stroke-linecap="round"/><circle cx="30" cy="-64" r="10" fill="#ef4b3c" {o4}/>', "0% 100%") + '</g>')
pages["p10"] = svg("#fff3c9", f'<rect width="600" height="600" fill="#fff3c9"/><rect y="500" width="600" height="100" fill="#c98a4b" {O}/>'
    + fullkid(120, 570, .62, ZOE, ZSK, ("shirt", "pants", "shoes"), wave="both", colors={"shirt": "#2f9be1", "pants": "#ff8fb1", "shoes": "#ef4b3c"})
    + fullkid(480, 570, .62, MIA, MSK, ("shirt", "pants", "shoes"), wave=True, colors={"shirt": "#ffd23f", "pants": "#3fbf7f", "shoes": "#7c4dff"})
    + kid(BEN, BSK, "excited", 300, 300, .7) + drum
    + part("drift", note(150, 110) + note(300, 70, .9, "#ef4b3c") + note(460, 110, 1.1, "#3fbf7f")) + burst(300, 380, .4, "#ff8fb1"))

save("we-can-make-sounds", pages)
