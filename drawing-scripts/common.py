"""Shared helpers for the new books.
Importing an older make_*.py runs its drawing code; the hook below sends those
writes to a scratch folder so existing books are never touched."""
import sys, os, math, importlib.abc, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
SCRATCH = "/tmp/pb_scratch"

class _Redirect(importlib.abc.MetaPathFinder, importlib.abc.Loader):
    def find_spec(self, name, path, target=None):
        f = os.path.join(HERE, name + ".py")
        if name.startswith("make_") and os.path.exists(f):
            return importlib.util.spec_from_loader(name, self, origin=f)
    def create_module(self, spec): return None
    def exec_module(self, mod):
        src = open(mod.__spec__.origin).read()
        lines = src.split("\n")
        for i, l in enumerate(lines):
            if l.startswith("OUT = "):
                lines[i] = f'OUT = "{SCRATCH}/{mod.__name__}"'
        mod.__file__ = mod.__spec__.origin
        exec(compile("\n".join(lines), mod.__file__, "exec"), mod.__dict__)

sys.meta_path.insert(0, _Redirect())
sys.path.insert(0, HERE)

K = "#2b2118"
S = f'stroke="{K}" stroke-width="6"'
SKY = "#cfeaff"
SITE = "/home/claude/site/books"

def svg(bg, body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600">\n'
            f'<defs><clipPath id="card"><rect width="600" height="600" rx="40"/></clipPath>{defs}</defs>\n'
            f'<g clip-path="url(#card)" stroke-linejoin="round" stroke-linecap="round">\n'
            f'<rect width="600" height="600" fill="{bg}"/>\n{body}\n</g>\n</svg>\n')

def save(book, pages):
    out = f"{SITE}/{book}"
    os.makedirs(out, exist_ok=True)
    for n, s in pages.items():
        open(f"{out}/{n}.svg", "w").write(s)
    print(book, len(pages), "pictures")

def grass(y=450, c="#8bd46a"):
    return f'<path d="M0 {y} Q300 {y-30} 600 {y} V600 H0 Z" fill="{c}"/>'

def cloud(x, y, s=1, c="#fff"):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="{c}"><circle cx="-30" cy="0" r="24"/><circle cx="0" cy="-12" r="30"/>'
            '<circle cx="32" cy="0" r="24"/><rect x="-54" y="0" width="110" height="24" rx="12"/></g>')

def sun(x, y, r=40, face=False):
    rays = "".join(f'<path d="M{x+(r+10)*math.cos(a):.0f} {y+(r+10)*math.sin(a):.0f} L{x+(r+28)*math.cos(a):.0f} {y+(r+28)*math.sin(a):.0f}" stroke="#ffb627" stroke-width="{max(5, r/6):.0f}"/>' for a in [i*math.pi/4 for i in range(8)])
    f = ""
    if face:
        e = r * .3
        f = (f'<circle cx="{x-e:.0f}" cy="{y-e*.4:.0f}" r="{r*.08:.0f}" fill="{K}"/><circle cx="{x+e:.0f}" cy="{y-e*.4:.0f}" r="{r*.08:.0f}" fill="{K}"/>'
             f'<path d="M{x-e:.0f} {y+e*.6:.0f} Q{x} {y+e*1.6:.0f} {x+e:.0f} {y+e*.6:.0f}" fill="none" stroke="{K}" stroke-width="{max(4, r/14):.0f}"/>'
             f'<circle cx="{x-e*1.6:.0f}" cy="{y+e*.5:.0f}" r="{r*.12:.0f}" fill="#ff8f6b" opacity=".6"/><circle cx="{x+e*1.6:.0f}" cy="{y+e*.5:.0f}" r="{r*.12:.0f}" fill="#ff8f6b" opacity=".6"/>')
    return rays + f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffd23f" stroke="{K}" stroke-width="{max(5, r/16):.0f}"/>' + f

def shadow(cx, cy, rx):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{rx*.18:.0f}" fill="{K}" opacity=".15"/>'

def check(x, y, w, h, c="#ef4b3c", n=8, id_="ck"):
    """red-and-white picnic check, as a pattern fill rect"""
    sz = w / n
    d = (f'<pattern id="{id_}" width="{sz*2:.1f}" height="{sz*2:.1f}" patternUnits="userSpaceOnUse" x="{x}" y="{y}">'
         f'<rect width="{sz*2:.1f}" height="{sz*2:.1f}" fill="#fff"/>'
         f'<rect width="{sz:.1f}" height="{sz*2:.1f}" fill="{c}" opacity=".55"/><rect width="{sz*2:.1f}" height="{sz:.1f}" fill="{c}" opacity=".55"/></pattern>')
    return d

def sunflower(x, y, s=1, stem=200):
    pet = "".join(f'<ellipse cx="{x+46*s*math.cos(a):.0f}" cy="{y+46*s*math.sin(a):.0f}" rx="{26*s:.0f}" ry="{12*s:.0f}" transform="rotate({math.degrees(a):.0f} {x+46*s*math.cos(a):.0f} {y+46*s*math.sin(a):.0f})" fill="#ffd23f" stroke="{K}" stroke-width="4"/>' for a in [i*math.pi/7 for i in range(14)])
    seeds = "".join(f'<circle cx="{x+r*s*math.cos(a):.0f}" cy="{y+r*s*math.sin(a):.0f}" r="{3*s:.1f}" fill="#3b2414"/>' for r in (10, 20) for a in [i*math.pi/(3 if r == 10 else 6) for i in range(6 if r == 10 else 12)])
    st = (f'<path d="M{x} {y} V{y+stem}" stroke="{K}" stroke-width="{16*s:.0f}"/><path d="M{x} {y} V{y+stem}" stroke="#3f8f3a" stroke-width="{9*s:.0f}"/>'
          f'<path d="M{x} {y+stem*.55:.0f} q{-60*s:.0f} {-30*s:.0f} {-80*s:.0f} {10*s:.0f} q{40*s:.0f} {20*s:.0f} {80*s:.0f} {-10*s:.0f} z" fill="#6cc04a" stroke="{K}" stroke-width="4"/>'
          f'<path d="M{x} {y+stem*.75:.0f} q{60*s:.0f} {-30*s:.0f} {80*s:.0f} {10*s:.0f} q{-40*s:.0f} {20*s:.0f} {-80*s:.0f} {-10*s:.0f} z" fill="#6cc04a" stroke="{K}" stroke-width="4"/>') if stem else ""
    return st + pet + f'<circle cx="{x}" cy="{y}" r="{34*s:.0f}" fill="#7a4f2a" stroke="{K}" stroke-width="5"/>' + seeds
