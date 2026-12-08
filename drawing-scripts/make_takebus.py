"""Taking the Bus — new pictures for Picture books 3rd.
Lily (a new girl in a yellow top) and her mum take the city bus to school: walking to the stop,
waiting on the bench, seeing the bus coming, climbing the steps, tapping her bus card, riding by
the window, hopping off, and walking the rest of the way to school.
Moving parts: wheels spin, the bus bobs, eyes blink, the card reader twinkles, the city drifts past."""
import common, math
from b3lib import *
import kids as KD, make_family as MF, vehicles as V

LILY = KD.P(style="long", hair="#2b2118", shirt="#ffd23f")
LSK = "#c98a5a"
MUM = dict(MF.PEOPLE["mom"], shirt="#2fb5a8")
MSK = "#c98a5a"
old = borrow("make_school.py", ["building"])

def lily(x, y, s=.42, expr="happy", wave=False):
    return KD.fullkid(x, y, s, LILY, LSK, wear=("shirt", "pants", "shoes", "backpack"), expr=expr, wave=wave, colors=dict(shirt="#ffd23f", pants="#ff8fb1", shoes="#7c4dff", bag="#ef4b3c"))

def mum(x, y, s=.62, expr="smile"):
    return KD.fullkid(x, y, s, MUM, MSK, wear=("shirt", "pants", "shoes"), expr=expr, colors=dict(shirt="#2fb5a8", pants="#3b4a8f", shoes="#2b2b2b"))

def citybus(x, y, s=1, door_open=False, faces=()):
    win = "".join(f'<rect x="{wx}" y="-200" width="70" height="70" rx="8" fill="#cfeaff" {O}/>' for wx in (-220, -130, -40, 50))
    door = (f'<rect x="150" y="-200" width="70" height="180" fill="#3d4b5c" {O}/><path d="M160 -40 H210 M160 -70 H210" stroke="#ffd23f" stroke-width="6"/>' if door_open
            else f'<rect x="150" y="-200" width="70" height="180" rx="6" fill="#cfeaff" {O}/><path d="M185 -200 V-20" stroke="{K}" stroke-width="5"/>')
    fc = "".join(V.head(p, sk, -185 + i * 90, -158, .22) for i, (p, sk) in enumerate(faces))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-260 -230 H230 Q270 -230 270 -190 V-20 H-260 Z" fill="#2f9be1" {O}/>'
            + win + fc + door + f'<path d="M-260 -110 H150" stroke="#fff" stroke-width="12"/><rect x="230" y="-210" width="36" height="80" rx="6" fill="#cfeaff" {O4}/>'
            + f'<rect x="-120" y="-262" width="160" height="34" rx="6" fill="#2b2b2b" {O4}/><text x="-40" y="-236" text-anchor="middle" {FONT} font-size="26" fill="#ffd23f">SCHOOL</text>'
            + V.wheel(-170, -20, 38) + V.wheel(150, -20, 38) + '</g>')

def stop_sign(x, y):
    return f'<path d="M{x} {y} V{y-260}" stroke="{K}" stroke-width="10"/><rect x="{x-44}" y="{y-320}" width="88" height="70" rx="10" fill="#ef4b3c" {O}/><rect x="{x-26}" y="{y-306}" width="52" height="30" rx="6" fill="#fff"/><rect x="{x-20}" y="{y-300}" width="40" height="12" rx="3" fill="#2f9be1"/>'

def street(bg="#e8f7ff", y=460):
    return (f'<rect width="600" height="600" fill="{bg}"/>' + cloud(110, 80, .8) + cloud(480, 60, .7) + skyline(y - 30, seed=2, hs=.45)
            + f'<rect x="-10" y="{y-30}" width="620" height="40" fill="#d9d2c6" {O}/><rect x="-10" y="{y+10}" width="620" height="{610-y}" fill="#8a96a3" {O}/>')

def shelter(x, y):
    return (f'<rect x="{x-150}" y="{y-260}" width="300" height="24" rx="6" fill="#ef4b3c" {O}/><path d="M{x-140} {y} V{y-236} M{x+140} {y} V{y-236}" stroke="{K}" stroke-width="10"/>'
            f'<rect x="{x-130}" y="{y-230}" width="260" height="150" fill="#cfeaff" fill-opacity=".4" stroke="{K}" stroke-width="4"/>')

P = {}
# cover: the city bus stops, Lily waves from the stop
P["cover"] = svg("#e8f7ff", street() + citybus(250, 480, .75) + stop_sign(520, 470) + lily(470, 520, .38, "excited", True))

# p3 I walk to the bus stop: Lily and Mum on the footpath
P["p3"] = svg("#e8f7ff", street("#e8f7ff", 470) + stop_sign(520, 450) + mum(260, 560) + lily(150, 560) + lines(60, 400, 3, 180, 34))

# p4 I wait for the bus: on the bench in the shelter
bench = f'<rect x="150" y="420" width="300" height="30" rx="8" fill="#c98a4b" {O}/><rect x="150" y="460" width="300" height="20" rx="6" fill="#c98a4b" {O}/><path d="M180 480 V540 M420 480 V540" stroke="{K}" stroke-width="10"/>'
P["p4"] = svg("#fff6e0", street("#fff6e0", 480) + shelter(300, 480)
    + KD.kid(MUM, MSK, "smile", 370, 330, .45) + KD.kid(LILY, LSK, "lookup", 230, 360, .4) + bench + clockface(520, 120, 40, 8, 0))

# p5 I see the bus come: it is coming down the street, Lily points
P["p5"] = svg("#e8f7ff", f'<rect width="600" height="600" fill="#e8f7ff"/>' + cloud(110, 80, .8)
    + f'<path d="M300 300 L-10 610 H610 Z" fill="#8a96a3" {O}/><path d="M300 300 V610" stroke="#fff" stroke-width="10" stroke-dasharray="30 30"/>'
    + f'<path d="M-10 300 H610" stroke="{K}" stroke-width="5"/>' + part("bob", citybus(300, 360, .28), "50% 100%")
    + lily(110, 590, .5, "excited", True) + stop_sign(520, 590))

# p6 I get on the bus: up the steps at the open door
P["p6"] = svg("#e8f7ff", street("#e8f7ff", 480) + citybus(220, 500, 1.0, True) + mum(520, 600, .55) + lily(390, 520, .36))

# p7 I pay for the bus ride: tapping her card on the reader
reader = (f'<rect x="360" y="200" width="140" height="300" rx="16" fill="#3d4b5c" {O}/><rect x="380" y="230" width="100" height="70" rx="8" fill="#5bbf4a" {O4}/>'
          + part("twinkle", f'<path d="M430 250 l10 14 l20 -24" fill="none" stroke="#fff" stroke-width="8"/>'))
card = part("bob", f'<rect x="300" y="320" width="90" height="56" rx="8" fill="#ffd23f" {O}/><path d="M310 340 H370" stroke="{K}" stroke-width="5"/>', "50% 50%")
P["p7"] = svg("#e6ebf0", f'<rect width="600" height="600" fill="#e6ebf0"/><rect x="-10" y="40" width="620" height="140" fill="#cfeaff" {O}/><path d="M200 40 V180 M400 40 V180" stroke="{K}" stroke-width="8"/>'
    + f'<rect x="-10" y="500" width="620" height="110" fill="#3d4b5c" {O}/>' + reader
    + KD.kid(LILY, LSK, "smile", 180, 330, .62, arms=KD.arm("M150 230 Q220 160 220 40", LILY["shirt"], 220, 30, LSK)) + card)

# p8 I ride on the bus: by the window, the city rolling past
P["p8"] = svg("#e6ebf0", f'<rect width="600" height="600" fill="#e6ebf0"/>' + f'<rect x="40" y="60" width="520" height="280" rx="20" fill="#cfeaff" {O}/>'
    + f'<g clip-path="url(#win)">' + part("drift", skyline(340, seed=5, hs=.5) + cloud(200, 120, .8)) + '</g>'
    + f'<rect x="40" y="60" width="520" height="280" rx="20" fill="none" {O}/>'
    + KD.kid(MUM, MSK, "smile", 420, 380, .55) + KD.kid(LILY, LSK, "happy", 230, 400, .5)
    + f'<rect x="60" y="470" width="480" height="140" rx="30" fill="#ef4b3c" {O}/>',
    '<clipPath id="win"><rect x="40" y="60" width="520" height="280" rx="20"/></clipPath>')

# p9 I get off the bus: a jump off the last step
P["p9"] = svg("#e8f7ff", street("#e8f7ff", 480) + citybus(160, 500, 1.0, True) + part("bob", lily(430, 480, .38, "excited", "both"), "50% 100%") + mum(540, 600, .5))

# p10 I walk the rest of the way to school
P["p10"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + cloud(110, 80, .8)
    + old["building"](120, 420, 400, 240) + f'<rect x="-10" y="420" width="620" height="190" fill="#9edc76" {O}/>'
    + f'<path d="M240 420 L120 610 H480 L360 420 Z" fill="#d9d2c6" {O}/>' + mum(330, 590, .45) + lily(250, 600, .32))

save("taking-the-bus", P)
