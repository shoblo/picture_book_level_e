"""audio3.py <extract-dir> <book-id> <title-cut-seconds>
(site 3) Copies page MP3s as-is (p3.mp3 ...), trims the title MP3 so it only says the title,
and prints the speech [start, end] for every clip (used for the word highlight)."""
import sys, os, glob, re, shutil, subprocess, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from segs import load, segs
src, bid, cut = sys.argv[1], sys.argv[2], float(sys.argv[3])
out = f"/home/claude/site3/books/{bid}"; os.makedirs(out, exist_ok=True)
files = sorted(glob.glob(src + "/page*__*.mp3"))
res = {}
for f in files:
    pg = int(re.search(r"page(\d+)__", f).group(1))
    if pg == 2: continue                      # duplicate title page
    name = "title.mp3" if pg == 1 else f"p{pg}.mp3"
    dst = os.path.join(out, name)
    if pg == 1:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-t", f"{cut:.2f}", "-af", f"afade=t=out:st={cut-0.08:.2f}:d=0.08",
                        "-ac", "1", "-ar", "44100", "-b:a", "80k", dst], check=True)
    else:
        shutil.copyfile(f, dst)
    sg, d = segs(load(dst))
    res[name] = [max(0.02, round(sg[0][0], 2)), round(sg[-1][1], 2)]
    print(f"{name:10s} dur {d:4.2f} speech {res[name]}  segs {sg}")
json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"timing3_{bid}.json"), "w"))
