"""What Is at the Zoo? — new pictures for Picture books 4th.
A zoo visit: a polar bear (b3lib.polarbear), monkeys, an elephant and a giraffe (animals.sitter), a lion and a tiger
(sitter lion, b3lib.bigcat), a hippo and a sea lion (borrowed from make_animalseat.py) — but no dinosaurs: just an
empty pen with a sign. Each animal stands by a little zoo sign drawn with its picture.
Moving parts: eyes blink, tails wag, the sea lion's ball bobs, the question mark bobs."""
from b4lib import *

_b = borrow("make_animalseat.py", ["seal"])
for _f in _b.values():
    for _n, _v in (("O", O), ("O4", O4), ("K", K), ("part", part)):
        _f.__globals__.setdefault(_n, _v)
seal = _b["seal"]

def zoo(sky="#dff3ff", ground="#c9e8a0"):
    fence = "".join(f'<rect x="{x}" y="400" width="12" height="80" fill="#a0683a"/>' for x in range(0, 600, 50))
    return (f'<rect width="600" height="600" fill="{sky}"/>' + cloud(110, 80, .7) + cloud(480, 70, .6)
            + f'<rect y="440" width="600" height="160" fill="{ground}"/><path d="M0 440 H600" stroke="{K}" stroke-width="5"/>' + fence
            + f'<path d="M0 420 H600 M0 450 H600" stroke="#a0683a" stroke-width="8"/>')

def hippo(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-110" y="-60" width="40" height="60" rx="14" fill="#a99ab8" {O}/><rect x="60" y="-60" width="40" height="60" rx="14" fill="#a99ab8" {O}/>'
            f'<ellipse cx="-10" cy="-110" rx="150" ry="90" fill="#b9aac8" {O}/><ellipse cx="140" cy="-130" rx="80" ry="60" fill="#b9aac8" {O}/>'
            f'<circle cx="120" cy="-190" r="14" fill="#b9aac8" {O4}/><circle cx="160" cy="-190" r="14" fill="#b9aac8" {O4}/>'
            + part("blink", f'<circle cx="130" cy="-160" r="7" fill="{K}"/><circle cx="160" cy="-160" r="7" fill="{K}"/>')
            + f'<circle cx="190" cy="-120" r="6" fill="{K}"/><circle cx="200" cy="-104" r="6" fill="{K}"/><path d="M110 -96 Q150 -80 200 -90" fill="none" stroke="{K}" stroke-width="5"/>'
            + part("wag", f'<path d="M-160 -120 l-24 10" stroke="{K}" stroke-width="8"/>', "100% 50%") + '</g>')

P = {}
# cover: the zoo gate with an elephant peeking over
gate = f'<rect x="100" y="230" width="40" height="250" fill="#a0683a" {O}/><rect x="460" y="230" width="40" height="250" fill="#a0683a" {O}/><path d="M80 230 Q300 150 520 230 V270 Q300 190 80 270 Z" fill="#3fbf7f" {O}/>' + text(300, 238, "ZOO", 48, "#fff", extra=f'stroke="{K}" stroke-width="2"')
P["cover"] = svg("#dff3ff", zoo() + A.sitter(300, 560, .5, "elephant") + gate + A.sitter(530, 590, .45, "giraffe"))

# p3 Are there bears at the zoo? Yes, there are.
P["p3"] = svg("#e3f1ff", zoo("#e3f1ff", "#eef4fa") + iceberg(420, 520, .9) + polarbear(250, 560, .9))

# p4 Are there monkeys at the zoo? Yes, there are.  Two monkeys on a climbing frame
frame = f'<path d="M100 600 V280 H500 V600 M300 280 V600" fill="none" stroke="#a0683a" stroke-width="18"/>'
P["p4"] = svg("#e6f7e0", zoo("#e6f7e0") + frame + A.sitter(200, 290, .45, "ape") + A.sitter(420, 590, .5, "ape"))

# p5 Are there elephants at the zoo? Yes, there are.
P["p5"] = svg("#dff3ff", zoo() + A.sitter(300, 590, .9, "elephant"))

# p6 Are there giraffes at the zoo? Yes, there are.
P["p6"] = svg("#fff4d6", zoo("#fff4d6") + tree(480, 450, .9) + A.sitter(260, 590, .75, "giraffe"))

# p7 Are there lions and tigers at the zoo? Yes, there are.
P["p7"] = svg("#fff1d6", zoo("#fff1d6", "#e8d29a") + rock(470, 470, 1.2, "#b8b0a6") + A.sitter(160, 590, .55, "lion") + bigcat(420, 590, .6, "tiger", True))

# p8 Are there hippos at the zoo? Yes, there are.
P["p8"] = svg("#dff3ff", zoo() + f'<ellipse cx="300" cy="540" rx="280" ry="60" fill="#5ac8f5" {O}/>' + hippo(280, 560, .9))

# p9 Are there sea lions at the zoo? Yes, there are.  Balancing a ball on its nose
P["p9"] = svg("#cfeeff", zoo("#cfeeff", "#5ac8f5") + f'<rect x="100" y="470" width="400" height="40" rx="10" fill="#c9d1d9" {O}/>' + seal(270, 480, .9)
    + part("bob", ballz(420, 260, 40)))

# p10 Are there dinosaurs at the zoo? No, there are not.  An empty pen; the sign shows a dinosaur crossed out
sign = (f'<rect x="200" y="200" width="200" height="140" rx="10" fill="#fff" {O}/><rect x="290" y="340" width="20" height="120" fill="#a0683a" {O4}/>'
        f'<path d="M225 300 Q250 296 262 280 Q300 262 330 280 Q336 250 340 228 Q342 214 356 214 Q372 216 370 230 L352 236 Q348 270 345 296 Q340 318 322 318 L322 330 L308 330 L308 318 L280 318 L280 330 L266 330 L266 316 Q240 312 225 300 Z" fill="#6cc04a" {O4}/>'
        f'<path d="M220 220 L380 320 M380 220 L220 320" stroke="#ef4b3c" stroke-width="12"/>')
P["p10"] = svg("#dff3ff", zoo() + sign + kid("leo", 500, 590, .42, "scared") + part("bob", text(130, 250, "?", 100, "#7c4dff", extra=f'stroke="{K}" stroke-width="3"')))

save("what-is-at-the-zoo", P)
