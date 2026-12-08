"""All Kinds of Faces — new pictures for Picture books 2nd.
Kids are built from the family characters' hair styles (make_family.py) with new faces
for each feeling. Moving parts: eyes blink, tears drop, balloon drifts, mouth yawns, Zzz twinkle."""
import common
from pb2 import K, svg, save, part, stars, cloud
import make_family as mf
from make_toys import teddy

from kids import P, kid, arm, face, brows, W

def balloon(x, y, c, expr, s=1, string=True):
    st = f'<path d="M{x} {y+62*s:.0f} q-12 40 6 80 q14 40 -4 90" fill="none" stroke="{K}" stroke-width="3"/>' if string else ""
    f = {"happy": f'<path d="M-20 4 Q0 26 20 4" fill="none" stroke="{K}" stroke-width="5"/>',
         "sad": f'<path d="M-18 16 Q0 2 18 16" fill="none" stroke="{K}" stroke-width="5"/>',
         "mad": f'<path d="M-24 -26 L-6 -16 M24 -26 L6 -16" stroke="{K}" stroke-width="5"/><path d="M-14 14 H14" stroke="{K}" stroke-width="5"/>',
         "wow": f'<ellipse cx="0" cy="12" rx="9" ry="11" fill="{K}"/>',
         "sleepy": f'<path d="M-14 10 H14" stroke="{K}" stroke-width="5"/>', None: ""}[expr]
    e = "" if expr is None else (f'<path d="M-24 -10 Q-16 -2 -8 -10 M8 -10 Q16 -2 24 -10" fill="none" stroke="{K}" stroke-width="5"/>' if expr == "sleepy"
         else part("blink", f'<circle cx="-16" cy="-10" r="6" fill="{K}"/><circle cx="16" cy="-10" r="6" fill="{K}"/>'))
    return (st + f'<g transform="translate({x} {y}) scale({s})">'
            f'<ellipse cx="0" cy="0" rx="52" ry="62" fill="{c}" stroke="{K}" stroke-width="6"/><path d="M-8 60 L8 60 L12 72 L-12 72 Z" fill="{c}" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-30 -30 Q-28 -46 -14 -50" fill="none" stroke="#fff" stroke-width="7" opacity=".7"/>' + e + f + '</g>')

pages = {}
# cover: a bunch of feeling-face balloons
pages["cover"] = svg("#e8f4ff", cloud(110, 90, 1.1) + cloud(500, 520, 1.2)
    + part("bob", balloon(170, 210, "#ffd23f", "happy", 1.05), "50% 100%")
    + part("tilt", balloon(300, 150, "#ff6f91", "wow", 1.15), "50% 100%")
    + part("bob", balloon(430, 220, "#7cc7ff", "sad", 1.05), "50% 100%")
    + part("tilt", balloon(230, 370, "#ff8a3d", "mad", .95), "50% 100%")
    + part("bob", balloon(380, 380, "#b892ff", "sleepy", .95), "50% 100%")
    + f'<circle cx="300" cy="560" r="16" fill="#f3cfa8" stroke="{K}" stroke-width="5"/>'
    + f'<path d="M300 545 L170 290 M300 545 L300 240 M300 545 L430 300 M300 545 L230 440 M300 545 L380 450" stroke="{K}" stroke-width="2.5" opacity=".6"/>')

# p3 happy: girl with braids under a smiling sun
sis = P(style="braids", hair="#2b1a10", shirt="#3fbf7f", bow="#ffd23f")
from common import sun
pages["p3"] = svg("#fff3c4", sun(500, 90, 50, face=True) + stars([(90, 110, 1.1), (130, 420, .8), (500, 380, .9)], "#ff8fb1")
    + kid(sis, "#a86a45", "happy", 300, 300, 1.15))

# p4 sad: boy whose red balloon floats away
me = P(style="messy", hair="#6b3a1e", shirt="#2f9be1")
rain = cloud(150, 110, 1.4, "#c3cfdc") + part("bob", '<path d="M110 160 l-8 18 M150 166 l-8 18 M190 160 l-8 18" stroke="#2f7de1" stroke-width="6"/>')
gone = part("drift", balloon(470, 110, "#ef4b3c", None, .8, string=False) + f'<path d="M470 168 q-10 30 4 60" fill="none" stroke="{K}" stroke-width="3"/>')
pages["p4"] = svg("#dceaff", rain + gone + kid(me, "#f3cfa8", "sad", 290, 320, 1.1,
    arms=arm("M150 220 Q190 120 170 60", me["shirt"], 170, 52, "#f3cfa8")))

# p5 sorry: girl holding out a flower to say sorry
lg = P(style="long", hair="#c0601e", shirt="#ff8fb1")
flower = part("wag", (f'<path d="M0 0 V-90" stroke="{K}" stroke-width="12"/><path d="M0 0 V-90" stroke="#3f8f3a" stroke-width="6"/>'
    + "".join(f'<circle cx="{26*__import__("math").cos(a):.0f}" cy="{-110+26*__import__("math").sin(a):.0f}" r="18" fill="#ffd23f" stroke="{K}" stroke-width="4"/>' for a in [i*1.2566 for i in range(5)])
    + f'<circle cx="0" cy="-110" r="15" fill="#ff7a1a" stroke="{K}" stroke-width="4"/>'), "50% 100%")
pages["p5"] = svg("#f3ecff", f'<rect x="40" y="60" width="140" height="120" rx="12" fill="#fff" stroke="{K}" stroke-width="5"/><path d="M110 60 V180 M40 120 H180" stroke="{K}" stroke-width="5"/>'
    + kid(lg, "#e0ac7e", "sorry", 270, 300, 1.1,
          arms=arm("M140 230 Q185 225 190 180", lg["shirt"], 192, 172, "#e0ac7e")
               + f'<g transform="translate(192 175)">{flower}</g>'))

# p6 excited: boy in a cap, arms up, confetti
bro = P(style="cap", hair="#1f1a17", shirt="#ffd23f", cap="#7c4dff")
conf = "".join(f'<rect x="{x}" y="{y}" width="16" height="9" rx="3" fill="{c}" transform="rotate({r} {x} {y})"/>' for x, y, c, r in
               ((70, 120, "#ef4b3c", 30), (520, 140, "#2f9be1", -20), (60, 330, "#3fbf7f", 60), (540, 330, "#ff8fb1", 10), (130, 230, "#ffd23f", -40), (470, 250, "#7c4dff", 45)))
pages["p6"] = svg("#ffe6d6", part("twinkle", conf) + stars([(90, 70, 1.2), (510, 60, 1.3), (300, 40, .9)])
    + kid(bro, "#7a4a2e", "excited", 300, 330, 1.05,
          arms=arm("M-150 220 Q-220 120 -200 0", bro["shirt"], -200, -10, "#7a4a2e") + arm("M150 220 Q220 120 200 0", bro["shirt"], 200, -10, "#7a4a2e")))

# p7 scared: a tiny spider drops down
sc = P(style="messy", hair="#e0b25a", shirt="#3fbf7f")
spider = part("bob", f'<path d="M470 0 V170" stroke="{K}" stroke-width="2"/>'
    + f'<g transform="translate(470 196)">' + "".join(f'<path d="M0 0 q{sx*26} {-18+k*12} {sx*40} {-4+k*14}" fill="none" stroke="{K}" stroke-width="5"/>' for sx in (-1, 1) for k in range(4))
    + f'<circle r="26" fill="#5a4a7a" stroke="{K}" stroke-width="5"/><circle cx="-9" cy="-4" r="6" fill="#fff"/><circle cx="9" cy="-4" r="6" fill="#fff"/><circle cx="-9" cy="-3" r="3" fill="{K}"/><circle cx="9" cy="-3" r="3" fill="{K}"/>'
    + f'<path d="M-8 10 Q0 16 8 10" fill="none" stroke="#fff" stroke-width="3"/></g>')
pages["p7"] = svg("#e6f7ef", spider
    + kid(sc, "#f6d5b8", "scared", 260, 330, 1.05,
          arms=arm("M-150 230 Q-150 130 -90 70", sc["shirt"], -86, 62, "#f6d5b8") + arm("M150 230 Q150 130 90 70", sc["shirt"], 86, 62, "#f6d5b8")))

# p8 shy: girl peeking out from behind a curtain
sh = P(style="bun", hair="#1f1a17", shirt="#ffc93c")
curtain = (f'<path d="M330 -10 Q350 150 320 300 Q350 450 330 610 H610 V-10 Z" fill="#ef6f6f" stroke="{K}" stroke-width="6"/>'
           f'<path d="M400 0 Q420 300 390 610 M470 0 Q490 300 460 610 M540 0 Q560 300 530 610" fill="none" stroke="#c94a4a" stroke-width="6"/>'
           f'<path d="M300 -10 H610 V30 H300 Z" fill="#a86b3c" stroke="{K}" stroke-width="6"/>')
pages["p8"] = svg("#e9f6ff", f'<rect x="60" y="80" width="150" height="140" rx="14" fill="#bfe6ff" stroke="{K}" stroke-width="5"/>' + cloud(130, 150, .8)
    + kid(sh, "#c68a5c", "shy", 320, 320, 1.1, arms=arm("M-150 240 Q-120 160 -50 90", sh["shirt"], -44, 84, "#c68a5c")) + curtain)

# p9 mad: arms crossed, steam puffs
md = P(style="short", hair="#2b2118", shirt="#ef4b3c")
puff = lambda x, y, s: f'<g transform="translate({x} {y}) scale({s})" fill="#fff" stroke="{K}" stroke-width="4"><circle cx="-14" cy="0" r="16"/><circle cx="8" cy="-10" r="20"/><circle cx="22" cy="6" r="14"/></g>'
crossed = (mf.sleeve("M-150 230 Q-60 300 60 250", md["shirt"]) + mf.sleeve("M150 230 Q60 300 -60 250", md["shirt"]))
pages["p9"] = svg("#ffe9c9", part("bob", puff(160, 160, 1.2) + puff(440, 150, 1.2)) + '<path d="M80 470 l30 -40 l30 40 Z M470 470 h60 v-60 h-60 Z" fill="#ffb627" stroke="#2b2118" stroke-width="5"/>'
    + kid(md, "#e0ac7e", "mad", 300, 300, 1.12, over=crossed + mf.hand(62, 250) + mf.hand(-62, 250)))

# p10 sleepy: nightcap, yawn, Zzz, teddy
sl = P(style="messy", hair="#3b2414", shirt="#9b6bff")
cap = (f'<path d="M-100 -40 Q-90 -150 20 -140 Q120 -120 180 -20 Q120 -80 60 -70 Q0 -60 -100 -40 Z" fill="#5ad1e0" stroke="{K}" stroke-width="{W}"/>'
       f'<path d="M-104 -40 Q0 -70 102 -36" fill="none" stroke="#fff" stroke-width="22"/><path d="M-104 -40 Q0 -70 102 -36" fill="none" stroke="{K}" stroke-width="3" opacity=".3"/>'
       + part("bob", f'<circle cx="186" cy="-14" r="20" fill="#fff" stroke="{K}" stroke-width="{W}"/>'))
zz = "".join(part("twinkle", f'<text x="{x}" y="{y}" font-family="Fredoka,Arial,sans-serif" font-weight="700" font-size="{fs}" fill="#fff" stroke="{K}" stroke-width="2">Z</text>') for x, y, fs in ((440, 190, 40), (480, 140, 54), (530, 80, 68)))
moon = f'<path d="M120 60 a60 60 0 1 0 50 100 a48 48 0 1 1 -50 -100 Z" fill="#ffe680" stroke="{K}" stroke-width="5"/>'
pages["p10"] = svg("#34407a", moon + stars([(260, 60, .8), (60, 230, .7), (560, 260, .7), (380, 40, .6)], "#fff6a8") + zz
    + kid(sl, "#f3cfa8", "sleepy", 280, 320, 1.05, hat=cap) + teddy(470, 560, .6, "#d99a5b"))

save("all-kinds-of-faces", pages)
