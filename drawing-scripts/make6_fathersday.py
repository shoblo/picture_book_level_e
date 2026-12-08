"""Nothing for Father's Day — new pictures for Picture books 6th.
Dad says he wants nothing.  The family remembers past presents — a wild fish tie, a floppy bunny-ear hat,
striped socks worn once, a computer game that made the screen smoke — then makes a plan: TV, games, and
the biggest hug.  Narrator Leo, sister Mia, brother Jack, Mom and Dad from our roster, plus the cat.
Moving parts: eyes blink, the bunny ears and tie wag, smoke and hearts bob, the TV screen twinkles."""
from b6lib import *

def recliner(x, y, s=1, c="#7cc7ff", c2="#5aa8e0"):
    return armchair(x, y, s, c, c2)

def funnytie():
    return (f'<path d="M-14 -372 H14 L22 -340 L34 -200 L0 -170 L-34 -200 L-22 -340 Z" fill="#ff5fa2" {O4}/>'
            + "".join(f'<g transform="translate(0 {y})"><ellipse rx="14" ry="8" fill="#ffd23f" stroke="{K}" stroke-width="3"/><path d="M14 0 l8 -6 v12 Z" fill="#ffd23f"/></g>' for y in (-320, -270, -220)))

def bunnyhat():
    ears = part("wag", "".join(f'<g transform="rotate({a})"><ellipse cx="0" cy="-200" rx="30" ry="90" fill="#fff" {O}/><ellipse cx="0" cy="-200" rx="14" ry="64" fill="#ffb3c8"/></g>' for a in (-18, 18)), "50% 100%")
    return ears + f'<path d="M-104 -30 Q-108 -134 0 -136 Q108 -134 104 -30 Z" fill="#fff" {O}/>'

def socks():
    return "".join(f'<g transform="translate({sx} -30)"><rect x="-16" y="-40" width="32" height="50" fill="#fff" {O4}/><path d="M-16 -30 H16 M-16 -16 H16" stroke="#ef4b3c" stroke-width="6"/></g>' for sx in (-40, 40))

def tv(x, y, w=200, h=140, show=True):
    screen = part("twinkle", f'<rect x="{x - w / 2 + 14}" y="{y - h + 14}" width="{w - 28}" height="{h - 28}" rx="8" fill="#7cc7ff"/><circle cx="{x}" cy="{y - h / 2}" r="22" fill="#ffd23f"/>') if show else f'<rect x="{x - w / 2 + 14}" y="{y - h + 14}" width="{w - 28}" height="{h - 28}" rx="8" fill="#3d4b5c"/>'
    return f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" rx="14" fill="#2b2b3b" {O}/>{screen}<rect x="{x - 30}" y="{y}" width="60" height="30" fill="#2b2b3b" {O4}/>'

def computer(x, y, smoke=True):
    g = f'<rect x="{x - 110}" y="{y - 170}" width="220" height="150" rx="10" fill="#d7dde3" {O}/><rect x="{x - 94}" y="{y - 156}" width="188" height="118" fill="#cfeaff"/>'
    g += f'<path d="M{x - 80} {y - 130} l40 30 l-30 20 l60 10 l-20 30 l60 -10" fill="none" stroke="#ef3b2c" stroke-width="6"/><rect x="{x - 20}" y="{y - 20}" width="40" height="30" fill="#9aa3ad" {O4}/>'
    if smoke:
        g += part("bob", "".join(f'<circle cx="{x + dx}" cy="{y - 190 + dy}" r="{r}" fill="#9aa3ad" {O4}/>' for dx, dy, r in ((40, 0, 30), (80, -40, 36), (40, -90, 28), (100, -100, 22))))
    return g

def lamp(x, y):
    return f'<path d="M{x} {y} V{y - 260}" stroke="{K}" stroke-width="8"/><path d="M{x - 60} {y - 250} L{x - 40} {y - 330} H{x + 40} L{x + 60} {y - 250} Z" fill="#ffe8a3" {O}/><ellipse cx="{x}" cy="{y}" rx="40" ry="10" fill="#3d4b5c"/>'

def livingroom(wall="#ffe2d0"):
    return room(wall, "#c9a77a", 480, None) + lamp(80, 520)

def dad_in_chair(x=380, y=590, expr="happy", hat="", over=""):
    return recliner(x, y, 1.3) + cut_below(bust("dad", x, y - 270, .55, expr=expr, hat=hat, over=over), y - 150, f"dc{x}{y}") + f'<rect x="{x - 110}" y="{y - 160}" width="220" height="60" rx="22" fill="#7cc7ff" {O}/>'

P = {}
# cover: Dad stretches out in his armchair with a big smile; the kids sneak up with a bow
P["cover"] = svg("#ffe2d0", livingroom() + dad_in_chair(380, 590, "smile") + person("leo", 170, 590, .55, wave=True) + person("mia", 250, 590, .45)
    + f'<g transform="translate(300 130)"><path d="M0 0 L-60 -40 V40 Z M0 0 L60 -40 V40 Z" fill="#ef4b3c" {O}/><circle r="16" fill="#ef4b3c" {O}/></g>')

# p3 nothing at all? Leo and his little sister ask; Dad shrugs from his armchair holding the cat
P["p3"] = svg("#ffe2d0", livingroom() + dad_in_chair(390, 590, "smile") + sitcat(390, 470, .45) + person("leo", 150, 590, .55, expr="lookup")
    + bubble(150, 100, "Nothing at all?", 26) + bubble(470, 160, "Not a thing!", 26, "right"))

# p4 the funny tie: last year's tie, pink with yellow fish; everyone laughs
P["p4"] = svg("#e9f7e0", room("#e9f7e0", "#c9a77a", 480, None) + person("dad", 300, 590, .72, over=funnytie(), expr="sorry")
    + person("mom", 480, 590, .62, expr="excited") + person("mia", 120, 590, .45, expr="excited") + text(300, 80, "Ha ha!", 50, "#ff5fa2"))

# p5 the bunny hat: a floppy white hat with long ears; Dad looks like a big rabbit
P["p5"] = svg("#f1e7ff", room("#f1e7ff", "#c9a77a", 480, None) + person("dad", 320, 590, .7, hat=bunnyhat(), expr="sorry")
    + person("mia", 130, 590, .45, wave=True, expr="excited") + A.rabbit(500, 590, .6, "#fff", "#fff", "#ffb3c8", "sit"))

# p6 the socks: striped socks, worn just once; a pile of more socks in the box
box = f'<rect x="380" y="480" width="160" height="90" rx="8" fill="#3fbf7f" {O}/>' + "".join(f'<path d="M{x} 490 q10 -40 30 -30" fill="none" stroke="{c}" stroke-width="14"/>' for x, c in ((400, "#ef4b3c"), (440, "#2f9be1"), (480, "#ffd23f")))
P["p6"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 480, None) + person("dad", 220, 590, .68, colors=dict(shoes="#fff"), expr="sorry", over=socks()) + person("jack", 420, 590, .5) + box)

# p7 the computer game: the screen crackles and smoke puffs out; Dad and Mom stare
P["p7"] = svg("#e8f0ff", room("#e8f0ff", "#c9a77a", 480, None) + table(380, 600, 300, 150, "#e8b468") + computer(380, 440)
    + person("dad", 140, 590, .68, expr="scared") + bubble(170, 90, "Enough games!", 30))

# p8 this year: Dad wants to watch TV and take it easy, feet up, kids around
P["p8"] = svg("#ffe2d0", livingroom() + tv(500, 300, 160, 120) + f'<rect x="440" y="330" width="120" height="150" fill="#c98a4b" {O}/>' + dad_in_chair(270, 590, "smile")
    + person("jack", 470, 600, .42) + sitcat(130, 590, .35))

# p9 the plan: the kids and Mom huddle and whisper by the door while Dad relaxes
P["p9"] = svg("#ffe2d0", livingroom() + dad_in_chair(450, 590, "sleepy") + zzz(470, 190, .6)
    + person("mom", 170, 590, .62) + person("leo", 250, 590, .5, expr="smile") + person("mia", 100, 590, .42, expr="smile") + person("jack", 320, 590, .46, expr="smile")
    + part("twinkle", text(220, 110, "Shh!", 46, "#7c4dff")))

# p10 the biggest hug: everyone piles onto Dad's armchair for a giant Father's Day hug
P["p10"] = svg("#ffe9f2", livingroom("#ffe9f2") + balloons([(90, 130, "#ef4b3c"), (520, 120, "#2f9be1")], None) + dad_in_chair(300, 600, "smile")
    + cut_below(bust("mom", 470, 320, .38, expr="smile") + bust("leo", 170, 370, .4, expr="smile") + bust("mia", 420, 400, .36, expr="smile") + bust("jack", 230, 440, .34, expr="smile"), 480, "pile")
    + heart(300, 120, .9) + heart(200, 170, .5) + heart(410, 170, .5))

save("nothing-for-fathers-day", P)
