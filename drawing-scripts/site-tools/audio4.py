"""audio4.py <extract-dir> <book-id> <title-cut-seconds> [pdf-page ...]
(site 4) Copies page MP3s as-is, trims the title MP3 so it only says the title, and prints the
speech [start, end] for every clip (used for the word highlight).
Pages: PDF page 1 = title.mp3. Give the PDF pages to keep after it (default: every page from 3 that has
one MP3). They are renumbered p3.mp3, p4.mp3 ... in that order, so skipped pages leave no gaps."""
import sys, os, glob, re, shutil, subprocess, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from segs import load, segs
src, bid, cut = sys.argv[1], sys.argv[2], float(sys.argv[3])
out = f"/home/claude/site4/books/{bid}"; os.makedirs(out, exist_ok=True)
bypage = {}
for f in sorted(glob.glob(src + "/page*__*.mp3")):
    bypage.setdefault(int(re.search(r"page(\d+)__", f).group(1)), []).append(f)
keep = [int(a) for a in sys.argv[4:]] or [p for p in sorted(bypage) if p >= 3]
for p in [1] + keep:
    assert len(bypage.get(p, [])) == 1, f"PDF page {p} has {len(bypage.get(p, []))} MP3s - choose by hand"
res = {}
for k, pg in enumerate([1] + keep):
    f = bypage[pg][0]
    name = "title.mp3" if pg == 1 else f"p{k+2}.mp3"
    dst = os.path.join(out, name)
    if pg == 1:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-t", f"{cut:.2f}", "-af", f"afade=t=out:st={cut-0.08:.2f}:d=0.08",
                        "-ac", "1", "-ar", "44100", "-b:a", "80k", dst], check=True)
    else:
        shutil.copyfile(f, dst)
    sg, d = segs(load(dst))
    res[name] = [max(0.02, round(sg[0][0], 2)), round(sg[-1][1], 2)]
    print(f"{name:10s} <- pdf p{pg:<3d} dur {d:4.2f} speech {res[name]}  segs {sg}")
json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"timing4_{bid}.json"), "w"))
