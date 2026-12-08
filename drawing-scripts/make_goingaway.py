"""Going Away — new pictures for Picture books 4th.
Sam, Mia and Leo try every way to go away: the family car (vehicles.familycar), a little sailboat, a plane,
two bikes, a hot-air balloon, a train, a rocket, and finally their own two feet.
Moving parts: wheels spin, eyes blink, sails and flags wag, the balloon and boat bob, rocket flames and stars twinkle,
clouds and speed lines drift."""
from b4lib import *
import vehicles as V

def pk(who): p, sk, _ = ROSTER[who]; return p, sk
FACES = [pk("sam"), pk("mia"), pk("leo")]

def road(sky="#cfeeff", y=470):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + cloud(110, 80, .8) + cloud(470, 60, .7) + hills(380)
            + f'<rect y="{y}" width="600" height="{600-y}" fill="#7a8794"/><path d="M0 {y} H600" stroke="{K}" stroke-width="6"/>'
            + part("drift", "".join(f'<rect x="{x}" y="{y+56}" width="60" height="12" rx="6" fill="#fff"/>' for x in range(20, 640, 130))))

def sailboat(x, y, s=1, crew=""):
    hull = f'<path d="M-200 -60 H200 Q170 20 120 20 H-130 Q-180 20 -200 -60 Z" fill="#ff9f1c" {O}/><path d="M-196 -40 H196" stroke="#fff" stroke-width="10"/>'
    sail = part("tilt", f'<path d="M10 -360 L10 -90 L180 -90 Z" fill="#fff" {O}/><path d="M-10 -340 L-10 -100 L-150 -100 Z" fill="#ef4b3c" {O}/>', "50% 100%")
    flag = part("wag", f'<path d="M0 -380 L40 -366 L0 -352 Z" fill="#2f9be1" {O4}/>', "0% 50%")
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -380 V-60" stroke="{K}" stroke-width="14"/>' + sail + flag
            + f'</g>' + crew + f'<g transform="translate({x} {y}) scale({s})">{hull}</g>')

def hotair(x, y, s=1, crew=""):
    cols = ("#ef4b3c", "#ffd23f", "#2f9be1", "#3fbf7f", "#ffd23f", "#ef4b3c")
    gores = "".join(f'<path d="M0 -320 Q{-170+i*68} -300 {-150+i*60} -150 Q{-110+i*44} -40 {-40+i*16} 20 L{-24+i*16} 20 Q{-90+i*44+14} -40 {-90+i*60} -150 Q{-110+i*68} -300 0 -320 Z" fill="{cols[i]}"/>' for i in range(6))
    env = (f'<path d="M0 -330 Q-190 -330 -180 -160 Q-170 -60 -50 20 H50 Q170 -60 180 -160 Q190 -330 0 -330 Z" fill="#ef4b3c" {O}/>'
           + f'<path d="M0 -330 Q-90 -300 -80 -160 Q-70 -60 -25 20 H25 Q70 -60 80 -160 Q90 -300 0 -330 Z" fill="#ffd23f" {O4}/>'
           + f'<path d="M0 -330 V20" stroke="{K}" stroke-width="4"/>')
    ropes = f'<path d="M-50 20 L-60 110 M50 20 L60 110" stroke="{K}" stroke-width="5"/>'
    basket = f'<path d="M-80 110 H80 L66 200 H-66 Z" fill="#c98a4b" {O}/><path d="M-76 140 H76 M-72 170 H72" stroke="#8a5a33" stroke-width="5"/>'
    return part("bob", f'<g transform="translate({x} {y}) scale({s})">{env}{ropes}</g>' + crew + f'<g transform="translate({x} {y}) scale({s})">{basket}</g>', "50% 50%")

def rocket(x, y, s=1, windows=()):
    w = "".join(f'<circle cx="{x}" cy="{y+wy*s:.0f}" r="{44*s:.0f}" fill="#cfeaff" {O}/>' + in_circle(bust(who, x, y + wy * s + 8 * s, .36 * s, "excited"), x, y + wy * s, 40 * s, f"rw{i}")
                + f'<circle cx="{x}" cy="{y+wy*s:.0f}" r="{44*s:.0f}" fill="none" stroke="#9aa3ad" stroke-width="{10*s:.0f}"/>' for i, (who, wy) in enumerate(windows))
    flames = part("twinkle", f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 150 Q-40 260 0 320 Q40 260 60 150 Z" fill="#ff9f1c" {O4}/><path d="M-30 150 Q-20 220 0 260 Q20 220 30 150 Z" fill="#ffd23f"/></g>', "50% 0%")
    body = (f'<g transform="translate({x} {y}) scale({s})"><path d="M-80 60 L-160 170 L-80 150 Z M80 60 L160 170 L80 150 Z" fill="#ef4b3c" {O}/>'
            f'<path d="M0 -330 Q100 -230 90 0 V150 H-90 V0 Q-100 -230 0 -330 Z" fill="#f2f4f7" {O}/><path d="M0 -330 Q60 -270 72 -210 H-72 Q-60 -270 0 -330 Z" fill="#ef4b3c" {O}/>'
            f'<rect x="-90" y="120" width="180" height="30" fill="#9aa3ad" {O4}/></g>')
    return flames + body + w

P = {}
# cover: three friends with suitcases under a signpost pointing every way
sign = (f'<rect x="290" y="150" width="20" height="330" fill="#a0683a" {O}/>'
        + part("wag", f'<path d="M300 170 H440 L470 195 L440 220 H300 Z" fill="#ffd23f" {O}/>' + text(380, 207, "GO", 30), "0% 50%")
        + f'<path d="M300 250 H160 L130 275 L160 300 H300 Z" fill="#3fbf7f" {O}/>' + text(220, 287, "GO", 30))
case = lambda x, c: f'<rect x="{x-40}" y="500" width="80" height="70" rx="10" fill="{c}" {O}/><path d="M{x-16} 500 v-14 h32 v14" fill="none" stroke="{K}" stroke-width="6"/>'
P["cover"] = svg("#cfeeff", yard("#cfeeff", 470) + sign + kid("sam", 110, 580, .44, wave=True) + kid("mia", 470, 580, .44, "excited") + kid("leo", 270, 590, .4)
    + case(175, "#ef4b3c") + case(530, "#2f9be1"))

# p3 We can get in a car. We can drive away.
P["p3"] = svg("#cfeeff", road() + V.familycar(300, 520, .9, "#ef4b3c", [(p, sk, .36) for p, sk in FACES])
    + part("drift", f'<path d="M30 430 h50 M10 460 h60" stroke="{K}" stroke-width="6"/>'))

# p4 We can get in a boat. We can sail away.
crew = bust("sam", 210, 380, .3, "happy") + bust("mia", 300, 372, .3, "excited") + bust("leo", 390, 380, .3, "happy")
P["p4"] = svg("#cfeeff", f'<rect width="600" height="600" fill="#cfeeff"/>' + sun(510, 80, 36) + cloud(120, 90, .8)
    + part("bob", sailboat(300, 480, .9, cut_below(crew, 470, "crew"))) + waves(500))

# p5 We can get on a plane. We can fly away.
P["p5"] = svg("#bfe6ff", f'<rect width="600" height="600" fill="#bfe6ff"/>' + part("drift", cloud(120, 470, 1.1) + cloud(480, 520, .9) + cloud(500, 120, .7))
    + part("bob", V.plane(300, 290, 1.0, "#ffffff", "#ef4b3c", faces=FACES)))

# p6 We can get on a bike. We can pedal away.
P["p6"] = svg("#e6f7e0", yard("#e6f7e0", 450) + f'<path d="M-10 520 Q300 490 610 520 V600 H-10 Z" fill="#f2d79a" {O4}/>'
    + V.bike(170, 540, .75, "#2f9be1", (FACES[1][0], FACES[1][1], "#ff5fa2")) + V.bike(430, 560, .75, "#ef4b3c", (FACES[2][0], FACES[2][1], "#ef4b3c")))

# p7 We can get in a balloon. We can float away.
crew = bust("sam", 250, 430, .26, "excited") + bust("mia", 300, 424, .26, "happy") + bust("leo", 350, 430, .26, "happy")
P["p7"] = svg("#ffe9d6", f'<rect width="600" height="600" fill="#ffe9d6"/>' + part("drift", cloud(90, 380, .9) + cloud(510, 450, .8) + cloud(480, 120, .6))
    + hills(560, "#9bd47a", "#7cc05a") + hotair(300, 360, 1.0, cut_below(crew, 470, "bcrew")))

# p8 We can get on a train. We can chug away.
P["p8"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + hills(400) + f'<rect y="510" width="600" height="20" fill="#8a5a33"/>'
    + "".join(f'<rect x="{x}" y="500" width="14" height="40" fill="#a0683a"/>' for x in range(0, 600, 40)) + part("drift", cloud(470, 120, .8))
    + V.train(420, 510, .72, "#2f9be1", 2, faces=FACES))

# p9 We can get in a rocket. We can zoom away.
P["p9"] = svg("#20264a", f'<rect width="600" height="600" fill="#20264a"/>' + stars([(70, 90, 1), (520, 80, .8), (110, 380, .7), (500, 420, 1), (300, 40, .6), (80, 520, .6)])
    + f'<circle cx="500" cy="200" r="50" fill="#ffd23f" {O}/><circle cx="485" cy="190" r="10" fill="#f0b81a"/>'
    + rocket(270, 330, .85, [("mia", -150), ("sam", -40)]))

# p10 We can put on our shoes. We can run away.
P["p10"] = svg("#e6f7e0", yard("#e6f7e0", 430) + f'<path d="M-10 500 Q300 470 610 500 V600 H-10 Z" fill="#f2d79a" {O4}/>'
    + runkid("leo", 120, 470, .45) + runkid("mia", 280, 460, .45) + runkid("sam", 440, 470, .45)
    + part("drift", f'<path d="M20 400 h40 M10 430 h50" stroke="{K}" stroke-width="6"/>'))

save("going-away", P)
