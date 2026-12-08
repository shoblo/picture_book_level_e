"""What's My Job? — new pictures for Picture books 4th.
Mia meets the women she knows at work: an artist at her easel, a boss at her desk, a truck driver, a teacher and a
zookeeper feeding a zebra. Mia dreams of her own job one day — and for now, her job is to play.
Moving parts: eyes blink, the paintbrush and handshake wag, truck wheels spin, the thought bubble bobs."""
import vehicles as V
from b4lib import *

W = {
    "artist":  (KD.P(style="short", hair="#2b2118", shirt="#ff8fb1"), SKINS["tan"], dict(shirt="#ff8fb1", pants="#3f6fb5")),
    "boss":    (KD.P(style="bun", hair="#5a2f1b", shirt="#7c4dff", neck="collar"), SKINS["dark"], dict(shirt="#7c4dff", pants="#3d4b5c")),
    "driver":  (KD.P(style="cap", cap="#3fbf7f", hair="#c0601e", shirt="#3fbf7f"), SKINS["light"], dict(shirt="#3fbf7f", pants="#3d4b5c")),
    "keeper":  (KD.P(style="cap", cap="#2f9be1", hair="#2b2118", shirt="#2f9be1"), SKINS["brown"], dict(shirt="#2f9be1", pants="#c9a06a")),
}
def woman(who, x, y=590, s=.62, expr="smile", **k):
    if who in W:
        p, sk, c = W[who]
        return KD.fullkid(x, y, s, p, sk, wear=("shirt", "pants", "shoes"), expr=expr, colors=c, **k)
    return kid(who, x, y, s, expr, **k)
def womanb(who, x, y, s=.5, expr="smile", **k):
    p, sk, _ = W[who]
    return KD.kid(p, sk, expr, x, y, s, **k)

def carrot(x, y, rot=-30):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><path d="M-12 -40 L12 -40 L0 40 Z" fill="#ff9f1c" {O4}/>'
            f'<path d="M0 -40 l-10 -20 M0 -40 l0 -24 M0 -40 l10 -20" stroke="#3f8f3a" stroke-width="6"/></g>')

P = {}
# cover: Mia with a big book of jobs
book = f'<g transform="translate(300 460)"><rect x="-140" y="-90" width="280" height="180" rx="10" fill="#3fbf7f" {O}/>' + text(0, 0, "JOBS", 54, "#fff", extra=f'stroke="{K}" stroke-width="2"') + '</g>'
P["cover"] = svg("#e8f0ff", room("#e8f0ff", "#c9a77a", 470) + bust("mia", 300, 260, .55, "excited") + book)

# p3 Women I know do many jobs.  Four women in their work clothes, Mia in the middle
P["p3"] = svg("#fff4e0", f'<rect width="600" height="600" fill="#fff4e0"/><rect y="500" width="600" height="100" fill="#c9a77a"/>'
    + woman("artist", 80, 590, .5) + woman("boss", 200, 590, .5) + kid("mia", 300, 590, .4, "excited") + woman("driver", 400, 590, .5) + woman("keeper", 520, 590, .5))

# p4 A woman I know makes art.
art = f'<circle cx="0" cy="-260" r="40" fill="#ffd23f"/><path d="M-90 -170 L-30 -240 L20 -190 L60 -230 L100 -170 Z" fill="#3fbf7f"/>'
brush = part("wag", f'<g transform="translate(260 300) rotate(-40)"><rect x="-6" y="0" width="12" height="90" rx="5" fill="#c98a4a" {O4}/><path d="M-8 0 Q0 -30 8 0 Z" fill="#ef4b3c" {O4}/></g>', "50% 100%")
P["p4"] = svg("#f2ecff", room("#f2ecff", "#c9a77a", 470) + easel(390, 590, 1.0, art) + woman("artist", 170, 590, .6, "smile", wave=True) + brush)

# p5 A woman I know is a boss.  At her desk with a laptop and plant
P["p5"] = svg("#e8f0ff", room("#e8f0ff", "#c9a77a", 470, window=(400, 60)) + cut_below(womanb("boss", 300, 270, .55, "happy"), 430, "bs")
    + table(300, 600, 500, 160, "#a0683a") + f'<rect x="200" y="380" width="120" height="70" rx="6" fill="#3d4b5c" {O}/><rect x="190" y="440" width="140" height="12" rx="4" fill="#9aa3ad" {O4}/>'
    + f'<path d="M420 440 h40 l-6 -40 h-28 Z" fill="#ef6f4c" {O4}/>' + bush(440, 400, .4))

# p6 A woman I know drives a truck.
p, sk, _ = W["driver"]
def truck(x, y, s=1):
    """a big delivery truck facing right, the driver's head in the cab window; wheels spin"""
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-260" y="-250" width="330" height="200" rx="14" fill="#ffd23f" {O}/>'
            + text(-95, -135, "FRUIT", 44, "#ef4b3c")
            + f'<path d="M80 -50 V-190 H180 Q210 -190 230 -140 L250 -110 V-50 Z" fill="#3fbf7f" {O}/><path d="M100 -180 H175 Q195 -180 210 -140 H100 Z" fill="#cfefff" {O4}/>'
            + V.head(p, sk, 140, -150, .36) + f'<path d="M100 -180 H175 Q195 -180 210 -140 H100 Z" fill="none" {O4}/>'
            + "".join(V.wheel(wx, -40, 38) for wx in (-180, -40, 170)) + '</g>')
P["p6"] = svg("#dff3ff", yard("#dff3ff", 430, "#7a8794") + f'<path d="M0 520 H600" stroke="#fff" stroke-width="8" stroke-dasharray="40 30"/>' + truck(300, 560, .95))

# p7 A woman I know is a teacher.
P["p7"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 470) + board(250, 90, 300, 170, "1 2 3") + kid("teacher", 170, 590, .62, "smile", wave=True)
    + cut_below(bust("leo", 420, 450, .36, "lookup") + bust("mia", 530, 460, .34, "lookup"), 600, "cl"))

# p8 A woman I know works in a zoo.  The zookeeper feeds a zebra
P["p8"] = svg("#e6f7e0", yard("#e6f7e0", 440) + A.sitter(400, 590, .7, "zebra") + woman("keeper", 160, 590, .6, "happy", wave=True)
    + carrot(250, 310))

# p9 I will do a job one day.  Mia dreams of being a painter, a boss or a zookeeper
palette = f'<g transform="translate(230 150)"><path d="M-50 0 Q-50 -40 0 -40 Q50 -40 50 0 Q50 30 10 30 Q0 10 -14 26 Q-50 40 -50 0 Z" fill="#f2c88a" {O4}/>' + "".join(f'<circle cx="{cx}" cy="{cy}" r="8" fill="{c}"/>' for cx, cy, c in ((-26, -10, "#ef4b3c"), (0, -22, "#2f9be1"), (26, -10, "#ffd23f"))) + '</g>'
case = f'<g transform="translate(340 150)"><rect x="-44" y="-26" width="88" height="56" rx="8" fill="#8a5a33" {O4}/><path d="M-16 -26 V-40 H16 V-26" fill="none" stroke="{K}" stroke-width="5"/></g>'
wheel_ = f'<g transform="translate(450 150)"><circle r="36" fill="none" stroke="{K}" stroke-width="12"/><path d="M-36 0 H36 M0 0 V36" stroke="{K}" stroke-width="8"/></g>'
hats = palette + case + wheel_
P["p9"] = svg("#e8f0ff", room("#e8f0ff", "#c9a77a", 470) + thought(340, 150, 340, 160, hats, (200, 300)) + bust("mia", 180, 400, .55, "lookup"))

# p10 Now my job is to play!  Running in the park with friends and a dog
P["p10"] = svg("#dff3ff", yard("#dff3ff", 430) + runkid("mia", 150, 470, .45) + runkid("zoe", 330, 470, .45) + runpup(470, 580, .55, "#c9a07a"))

save("whats-my-job", P)
