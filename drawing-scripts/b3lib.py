"""Shared drawings for "Picture books 3rd" (RAZ level B).

borrow(file, names) copies drawing functions (and the constants they need) from an older
make_*.py without running that script.  The rest are new characters and props for level B.
Moving parts use the classes index.html animates: blink, wag, flap, flapR, spin, bob,
twinkle, talk, tilt, drift (pivot with --o via part(cls, body, "x% y%"))."""
import ast, os, math
import common
from pb3 import K, S, svg, save, part, eyes, stars, hills, cloud, sun, shadow, grass

HERE = os.path.dirname(os.path.abspath(__file__))
O = f'stroke="{K}" stroke-width="6"'
O4 = f'stroke="{K}" stroke-width="4"'
FONT = 'font-family="Fredoka,Arial,sans-serif" font-weight="700"'

def borrow(fn, names):
    """return {name: function} copied from an older script, with its simple top-level constants"""
    g = dict(FONT="Fredoka, Arial, sans-serif", K=K, S=S, part=part, eyes=eyes, math=math, svg=svg, cloud=cloud, sun=sun, shadow=shadow, stars=stars, hills=hills, grass=grass)
    path = os.path.join(HERE, fn)
    tree = ast.parse(open(path).read())
    for node in tree.body:
        if isinstance(node, ast.Assign):
            try: exec(compile(ast.Module([node], []), path, "exec"), g)
            except Exception: pass
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and (node.name in names or node.name.startswith("_")):
            exec(compile(ast.Module([node], []), path, "exec"), g)
    return {n: g[n] for n in names}

# ---------------- small props ----------------
def bubble(x, y, text, size=44, tail="left", c="#fff"):
    """speech bubble with a word in it; (x, y) = centre. tail: left / right (points down that side)"""
    w = max(90, len(text) * size * .62 + 40); h = size * 1.7
    tx = -w * .25 if tail == "left" else w * .25
    d = -1 if tail == "left" else 1
    return part("bob", f'<g transform="translate({x} {y})">'
                f'<path d="M{tx-14*d:.0f} {h/2-6:.0f} L{tx-34*d:.0f} {h/2+34:.0f} L{tx+16*d:.0f} {h/2-6:.0f} Z" fill="{c}" {O}/>'
                f'<rect x="{-w/2:.0f}" y="{-h/2:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{h/2:.0f}" fill="{c}" {O}/>'
                f'<path d="M{tx-12*d:.0f} {h/2-9:.0f} L{tx+14*d:.0f} {h/2-9:.0f}" stroke="{c}" stroke-width="8"/>'
                f'<text x="0" y="{size*.36:.0f}" text-anchor="middle" {FONT} font-size="{size}" fill="{K}">{text}</text></g>', "50% 100%")

def notes(pts, c="#7c4dff"):
    return "".join(part("twinkle", f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-46 L30 -54 V-8" fill="none" stroke="{K}" stroke-width="5"/>'
                   f'<ellipse cx="-8" cy="2" rx="12" ry="9" fill="{c}" {O4}/><ellipse cx="22" cy="-6" rx="12" ry="9" fill="{c}" {O4}/></g>') for x, y, s in pts)

def lines(x, y, n=3, ang=0, ln=40, c=K):
    """motion / noise lines fanning out from x,y"""
    out = ""
    for i in range(n):
        a = math.radians(ang + (i - (n - 1) / 2) * 22)
        out += f'<path d="M{x+math.cos(a)*10:.0f} {y+math.sin(a)*10:.0f} L{x+math.cos(a)*(10+ln):.0f} {y+math.sin(a)*(10+ln):.0f}" stroke="{c}" stroke-width="7"/>'
    return part("twinkle", out)

def zzz(x, y, s=1):
    return part("drift", "".join(f'<text x="{x+i*30*s:.0f}" y="{y-i*36*s:.0f}" {FONT} font-size="{(40+i*12)*s:.0f}" fill="#7c4dff" stroke="{K}" stroke-width="2">Z</text>' for i in range(3)))

def bush(x, y, s=1, c="#6cc04a"):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 0 Q-90 -50 -40 -60 Q-20 -100 20 -80 Q70 -90 70 -40 Q100 -10 70 0 Z" fill="{c}" {O}/></g>'

def tree(x, y, s=1, top="#5bbf4a", fruit=None):
    f = "".join(f'<circle cx="{fx}" cy="{fy}" r="15" fill="{fruit}" {O4}/><path d="M{fx} {fy-15} l3 -8" stroke="{K}" stroke-width="4"/>' for fx, fy in ((-60, -190), (40, -230), (70, -160), (-20, -140), (-80, -250), (10, -290))) if fruit else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-22 0 L-14 -150 H14 L22 0 Z" fill="#9a6235" {O}/>'
            f'<path d="M-130 -170 Q-150 -260 -70 -290 Q-40 -360 30 -330 Q120 -330 120 -250 Q160 -180 100 -140 Q40 -110 -20 -130 Q-110 -110 -130 -170 Z" fill="{top}" {O}/>{f}</g>')

def rock(x, y, s=1, c="#b8b0a6"):
    return f'<path transform="translate({x} {y}) scale({s})" d="M-90 0 Q-100 -50 -50 -70 Q0 -100 50 -70 Q100 -50 90 0 Z" fill="{c}" {O}/>'

def waves(y, c="#5ac8f5", c2="#8fdcff"):
    return (f'<path d="M-10 {y} q40 -24 80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 V610 H-10 Z" fill="{c}" {O}/>'
            + part("drift", "".join(f'<path d="M{x} {y+50+k*60} q20 -12 40 0 t40 0" fill="none" stroke="{c2}" stroke-width="6"/>' for k, x in enumerate((80, 380, 160, 440)))))

# ---------------- animals ----------------
def fish(x, y, s=1, c="#ff7a1a", c2="#ffd23f", flip=False, scales=True):
    f = -1 if flip else 1
    sc = "".join(f'<path d="M{sx} {sy} q12 12 0 24" fill="none" stroke="{c2}" stroke-width="5"/>' for sx in (-30, -10, 10) for sy in (-30, -6, 18) if not (sx == 10 and sy == -30)) if scales else ""
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})">'
            + part("wag", f'<path d="M-60 0 L-110 -40 Q-96 0 -110 40 Z" fill="{c}" {O}/>', "100% 50%")
            + f'<path d="M-10 -40 Q10 -80 40 -46 Z" fill="{c2}" {O}/><ellipse rx="72" ry="50" fill="{c}" {O}/>{sc}'
            + f'<path d="M30 -46 Q10 0 30 46" fill="none" stroke="{K}" stroke-width="4" opacity=".4"/>'
            + part("blink", f'<circle cx="44" cy="-12" r="13" fill="#fff" {O4}/><circle cx="47" cy="-12" r="6" fill="{K}"/>')
            + f'<path d="M60 16 Q66 22 72 14" fill="none" stroke="{K}" stroke-width="4"/></g>')

def snake(x, y, s=1, c="#3fbf7f", c2="#ffd23f", flip=False, tongue=True):
    """a wavy snake lying on the ground, head on the right; (x, y) = middle of its body"""
    f = -1 if flip else 1
    d = "M-180 20 Q-140 -50 -90 10 T0 10 T90 0"
    spots = "".join(f'<circle cx="{px}" cy="{py}" r="7" fill="{c2}"/>' for px, py in ((-160, -4), (-120, -14), (-70, 22), (-30, 30), (30, -4), (60, -2)))
    t = part("talk", f'<path d="M156 -24 h26 l10 -8 M182 -24 l10 6" fill="none" stroke="#ef4b3c" stroke-width="5"/>', "0% 50%") if tongue else ""
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})">'
            + part("wag", f'<path d="M-180 20 Q-200 40 -230 30" fill="none" stroke="{K}" stroke-width="24"/><path d="M-180 20 Q-200 40 -230 30" fill="none" stroke="{c}" stroke-width="12"/>', "100% 0%")
            + f'<path d="{d}" fill="none" stroke="{K}" stroke-width="48"/><path d="{d}" fill="none" stroke="{c}" stroke-width="36"/>{spots}'
            + f'<path d="M80 6 Q100 -40 140 -40 Q176 -38 172 -16 Q168 6 120 10 Z" fill="{c}" {O}/>' + t
            + part("blink", f'<circle cx="138" cy="-26" r="7" fill="{K}"/><circle cx="140" cy="-28" r="2.5" fill="#fff"/>') + '</g>')

def hedgehog(x, y, s=1, flip=False):
    f = -1 if flip else 1
    sp = []
    for i in range(15):
        a = math.radians(200 + i * 10)
        r0, r1 = 74, 106
        sp.append(f'{math.cos(a)*r1-10:.0f},{math.sin(a)*r1-10:.0f} {math.cos(a+.09)*r0-10:.0f},{math.sin(a+.09)*r0-10:.0f}')
    spikes = f'<polygon points="-84,0 {" ".join(sp)} 70,-10" fill="#7a5230" {O}/>'
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})">' + shadow(0, 2, 90)
            + spikes + f'<path d="M-80 0 Q-80 -80 -10 -84 Q60 -84 70 -10 Z" fill="#9b6b40" stroke="{K}" stroke-width="4"/>'
            + f'<path d="M30 -60 Q90 -60 118 -16 Q100 0 40 0 Z" fill="#f2d6aa" {O}/><circle cx="118" cy="-18" r="10" fill="{K}"/>'
            + part("blink", f'<circle cx="74" cy="-36" r="7" fill="{K}"/><circle cx="76" cy="-38" r="2.5" fill="#fff"/>')
            + f'<circle cx="42" cy="-58" r="10" fill="#e8b98a" {O4}/><ellipse cx="-40" cy="0" rx="16" ry="9" fill="#5a3a20"/><ellipse cx="30" cy="0" rx="16" ry="9" fill="#5a3a20"/></g>')

def urchin(x, y, s=1, c="#b04fd8"):
    sp = "".join(f'<path d="M0 0 L{math.cos(i*math.pi/10)*70:.0f} {math.sin(i*math.pi/10)*70-0:.0f}" stroke="{K}" stroke-width="9"/><path d="M0 0 L{math.cos(i*math.pi/10)*66:.0f} {math.sin(i*math.pi/10)*66:.0f}" stroke="{c}" stroke-width="4"/>' for i in range(10, 21))
    return f'<g transform="translate({x} {y}) scale({s})">' + part("twinkle", sp) + f'<path d="M-44 0 A44 40 0 0 1 44 0 Z" fill="{c}" {O}/></g>'

def armadillo(x, y, s=1, flip=False, c="#b9a07e", c2="#8f7656"):
    f = -1 if flip else 1
    bands = "".join(f'<path d="M{bx} -112 Q{bx+8} -60 {bx} -24" fill="none" stroke="{c2}" stroke-width="6"/>' for bx in (-60, -36, -12, 12, 36))
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})">' + shadow(0, 4, 110)
            + part("wag", f'<path d="M-96 -40 Q-150 -30 -160 -4" fill="none" stroke="{K}" stroke-width="22"/><path d="M-96 -40 Q-150 -30 -160 -4" fill="none" stroke="{c}" stroke-width="10"/>', "100% 0%")
            + "".join(f'<rect x="{lx}" y="-34" width="26" height="36" rx="10" fill="#d8c3a0" {O}/>' for lx in (-70, -30, 20, 56))
            + f'<path d="M-104 -24 Q-110 -130 0 -132 Q106 -130 100 -24 Z" fill="{c}" {O}/>{bands}'
            + f'<path d="M-104 -24 H100" stroke="{K}" stroke-width="6"/>'
            + part("tilt", f'<path d="M86 -70 Q140 -90 180 -40 Q150 -20 96 -30 Z" fill="#d8c3a0" {O}/><path d="M100 -76 L96 -120 L122 -82 Z" fill="#e6b9a0" {O}/>'
                   f'<circle cx="180" cy="-40" r="8" fill="{K}"/>' + part("blink", f'<circle cx="128" cy="-66" r="7" fill="{K}"/>'), "10% 80%") + '</g>')

def beetle(x, y, s=1, c="#2f9be1", rot=0):
    legs = "".join(f'<path d="M{sx*40} {ly} q{sx*30} {-10} {sx*44} {ly/2+10:.0f}" fill="none" stroke="{K}" stroke-width="7"/>' for sx in (-1, 1) for ly in (-20, 10, 40))
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + part("wag", legs, "50% 50%")
            + f'<path d="M-14 -70 Q-30 -110 -40 -100 M14 -70 Q30 -110 40 -100" fill="none" stroke="{K}" stroke-width="6"/>'
            + f'<ellipse cx="0" cy="-60" rx="30" ry="22" fill="#2b3340" {O}/>'
            + f'<ellipse cx="0" cy="12" rx="54" ry="70" fill="{c}" {O}/><path d="M0 -56 V80" stroke="{K}" stroke-width="5"/>'
            + f'<ellipse cx="-22" cy="-14" rx="10" ry="22" fill="#fff" opacity=".45"/>'
            + part("blink", '<circle cx="-12" cy="-66" r="5" fill="#fff"/><circle cx="12" cy="-66" r="5" fill="#fff"/>') + '</g>')

def tortoise(x, y, s=1, flip=False, shell="#3f8f3a", skin="#9ccf5a"):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})">' + shadow(0, 4, 100)
            + "".join(f'<rect x="{lx}" y="-36" width="28" height="38" rx="12" fill="{skin}" {O}/>' for lx in (-70, -30, 24, 58))
            + part("tilt", f'<path d="M80 -50 Q100 -96 140 -86 Q166 -76 156 -48 Q140 -30 96 -36 Z" fill="{skin}" {O}/>'
                   + part("blink", f'<circle cx="136" cy="-70" r="7" fill="{K}"/>') + f'<path d="M140 -52 Q150 -48 156 -54" fill="none" stroke="{K}" stroke-width="4"/>', "0% 100%")
            + f'<path d="M-100 -26 Q-100 -140 0 -140 Q100 -140 100 -26 Z" fill="{shell}" {O}/>'
            + f'<path d="M-30 -110 L30 -110 L46 -70 L0 -44 L-46 -70 Z M-30 -110 L-60 -120 M30 -110 L60 -120 M-46 -70 L-90 -60 M46 -70 L90 -60 M0 -44 V-28" fill="none" stroke="{K}" stroke-width="5"/>'
            + f'<path d="M-104 -26 H104" stroke="{K}" stroke-width="10"/><path d="M-104 -26 H104" stroke="#e6c35a" stroke-width="4"/></g>')

def hermit(x, y, s=1, shell="#ffb86b"):
    """hermit crab in a twisty shell"""
    return (f'<g transform="translate({x} {y}) scale({s})">' + shadow(0, 2, 70)
            + part("wag", f'<path d="M50 -20 q30 -10 40 -40 q14 4 8 20 q14 -6 14 10 q-10 24 -40 22 Z" fill="#ef4b3c" {O}/>', "0% 100%")
            + "".join(f'<path d="M{lx} -10 q14 4 20 16" fill="none" stroke="{K}" stroke-width="12"/><path d="M{lx} -10 q14 4 20 16" fill="none" stroke="#ef4b3c" stroke-width="5"/>' for lx in (30, 50))
            + f'<path d="M40 -34 L56 -80 M60 -30 L82 -72" stroke="{K}" stroke-width="5"/>'
            + part("blink", f'<circle cx="56" cy="-82" r="9" fill="#fff" {O4}/><circle cx="57" cy="-82" r="4" fill="{K}"/><circle cx="82" cy="-74" r="9" fill="#fff" {O4}/><circle cx="83" cy="-74" r="4" fill="{K}"/>')
            + f'<path d="M-80 0 Q-90 -90 -10 -110 Q50 -110 50 -40 Q50 0 10 0 Z" fill="{shell}" {O}/>'
            + f'<path d="M-50 -20 Q-56 -80 0 -84 Q30 -80 26 -44 Q20 -20 -10 -24" fill="none" stroke="{K}" stroke-width="5"/></g>')

def clam(x, y, s=1, c="#ff8fb1"):
    ribs = "".join(f'<path d="M0 0 L{math.cos(a)*76:.0f} {-abs(math.sin(a))*60:.0f}" stroke="{K}" stroke-width="3" opacity=".5"/>' for a in [math.pi * (i + 1) / 8 for i in range(7)])
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-80 0 Q0 40 80 0 Z" fill="{c}" {O}/>'
            + f'<circle cx="0" cy="-4" r="16" fill="#fff" {O4}/>'
            + part("tilt", f'<path d="M-80 0 Q-80 -70 0 -70 Q80 -70 80 0 Z" fill="{c}" {O}/>{ribs}', "100% 100%") + '</g>')

def puffer(x, y, s=1, c="#ffd23f"):
    sp = "".join(f'<path d="M{math.cos(a)*58:.0f} {math.sin(a)*58:.0f} L{math.cos(a)*80:.0f} {math.sin(a)*80:.0f}" stroke="{K}" stroke-width="7"/>' for a in [i * math.pi / 8 for i in range(16)])
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("twinkle", sp)
            + part("wag", f'<path d="M-60 0 L-96 -24 V24 Z" fill="{c}" {O}/>', "100% 50%")
            + f'<circle r="62" fill="{c}" {O}/><path d="M-40 20 Q0 56 40 20 Q0 62 -40 20" fill="#fff6d0"/>'
            + part("blink", f'<circle cx="24" cy="-16" r="14" fill="#fff" {O4}/><circle cx="28" cy="-16" r="7" fill="{K}"/>')
            + f'<ellipse cx="56" cy="10" rx="8" ry="10" fill="#ef4b3c" {O4}/></g>')

def camel(x, y, s=1, flip=False, c="#d9a25a", c2="#b57d3a"):
    """walking camel, side view facing right; feet at y=0"""
    f = -1 if flip else 1
    def leg(lx, ang, cls):
        return part(cls, f'<path d="M{lx} -150 L{lx} -14" stroke="{K}" stroke-width="30"/><path d="M{lx} -150 L{lx} -14" stroke="{c}" stroke-width="18"/>'
                    f'<ellipse cx="{lx+6}" cy="-8" rx="20" ry="10" fill="{c2}" {O4}/>', f"{50}% 0%")
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})">' + shadow(0, 2, 140)
            + leg(-70, 0, "wag") + leg(60, 0, "tilt")
            + part("wag", f'<path d="M-120 -190 Q-150 -150 -140 -100" fill="none" stroke="{K}" stroke-width="12"/>', "0% 0%")
            + f'<path d="M-130 -150 Q-140 -230 -80 -240 Q-50 -320 0 -250 Q40 -320 80 -240 Q130 -230 120 -150 Q100 -120 -100 -120 Z" fill="{c}" {O}/>'
            + leg(-40, 0, "tilt") + leg(84, 0, "wag")
            + part("tilt", f'<path d="M100 -190 Q150 -220 160 -300 L200 -300 Q200 -220 130 -150 Z" fill="{c}" {O}/>'
                   f'<path d="M150 -310 Q170 -350 230 -330 Q262 -316 250 -290 Q230 -280 190 -284 Z" fill="{c}" {O}/>'
                   f'<path d="M168 -338 L160 -360 L180 -344" fill="{c2}" {O4}/>' + part("blink", f'<circle cx="200" cy="-318" r="7" fill="{K}"/><path d="M190 -330 h20" stroke="{K}" stroke-width="4"/>')
                   + f'<path d="M236 -296 Q244 -292 250 -298" fill="none" stroke="{K}" stroke-width="4"/>', "20% 100%") + '</g>')

def horse(x, y, s=1, flip=False, c="#a8643a", mane="#4a2a14"):
    """galloping horse facing right; (x, y) = ground under its middle"""
    f = -1 if flip else 1
    def leg(d, cls, o):
        return part(cls, f'<path d="{d}" fill="none" stroke="{K}" stroke-width="30"/><path d="{d}" fill="none" stroke="{c}" stroke-width="18"/>', o)
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})">' + shadow(0, 2, 130)
            + leg("M-90 -140 L-150 -80 L-170 -60", "wag", "90% 0%") + leg("M80 -140 L150 -110 L170 -70", "tilt", "0% 0%")
            + part("wag", f'<path d="M-120 -170 Q-200 -170 -210 -90 Q-170 -120 -150 -110 Q-180 -150 -120 -150 Z" fill="{mane}" {O}/>', "100% 30%")
            + f'<ellipse cx="0" cy="-170" rx="140" ry="62" fill="{c}" {O}/>'
            + leg("M-70 -130 L-110 -50 L-90 -20", "tilt", "50% 0%") + leg("M90 -130 L120 -60 L170 -50", "wag", "0% 0%")
            + part("tilt", f'<path d="M90 -200 Q120 -280 170 -300 L200 -250 Q150 -230 140 -150 Z" fill="{c}" {O}/>'
                   f'<path d="M160 -310 Q200 -330 250 -280 Q270 -250 240 -236 Q210 -236 180 -250 Z" fill="{c}" {O}/>'
                   f'<path d="M100 -210 Q110 -290 170 -320 Q150 -280 140 -200 Z" fill="{mane}" {O4}/>'
                   f'<path d="M170 -316 L166 -346 L190 -320" fill="{c}" {O4}/>' + part("blink", f'<circle cx="200" cy="-290" r="8" fill="{K}"/><circle cx="202" cy="-292" r="3" fill="#fff"/>')
                   + f'<circle cx="244" cy="-256" r="4" fill="{K}"/>', "0% 100%") + '</g>')

def polarbear(x, y, s=1):
    """polar bear swimming: head and paws above the water line at y"""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            + part("wag", f'<ellipse cx="-120" cy="-6" rx="40" ry="20" fill="#fbfbf4" {O}/>', "100% 50%")
            + part("tilt", f'<ellipse cx="110" cy="-4" rx="40" ry="20" fill="#fbfbf4" {O}/>', "0% 50%")
            + f'<ellipse cx="0" cy="0" rx="100" ry="34" fill="#fbfbf4" {O}/>'
            + f'<circle cx="-56" cy="-128" r="22" fill="#fbfbf4" {O}/><circle cx="56" cy="-128" r="22" fill="#fbfbf4" {O}/>'
            + f'<circle cx="0" cy="-70" r="78" fill="#fbfbf4" {O}/><ellipse cx="0" cy="-40" rx="36" ry="28" fill="#fff" {O4}/>'
            + f'<ellipse cx="0" cy="-54" rx="14" ry="10" fill="{K}"/><path d="M-14 -30 Q0 -20 14 -30" fill="none" stroke="{K}" stroke-width="4"/>'
            + part("blink", f'<circle cx="-30" cy="-86" r="8" fill="{K}"/><circle cx="30" cy="-86" r="8" fill="{K}"/>') + '</g>')

def iceberg(x, y, s=1):
    return f'<path transform="translate({x} {y}) scale({s})" d="M-80 0 L-60 -50 L-20 -70 L30 -60 L70 -20 L80 0 Z" fill="#eaf8ff" {O}/><path transform="translate({x} {y}) scale({s})" d="M-20 -70 L-10 -20 L30 -60" fill="none" stroke="#bfe6ff" stroke-width="5"/>'

def caterpillar(x, y, s=1, c="#8bd34a", c2="#5aa02a"):
    segs = "".join(f'<circle cx="{-i*34}" cy="{-26 - (8 if i % 2 else 0)}" r="26" fill="{c if i % 2 == 0 else c2}" {O}/>' for i in range(5, 0, -1))
    feet = "".join(f'<path d="M{-i*34} -2 v8" stroke="{K}" stroke-width="6"/>' for i in range(1, 6))
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("bob", feet + segs, "50% 100%")
            + f'<circle cx="10" cy="-40" r="34" fill="#ffd23f" {O}/><path d="M0 -72 L-8 -96 M20 -72 L28 -96" stroke="{K}" stroke-width="5"/>'
            + f'<circle cx="-8" cy="-98" r="6" fill="#ef4b3c"/><circle cx="28" cy="-98" r="6" fill="#ef4b3c"/>'
            + part("blink", f'<circle cx="2" cy="-46" r="6" fill="{K}"/><circle cx="24" cy="-46" r="6" fill="{K}"/>')
            + f'<path d="M0 -28 Q12 -18 24 -28" fill="none" stroke="{K}" stroke-width="4"/></g>')

def hen(x, y, s=1, flip=False, c="#ffffff"):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})">' + shadow(0, 2, 70)
            + f'<path d="M-20 0 v-20 M20 0 v-20" stroke="#ff9f1c" stroke-width="8"/>'
            + part("wag", f'<path d="M-60 -70 Q-110 -120 -90 -60 Z" fill="{c}" {O}/>', "100% 100%")
            + f'<path d="M-70 -50 Q-70 -110 0 -110 Q50 -150 70 -100 Q80 -50 50 -24 Q0 0 -40 -20 Z" fill="{c}" {O}/>'
            + part("flap", f'<path d="M-30 -70 Q10 -90 20 -50 Q-10 -40 -30 -70 Z" fill="#f0f0f0" {O4}/>', "20% 20%")
            + f'<path d="M40 -146 q6 -16 14 -2 q8 -16 14 2 q8 -6 4 10 H40 Z" fill="#ef4b3c" {O4}/>'
            + f'<path d="M74 -118 L98 -110 L74 -102 Z" fill="#ffb627" {O4}/><path d="M72 -98 q6 14 -4 18 q-6 -8 0 -18" fill="#ef4b3c" {O4}/>'
            + part("blink", f'<circle cx="60" cy="-120" r="6" fill="{K}"/>') + '</g>')

def bee(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            + part("flap", f'<ellipse cx="-14" cy="-30" rx="18" ry="24" fill="#e8f6ff" fill-opacity=".9" {O4}/>', "100% 100%")
            + part("flapR", f'<ellipse cx="14" cy="-30" rx="18" ry="24" fill="#e8f6ff" fill-opacity=".9" {O4}/>', "0% 100%")
            + f'<path d="M-46 0 L-58 0" stroke="{K}" stroke-width="5"/><ellipse rx="44" ry="30" fill="#ffd23f" {O4}/>'
            + f'<path d="M-14 -28 Q-20 0 -14 28 M10 -29 Q4 0 10 29" fill="none" stroke="{K}" stroke-width="10"/>'
            + part("blink", f'<circle cx="28" cy="-6" r="5" fill="{K}"/>') + f'<path d="M24 10 Q30 14 36 8" fill="none" stroke="{K}" stroke-width="3"/></g>')

def hive(x, y, s=1):
    bands = "".join(f'<path d="M{-w} {yy} H{w}" stroke="{K}" stroke-width="5"/>' for yy, w in ((-40, 86), (-80, 82), (-120, 70), (-150, 50)))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -240 V-180" stroke="#7a4f2a" stroke-width="12"/>'
            f'<path d="M-90 0 Q-100 -100 -60 -150 Q0 -200 60 -150 Q100 -100 90 0 Z" fill="#ffc93c" {O}/>{bands}<ellipse cx="0" cy="-30" rx="18" ry="14" fill="{K}"/></g>')

def flower(x, y, s=1, c="#ff5fa2", stem=90):
    pet = "".join(f'<circle cx="{math.cos(a)*22:.0f}" cy="{math.sin(a)*22:.0f}" r="16" fill="{c}" {O4}/>' for a in [i * math.pi / 3 for i in range(6)])
    st = f'<path d="M0 0 V{stem}" stroke="{K}" stroke-width="12"/><path d="M0 0 V{stem}" stroke="#3f8f3a" stroke-width="6"/><path d="M0 {stem*.6:.0f} q24 -20 40 -6 q-20 16 -40 6" fill="#6cc04a" {O4}/>' if stem else ""
    return f'<g transform="translate({x} {y}) scale({s})">{st}' + part("tilt", pet + f'<circle r="14" fill="#ffd23f" {O4}/>', "50% 50%") + '</g>'

# ---------------- kitchen ----------------
def pot(x, y, s=1, c="#3d4b5c", fill="#ffe8a3", steam=True):
    st = part("drift", "".join(f'<path d="M{sx} -150 q-20 -30 0 -60 q20 -30 0 -60" fill="none" stroke="#fff" stroke-width="12" opacity=".9"/>' for sx in (-50, 0, 50))) if steam else ""
    return (f'<g transform="translate({x} {y}) scale({s})">{st}'
            f'<path d="M-130 -110 H-180 Q-196 -110 -196 -96 Q-196 -84 -180 -84 H-130" fill="#7c4dff" {O}/>'
            f'<path d="M130 -110 H180 Q196 -110 196 -96 Q196 -84 180 -84 H130" fill="#7c4dff" {O}/>'
            f'<path d="M-130 -120 V-20 Q-130 0 -100 0 H100 Q130 0 130 -20 V-120 Z" fill="{c}" {O}/>'
            f'<ellipse cx="0" cy="-120" rx="130" ry="26" fill="{fill}" {O}/><path d="M-110 -70 V-30" stroke="#fff" stroke-width="8" opacity=".3"/></g>')

def bowl(x, y, s=1, c="#4fc3f7", fill="#ffe08a", lumps=True):
    lp = "".join(f'<circle cx="{lx}" cy="{ly}" r="{lr}" fill="{fill}" {O4}/>' for lx, ly, lr in ((-50, -64, 22), (-14, -74, 26), (26, -70, 24), (58, -60, 18))) if lumps else ""
    return (f'<g transform="translate({x} {y}) scale({s})">{lp}<path d="M-96 -56 H96 Q90 0 0 0 Q-90 0 -96 -56 Z" fill="{c}" {O}/>'
            f'<ellipse cx="0" cy="-56" rx="96" ry="14" fill="{fill}" {O}/><path d="M-60 -36 Q-50 -16 -20 -12" fill="none" stroke="#fff" stroke-width="7" opacity=".5"/></g>')

def board(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-160" y="-50" width="320" height="100" rx="24" fill="#d99a5b" {O}/><rect x="160" y="-16" width="50" height="32" rx="16" fill="#d99a5b" {O}/><circle cx="190" cy="0" r="7" fill="#fff6e0"/></g>'

def knife(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 -14 H150 Q170 -14 160 10 H0 Z" fill="#dfe6ec" {O}/>'
            f'<rect x="-90" y="-16" width="96" height="30" rx="12" fill="#ef4b3c" {O}/><circle cx="-60" cy="-1" r="4" fill="#fff"/><circle cx="-30" cy="-1" r="4" fill="#fff"/></g>')

def half_apple(x, y, s=1, c="#e53935", rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-50 0 A50 46 0 0 0 50 0 Z" fill="{c}" {O}/>'
            f'<path d="M-42 0 A42 36 0 0 0 42 0 Z" fill="#fff6d6"/><path d="M-50 0 H50" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-10 8 q4 10 8 0 M8 8 q4 10 8 0" fill="#5a3418" stroke="{K}" stroke-width="2"/></g>')

def stove(y=470):
    return (f'<rect x="-10" y="{y}" width="620" height="200" fill="#e6ebf0" {O}/>'
            f'<ellipse cx="300" cy="{y+20}" rx="170" ry="20" fill="#3d4b5c" {O}/>'
            + part("twinkle", f'<ellipse cx="300" cy="{y+20}" rx="140" ry="12" fill="none" stroke="#ff7a1a" stroke-width="8"/>')
            + "".join(f'<circle cx="{kx}" cy="{y+110}" r="22" fill="#fff" {O}/><path d="M{kx} {y+92} v18" stroke="{K}" stroke-width="5"/>' for kx in (120, 220, 380, 480)))

def shaker(x, y, s=1, rot=0, label="#a0522d"):
    holes = "".join(f'<circle cx="{hx}" cy="-104" r="3" fill="{K}"/>' for hx in (-16, 0, 16))
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-40" y="-90" width="80" height="120" rx="14" fill="#fff8ee" {O}/>'
            f'<rect x="-40" y="-40" width="80" height="44" fill="{label}" {O4}/><path d="M-22 -18 h44" stroke="#ffd9a8" stroke-width="6"/>'
            f'<rect x="-44" y="-116" width="88" height="30" rx="8" fill="#c9ced6" {O}/>{holes}</g>')

def spoon(x, y, s=1, rot=0, c="#c9ced6"):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-8" y="0" width="16" height="140" rx="8" fill="{c}" {O4}/><ellipse cx="0" cy="-18" rx="26" ry="34" fill="{c}" {O4}/></g>'

def masher(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-14" y="-200" width="28" height="80" rx="12" fill="#3fbf7f" {O}/>'
            f'<path d="M-6 -120 L-50 0 M6 -120 L50 0" stroke="{K}" stroke-width="12"/><path d="M-6 -120 L-50 0 M6 -120 L50 0" stroke="#c9ced6" stroke-width="5"/>'
            f'<path d="M-60 0 q15 -14 30 0 t30 0 t30 0 t30 0" fill="none" stroke="{K}" stroke-width="12"/><path d="M-60 0 q15 -14 30 0 t30 0 t30 0 t30 0" fill="none" stroke="#c9ced6" stroke-width="5"/></g>')

def kitchen_bg(bg="#fff1e0", top=420, wall2="#ffe3c4"):
    tiles = "".join(f'<rect x="{tx}" y="{ty}" width="56" height="40" rx="6" fill="{wall2}"/>' for tx in range(20, 600, 66) for ty in range(30, top - 40, 52))
    return f'<rect width="600" height="600" fill="{bg}"/>{tiles}<rect x="-10" y="{top}" width="620" height="200" fill="#c8e6a0" {O}/>'

def flyer(x, y, s, body, belly, wing, flip=False, **kw):
    """animals.bird in flight: no legs, a big wing that flaps"""
    import animals as _A
    g = _A.bird(x, y, s, body, belly, wing, flip=flip, flapping=True, **kw)
    g = g.replace('<path d="M-14 56 V86 M26 56 V86" stroke="#e08a2a" stroke-width="8"/><path d="M-26 88 h26 M14 88 h26" stroke="#e08a2a" stroke-width="7"/>', "")
    big = part("flap", f'<path d="M-20 -30 Q-60 -150 30 -170 Q40 -90 30 -20 Z" fill="{wing}" {O}/><path d="M-6 -60 Q4 -110 22 -140" fill="none" stroke="{K}" stroke-width="4" opacity=".4"/>', "80% 100%")
    return g[:-4] + big + '</g>'

# ---------------- city & weather ----------------
def skyline(y, cols=("#7fa7c9", "#9bb7d4", "#6f8fb5", "#a9c1dd", "#8aa6c8"), lit="#fff3b0", seed=0, night=False, hs=.6):
    """a row of city buildings standing on y"""
    spec = [(-10, 110, 230), (90, 90, 320), (170, 120, 200), (280, 80, 380), (350, 110, 260), (450, 90, 330), (530, 90, 220)]
    out = ""
    for i, (x, w, h) in enumerate(spec):
        h = (h - (seed * 37 * (i % 3)) % 80) * hs
        c = cols[(i + seed) % len(cols)]
        out += f'<rect x="{x}" y="{y-h}" width="{w}" height="{h+20}" fill="{c}" {O4}/>'
        if i == 3: out += f'<path d="M{x+w/2} {y-h} V{y-h-50}" stroke="{K}" stroke-width="5"/>' + part("twinkle", f'<circle cx="{x+w/2}" cy="{y-h-54}" r="7" fill="#ef4b3c"/>')
        for wy in range(int(y - h + 24), int(y - 20), 40):
            for wx in range(int(x + 16), int(x + w - 20), 30):
                on = ((wx * 7 + wy * 3 + seed) % 5 == 0)
                out += f'<rect x="{wx}" y="{wy}" width="14" height="20" rx="3" fill="{lit if (on or not night) else "#4a5a78"}" opacity="{1 if on or night else .7}"/>'
    return out

def rain(n=30, c="#5aa9e6", y0=0, y1=470, seed=1):
    drops = ""
    for i in range(n):
        x = (i * 97 + seed * 53) % 600; y = y0 + (i * 61 + seed * 29) % max(1, (y1 - y0))
        drops += f'<path d="M{x} {y} l-8 26" stroke="{c}" stroke-width="6"/>'
    return part("drift", drops)

def umbrella(x, y, s=1, c="#ef4b3c", c2="#ffd23f", rot=0, handle=True):
    pan = "".join(f'<path d="M0 -120 Q{-150+i*60+30} -110 {-150+(i+1)*60} 0 Q{-150+i*60+30} -20 {-150+i*60} 0 Q{-150+i*60+30} -110 0 -120 Z" fill="{c if i % 2 == 0 else c2}" stroke="{K}" stroke-width="5"/>' for i in range(5))
    h = f'<path d="M0 0 V110 q0 26 -24 26 q-20 0 -20 -20" fill="none" stroke="{K}" stroke-width="9"/>' if handle else ""
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{h}{pan}<circle cy="-124" r="8" fill="{K}"/></g>'

def puddle(x, y, rx=150, ry=34):
    return (f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#8fd0f5" {O}/>'
            + part("twinkle", f'<ellipse cx="{x-rx*.3:.0f}" cy="{y}" rx="{rx*.25:.0f}" ry="{ry*.3:.0f}" fill="none" stroke="#fff" stroke-width="4"/><ellipse cx="{x+rx*.35:.0f}" cy="{y+4}" rx="{rx*.18:.0f}" ry="{ry*.22:.0f}" fill="none" stroke="#fff" stroke-width="4"/>'))

def greycloud(x, y, s=1, c="#9aa5b1"):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-110 30 Q-140 -20 -80 -30 Q-70 -90 0 -80 Q60 -110 90 -40 Q150 -40 130 30 Z" fill="{c}" {O}/></g>'

def bolt(x, y, s=1):
    return part("twinkle", f'<path transform="translate({x} {y}) scale({s})" d="M20 -120 L-30 0 H10 L-20 120 L60 -20 H20 L50 -120 Z" fill="#ffe14d" {O}/>')

def rainbow(cx, cy, r=260, w=26):
    cols = ("#ef4b3c", "#ff9f1c", "#ffd23f", "#5bbf4a", "#2f9be1", "#7c4dff")
    return "".join(f'<path d="M{cx-(r-i*w)} {cy} A{r-i*w} {r-i*w} 0 0 1 {cx+(r-i*w)} {cy}" fill="none" stroke="{c}" stroke-width="{w}"/>' for i, c in enumerate(cols))

# ---------------- bananas ----------------
def banana(x, y, s=1, rot=0, face=False, mood="smile", c="#ffd84a"):
    f = ""
    if face:
        m = "M-26 6 Q0 26 26 6" if mood == "smile" else "M-26 20 Q0 2 26 20"
        f = part("blink", f'<circle cx="-22" cy="-10" r="6" fill="{K}"/><circle cx="22" cy="-10" r="6" fill="{K}"/>') + f'<path d="{m}" fill="none" stroke="{K}" stroke-width="5"/>'
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-120 -30 Q-110 60 0 60 Q110 60 120 -30 Q60 20 0 20 Q-60 20 -120 -30 Z" fill="{c}" {O}/>'
            f'<path d="M120 -30 l14 -16 l8 8 l-12 14 Z" fill="#7a5a20" {O4}/><path d="M-120 -30 l-8 -8" stroke="{K}" stroke-width="8"/>'
            f'<path d="M-80 30 Q0 50 80 30" fill="none" stroke="#e0b020" stroke-width="5"/><g transform="translate(0 30)">{f}</g></g>')

def bunch(x, y, s=1, rot=0, n=5):
    fingers = "".join(f'<g transform="rotate({-50 + i * (100 / (n - 1)):.0f})"><path d="M-22 0 Q-30 -120 10 -170 Q30 -170 26 -150 Q4 -100 22 0 Z" fill="#ffd84a" {O}/><path d="M10 -170 l6 -14" stroke="#7a5a20" stroke-width="8"/></g>' for i in range(n))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{fingers}<rect x="-26" y="-10" width="52" height="40" rx="12" fill="#a8742f" {O}/></g>'

def plate(x, y, r=170, c="#ffffff"):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {O}/><circle cx="{x}" cy="{y}" r="{r*.78:.0f}" fill="none" stroke="#c8d4df" stroke-width="5"/>'

# ---------------- animal heads (for riders and drivers) ----------------
def ahead(kind, x, y, s=1, flip=False):
    """a round animal head facing the viewer, radius about 60; kinds: cow pig goat dog cat duck"""
    f = -1 if flip else 1
    e = part("blink", f'<circle cx="-22" cy="-8" r="8" fill="{K}"/><circle cx="22" cy="-8" r="8" fill="{K}"/><circle cx="-19" cy="-11" r="3" fill="#fff"/><circle cx="25" cy="-11" r="3" fill="#fff"/>')
    c = {"cow": "#ffffff", "pig": "#ffb3c1", "goat": "#c9a27a", "dog": "#d9a25a", "cat": "#ff9f43", "duck": "#ffd23f"}[kind]
    g = ""
    if kind == "cow":
        g = (f'<path d="M-40 -50 Q-60 -90 -44 -96 M40 -50 Q60 -90 44 -96" fill="none" stroke="{K}" stroke-width="12"/><path d="M-40 -50 Q-60 -90 -44 -96 M40 -50 Q60 -90 44 -96" fill="none" stroke="#f2e2b0" stroke-width="6"/>'
             f'<ellipse cx="-66" cy="-24" rx="26" ry="14" fill="{c}" {O4}/><ellipse cx="66" cy="-24" rx="26" ry="14" fill="{c}" {O4}/>'
             f'<circle r="60" fill="{c}" {O}/><path d="M10 -58 Q50 -50 50 -10 Q30 -20 10 -58 Z" fill="{K}"/>{e}'
             f'<ellipse cx="0" cy="30" rx="44" ry="26" fill="#ffb3c1" {O4}/><circle cx="-14" cy="30" r="5" fill="{K}"/><circle cx="14" cy="30" r="5" fill="{K}"/>')
    elif kind == "pig":
        g = (f'<path d="M-50 -40 L-56 -86 L-14 -58 Z M50 -40 L56 -86 L14 -58 Z" fill="{c}" {O4}/><circle r="60" fill="{c}" {O}/>{e}'
             f'<ellipse cx="0" cy="22" rx="28" ry="20" fill="#ff8fa3" {O4}/><circle cx="-9" cy="22" r="5" fill="{K}"/><circle cx="9" cy="22" r="5" fill="{K}"/>')
    elif kind == "goat":
        g = (f'<path d="M-24 -50 Q-40 -110 -70 -100 M24 -50 Q40 -110 70 -100" fill="none" stroke="{K}" stroke-width="14"/><path d="M-24 -50 Q-40 -110 -70 -100 M24 -50 Q40 -110 70 -100" fill="none" stroke="#e8dcc0" stroke-width="7"/>'
             f'<ellipse cx="-62" cy="-14" rx="28" ry="12" fill="{c}" {O4}/><ellipse cx="62" cy="-14" rx="28" ry="12" fill="{c}" {O4}/>'
             f'<path d="M-54 -10 Q-50 -64 0 -64 Q50 -64 54 -10 Q46 60 0 66 Q-46 60 -54 -10 Z" fill="{c}" {O}/>{e}'
             f'<path d="M-10 66 L0 100 L10 66 Z" fill="#f2e2b0" {O4}/><ellipse cx="0" cy="30" rx="12" ry="8" fill="{K}"/>')
    elif kind == "dog":
        g = (f'<circle r="60" fill="{c}" {O}/><path d="M-54 -40 Q-90 -30 -80 30 Q-56 20 -46 -10 Z M54 -40 Q90 -30 80 30 Q56 20 46 -10 Z" fill="#8a5a33" {O4}/>{e}'
             f'<ellipse cx="0" cy="24" rx="30" ry="22" fill="#f3dcb8" {O4}/><ellipse cx="0" cy="14" rx="11" ry="8" fill="{K}"/>'
             + part("talk", f'<path d="M-6 40 Q0 58 8 40 Z" fill="#ff6f91" {O4}/>', "50% 0%"))
    elif kind == "cat":
        g = (f'<path d="M-50 -30 L-50 -88 L-10 -56 Z M50 -30 L50 -88 L10 -56 Z" fill="{c}" {O4}/><circle r="60" fill="{c}" {O}/>{e}'
             f'<path d="M-8 14 L8 14 L0 24 Z" fill="#ff8fa3"/><path d="M0 24 Q-10 36 -18 30 M0 24 Q10 36 18 30" fill="none" stroke="{K}" stroke-width="4"/>'
             f'<path d="M-30 20 H-72 M-30 30 L-70 40 M30 20 H72 M30 30 L70 40" stroke="{K}" stroke-width="3"/>')
    elif kind == "duck":
        g = (f'<circle r="60" fill="{c}" {O}/>{e}<path d="M-34 14 Q0 2 34 14 Q20 40 0 40 Q-20 40 -34 14 Z" fill="#ff9f1c" {O4}/>'
             f'<path d="M-10 -60 Q0 -84 14 -62" fill="none" stroke="{K}" stroke-width="6"/>')
    return f'<g transform="translate({x} {y}) scale({s*f} {s})">{g}</g>'

def sniffer(x, y, s=1, flip=False, c="#fff8ee", patch="#c9783a", head_dy=0):
    """a standing dog, side view facing right, white with brown patches; feet at y=0.
    head_dy moves the head down (sniffing the ground, + values) or up (- values)"""
    f = -1 if flip else 1
    def leg(lx, cls):
        return part(cls, f'<rect x="{lx-14}" y="-80" width="28" height="80" rx="12" fill="{c}" {O}/><ellipse cx="{lx+6}" cy="-4" rx="20" ry="10" fill="{c}" {O4}/>', "50% 0%")
    hy = -150 + head_dy
    sniff = part("twinkle", f'<path d="M{178} {hy+10} q14 -10 24 0 M{184} {hy+26} q14 -6 26 6 M{180} {hy-8} q12 -14 26 -8" fill="none" stroke="{K}" stroke-width="4"/>')
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})">' + shadow(0, 2, 120)
            + part("wag", f'<path d="M-100 -110 Q-150 -150 -140 -200" fill="none" stroke="{K}" stroke-width="26"/><path d="M-100 -110 Q-150 -150 -140 -200" fill="none" stroke="{c}" stroke-width="14"/>', "0% 100%")
            + leg(-70, "wag") + leg(60, "tilt")
            + f'<ellipse cx="0" cy="-110" rx="115" ry="55" fill="{c}" {O}/><ellipse cx="-30" cy="-128" rx="44" ry="30" fill="{patch}"/>'
            + leg(-40, "tilt") + leg(90, "wag")
            + f'<path d="M80 -130 Q100 {hy+10} 120 {hy+30}" stroke="{K}" stroke-width="64"/><path d="M80 -130 Q100 {hy+10} 120 {hy+30}" stroke="{c}" stroke-width="52"/>'
            + part("tilt", f'<ellipse cx="120" cy="{hy}" rx="52" ry="46" fill="{c}" {O}/><path d="M140 {hy-20} Q190 {hy-14} 180 {hy+20} Q150 {hy+34} 136 {hy+20} Z" fill="{c}" {O}/>'
                   + f'<ellipse cx="180" cy="{hy+2}" rx="12" ry="10" fill="{K}"/><path d="M150 {hy+26} q10 8 22 2" fill="none" stroke="{K}" stroke-width="4"/>'
                   + f'<path d="M90 {hy-36} Q60 {hy-10} 80 {hy+40} Q104 {hy+20} 104 {hy-20} Z" fill="{patch}" {O4}/>'
                   + part("blink", f'<circle cx="136" cy="{hy-14}" r="8" fill="{K}"/><circle cx="138" cy="{hy-16}" r="3" fill="#fff"/>')
                   + f'<path d="M86 {hy+30} q20 14 40 6" fill="none" stroke="#ef4b3c" stroke-width="12"/><circle cx="110" cy="{hy+48}" r="9" fill="#ffd23f" {O4}/>', "0% 100%")
            + sniff + '</g>')

def rosebush(x, y, s=1):
    rose = lambda rx, ry: f'<circle cx="{rx}" cy="{ry}" r="22" fill="#ef4b3c" {O4}/><path d="M{rx-10} {ry} q10 -14 20 0 q-10 10 -20 0" fill="none" stroke="#a8201a" stroke-width="4"/>'
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-120 0 Q-150 -100 -80 -150 Q-30 -220 40 -170 Q120 -170 120 -80 Q140 -30 110 0 Z" fill="#3f8f3a" {O}/>'
            + part("twinkle", "".join(rose(rx, ry) for rx, ry in ((-70, -110), (0, -160), (60, -90), (-20, -60), (80, -150))), "50% 50%") + '</g>')

# ---------------- home & school props ----------------
def clockface(x, y, r=60, h=9, m=0, c="#fff"):
    ha = math.radians((h % 12 + m / 60) * 30 - 90); ma = math.radians(m * 6 - 90)
    ticks = "".join(f'<path d="M{x+math.cos(a)*r*.8:.0f} {y+math.sin(a)*r*.8:.0f} L{x+math.cos(a)*r*.92:.0f} {y+math.sin(a)*r*.92:.0f}" stroke="{K}" stroke-width="{5 if i % 3 == 0 else 3}"/>' for i, a in enumerate([k * math.pi / 6 for k in range(12)]))
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{K}" stroke-width="7"/>' + ticks
            + f'<path d="M{x} {y} L{x+math.cos(ha)*r*.5:.0f} {y+math.sin(ha)*r*.5:.0f}" stroke="{K}" stroke-width="8"/>'
            + part("twinkle", f'<path d="M{x} {y} L{x+math.cos(ma)*r*.75:.0f} {y+math.sin(ma)*r*.75:.0f}" stroke="#ef4b3c" stroke-width="5"/>')
            + f'<circle cx="{x}" cy="{y}" r="6" fill="{K}"/>')

def bigbook(x, y, s=1, c="#ef4b3c", pic="#ffd23f"):
    ln = "".join(f'<path d="M-130 {-60+i*24} H-20 M20 {-60+i*24} H130" stroke="#bbb" stroke-width="5"/>' for i in range(5))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-160 -100 Q-80 -120 0 -90 Q80 -120 160 -100 V80 Q80 60 0 90 Q-80 60 -160 80 Z" fill="{c}" {O}/>'
            f'<path d="M-146 -88 Q-74 -106 0 -78 Q74 -106 146 -88 V64 Q74 46 0 74 Q-74 46 -146 64 Z" fill="#fff" {O4}/>{ln}'
            f'<path d="M0 -78 V74" stroke="{K}" stroke-width="4"/><circle cx="-80" cy="20" r="22" fill="{pic}" {O4}/></g>')

def roomwall(wall="#ffe9f0", floor="#c9a77a", fy=470, window=True, frame=True):
    w = (f'<rect x="380" y="60" width="170" height="150" rx="10" fill="#cfeaff" {O}/><path d="M465 60 V210 M380 135 H550" stroke="{K}" stroke-width="6"/>' if window else "")
    fr = (f'<rect x="70" y="80" width="110" height="90" rx="6" fill="#fff" {O}/><path d="M90 150 L120 110 L140 135 L155 120 L170 150 Z" fill="#5bbf4a"/><circle cx="150" cy="105" r="9" fill="#ffd23f"/>' if frame else "")
    return f'<rect width="600" height="600" fill="{wall}"/><rect x="-10" y="{fy}" width="620" height="{620-fy}" fill="{floor}" {O}/>' + w + fr

def toybox(x, y, s=1, c="#2f9be1"):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-110" y="-110" width="220" height="110" rx="10" fill="{c}" {O}/>'
            f'<path d="M-110 -110 L-130 -170 H90 L110 -110 Z" fill="#7cc7ff" {O}/><text x="0" y="-38" text-anchor="middle" {FONT} font-size="44" fill="#fff" stroke="{K}" stroke-width="2">TOYS</text></g>')

def bed(x, y, s=1, c="#7c4dff", sheet="#ffd23f"):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-180" y="-200" width="30" height="200" rx="10" fill="#c98a4b" {O}/><rect x="150" y="-130" width="30" height="130" rx="10" fill="#c98a4b" {O}/>'
            f'<rect x="-160" y="-110" width="320" height="70" rx="14" fill="#fff" {O}/><path d="M-60 -116 H170 V-40 H-60 Z" fill="{sheet}" {O}/>'
            f'<ellipse cx="-110" cy="-120" rx="44" ry="22" fill="#fff" {O}/></g>')

def toycar(x, y, s=1, c="#ef4b3c", rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-60 0 V-26 Q-56 -36 -40 -36 L-24 -60 H30 L48 -36 Q60 -34 60 -20 V0 Z" fill="{c}" {O4}/>'
            f'<path d="M-18 -54 H0 V-38 H-30 Z M8 -54 H26 L38 -38 H8 Z" fill="#cfeaff" {O4}/>'
            f'<circle cx="-34" cy="2" r="13" fill="{K}"/><circle cx="34" cy="2" r="13" fill="{K}"/><circle cx="-34" cy="2" r="5" fill="#ccc"/><circle cx="34" cy="2" r="5" fill="#ccc"/></g>')

def sneaker(x, y, s=1, c="#ef4b3c", rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-60 0 V-40 Q-60 -54 -44 -54 H-6 Q4 -30 30 -24 Q60 -18 60 0 Z" fill="{c}" {O4}/>'
            f'<path d="M-60 -6 H60" stroke="#fff" stroke-width="8"/><path d="M-30 -44 l12 10 M-20 -48 l12 10" stroke="#fff" stroke-width="4"/></g>')

def ballz(x, y, r=40, c="#2f9be1", c2="#ffd23f"):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {O}/><path d="M{x-r} {y} Q{x} {y-r*.6:.0f} {x+r} {y} M{x-r*.7:.0f} {y+r*.7:.0f} Q{x} {y+r*.2:.0f} {x+r*.7:.0f} {y+r*.7:.0f}" fill="none" stroke="{c2}" stroke-width="8"/>'

def pine(x, y, s=1, c="#3f8f3a"):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-14" y="-40" width="28" height="44" fill="#8a5a33" {O4}/>'
            f'<path d="M-90 -40 L0 -160 L90 -40 Z M-76 -120 L0 -230 L76 -120 Z M-60 -190 L0 -290 L60 -190 Z" fill="{c}" {O}/></g>')

def birdie(x, y, s=1, c="#2f9be1", belly="#cfeaff", flip=False, fly=False, hat="", beak="#ff9f1c", legs=True):
    """a round little bird (radius ~60) facing right; feet at y=0 when standing. fly=True: wings up, no legs.
    hat: extra SVG drawn on top of the head (local coords, head top is about (10, -150))"""
    f = -1 if flip else 1
    back = part("flap", f'<path d="M-30 -110 Q-110 -230 -10 -210 Q10 -160 0 -120 Z" fill="{c}" {O}/>', "80% 100%") if fly else ""
    wing = (part("flap", f'<path d="M-50 -72 Q-60 -40 0 -50 Q30 -60 10 -76 Z" fill="{c}" {O4}/>', "80% 50%") if fly
            else part("flap", f'<path d="M-40 -70 Q-10 -110 30 -70 Q0 -40 -40 -70 Z" fill="{c}" {O4}/>', "20% 50%"))
    lg = f'<path d="M-14 -20 V0 M14 -20 V0" stroke="#ff9f1c" stroke-width="7"/><path d="M-24 0 h20 M4 0 h20" stroke="#ff9f1c" stroke-width="6"/>' if legs and not fly else ""
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})">{lg}'
            + part("wag", f'<path d="M-50 -70 L-100 -90 L-90 -50 Z" fill="{c}" {O}/>', "100% 50%") + back
            + f'<circle cx="0" cy="-80" r="62" fill="{c}" {O}/><ellipse cx="8" cy="-60" rx="38" ry="34" fill="{belly}"/>'
            + f'<path d="M56 -94 L90 -84 L56 -72 Z" fill="{beak}" {O4}/>'
            + part("blink", f'<circle cx="30" cy="-104" r="9" fill="{K}"/><circle cx="33" cy="-107" r="3" fill="#fff"/>')
            + f'<circle cx="34" cy="-80" r="8" fill="#ff8fa3" opacity=".6"/>' + wing + hat + '</g>')

def bigcat(x, y, s=1, kind="tiger", flip=False):
    """a walking big cat, side view facing right, feet at y=0. kind: tiger (orange, black stripes) or cheetah (gold, black spots)"""
    f = -1 if flip else 1
    c, belly = ("#ff9f1c", "#fff3e0") if kind == "tiger" else ("#f2c14e", "#fff6dc")
    if kind == "tiger":
        pat = "".join(f'<path d="M{px} -170 q-10 30 4 56" fill="none" stroke="{K}" stroke-width="9"/>' for px in (-90, -60, -30, 0, 30, 60))
    else:
        pat = "".join(f'<circle cx="{px}" cy="{py}" r="7" fill="{K}"/>' for px in range(-100, 90, 26) for py in (-160, -134, -108) if (px // 26 + py // 26) % 2 == 0)
    def leg(lx, cls):
        return part(cls, f'<rect x="{lx-15}" y="-100" width="30" height="100" rx="13" fill="{c}" {O}/><ellipse cx="{lx+6}" cy="-6" rx="22" ry="11" fill="{belly}" {O4}/>', "50% 0%")
    tailpat = "".join(f'<path d="M{tx} {ty} l10 10" stroke="{K}" stroke-width="7"/>' for tx, ty in ((-150, -150), (-176, -126), (-196, -98))) if kind == "tiger" else ""
    face_pat = (f'<path d="M150 -238 v18 M170 -240 v16" stroke="{K}" stroke-width="5"/>' if kind == "tiger"
                else f'<path d="M180 -192 Q174 -170 186 -158" fill="none" stroke="{K}" stroke-width="5"/>')
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})">' + shadow(0, 2, 140)
            + part("wag", f'<path d="M-110 -150 Q-170 -150 -200 -90" fill="none" stroke="{K}" stroke-width="28"/><path d="M-110 -150 Q-170 -150 -200 -90" fill="none" stroke="{c}" stroke-width="16"/>' + tailpat, "0% 0%")
            + leg(-80, "wag") + leg(70, "tilt")
            + f'<defs><clipPath id="bc{kind}"><ellipse cx="0" cy="-130" rx="125" ry="52"/></clipPath></defs>'
            + f'<ellipse cx="0" cy="-130" rx="125" ry="52" fill="{c}" {O}/><g clip-path="url(#bc{kind})">{pat}<ellipse cx="0" cy="-86" rx="100" ry="20" fill="{belly}"/></g>'
            + leg(-50, "tilt") + leg(100, "wag")
            + part("tilt", f'<circle cx="130" cy="-238" r="20" fill="{c}" {O}/><circle cx="196" cy="-238" r="20" fill="{c}" {O}/>'
                   f'<circle cx="160" cy="-200" r="52" fill="{c}" {O}/><ellipse cx="172" cy="-178" rx="30" ry="22" fill="{belly}" {O4}/>' + face_pat
                   + f'<path d="M164 -190 h18 l-9 10 Z" fill="#8a4a2a"/><path d="M173 -180 v8 M160 -170 q13 8 26 0" fill="none" stroke="{K}" stroke-width="4"/>'
                   + part("blink", f'<circle cx="146" cy="-210" r="7" fill="{K}"/><circle cx="184" cy="-210" r="7" fill="{K}"/>'), "0% 100%") + '</g>')

def shark(x, y, s=1, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})">'
            + part("wag", f'<path d="M-170 0 L-240 -60 L-220 0 L-240 60 Z" fill="#8f9aa8" {O}/>', "100% 50%")
            + f'<path d="M-30 -50 L10 -120 L40 -50 Z" fill="#8f9aa8" {O}/>'
            + f'<path d="M-180 0 Q-100 -70 60 -60 Q180 -50 210 0 Q180 50 60 50 Q-100 60 -180 0 Z" fill="#8f9aa8" {O}/>'
            + f'<path d="M-150 10 Q0 50 190 12 Q160 44 60 46 Q-80 52 -150 10 Z" fill="#eef2f6"/>'
            + f'<path d="M0 30 L-30 80 L40 40 Z" fill="#8f9aa8" {O4}/>'
            + part("blink", f'<circle cx="140" cy="-14" r="8" fill="{K}"/>') + f'<path d="M150 20 Q170 26 190 16" fill="none" stroke="{K}" stroke-width="4"/>'
            + "".join(f'<path d="M{gx} -20 q-6 14 0 28" fill="none" stroke="{K}" stroke-width="3"/>' for gx in (90, 104, 118)) + '</g>')

def lemur(x, y, s=1, flip=False):
    """a ring-tailed lemur sitting, feet at y=0, facing the viewer slightly right"""
    f = -1 if flip else 1
    rings = "".join(f'<path d="M{-80-i*4} {-60-i*44} h-40" stroke="{K if i % 2 else "#fff"}" stroke-width="26"/>' for i in range(7))
    tail = part("wag", f'<g><path d="M-60 -20 Q-120 -60 -100 -340" fill="none" stroke="{K}" stroke-width="40"/><path d="M-60 -20 Q-120 -60 -100 -340" fill="none" stroke="#fff" stroke-width="30"/>'
                + "".join(f'<path d="M{-112+i*1} {-70-i*38} l26 4" stroke="{K}" stroke-width="16"/>' for i in range(7)) + '</g>', "100% 100%")
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})">' + tail
            + f'<ellipse cx="0" cy="-90" rx="70" ry="90" fill="#b8c0c8" {O}/><ellipse cx="0" cy="-70" rx="44" ry="60" fill="#eef2f6"/>'
            + f'<ellipse cx="-40" cy="-10" rx="30" ry="14" fill="#9aa3ad" {O4}/><ellipse cx="40" cy="-10" rx="30" ry="14" fill="#9aa3ad" {O4}/>'
            + f'<path d="M-50 -210 L-70 -260 L-24 -232 Z M50 -210 L70 -260 L24 -232 Z" fill="#b8c0c8" {O4}/>'
            + f'<circle cx="0" cy="-200" r="56" fill="#b8c0c8" {O}/><path d="M-40 -190 Q0 -150 40 -190 Q30 -150 0 -140 Q-30 -150 -40 -190 Z" fill="#fff"/>'
            + f'<ellipse cx="-22" cy="-206" rx="18" ry="16" fill="#2b2b2b"/><ellipse cx="22" cy="-206" rx="18" ry="16" fill="#2b2b2b"/>'
            + part("blink", f'<circle cx="-22" cy="-206" r="9" fill="#ff9f1c"/><circle cx="22" cy="-206" r="9" fill="#ff9f1c"/><circle cx="-22" cy="-206" r="4" fill="{K}"/><circle cx="22" cy="-206" r="4" fill="{K}"/>')
            + f'<ellipse cx="0" cy="-160" rx="9" ry="6" fill="{K}"/></g>')
