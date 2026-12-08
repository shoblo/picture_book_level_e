"""Under — under the chair, desk, table, bed, pillow, umbrella, swing, tree.
Stars my monkey from the book "In"."""
import math
from common import *
import make_in as M          # my monkey
import make_classroom as CL  # chair, desk
import make_backyard as BY   # swing set
import make_summer as SU     # tree
import make_supermarket as SM  # apple, bananas, grapes

ROOM = "#fff1d6"
FLOOR = '<path d="M0 480 H600 V600 H0 Z" fill="#c9a77a"/>' + "".join(f'<path d="M{x} 480 L{x-40} 600" stroke="#b08c60" stroke-width="4"/>' for x in range(60, 700, 110))
RUG = '<ellipse cx="300" cy="545" rx="250" ry="40" fill="#9cc8f0" stroke="#2b2118" stroke-width="5"/>'

def frame_pic(x, y):
    return (f'<rect x="{x}" y="{y}" width="120" height="90" rx="6" fill="#a0683a" stroke="{K}" stroke-width="5"/><rect x="{x+12}" y="{y+12}" width="96" height="66" fill="#cfeaff"/>'
            + sun(x + 80, y + 34, 12) + f'<path d="M{x+12} {y+78} L{x+44} {y+40} L{x+70} {y+78} Z" fill="#6cc04a"/>')

def table(x, y, w=420, h=230, cloth=True):
    legs = f'<path d="M{x-w/2+30} {y} V{y+h} M{x+w/2-30} {y} V{y+h}" stroke="{K}" stroke-width="22"/><path d="M{x-w/2+30} {y} V{y+h} M{x+w/2-30} {y} V{y+h}" stroke="#c98a4a" stroke-width="12"/>'
    top = f'<rect x="{x-w/2}" y="{y-24}" width="{w}" height="30" rx="8" fill="#e8b468" stroke="{K}" stroke-width="6"/>'
    cl = ""
    if cloth:
        hem = "".join(f'Q{x-w/2+10+i*w/8+w/16:.0f} {y+80} {x-w/2+10+(i+1)*w/8:.0f} {y+60} ' for i in range(8))
        cl = (f'<path d="M{x-w/2-10} {y-30} H{x+w/2+10} V{y+60} {hem.replace(f"{x-w/2+10+8*w/8:.0f} {y+60}", f"{x+w/2+10:.0f} {y+60}")} L{x-w/2-10} {y+60} Z" fill="#ffb3c7" stroke="{K}" stroke-width="6"/>')
        cl = (f'<path d="M{x-w/2-10} {y-30} H{x+w/2+10} V{y+60} L{x-w/2-10} {y+60} Z" fill="#ffb3c7" stroke="{K}" stroke-width="6"/>'
              + "".join(f'<circle cx="{x-w/2+20+i*40}" cy="{y+20}" r="7" fill="#fff"/>' for i in range(int(w // 40))))
    return legs + (cl if cloth else top)

def bowl(x, y):
    return (SM.bananas(x - 30, y - 40, .7) + SM.apple(x + 30, y - 40) + SM.grapes(x + 60, y - 30, .6)
            + f'<path d="M{x-80} {y-40} Q{x} {y+30} {x+80} {y-40} Z" fill="#2f9be1" stroke="{K}" stroke-width="6"/>')

def bed(x, y):
    return (f'<rect x="{x-260}" y="{y-330}" width="40" height="340" rx="10" fill="#a0683a" stroke="{K}" stroke-width="6"/>'
            f'<rect x="{x+220}" y="{y-230}" width="40" height="240" rx="10" fill="#a0683a" stroke="{K}" stroke-width="6"/>'
            f'<rect x="{x-230}" y="{y-200}" width="460" height="50" rx="10" fill="#c98a4a" stroke="{K}" stroke-width="6"/>'
            f'<path d="M{x-230} {y-200} Q{x-240} {y-280} {x-180} {y-280} H{x+220} V{y-130} H{x-230} Z" fill="#9b6bff" stroke="{K}" stroke-width="6"/>'
            + "".join(f'<circle cx="{x-180+i*60}" cy="{y-210+(i%2)*30}" r="10" fill="#ffd23f"/>' for i in range(7))
            + f'<path d="M{x-230} {y-150} H{x+220} V{y-110} Q{x} {y-90} {x-230} {y-110} Z" fill="#7c4dff" stroke="{K}" stroke-width="5"/>'
            f'<ellipse cx="{x-150}" cy="{y-290}" rx="80" ry="34" fill="#fff" stroke="{K}" stroke-width="6"/>')

def pillow(x, y, s=1, c="#7ed9a7"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-170 -40 Q-180 -110 -100 -110 H100 Q180 -110 170 -40 Q180 30 100 30 H-100 Q-180 30 -170 -40 Z" fill="{c}" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-120 -80 Q0 -60 120 -80" fill="none" stroke="#fff" stroke-width="8" opacity=".6"/>'
            + "".join(f'<circle cx="{cx}" cy="{cy}" r="12" fill="#ffd23f" stroke="{K}" stroke-width="4"/>' for cx, cy in ((-170, -100), (170, -100), (-170, 20), (170, 20)))
            + '</g>')

def umbrella(x, y, s=1):
    cols = ["#ef4b3c", "#ffd23f", "#2f9be1", "#3fae49"]
    segs = "".join(f'<path d="M0 -200 L{-180+i*90} -60 Q{-135+i*90} -80 {-90+i*90} -60 Z" fill="{c}" stroke="{K}" stroke-width="5"/>' for i, c in enumerate(cols))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -200 V100 q0 30 -30 30" fill="none" stroke="{K}" stroke-width="10"/>'
            f'<path d="M-180 -60 Q0 -260 180 -60" fill="#fff"/>{segs}<path d="M0 -200 V-226" stroke="{K}" stroke-width="10"/></g>')

def rain(pts):
    return "".join(f'<path d="M{x} {y} q10 16 0 26 q-10 -10 0 -26 Z" fill="#5ec8ef" stroke="{K}" stroke-width="3"/>' for x, y in pts)

def mushroom(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 0 Q-40 -150 -30 -170 H30 Q40 -150 50 0 Z" fill="#fff3d6" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-230 -160 Q-220 -380 0 -390 Q220 -380 230 -160 Q0 -120 -230 -160 Z" fill="#ef4b3c" stroke="{K}" stroke-width="7"/>'
            + "".join(f'<ellipse cx="{dx}" cy="{dy}" rx="{r}" ry="{r*.8:.0f}" fill="#fff"/>' for dx, dy, r in ((-120, -250, 30), (20, -320, 34), (130, -240, 26), (-30, -220, 18), (180, -190, 14)))
            + '</g>')

P = {}
P["cover"] = svg("#e3f7e0", grass(480) + mushroom(300, 560, 1.15) + M.monkey(300, 450, .62, "wave"))
# under the chair
P["p3"] = svg(ROOM, FLOOR + RUG + CL.chair(300, 560, 1.5, "#2f9be1") + M.monkey(300, 470, .48, "up"))
# under the desk
P["p4"] = svg(ROOM, FLOOR + frame_pic(400, 60) + CL.desk(300, 560, 1.35,
  f'<rect x="-120" y="-230" width="70" height="20" rx="6" fill="#ffd23f" stroke="{K}" stroke-width="4"/>') + M.monkey(300, 508, .4, "wave"))
# under the table (with a tablecloth and a fruit bowl)
P["p5"] = svg("#e8f6ff", FLOOR + table(300, 290, 440, 260) + bowl(300, 250) + M.monkey(300, 450, .62, "up"))
# under the bed
P["p6"] = svg("#f3e8ff", FLOOR + frame_pic(330, 50) + bed(300, 520) + M.monkey(260, 478, .42, "wave"))
# under the pillow: holding up a big pillow
P["p7"] = svg("#fff3d6", FLOOR + RUG + M.monkey(300, 420, .8, "up") + pillow(300, 290, 1.05))
# under the umbrella in the rain
P["p8"] = svg("#c9d6e3", cloud(150, 70, 1.8, "#9aa3ad") + cloud(460, 60, 1.6, "#b8c2cc") + grass(480, "#7cc35b")
  + rain(((60, 170), (120, 260), (70, 360), (520, 180), (560, 280), (500, 380), (40, 460), (560, 450)))
  + '<ellipse cx="300" cy="545" rx="160" ry="24" fill="#5ec8ef" stroke="#2b2118" stroke-width="4"/>'
  + M.monkey(290, 430, .75, "wave") + umbrella(374, 250, 1.0))
# under the swing
P["p9"] = svg(SKY, cloud(140, 70) + grass(430) + BY.swingset(300, 560, 1.05) + M.monkey(215, 495, .42, "wave"))
# under the tree
P["p10"] = svg(SKY, cloud(480, 70, .8) + grass(470) + SU.tree(300, 560, 1.2) + M.monkey(400, 470, .55, "wave")
  + "".join(f'<path transform="translate({x} {y}) rotate({r})" d="M0 0 Q14 -14 28 0 Q14 14 0 0 Z" fill="#4fbf4a" stroke="{K}" stroke-width="3"/>' for x, y, r in ((120, 540, 20), (480, 550, -30), (200, 580, 60))))
if __name__ == "__main__":
    save("under", P)
