"""build_index5.py : write /home/claude/site5/index.html from index5.template.html + books5.py + timing5_*.json"""
import json, os, re
from books5 import BOOKS
H = os.path.dirname(os.path.abspath(__file__))
SITE = "/home/claude/site5"
out = []
for bid, title, pages in BOOKS:
    tm = json.load(open(f"{H}/timing5_{bid}.json"))
    names = ["cover.svg"] + [f"p{i}.svg" for i in range(3, 3 + len(pages) - 1)]
    auds = ["title.mp3"] + [f"p{i}.mp3" for i in range(3, 3 + len(pages) - 1)]
    pics = open(f"{SITE}/books/{bid}/pictures.js").read()
    rows = []
    for (text, anim), img, au in zip(pages, names, auds):
        assert f'"{img}"' in pics, (bid, img)
        assert os.path.exists(f"{SITE}/books/{bid}/{au}"), (bid, au)
        s, e = tm[au]
        rows.append(f'      {{ img: {json.dumps(img)}, text: {json.dumps(text)}, anim: {json.dumps(anim)}, audio: {json.dumps(au)}, speech: [{s:.2f}, {e:.2f}] }}')
    out.append(f'  {{ id: {json.dumps(bid)}, title: {json.dumps(title)}, cover: "cover.svg",\n    pages: [\n' + ",\n".join(rows) + "\n    ] }")
t = open(f"{H}/index5.template.html", encoding="utf-8").read().replace("/*BOOKS*/", ",\n".join(out))
open(f"{SITE}/index.html", "w", encoding="utf-8").write(t)
print("books:", len(BOOKS))
