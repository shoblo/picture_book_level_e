"""I Can — new pictures for Picture books 2nd.
Different kids (kids.py: fullkid, runner, kid) show what they can do in a playground.
Moving parts: legs and arms swing, the swing rocks, balls bob, bike wheels spin, eyes blink."""
import common
from pb2 import K, svg, save, part, stars, cloud, sun, grass, shadow
from kids import P, kid, arm, fullkid, runner
from vehicles import bike

A = (P(style="messy", hair="#1f1a17", shirt="#2fb5a8"), "#c68a5c")
B = (P(style="braids", hair="#e0b25a", shirt="#ff8fb1", bow="#7c4dff"), "#f6d5b8")
C = (P(style="cap", hair="#3b2414", shirt="#ffd23f", cap="#2f9be1"), "#8d5a3b")
D = (P(style="long", hair="#1f1a17", shirt="#7c4dff"), "#e0ac7e")
E = (P(style="bun", hair="#3b2414", shirt="#3fbf7f"), "#a86a45")

def park(sky="#dff3ff", gy=470):
    return f'<rect width="600" height="600" fill="{sky}"/>' + cloud(110, 90) + grass(gy, "#9edc76")

def motion(x, y):
    return f'<path d="M{x} {y} q-14 -16 -4 -36 M{x+24} {y+6} q-18 -22 -6 -48" fill="none" stroke="{K}" stroke-width="6" opacity=".5"/>'

pages = {}
pages["cover"] = svg("#fff3c9", stars([(80, 90, 1.2), (520, 80, 1.3), (300, 50, .9)], "#ff9f1c") + grass(500, "#9edc76")
    + shadow(190, 560, 60) + shadow(420, 560, 60) + part("bob", fullkid(190, 520, .78, *B, ("shirt", "pants", "shoes"), wave="both", colors={"shirt": "#ff8fb1"}))
    + part("bob", fullkid(420, 500, .78, *C, ("shirt", "pants", "shoes"), wave="both", colors={"shirt": "#ffd23f", "pants": "#2b4a8a"})))

# run
pages["p3"] = svg("#e8f4ff", park() + '<path d="M-10 540 Q300 500 610 540" fill="none" stroke="#ff9f6b" stroke-width="50"/>'
    + f'<path d="M80 300 h70 M60 350 h80 M90 400 h60" stroke="{K}" stroke-width="6" opacity=".35"/>' + runner(320, 560, .85, C[0], C[1], shirt="#ffd23f", bag="#ef4b3c"))

# jump: high above her shadow, with a jump rope
rope = f'<path d="M150 210 Q300 40 450 210" fill="none" stroke="#ef4b3c" stroke-width="8"/>'
pages["p4"] = svg("#f3ecff", park("#f3ecff", 480) + shadow(300, 560, 80) + motion(200, 470) + motion(380, 470)
    + part("bob", rope + fullkid(300, 470, .72, *B, ("shirt", "pants", "shoes"), wave="both", colors={"shirt": "#ff8fb1"})))

# swing: sitting on a swing under a tree branch
sk = D[1]; sh = D[0]["shirt"]
sitter = (f'<path d="M-6 0 L120 10 L130 100" fill="none" stroke="{K}" stroke-width="40"/><path d="M-6 0 L120 10 L130 100" fill="none" stroke="#3f6fb5" stroke-width="28"/>'
          f'<path d="M110 100 Q140 92 160 106 L150 118 H112 Z" fill="#ef4b3c" stroke="{K}" stroke-width="5"/>'
          f'<path d="M-40 -150 Q-60 -60 -30 10 H40 Q60 -60 30 -150 Z" fill="{sh}" stroke="{K}" stroke-width="6"/>'
          + arm("M20 -130 Q50 -100 60 -150", sh, 62, -160, sk) + kid(D[0], sk, "happy", 0, -230, .55, body=False))
swing = part("tilt", f'<path d="M230 40 V430 M370 40 V430" stroke="#8a5a33" stroke-width="7"/><rect x="200" y="420" width="200" height="22" rx="8" fill="#ef4b3c" stroke="{K}" stroke-width="5"/>'
             f'<g transform="translate(260 420)">{sitter}</g>', "50% 0%")
pages["p5"] = svg("#e9f8e6", park("#e9f8e6", 500) + f'<path d="M-10 40 H610" stroke="{K}" stroke-width="40"/><path d="M-10 40 H610" stroke="#a0683a" stroke-width="28"/>' + swing)

# hop: on one foot along the hopscotch squares
sq = "".join(f'<g><rect x="{x}" y="{y}" width="90" height="60" fill="none" stroke="#fff" stroke-width="7"/><text x="{x+45}" y="{y+44}" text-anchor="middle" font-family="Fredoka,Arial,sans-serif" font-weight="700" font-size="34" fill="#fff">{n}</text></g>'
             for n, (x, y) in enumerate(((60, 520), (160, 520), (260, 520), (360, 520), (460, 520)), 1))
pages["p6"] = svg("#fff0e0", park("#fff0e0", 480) + '<rect x="-10" y="500" width="620" height="110" fill="#c9d1d9" stroke="#2b2118" stroke-width="5"/>' + sq
    + shadow(310, 575, 50) + motion(230, 460) + part("bob", fullkid(310, 500, .7, *E, ("shirt", "pants", "shoes"), wave=True, colors={"shirt": "#3fbf7f"})))

# ride: riding a bike
pages["p7"] = svg("#e6f2ff", park("#e6f2ff", 460) + '<path d="M-10 540 Q300 500 610 540" fill="none" stroke="#e6c79a" stroke-width="50"/>'
    + bike(300, 500, .95, "#ef4b3c", (A[0], A[1], "#2fb5a8")))

# climb: up the climbing frame
rungs = "".join(f'<path d="M150 {y} H450" stroke="{K}" stroke-width="16"/><path d="M150 {y} H450" stroke="#ffd23f" stroke-width="8"/>' for y in range(110, 560, 75))
posts = f'<path d="M150 60 V600 M450 60 V600" stroke="{K}" stroke-width="26"/><path d="M150 60 V600 M450 60 V600" stroke="#ef4b3c" stroke-width="16"/>'
pages["p8"] = svg("#e8f7ff", park("#e8f7ff", 520) + posts + rungs + fullkid(300, 410, .62, *C, ("shirt", "pants", "shoes"), wave="both", colors={"shirt": "#ffd23f"})
    + f'<path d="M150 335 H450" stroke="{K}" stroke-width="16"/><path d="M150 335 H450" stroke="#ffd23f" stroke-width="8"/>')

# crawl: through a play tunnel
tunnel = (f'<path d="M40 300 Q40 230 120 230 H420 V470 H120 Q40 470 40 400 Z" fill="#7cc7ff" stroke="{K}" stroke-width="6"/>'
          + "".join(f'<path d="M{x} 230 V470" stroke="#2f9be1" stroke-width="8"/>' for x in (140, 220, 300, 380))
          + f'<ellipse cx="420" cy="350" rx="60" ry="120" fill="#2b4a8a" stroke="{K}" stroke-width="6"/>')
crawler = (kid(B[0], B[1], "excited", 440, 330, .55, body=False)
           + f'<circle cx="400" cy="440" r="20" fill="{B[1]}" stroke="{K}" stroke-width="5"/><circle cx="480" cy="440" r="20" fill="{B[1]}" stroke="{K}" stroke-width="5"/>')
pages["p9"] = svg("#fff6dc", park("#fff6dc", 470) + tunnel + part("peek", crawler))

# play: two friends and a big beach ball
ball = part("bob", f'<g transform="translate(300 140)"><circle r="62" fill="#fff" stroke="{K}" stroke-width="6"/><path d="M-62 0 Q0 -40 62 0" fill="#ef4b3c" stroke="{K}" stroke-width="4"/>'
            f'<path d="M0 -62 Q-30 0 0 62" fill="none" stroke="#2f9be1" stroke-width="10"/><path d="M-62 0 Q0 40 62 0" fill="#ffd23f" stroke="{K}" stroke-width="4"/></g>')
pages["p10"] = svg("#e9fbe9", park("#e9fbe9", 480) + fullkid(170, 560, .7, *E, ("shirt", "pants", "shoes"), wave="both", colors={"shirt": "#3fbf7f"})
    + fullkid(440, 560, .7, *A, ("shirt", "pants", "shoes"), wave="both", colors={"shirt": "#2fb5a8"}) + ball)

save("i-can", pages)
