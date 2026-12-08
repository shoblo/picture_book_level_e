"""Yummy, Yummy — new pictures for Picture books 4th.
Leo at the kitchen table, trying food after food: popcorn, pizza, bread and jam, apples and bananas, corn on the cob,
carrots and peas, cookies and milk — all yummy. Lima beans: yucky!
Moving parts: eyes blink, popcorn and food bob, hearts and "yuck" lines twinkle."""
from b4lib import *
import fruits as FR

def scene(expr, food_, bg="#fff4e0", extra=""):
    """Leo behind the table with the food on a plate in front of him"""
    return svg(bg, room(bg, "#c9a77a", 470, window=(410, 50)) + cut_below(bust("leo", 300, 280, .55, expr), 440, "leo") + table(300, 600, 520, 160, "#e8b468") + food_ + extra)

def glass_milk(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 -100 H30 L24 0 H-24 Z" fill="#ffffff" {O}/><path d="M-30 -100 H30" stroke="{K}" stroke-width="4"/></g>'
def popcorn(x, y, s=1):
    pops = "".join(f'<circle cx="{px}" cy="{py}" r="18" fill="#fff6dc" {O4}/>' for px, py in ((-40, -130), (-10, -150), (24, -138), (50, -120), (-20, -112), (14, -110)))
    return f'<g transform="translate({x} {y}) scale({s})">{pops}<path d="M-60 -110 L-44 0 H44 L60 -110 Z" fill="#fff" {O}/>' + "".join(f'<path d="M{sx} -110 L{sx*.72:.0f} 0" stroke="#ef4b3c" stroke-width="14"/>' for sx in (-36, 0, 36)) + '</g>'
def pizza(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-90 -20 L90 -20 L0 70 Z" fill="#ffd27a" {O}/><path d="M-96 -30 H96" stroke="#c98a3a" stroke-width="24"/>' + "".join(f'<circle cx="{px}" cy="{py}" r="12" fill="#ef4b3c" {O4}/>' for px, py in ((-30, 0), (20, 4), (0, 34))) + '</g>'
def toast_jam(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 40 V-40 Q-80 -80 -40 -80 Q0 -100 40 -80 Q80 -80 70 -40 V40 Z" fill="#f2c88a" {O}/><path d="M-50 30 V-30 Q-56 -60 -26 -62 Q0 -76 26 -62 Q56 -60 50 -30 V30 Z" fill="#7c4dff"/></g>'
def corncob(x, y, s=1):
    return (f'<g transform="translate({x} {y}) rotate(-15) scale({s})"><rect x="-110" y="-30" width="220" height="60" rx="30" fill="#ffd23f" {O}/>'
            + "".join(f'<path d="M{cx} -28 V28" stroke="#e0a91a" stroke-width="4"/>' for cx in range(-90, 100, 20)) + '</g>')
def carrots_peas(x, y):
    car = "".join(f'<g transform="translate({x+dx} {y-10}) rotate({r})"><path d="M-8 -30 L8 -30 L0 30 Z" fill="#ff9f1c" {O4}/><path d="M0 -30 l-6 -14 M0 -30 l6 -14" stroke="#3f8f3a" stroke-width="4"/></g>' for dx, r in ((-50, 60), (-30, 80), (-60, 100)))
    peas = "".join(f'<circle cx="{x+dx}" cy="{y+dy}" r="9" fill="#6cc04a" {O4}/>' for dx, dy in ((20, -10), (40, -14), (30, 4), (55, 0), (15, 8), (45, 14)))
    return car + peas
def cookies(x, y):
    return "".join(f'<circle cx="{x+dx}" cy="{y}" r="30" fill="#d99a52" {O4}/>' + "".join(f'<circle cx="{x+dx+cx}" cy="{y+cy}" r="4" fill="#5a3418"/>' for cx, cy in ((-10, -8), (8, 4), (-4, 12))) for dx in (-40, 20))
def beans(x, y):
    return "".join(f'<ellipse cx="{x+dx}" cy="{y+dy}" rx="14" ry="9" fill="#c9e08a" {O4}/>' for dx, dy in ((-40, -6), (-16, 4), (8, -8), (30, 6), (-24, -18), (16, 12), (40, -14)))

yum = lambda: heart(470, 220, .7) + heart(130, 200, .5, "#ff5fa2")

P = {}
# cover: Leo with a big plate of his favourites
P["cover"] = scene("excited", plate(300, 470, 150, pizza(250, 455, .5) + toast_jam(340, 460, .4)) + popcorn(470, 440, .6), extra=yum())

P["p3"] = scene("excited", part("bob", popcorn(300, 470, .9)), extra=yum())
P["p4"] = scene("happy", plate(300, 470, 120, pizza(300, 460, .8)), "#ffefe6", yum())
P["p5"] = scene("excited", plate(300, 470, 120, toast_jam(300, 455, .7)), "#f2ecff", yum())
P["p6"] = scene("happy", plate(300, 470, 140, FR.fruit("apple", 240, 450, .5, False) + B3.banana(340, 450, .5, -20)), "#e9f7ef", yum())
P["p7"] = scene("excited", plate(300, 470, 140, corncob(300, 455, .9)), "#fff9d6", yum())
P["p8"] = scene("smile", plate(300, 470, 120, carrots_peas(300, 460)), "#e6f7e0", yum())
P["p9"] = scene("happy", plate(260, 470, 100, cookies(260, 458)) + glass_milk(440, 470, .9), "#fff4e0", yum())
yuck = part("twinkle", f'<path d="M200 230 l-20 -14 M196 250 h-24 M400 230 l20 -14 M404 250 h24" stroke="{K}" stroke-width="5"/>')
P["p10"] = scene("mad", plate(300, 470, 120, beans(300, 460)), "#e3eef0", yuck)

save("yummy-yummy", P)
