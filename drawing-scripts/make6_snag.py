"""Happy Birthday, Snag! — new pictures for Picture books 6th.
Four monster friends (our own b6lib monster bipeds: Bonk, Uzzle, Lurk and Jupe) get a party ready —
balloons on the chairs, candles on the cake, a pile of presents — and Bonk's surprise is the birthday
monster himself, little orange Snag from next door.
Moving parts: eyes blink, tails wag, balloons bob, candles and confetti twinkle, streamers sway (tilt)."""
from b6lib import *

MON = {"bonk": (("#ff7a8a", "#ffd0d6", "#c94a5a"), horns("#ffd23f", "antenna")),
       "uzzle": (("#7fd8c8", "#d6f5ef", "#3f9f8f"), horns("#ff8a1f", "curly")),
       "lurk": (("#a8d86a", "#e4f5c8", "#6a9f3a"), horns("#fff6c8")),
       "jupe": (("#c9a2e8", "#efe2fb", "#8a5ab8"), horns("#7cc7ff", "curly")),
       "snag": (("#ffb03a", "#ffe2a8", "#d97a1a"), horns("#ff5fa2"))}

def mon(who, x, y, s=.8, hands=((-80, -100), (80, -100)), expr="happy", held="", flip=False, tilt=0):
    cols, hat = MON[who]
    return biped(x, y, s, "monster", hands, expr, hat=hat, held=held, flip=flip, tilt=tilt, colors=cols)

def party(wall="#fff1d6", fy=480):
    streamers = part("tilt", "".join(f'<path d="M{x} 0 Q{x + 75} 70 {x + 150} 0" fill="none" stroke="{c}" stroke-width="14"/>' for x, c in ((-20, "#ff5fa2"), (130, "#2f9be1"), (280, "#ffd23f"), (430, "#3fbf7f"))), "50% 0%")
    return f'<rect width="600" height="600" fill="{wall}"/><rect y="{fy}" width="600" height="{600 - fy}" fill="#e0a87a"/><path d="M0 {fy} H600" stroke="{K}" stroke-width="6"/>' + streamers

def chair(x, y, s=1, c="#a0683a"):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-50" y="-260" width="100" height="140" rx="16" fill="{c}" {O}/><rect x="-60" y="-130" width="120" height="26" rx="8" fill="{c}" {O}/>'
            f'<rect x="-52" y="-104" width="16" height="104" fill="{c}" {O4}/><rect x="36" y="-104" width="16" height="104" fill="{c}" {O4}/></g>')

def partytable(x, y, w=360):
    dots = "".join(f'<circle cx="{x - w / 2 + 30 + k * 60}" cy="{y - 90}" r="14" fill="#ff5fa2"/>' for k in range(int(w // 60)))
    return f'<path d="M{x - w / 2} {y - 130} H{x + w / 2} L{x + w / 2 + 20} {y - 40} H{x - w / 2 - 20} Z" fill="#c9a2e8" {O}/>{dots}<rect x="{x - w / 2 + 20}" y="{y - 40}" width="20" height="40" fill="#a0683a" {O4}/><rect x="{x + w / 2 - 40}" y="{y - 40}" width="20" height="40" fill="#a0683a" {O4}/>'

def door(x, y, open_=False):
    """the front door, bottom-centre x,y; open_ shows the green yard outside"""
    g = f'<rect x="{x - 90}" y="{y - 300}" width="180" height="300" fill="#fff" {O}/>'
    if open_:
        return (g + f'<rect x="{x - 80}" y="{y - 290}" width="160" height="290" fill="#bfe6ff"/><rect x="{x - 80}" y="{y - 90}" width="160" height="90" fill="#9ad66a"/>'
                f'<path d="M{x - 80} {y - 290} L{x - 140} {y - 270} V{y + 10} L{x - 80} {y} Z" fill="#2f9be1" {O}/>')
    return g + f'<rect x="{x - 80}" y="{y - 290}" width="160" height="290" fill="#2f9be1" {O4}/><circle cx="{x + 56}" cy="{y - 140}" r="10" fill="#ffd23f" {O4}/>'

def present_pile(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})">' + gift(-70, 0, .8, "#2f9be1") + gift(70, 0, .8, "#ef4b3c", "#fff") + gift(0, -100, .7, "#3fbf7f") + gift(0, -180, .5, "#ff5fa2") + '</g>'

P = {}
# cover: Snag in a party hat beams in front of a cake; balloons bob behind him
P["cover"] = svg("#fff1d6", party() + balloons([(110, 150, "#ef4b3c"), (200, 110, "#2f9be1"), (480, 130, "#ffd23f")], None)
    + partytable(300, 600, 440) + cake(300, 470, .7, "#ff8fb1", "#fff", 5) + mon("snag", 130, 590, .7, ((-120, -280), (120, -280)), "proud", tilt=-6) + confetti(16, 5, 30, 300))

# p3 time for the party: Bonk hangs a big HAPPY BIRTHDAY sign over the door while Lurk claps
P["p3"] = svg("#fff1d6", party() + f'<path d="M80 150 Q300 210 520 150" fill="none" stroke="{K}" stroke-width="4"/>'
    + "".join(f'<path d="M{x} {150 + int(60 * math.sin((x - 80) / 440 * math.pi) * .5)} l20 40 l20 -40 Z" fill="{c}" {O4}/>' for x, c in zip(range(90, 520, 50), ("#ef4b3c", "#ffd23f", "#2f9be1", "#3fbf7f", "#ff5fa2", "#7c4dff", "#ef4b3c", "#ffd23f", "#2f9be1")))
    + mon("bonk", 200, 590, .9, ((-130, -300), (130, -300)), "proud") + mon("lurk", 440, 590, .85, ((-40, -200), (40, -200)), "happy"))

# p4 balloons: Uzzle ties balloons to the party chairs; Bonk asks
P["p4"] = svg("#e8f6ff", party("#e8f6ff") + chair(320, 590, .9, "#ef6f6c") + chair(470, 590, .9, "#2f9be1")
    + balloons([(300, 140, "#ef4b3c"), (350, 110, "#ffd23f")], (330, 360)) + balloons([(470, 130, "#3fbf7f"), (520, 170, "#7c4dff")], (480, 360))
    + mon("uzzle", 180, 590, .8, ((60, -240), (130, -220)), "look") + mon("bonk", 560, 600, .55, ((-60, -100), (60, -100)), "happy", flip=True))

# p5 cake: Lurk pushes candles into a tall pink cake; Bonk peeks in
P["p5"] = svg("#fff4e0", party("#fff4e0") + partytable(320, 600, 420) + cake(320, 470, .85, "#ff8fb1", "#fff", 5)
    + mon("lurk", 120, 600, .9, ((120, -210), (60, -160)), "proud") + mon("bonk", 520, 600, .6, ((-60, -100), (60, -100)), "look", flip=True))

# p6 presents: Jupe stacks bright presents into a tall pile
P["p6"] = svg("#f1e7ff", party("#f1e7ff") + present_pile(330, 590, 1.1)
    + mon("jupe", 140, 590, .85, ((-130, -300), (150, -290)), "proud", held=gift(150, -300, .4, "#ffd23f", "#ef4b3c")) + mon("bonk", 530, 600, .55, ((-60, -100), (60, -100)), "happy", flip=True))

# p7 ready: the four friends line up proudly; Lurk asks Bonk what he brought
P["p7"] = svg("#fff1d6", party() + present_pile(80, 590, .6) + cake(520, 470, .5) + partytable(520, 600, 160)
    + mon("uzzle", 140, 600, .6) + mon("lurk", 250, 600, .62, ((-80, -100), (80, -100)), "look") + mon("jupe", 360, 600, .6) + mon("bonk", 460, 600, .62, ((-130, -280), (130, -280)), "proud")
    + bubble(250, 90, "What did you bring?", 30))

# p8 next door: Bonk hurries out of the open front door
P["p8"] = svg("#ffe9c9", party("#ffe9c9") + door(320, 480, True) + mon("bonk", 330, 470, .7, ((-140, -220), (140, -150)), "happy", flip=True)
    + f'<path d="M180 420 h-60 M190 450 h-80 M180 480 h-60" stroke="#fff" stroke-width="10"/>')

# p9 empty-handed: Bonk comes back with empty hands; no balloons, no cake, no presents
P["p9"] = svg("#ffe9c9", party("#ffe9c9") + door(470, 480, False) + mon("bonk", 260, 590, .95, ((-160, -200), (160, -200)), "look")
    + "".join(f'<g transform="translate({x} 120)"><circle r="44" fill="#fff" {O4}/>{inner}<path d="M-30 30 L30 -30" stroke="#ef3b2c" stroke-width="10"/></g>'
              for x, inner in ((90, f'<ellipse cx="0" cy="-4" rx="18" ry="22" fill="#ef4b3c" {O4}/>'), (200, f'<rect x="-22" y="-14" width="44" height="30" fill="#ff8fb1" {O4}/>'), (310, f'<rect x="-18" y="-16" width="36" height="34" fill="#2f9be1" {O4}/>'))))

# p10 he has Snag!  Everyone cheers as little Snag bounds in; confetti flies
P["p10"] = svg("#fff1d6", party() + balloons([(80, 120, "#ef4b3c"), (520, 110, "#3fbf7f")], None) + mon("uzzle", 90, 600, .55, ((-120, -280), (120, -280)), "proud")
    + mon("lurk", 200, 600, .55, ((-120, -280), (120, -280)), "happy") + mon("snag", 330, 560, .6, ((-140, -300), (140, -300)), "proud")
    + mon("jupe", 450, 600, .55, ((-120, -280), (120, -280)), "happy") + mon("bonk", 540, 600, .55, ((-120, -280), (120, -280)), "proud") + confetti(24, 9, 20, 320))

save("happy-birthday-snag", P)
