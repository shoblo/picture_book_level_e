"""My Room — new pictures for Picture books 2nd.
A boy's room in blue and green: a rocket-quilt bed, a desk with a globe, a fish in a square tank,
a bookshelf, a toy chest, sneakers and clothes on a rail. Each page shows one thing big.
Moving parts: the fish swims (drift), bubbles bob, the robot and rocket wiggle, eyes blink."""
import common, math
from pb2 import K, svg, save, part, stars, cloud

O = f'stroke="{K}" stroke-width="6"'
o4 = f'stroke="{K}" stroke-width="4"'

def bed(x, y, s=1):
    rockets = "".join(f'<g transform="translate({rx} {ry}) rotate(-30)"><path d="M0 -22 Q10 -8 9 12 H-9 Q-10 -8 0 -22 Z" fill="#ef4b3c" {o4}/><circle cy="-4" r="4.5" fill="#cfeaff"/></g>'
                      for rx, ry in ((-60, -135), (0, -105), (60, -140), (120, -100), (160, -135), (30, -80)))
    stars_ = "".join(f'<circle cx="{sx}" cy="{sy}" r="4" fill="#ffd23f"/>' for sx, sy in ((-30, -150), (90, -120), (140, -85), (-70, -95)))
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-230 0 V-230 Q-230 -270 -200 -270 Q-170 -270 -170 -230 V0 Z" fill="#2f9be1" {O}/>'
            f'<path d="M180 0 V-170 Q180 -195 200 -195 Q220 -195 220 -170 V0 Z" fill="#2f9be1" {O}/>'
            f'<rect x="-175" y="-70" width="360" height="40" fill="#a0683a" {O}/><rect x="-160" y="-30" width="24" height="30" fill="#a0683a" {O}/><rect x="146" y="-30" width="24" height="30" fill="#a0683a" {O}/>'
            f'<rect x="-175" y="-120" width="360" height="50" rx="10" fill="#fff" {O}/>'
            f'<ellipse cx="-120" cy="-140" rx="50" ry="26" fill="#ffe680" {O}/>'
            f'<path d="M-80 -170 H170 Q192 -170 192 -148 V-40 Q192 -24 176 -24 H-70 Q-86 -24 -86 -40 V-160 Q-86 -170 -80 -170 Z" fill="#3f6fd8" {O}/>'
            + stars_ + rockets + '</g>')

def desk(x, y, s=1):
    globe = (f'<path d="M110 -150 V-110" stroke="{K}" stroke-width="10"/><ellipse cx="110" cy="-104" rx="40" ry="10" fill="#a0683a" {o4}/>'
             + part("spin", f'<circle cx="110" cy="-200" r="50" fill="#5ac8f5" {O}/><path d="M80 -230 q20 10 10 30 q-20 10 -10 30 M120 -240 q30 20 10 50" fill="#3fbf7f" {o4}/>', "50% 50%"))
    lamp = f'<path d="M-120 -150 L-90 -260 L-40 -230" fill="none" stroke="{K}" stroke-width="10"/><path d="M-60 -250 L0 -210 L-30 -180 Z" fill="#ffd23f" {O}/><ellipse cx="-120" cy="-150" rx="34" ry="10" fill="#555" {o4}/>'
    return (f'<g transform="translate({x} {y}) scale({s})">' + lamp + globe
            + f'<rect x="-200" y="-150" width="400" height="34" rx="8" fill="#3fbf7f" {O}/>'
            f'<rect x="-190" y="-116" width="30" height="116" fill="#2e8b57" {O}/><rect x="160" y="-116" width="30" height="116" fill="#2e8b57" {O}/>'
            f'<rect x="40" y="-116" width="120" height="80" fill="#3fbf7f" {O}/><circle cx="100" cy="-76" r="8" fill="#ffd23f" {o4}/>'
            f'<rect x="-40" y="-176" width="70" height="26" rx="4" fill="#fff" {o4}/></g>')

def tank(x, y, s=1):
    fish = part("drift", f'<g transform="translate(0 -120)"><path d="M-60 0 L-90 -24 V24 Z" fill="#ff7a1a" {o4}/><ellipse cx="0" cy="0" rx="62" ry="38" fill="#ff9f1c" {O}/>'
                f'<path d="M-10 -36 Q10 -56 30 -34" fill="#ff7a1a" {o4}/><path d="M-20 -30 V30 M0 -36 V36" stroke="#ffd23f" stroke-width="6"/>'
                + part("blink", f'<circle cx="34" cy="-8" r="9" fill="#fff" {o4}/><circle cx="36" cy="-8" r="4" fill="{K}"/>') + '</g>')
    weed = part("wag", f'<path d="M-130 -10 Q-150 -80 -120 -150 M-110 -10 Q-90 -70 -110 -130" fill="none" stroke="#3fbf7f" stroke-width="10"/>', "50% 100%")
    bub = part("bob", "".join(f'<circle cx="{bx}" cy="{by}" r="{r}" fill="none" stroke="#fff" stroke-width="4"/>' for bx, by, r in ((60, -190, 9), (80, -230, 6), (70, -260, 5))))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-200" y="-300" width="400" height="300" rx="14" fill="#7fd3f5" {O}/>'
            f'<rect x="-200" y="-300" width="400" height="40" fill="#bfeaff" opacity=".7"/>'
            + weed + fish + bub + f'<path d="M-196 -30 Q0 -70 196 -30 V-6 H-196 Z" fill="#e0c08a" {o4}/>'
            + "".join(f'<circle cx="{px}" cy="-24" r="8" fill="{c}"/>' for px, c in ((-60, "#ff8fb1"), (20, "#fff"), (100, "#b892ff")))
            + f'<rect x="-210" y="0" width="420" height="30" rx="6" fill="#a0683a" {O}/></g>')

def books(x, y, s=1):
    cols = ["#ef4b3c", "#2f9be1", "#ffd23f", "#3fbf7f", "#b892ff", "#ff9f1c", "#ff8fb1"]
    row = lambda yy: "".join(f'<rect x="{-170+i*48}" y="{yy-110+(i%3)*10}" width="40" height="{110-(i%3)*10}" rx="4" fill="{c}" {o4}/><path d="M{-160+i*48} {yy-80} h20" stroke="#fff" stroke-width="4"/>' for i, c in enumerate(cols))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-200" y="-300" width="400" height="300" rx="10" fill="#c98a4b" {O}/>'
            f'<rect x="-186" y="-286" width="372" height="130" fill="#e6b77a"/><rect x="-186" y="-146" width="372" height="132" fill="#e6b77a"/>'
            + row(-156) + row(-14) + f'<path d="M-200 -150 H200" stroke="{K}" stroke-width="6"/></g>')

def toychest(x, y, s=1):
    robot = part("tilt", f'<rect x="-120" y="-250" width="80" height="80" rx="10" fill="#c9d1d9" {O}/><path d="M-80 -250 V-280" stroke="{K}" stroke-width="5"/><circle cx="-80" cy="-284" r="8" fill="#ef4b3c" {o4}/>'
                 + part("blink", f'<circle cx="-100" cy="-214" r="9" fill="#2f9be1" {o4}/><circle cx="-60" cy="-214" r="9" fill="#2f9be1" {o4}/>') + f'<rect x="-100" y="-192" width="40" height="8" rx="4" fill="{K}"/>', "50% 100%")
    ball = f'<circle cx="20" cy="-200" r="50" fill="#ffd23f" {O}/><path d="M-30 -200 Q20 -170 70 -200 M20 -250 Q-4 -200 20 -150" fill="none" stroke="#ef4b3c" stroke-width="8"/>'
    blocks = "".join(f'<rect x="{bx}" y="{by}" width="54" height="54" rx="6" fill="{c}" {O}/>' for bx, by, c in ((80, -230, "#3fbf7f"), (100, -290, "#ef4b3c")))
    return (f'<g transform="translate({x} {y}) scale({s})">' + robot + ball + blocks
            + f'<rect x="-200" y="-170" width="400" height="170" rx="16" fill="#2fb5a8" {O}/><rect x="-200" y="-170" width="400" height="40" rx="12" fill="#3fd1c2" {O}/>'
            + "".join(f'<circle cx="{sx}" cy="-60" r="18" fill="#ffd23f" {O}/>' for sx in (-120, 0, 120)) + '</g>')

def sneaker(x, y, s=1, c="#3fbf7f"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-120 0 V-80 Q-110 -130 -50 -130 Q-10 -130 0 -100 L60 -70 Q130 -60 130 -10 V0 Z" fill="{c}" {O}/>'
            f'<path d="M-124 0 H134 V16 H-124 Z" fill="#fff" {O}/><path d="M-60 -110 l20 30 M-40 -116 l20 30 M-20 -110 l20 30" stroke="#fff" stroke-width="6"/>'
            f'<circle cx="-100" cy="-60" r="14" fill="#ffd23f" {o4}/></g>')

def clothes(x, y, s=1):
    hanger = lambda hx: f'<path d="M{hx} -260 q0 -20 14 -20 q14 0 14 14 L{hx} -246 L{hx-60} -210 H{hx+60} Z" fill="none" stroke="{K}" stroke-width="5"/>'
    tee = f'<path d="M-200 -210 L-160 -226 Q-140 -206 -120 -226 L-80 -210 L-66 -170 L-90 -160 V-40 H-190 V-160 L-214 -170 Z" fill="#ffd23f" {O}/><circle cx="-140" cy="-130" r="20" fill="#ef4b3c"/>'
    jeans = f'<path d="M-30 -210 H50 L58 -20 H24 L10 -140 L-6 -20 H-38 Z" fill="#3f6fb5" {O}/><path d="M-30 -196 H50" stroke="#2b4a8a" stroke-width="5"/>'
    dress = f'<path d="M110 -212 Q140 -196 170 -212 L180 -170 L210 -30 H70 L100 -170 Z" fill="#ff8fb1" {O}/><path d="M90 -110 H190" stroke="#fff" stroke-width="8"/>'
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-260 -280 H260" stroke="{K}" stroke-width="16"/><path d="M-260 -280 H260" stroke="#c9d1d9" stroke-width="8"/>'
            + hanger(-140) + hanger(10) + hanger(140) + part("wag", tee, "50% 0%") + part("wag", jeans, "50% 0%") + part("wag", dress, "50% 0%") + '</g>')

def wall(c="#dff1f7", floor="#d9b383"):
    return (f'<rect width="600" height="600" fill="{c}"/><rect x="-10" y="470" width="620" height="140" fill="{floor}" stroke="{K}" stroke-width="6"/>'
            + "".join(f'<path d="M{x} 470 L{x-40} 610" stroke="#c49a66" stroke-width="5"/>' for x in range(60, 640, 90)))

pages = {}
def window(x):
    return f'<rect x="{x}" y="60" width="170" height="140" rx="10" fill="#bfe6ff" {O}/>' + cloud(x + 60, 110, .5) + f'<path d="M{x+85} 60 V200 M{x} 130 H{x+170}" stroke="{K}" stroke-width="6"/>'
win = window(380)
pages["cover"] = svg("#dff1f7", wall() + win + stars([(80, 80, 1), (220, 60, .8), (300, 120, .7)], "#ffd23f") + bed(280, 470, 1.05))
pages["p3"] = svg("#e6f7ef", wall("#e6f7ef") + win + books(120, 300, .4) + bed(200, 530, .7) + desk(470, 470, .55) + toychest(480, 570, .35) + sneaker(320, 580, .3))
pages["p4"] = svg("#dff1f7", wall() + bed(290, 500, 1.15))
pages["p5"] = svg("#fff3e0", wall("#fff3e0") + window(60) + desk(300, 520, 1.15))
pages["p6"] = svg("#e9f6ff", wall("#e9f6ff", "#c9a77a") + f'<rect x="80" y="470" width="440" height="20" fill="#a0683a"/>' + tank(300, 440, 1.2))
pages["p7"] = svg("#f3ecff", wall("#f3ecff") + books(300, 520, 1.2))
pages["p8"] = svg("#fff6dc", wall("#fff6dc") + toychest(300, 520, 1.15))
pages["p9"] = svg("#e8f7e0", wall("#e8f7e0") + sneaker(190, 500, 1.15) + sneaker(410, 530, 1.15, "#2fb5a8"))
pages["p10"] = svg("#fdf0ff", wall("#fdf0ff") + clothes(300, 480, 1.05))

save("my-room", pages)
