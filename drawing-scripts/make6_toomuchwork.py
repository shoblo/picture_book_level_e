"""Too Much Work! — new pictures for Picture books 6th.
Tiger is a ginger house cat who decides to be a hunter. He puts on a little green hunting hat, fluffs up,
makes his eyes big and his body small, creeps through the garden with his tail flat, and stares at the
stripes of a yellow tiger-swallowtail butterfly ... JUMP! The butterfly flutters away, the hat flies off,
and Tiger curls up for a nap in the sun instead.
Moving parts: eyes blink, the butterfly flutters, the tail wags, sound words bob, zzz drift."""
from b6lib import *

C, BELLY, DARK = "#ffa94d", "#fff1de", "#e07a1f"
HAT = "#4f8a3a"

def hat(hx, hy, rot=0):
    return (f'<g transform="translate({hx} {hy}) rotate({rot})"><ellipse cx="0" cy="-30" rx="62" ry="14" fill="{HAT}" {O}/>'
            f'<path d="M-36 -34 Q-34 -84 0 -86 Q34 -84 36 -34 Z" fill="{HAT}" {O}/><path d="M-35 -46 Q0 -40 35 -46" stroke="#ffd23f" stroke-width="10"/>'
            f'<path d="M22 -60 q24 -30 36 -14 q-14 4 -30 22" fill="#ef4b3c" {O4}/></g>')

def tabby(x, y, s=1, pose="walk", tail="up", eyes="dot", wear_hat=False, fluff=False, flip=False):
    """Tiger the ginger cat, side view facing right, feet at y.
    pose: walk | crouch (low, front down) | flat (whole body pressed to the ground).  tail: up | flat.
    eyes: dot | big.  fluff: spiky fur along the back."""
    f = -1 if flip else 1
    by = {"walk": -100, "crouch": -74, "flat": -46}[pose]
    ry = {"walk": 46, "crouch": 40, "flat": 30}[pose]
    hy, hx = {"walk": (-150, 112), "crouch": (-96, 124), "flat": (-60, 128)}[pose]
    lh = {"walk": 80, "crouch": 56, "flat": 30}[pose]
    def leg(lx, cls):
        return part(cls, f'<rect x="{lx - 12}" y="{-lh}" width="24" height="{lh}" rx="11" fill="{C}" {O}/><ellipse cx="{lx + 6}" cy="-4" rx="17" ry="9" fill="{C}" {O4}/>', "50% 0%")
    g = [shadow(0, 2, 100)]
    if tail == "up":
        d = f"M-80 {by} Q-150 {by - 10} -140 {by - 110}"
    else:
        d = f"M-86 {by + 10} Q-160 {by + 20} -230 {by + 30}"
    g.append(part("wag" if tail == "up" else "drift", f'<path d="{d}" fill="none" stroke="{K}" stroke-width="28" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{C}" stroke-width="16" stroke-linecap="round"/>', "100% 100%"))
    g.append(leg(-50, "wag") + leg(60, "tilt"))
    if fluff:
        g.append(f'<path d="M-96 {by - 10} l-10 -26 l18 10 l0 -30 l16 22 l8 -30 l12 28 l14 -28 l8 30 l16 -24 l2 30 l18 -18 l-6 28 l20 -10 l-10 24 Z" fill="{C}" {O4}/>')
    g.append(f'<ellipse cx="0" cy="{by}" rx="100" ry="{ry}" fill="{C}" {O}/><ellipse cx="10" cy="{by + ry * .4}" rx="66" ry="{ry * .42}" fill="{BELLY}"/>'
             f'<path d="M-40 {by - ry + 4} q10 20 0 36 M-10 {by - ry} q10 20 0 36 M20 {by - ry + 2} q10 20 0 34" fill="none" stroke="{DARK}" stroke-width="7"/>')
    g.append(leg(-30, "tilt") + leg(80, "wag"))
    er = 7 if eyes == "dot" else 15
    eye = "".join(f'<circle cx="{ex}" cy="{hy - 10}" r="{er}" fill="#fff" {O4}/><circle cx="{ex + 3}" cy="{hy - 10}" r="{er * .55:.0f}" fill="{K}"/>' for ex in (hx - 6, hx + 30)) if eyes == "big" else \
        f'<circle cx="{hx - 4}" cy="{hy - 10}" r="7" fill="{K}"/><circle cx="{hx + 30}" cy="{hy - 10}" r="7" fill="{K}"/>'
    head = (f'<path d="M{hx - 40} {hy - 30} L{hx - 36} {hy - 84} L{hx - 4} {hy - 50} Z M{hx + 40} {hy - 30} L{hx + 36} {hy - 84} L{hx + 4} {hy - 50} Z" fill="{C}" {O4}/>'
            f'<circle cx="{hx}" cy="{hy}" r="50" fill="{C}" {O}/><ellipse cx="{hx + 14}" cy="{hy + 16}" rx="26" ry="18" fill="{BELLY}"/>'
            f'<path d="M{hx - 20} {hy - 46} l6 14 M{hx} {hy - 50} v14 M{hx + 20} {hy - 46} l-6 14" stroke="{DARK}" stroke-width="5"/>'
            + part("blink", eye)
            + f'<path d="M{hx + 10} {hy + 8} h12 l-6 7 Z" fill="#ff7a9a"/><path d="M{hx + 16} {hy + 15} q-8 10 -16 4 M{hx + 16} {hy + 15} q8 10 16 4" fill="none" stroke="{K}" stroke-width="3"/>'
            f'<path d="M{hx + 34} {hy + 10} h34 M{hx + 34} {hy + 18} l30 8 M{hx - 6} {hy + 10} h-30" stroke="{K}" stroke-width="2.5"/>'
            + (hat(hx, hy - 40) if wear_hat else ""))
    g.append(f'<path d="M60 {by - 20} Q{hx - 30} {hy + 10} {hx} {hy + 20}" stroke="{K}" stroke-width="60"/><path d="M60 {by - 20} Q{hx - 30} {hy + 10} {hx} {hy + 20}" stroke="{C}" stroke-width="48"/>')
    g.append(part("tilt", head, "50% 100%"))
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">' + "".join(g) + '</g>'

def swallowtail(x, y, s=1, rot=0):
    wing = lambda sx: (f'<path d="M0 0 Q{sx * 70} -80 {sx * 90} -30 Q{sx * 60} 0 0 0 Z" fill="#ffd23f" {O4}/>'
                       f'<path d="M0 6 Q{sx * 60} 20 {sx * 50} 60 Q{sx * 40} 80 {sx * 30} 96 Q{sx * 20} 50 0 6 Z" fill="#ffd23f" {O4}/>'
                       f'<path d="M{sx * 24} -40 L{sx * 30} -10 M{sx * 48} -58 L{sx * 52} -18 M{sx * 70} -56 L{sx * 70} -26" stroke="{K}" stroke-width="7"/>'
                       f'<path d="M{sx * 58} -36 Q{sx * 84} -36 {sx * 88} -30 M{sx * 44} 44 L{sx * 26} 24" stroke="{K}" stroke-width="7"/><circle cx="{sx * 36}" cy="70" r="6" fill="#2f9be1"/>')
    return part("flutter", f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{wing(-1)}{wing(1)}<ellipse cx="0" cy="10" rx="7" ry="34" fill="{K}"/>'
                f'<path d="M-2 -20 q-10 -24 -20 -28 M2 -20 q10 -24 20 -28" fill="none" stroke="{K}" stroke-width="3"/></g>')

def garden(sky="#dff3ff", gy=430):
    return yard(sky, gy) + bush(70, gy + 20, 1.1) + bush(540, gy + 10, .9, "#5bbf4a")

def door_room(wall="#ffe7c2", fy=470):
    return (f'<rect width="600" height="600" fill="{wall}"/><rect y="{fy}" width="600" height="{600 - fy}" fill="#c9cfd6"/><path d="M0 {fy} H600" stroke="{K}" stroke-width="6"/>'
            f'<rect x="60" y="90" width="200" height="380" fill="#dff3ff" {O}/><rect x="60" y="330" width="200" height="140" fill="#8bd46a"/>'
            f'<rect x="60" y="90" width="200" height="380" fill="none" stroke="{K}" stroke-width="10"/>')

P = {}
# cover: Tiger in his hunting hat, eyes big, a striped butterfly just above his nose
P["cover"] = svg("#e6f7d8", garden("#e6f7d8") + tabby(260, 540, 1.3, "crouch", eyes="big", wear_hat=True) + swallowtail(480, 120, .8, 15))

# p3 today Tiger is a hunter: he sets off through the open garden door
P["p3"] = svg("#ffe7c2", door_room() + potplant(545, 470, 1.0) + tabby(300, 560, 1.15) + swallowtail(160, 200, .5))

# p4 he puts on his hunting hat and fluffs up his coat
P["p4"] = svg("#e8f0ff", door_room("#e8f0ff") + tabby(320, 560, 1.25, wear_hat=True, fluff=True)
    + part("bob", f'<path d="M150 300 l-30 -20 M150 340 h-36 M160 380 l-30 20" stroke="{K}" stroke-width="6" stroke-linecap="round"/>'))

# p5 he makes his eyes big and his body small
P["p5"] = svg("#e6f7d8", garden() + tabby(280, 540, 1.0, "crouch", eyes="big", wear_hat=True) + swallowtail(500, 160, .55, 10))

# p6 he makes his paws creep and his tail lay flat through the long grass
P["p6"] = svg("#dff3ff", garden() + tabby(360, 560, 1.15, "flat", tail="flat", wear_hat=True)
    + "".join(f'<path d="M{x} 560 q6 -50 -6 -90 M{x + 14} 560 q-4 -40 10 -70" fill="none" stroke="#3f9f3a" stroke-width="7"/>' for x in (60, 150, 480, 560))
    + "".join(f'<ellipse cx="{x}" cy="582" rx="12" ry="6" fill="{DARK}" opacity=".5"/>' for x in (120, 170, 220)))

# p7 his eyes see stripes — his eyes see a tiger! A close-up: two huge eyes and the striped butterfly on a flower
EYES = "".join(f'<circle cx="{x}" cy="420" r="62" fill="#fff" {O}/><circle cx="{x + 14}" cy="420" r="34" fill="{K}"/><circle cx="{x + 26}" cy="404" r="10" fill="#fff"/>' for x in (190, 410))
P["p7"] = svg("#ffd9a8", f'<rect width="600" height="600" fill="#ffd9a8"/><ellipse cx="300" cy="560" rx="360" ry="260" fill="{C}" {O}/>'
    + f'<path d="M30 380 L70 200 L170 320 Z M570 380 L530 200 L430 320 Z" fill="{C}" {O}/>' + part("blink", EYES)
    + f'<path d="M285 500 h30 l-15 16 Z" fill="#ff7a9a" {O4}/>' + swallowtail(300, 170, 1.1))

# p8 his body gets smaller; his paws get ready to jump: wiggle, wiggle beside the flower bed
P["p8"] = svg("#e6f7d8", garden("#e6f7d8") + flower(500, 560, .9) + flower(560, 570, .7, "#ff8fb1")
    + part("wiggle", tabby(220, 560, 1.15, "flat", wear_hat=True, eyes="big")) + swallowtail(500, 260, .55, -10))

# p9 JUMP! The tiger (the butterfly) flies away; the hat tumbles off
P["p9"] = svg("#bfe6ff", f'<rect width="600" height="600" fill="#bfe6ff"/>' + cloud(120, 110, 1) + cloud(470, 420, .8)
    + f'<g transform="rotate(-25 280 380)">{tabby(280, 460, 1.1)}</g>' + part("spin", hat(150, 230, -40)) + swallowtail(470, 110, .7, 20)
    + soundword(170, 470, "JUMP!", 60))

# p10 Tiger thinks: too much work! Time for a nap — curled up on the rug in a patch of sun
P["p10"] = svg("#ffe7c2", f'<rect width="600" height="600" fill="#ffe7c2"/><rect y="440" width="600" height="160" fill="#c9cfd6"/><path d="M0 440 H600" stroke="{K}" stroke-width="6"/>'
    + f'<path d="M140 440 L80 600 H480 L420 440 Z" fill="#fff3b0" opacity=".8"/>' + rug(300, 540, 220, 50, "#7cc7ff")
    + curlcat(300, 540, 1.2, C, BELLY, DARK) + hat(450, 560, 10) + zzz(380, 360) + swallowtail(120, 150, .45, -10))

save("too-much-work", P)
