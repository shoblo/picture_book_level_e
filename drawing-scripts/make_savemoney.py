"""I Save Money — new pictures for Picture books 2nd.
A cartoon piggy bank (mint green, with a smiley face) gets one more coin or note on each page.
The coins and notes are plain and only show their value, so they are not copies of real money.
Moving parts: the coin/note drops (bob), the pig blinks and its tail wags, the count jar fills."""
import common
from pb2 import K, svg, save, part, stars, cloud

def pig(x, y, s=1, c="#7fe0c0", c2="#5cc4a2"):
    o = f'stroke="{K}" stroke-width="6"'
    return (f'<g transform="translate({x} {y}) scale({s})">'
            + part("wag", f'<path d="M-170 -110 q-40 -10 -30 -40 q14 -20 26 0 q8 20 -20 22" fill="none" stroke="{K}" stroke-width="7"/>', "100% 50%")
            + "".join(f'<rect x="{lx}" y="-40" width="50" height="60" rx="14" fill="{c2}" {o}/>' for lx in (-120, -50, 30, 90))
            + f'<ellipse cx="0" cy="-120" rx="180" ry="130" fill="{c}" {o}/>'
            f'<path d="M60 -226 L74 -290 L118 -238 Z M118 -214 L160 -262 L168 -196 Z" fill="{c2}" {o}/>'
            f'<rect x="-50" y="-252" width="100" height="18" rx="9" fill="{K}"/>'
            f'<ellipse cx="160" cy="-110" rx="44" ry="50" fill="{c2}" {o}/><ellipse cx="148" cy="-112" rx="7" ry="12" fill="{K}"/><ellipse cx="174" cy="-112" rx="7" ry="12" fill="{K}"/>'
            + part("blink", f'<circle cx="80" cy="-160" r="11" fill="{K}"/><circle cx="83" cy="-164" r="4" fill="#fff"/>')
            + f'<ellipse cx="100" cy="-110" rx="16" ry="10" fill="#ff8fa3" opacity=".7"/><path d="M80 -70 Q110 -50 130 -70" fill="none" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-120 -170 Q-100 -210 -60 -220" fill="none" stroke="#fff" stroke-width="12" opacity=".6"/></g>')

def coin(x, y, r, label, c="#c9d1d9", rim="#9aa3ad"):
    return (f'<g transform="translate({x} {y})"><circle r="{r}" fill="{c}" stroke="{K}" stroke-width="5"/><circle r="{r*.78:.0f}" fill="none" stroke="{rim}" stroke-width="4"/>'
            f'<text y="{r*.3:.0f}" text-anchor="middle" font-family="Fredoka,Arial,sans-serif" font-weight="700" font-size="{r*.8:.0f}" fill="{K}">{label}</text></g>')

def note(x, y, label, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-110" y="-50" width="220" height="100" rx="10" fill="#9fdc9a" stroke="{K}" stroke-width="5"/>'
            f'<rect x="-96" y="-38" width="192" height="76" rx="6" fill="none" stroke="#3f8f3a" stroke-width="4"/><ellipse cx="0" cy="0" rx="30" ry="30" fill="#cdeec9" stroke="#3f8f3a" stroke-width="4"/>'
            f'<text x="-70" y="-6" text-anchor="middle" font-family="Fredoka,Arial,sans-serif" font-weight="700" font-size="30" fill="#2e6b2a">{label}</text>'
            f'<text x="70" y="30" text-anchor="middle" font-family="Fredoka,Arial,sans-serif" font-weight="700" font-size="30" fill="#2e6b2a">{label}</text></g>')

COINS = {"penny": (44, "1¢", "#d98a4b", "#b5652a"), "nickel": (52, "5¢", "#c9d1d9", "#9aa3ad"),
         "dime": (38, "10¢", "#dfe5ea", "#9aa3ad"), "quarter": (60, "25¢", "#c9d1d9", "#9aa3ad")}
BGS = ["#fff3d6", "#e9f6ff", "#f3ecff", "#e8f7e0", "#fff0f0", "#fff6cc", "#e6f4ff", "#fdf0ff"]

def scene(i, drop):
    return svg(BGS[i], f'<rect x="-10" y="480" width="620" height="130" fill="#d9a86c" stroke="{K}" stroke-width="6"/>'
               + part("bob", drop) + f'<path d="M300 210 V240" stroke="{K}" stroke-width="5" stroke-dasharray="6 10" opacity=".5"/>' + pig(300, 500, 1.15))

pages = {}
pages["cover"] = svg("#fff3d6", stars([(90, 90, 1.1), (510, 80, 1.2), (520, 300, .8)], "#ffb627") + f'<rect x="-10" y="480" width="620" height="130" fill="#d9a86c" stroke="{K}" stroke-width="6"/>'
    + part("bob", coin(300, 100, 54, "25¢")) + pig(300, 500, 1.15))
for i, k in enumerate(("penny", "nickel", "dime", "quarter")):
    r, lab, c, rim = COINS[k]
    pages[f"p{i+3}"] = scene(i, coin(300, 120, r, lab, c, rim))
for i, lab in enumerate(("$1", "$5", "$10")):
    pages[f"p{i+7}"] = scene(i + 4, note(300, 120, lab, 1.15))
# p10 money: a happy pile of coins and notes beside the pig
pile = (note(470, 520, "$5", .7, -10) + note(500, 490, "$10", .7, 8) + note(120, 520, "$1", .7, 6)
        + coin(130, 470, 30, "1¢", "#d98a4b", "#b5652a") + coin(190, 520, 34, "5¢") + coin(420, 545, 26, "10¢", "#dfe5ea") + coin(520, 430, 38, "25¢"))
pages["p10"] = svg("#e9fbe9", stars([(80, 80, 1.2), (520, 70, 1.3), (300, 40, .9), (80, 250, .8), (530, 230, .8)], "#ffb627")
    + f'<rect x="-10" y="480" width="620" height="130" fill="#d9a86c" stroke="{K}" stroke-width="6"/>' + pig(300, 460, 1.0) + pile)

save("i-save-money", pages)
