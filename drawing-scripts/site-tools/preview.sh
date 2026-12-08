#!/bin/sh
# preview.sh <book-dir> : render every svg there to one contact sheet <book-dir>/../_preview_<book>.png
d=$1; b=$(basename $d); t=$(mktemp -d)
for f in $d/*.svg; do rsvg-convert -w 300 -h 300 "$f" -o "$t/$(basename ${f%.svg}).png"; done
python3 - "$t" "/home/claude/preview_$b.png" <<'P'
import sys, glob, re
from PIL import Image, ImageDraw
fs = sorted(glob.glob(sys.argv[1] + "/*.png"), key=lambda f: [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", f)])
cols = 4; rows = (len(fs)+3)//4
S = Image.new("RGB", (cols*310, rows*330), "white"); D = ImageDraw.Draw(S)
for k, f in enumerate(fs):
    x, y = (k % cols)*310, (k//cols)*330
    S.paste(Image.open(f).convert("RGB"), (x+5, y+25)); D.text((x+8, y+6), f.split("/")[-1], fill="black")
S.save(sys.argv[2])
P
