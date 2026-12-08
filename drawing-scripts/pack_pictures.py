"""Pack each book's page pictures into one file: books/<id>/pictures.js

The website host allows at most 512 files, so instead of one .svg per page
each book keeps cover.svg (for the bookshelf) plus one pictures.js holding
all its page pictures (and a copy of the cover). index.html loads that file when the book is opened.

usage: python3 pack_pictures.py /path/to/site [book-id ...]
Run it after a make_*.py script has written new .svg pictures.
"""
import sys, os, json, glob

site = sys.argv[1]
ids = sys.argv[2:] or sorted(os.listdir(os.path.join(site, "books")))
for bid in ids:
    d = os.path.join(site, "books", bid)
    packf = os.path.join(d, "pictures.js")
    pics = {}
    if os.path.exists(packf):   # keep what is already packed
        txt = open(packf, encoding="utf-8").read()
        pics = json.loads(txt[txt.index("] = ") + 4: txt.rstrip().rindex(";")])
    loose = [f for f in sorted(glob.glob(os.path.join(d, "*.svg"))) if os.path.basename(f) != "cover.svg"]
    for f in loose:
        pics[os.path.basename(f)] = open(f, encoding="utf-8").read()
    cov = os.path.join(d, "cover.svg")     # the cover stays as a file (bookshelf) and is packed too,
    if os.path.exists(cov):                 # so the first page can show it inline with moving parts
        pics["cover.svg"] = open(cov, encoding="utf-8").read()
    if not pics:
        continue
    with open(packf, "w", encoding="utf-8") as out:
        out.write("/* page pictures for this book, packed by pack_pictures.py */\n")
        out.write(f"(window.PICS = window.PICS || {{}})[{json.dumps(bid)}] = {json.dumps(pics, ensure_ascii=False)};\n")
    for f in loose:
        os.remove(f)
    print(f"{bid}: {len(pics)} pictures packed")
