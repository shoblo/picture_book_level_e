"""Helpers for the "Picture books 2nd" site.
Reuses common.py (svg card, sun, cloud, grass ...) and the older make_*.py characters,
and saves pictures into the new site (/home/claude/site2/books/<book>/).

Moving parts: give an SVG group a class and index.html animates it while the page is read:
  blink (eyes), wag (tails/arms, pivot via style="--o:x% y%"), flap/flapR (wings), spin (wheels),
  bob, twinkle, talk (mouths), tilt (heads), drift (sideways)."""
import os, math
from common import K, S, svg, grass, cloud, sun, shadow
SITE2 = "/home/claude/site2/books"

def save(book, pages):
    out = f"{SITE2}/{book}"
    os.makedirs(out, exist_ok=True)
    for n, s in pages.items():
        open(f"{out}/{n}.svg", "w").write(s)
    print(book, len(pages), "pictures")

def part(cls, body, o=None):
    st = f' style="--o:{o}"' if o else ""
    return f'<g class="{cls}"{st}>{body}</g>'

def eyes(pts, r=10, shine=True):
    """pairs of dot eyes that blink"""
    b = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{K}"/>' + (f'<circle cx="{x+r*.3:.1f}" cy="{y-r*.35:.1f}" r="{r*.35:.1f}" fill="#fff"/>' if shine else "") for x, y in pts)
    return part("blink", b)

def stars(pts, c="#ffd23f", s=1):
    return "".join(part("twinkle", f'<path transform="translate({x} {y}) scale({s*k})" d="M0 -16 L4 -5 L16 -5 L6 2 L10 14 L0 7 L-10 14 L-6 2 L-16 -5 L-4 -5 Z" fill="{c}" stroke="{K}" stroke-width="2.5"/>') for x, y, k in pts)

def hills(y, c1="#8bd46a", c2="#6cc04a"):
    return (f'<path d="M0 {y} Q150 {y-70} 320 {y-10} T640 {y-30} V600 H0 Z" fill="{c2}" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-20 {y+40} Q200 {y-20} 400 {y+30} T640 {y+20} V600 H-20 Z" fill="{c1}" stroke="{K}" stroke-width="5"/>')

def grab(fn, names, g):
    """copy some drawing functions from another book script without running that script"""
    import ast, os
    fn = os.path.join(os.path.dirname(os.path.abspath(__file__)), fn)
    tree = ast.parse(open(fn).read())
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name in names:
            exec(compile(ast.Module([node], []), fn, "exec"), g)
