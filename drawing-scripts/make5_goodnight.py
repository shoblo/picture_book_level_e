"""Our Good Night Story — new pictures for Picture books 5th.
Zoe and Mom choose books, cuddly book buddies and chairs for bedtime reading.  Their spotty dog Lucky wants
to join in: he barks, brings his own bone book and a pink pillow, climbs onto the chair, and is read to until
he falls asleep.  Moving parts: eyes blink, Lucky's tail wags, the lamp glows (twinkle), z's and stars twinkle."""
from b5lib import *

ZOE, MOM = "zoe", "mom"

def lucky(x, y, s=.6, flip=False, sleepy=False):
    """Lucky: a white dog with black ears and a red collar (b4lib fluffy)"""
    return fluffy(x, y, s, ear="#2b2118", collar="#ef4b3c", flip=flip, sleepy=sleepy)

def bookshelf(x, y, w=260, h=300):
    cols = ("#ef4b3c", "#2f9be1", "#ffd23f", "#3fbf7f", "#7c4dff", "#ff8a1f", "#ff5fa2")
    g = f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="#a0683a" {O}/>'
    for row in range(3):
        sy = y - h + 20 + row * (h - 20) / 3
        g += f'<rect x="{x + 14}" y="{sy:.0f}" width="{w - 28}" height="{(h - 20) / 3 - 16:.0f}" fill="#7a4f2a"/>'
        bx = x + 20
        k = row * 3
        while bx < x + w - 40:
            bw = 18 + (k * 7) % 14
            g += f'<rect x="{bx}" y="{sy + 10:.0f}" width="{bw}" height="{(h - 20) / 3 - 26:.0f}" fill="{cols[k % len(cols)]}" stroke="{K}" stroke-width="3"/>'
            bx += bw + 4; k += 1
    return g

def rocker(x, y, s=1, c="#e8b468"):
    """a child's rocking chair seen from the side-front, runners on y"""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-110 -10 Q0 30 110 -10" fill="none" stroke="{K}" stroke-width="18"/><path d="M-110 -10 Q0 30 110 -10" fill="none" stroke="{c}" stroke-width="10"/>'
            f'<path d="M-70 4 V-120 M70 4 V-120 M-70 -230 V-120 M-30 -230 V-130 M10 -230 V-130 M50 -230 V-130" stroke="{K}" stroke-width="14"/>'
            f'<path d="M-70 4 V-120 M70 4 V-120 M-70 -230 V-120 M-30 -230 V-130 M10 -230 V-130 M50 -230 V-130" stroke="{c}" stroke-width="7"/>'
            f'<rect x="-84" y="-134" width="168" height="24" rx="8" fill="{c}" {O4}/><rect x="-80" y="-244" width="150" height="22" rx="8" fill="{c}" {O4}/></g>')

def booklet(x, y, s=1, c="#2f9be1", rot=0, cover=""):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-50" y="-36" width="100" height="72" rx="6" fill="{c}" {O}/><path d="M0 -36 V36" stroke="{K}" stroke-width="4"/>{cover}</g>'

def bonebook(x, y, s=1, rot=-10):
    bone = f'<path d="M-30 0 H30" stroke="#fff" stroke-width="12"/>' + "".join(f'<circle cx="{bx}" cy="{by}" r="7" fill="#fff"/>' for bx in (-30, 30) for by in (-6, 6))
    return booklet(x, y, s, "#ffd23f", rot, bone)

def bunny_toy(x, y, s=1, c="#ff9fc0"):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="-16" cy="-110" rx="12" ry="40" fill="{c}" {O4}/><ellipse cx="16" cy="-110" rx="12" ry="40" fill="{c}" {O4}/>'
            f'<ellipse cx="0" cy="-30" rx="40" ry="34" fill="{c}" {O4}/><circle cx="0" cy="-72" r="30" fill="{c}" {O4}/><circle cx="-10" cy="-76" r="4" fill="{K}"/><circle cx="10" cy="-76" r="4" fill="{K}"/></g>')

def pillow(x, y, s=1, c="#ff9fc0"):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-80 -10 Q-90 -60 -40 -56 Q0 -70 40 -56 Q90 -60 80 -10 Q86 30 40 26 Q0 36 -40 26 Q-86 30 -80 -10 Z" fill="{c}" {O}/></g>'

def lamp(x, y):
    return (f'<rect x="{x - 40}" y="{y - 14}" width="80" height="14" rx="6" fill="#3d4b5c" {O4}/><rect x="{x - 5}" y="{y - 150}" width="10" height="140" fill="#3d4b5c" {O4}/>'
            + part("twinkle", f'<path d="M{x - 50} {y - 150} L{x - 30} {y - 210} H{x + 30} L{x + 50} {y - 150} Z" fill="#fff3b0" {O}/>'))

def cosyroom(wall="#c9c2ea", floor="#a89cd6", window=None):
    return room(wall, floor, 470, window)

def armchair_seated(who, x, y, s=1, c="#fff1c9", c2="#f2dca0", book=""):
    """a grown-up sitting in a big armchair: body behind the chair back, head above it"""
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-130" y="-300" width="260" height="210" rx="50" fill="{c2}" {O}/></g>'
            + cut_below(bust(who, x, y - 300 * s, .5 * s), y - 120 * s, f"seat{x}")
            + f'<g transform="translate({x} {y}) scale({s})"><rect x="-140" y="-130" width="280" height="70" rx="20" fill="{c}" {O}/><rect x="-170" y="-200" width="60" height="170" rx="26" fill="{c}" {O}/>'
            f'<rect x="110" y="-200" width="60" height="170" rx="26" fill="{c}" {O}/><rect x="-140" y="-60" width="280" height="40" rx="10" fill="{c2}" {O}/></g>' + book)

P = {}
# cover: Mom reads in the big armchair, Zoe in her rocker, Lucky sitting between them
P["cover"] = svg("#c9c2ea", cosyroom(window=(400, 60)) + lamp(80, 470) + armchair_seated(MOM, 420, 580, .9, book=booklet(420, 430, .9, "#3fbf7f"))
    + rocker(170, 590, .8) + cut_below(bust(ZOE, 170, 330, .42), 490, "zcov") + booklet(170, 450, .7, "#ef4b3c") + lucky(300, 590, .55))

# p3 I choose a book. Mom chooses a book.  At the tall bookshelf Zoe reaches up, Mom pulls out a blue book
P["p3"] = svg("#f2d7b0", room("#f2d7b0", "#c98a4b", 480) + bookshelf(60, 480, 300, 380) + person(MOM, 440, 590, .7, wave=True, over=booklet(128, -540, .6, "#2f9be1"))
    + kid(ZOE, 250, 590, .5, wave=True) + lucky(130, 590, .4))

# p4 I choose a book buddy. Mom chooses a book buddy.  At the toy box: Zoe holds a teddy, Mom a pink bunny
P["p4"] = svg("#ffd9b8", room("#ffd9b8", "#c98a4b", 470) + toybox(300, 590, 1.0)
    + person(ZOE, 140, 590, .56, over=teddy(-92, -200, .5)) + person(MOM, 460, 590, .66, wave=True, over=bunny_toy(128, -480, .7)))

# p5 I choose a chair. Mom chooses a chair.  The little rocking chair and the big comfy armchair side by side
P["p5"] = svg("#c9c2ea", cosyroom() + rocker(180, 590, 1.0) + armchair(430, 590, 1.0, "#fff1c9", "#f2dca0") + kid(ZOE, 300, 590, .4, wave=True)
    + heart(180, 150, .6) + heart(430, 120, .6))

# p6 We read our books. "Woof! Woof!" says Lucky. "Not now, Lucky," I say. "We're reading."  Lucky barks up at them
P["p6"] = svg("#c9c2ea", cosyroom(window=(420, 50)) + armchair_seated(MOM, 430, 590, .8, book=booklet(430, 460, .8, "#2f9be1"))
    + rocker(160, 590, .8) + cut_below(bust(ZOE, 160, 330, .42), 490, "z6") + booklet(160, 450, .7, "#ef4b3c")
    + lucky(300, 590, .6) + soundword(300, 180, "WOOF!", 56, "#fff", burst="#ff8a1f"))

# p7 Lucky brings a book. Lucky brings a book buddy.  Lucky trots in with a bone book and drags a pink pillow
P["p7"] = svg("#e8a06b", f'<rect width="600" height="600" fill="#e8a06b"/><rect y="470" width="600" height="130" fill="#c98a4b"/>'
    + pillow(170, 560, 1.2) + lucky(370, 590, .9) + bonebook(370, 470, .8))

# p8 Lucky climbs up on the chair. "I think Lucky wants to read, too," I say.  Lucky scrambles onto the rocker; Zoe laughs
P["p8"] = svg("#b9cdf2", room("#b9cdf2", "#a89cd6", 470) + rocker(260, 590, 1.0) + lucky(260, 464, .55) + bonebook(320, 400, .5, 10)
    + kid(ZOE, 470, 590, .55, wave=True))

# p9 We read to Lucky.  All three squeezed into the armchair, the bone book open on Mom's lap
P["p9"] = svg("#c9c2ea", cosyroom() + armchair_seated(MOM, 300, 590, 1.15, book=booklet(300, 420, 1.2, "#ffd23f"))
    + cut_below(bust(ZOE, 430, 330, .42), 450, "z9") + lucky(170, 440, .45) + heart(300, 120, .6))

# p10 "Good night, Lucky."  Night: Lucky asleep on the rocker; Zoe and Mom wave from the lit doorway
P["p10"] = svg("#6f62b0", room("#6f62b0", "#5a4f94", 470) + f'<rect x="60" y="60" width="140" height="130" fill="#2f3a6b" {O}/>' + moon(130, 120, 30)
    + f'<rect x="330" y="150" width="200" height="320" fill="#fff3b0" {O}/>' + person(MOM, 470, 470, .5, wave=True) + kid(ZOE, 390, 470, .36, wave=True)
    + rocker(180, 590, .95) + lucky(180, 476, .5, sleepy=True) + part("twinkle", text(250, 360, "z", 40, "#fff") + text(275, 330, "z", 30, "#fff")))

save("our-good-night-story", P)
