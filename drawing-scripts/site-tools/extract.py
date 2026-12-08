"""extract.py <pdf> <outdir> : save each page's MP3 (named by page index) + render pages"""
import sys, os, pikepdf, subprocess, json
pdf, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
p = pikepdf.open(pdf)
info = []
for i, page in enumerate(p.pages, 1):
    names = []
    found = {}
    def walk(o, depth=0):
        if depth > 12: return
        if isinstance(o, (pikepdf.Dictionary, pikepdf.Stream)):
            if "/EF" in o:
                n = str(o.get("/UF", o.get("/F", "x")))
                if n.lower().endswith(".mp3"):
                    found[n] = o.EF.F.read_bytes()
                return
            for k in o.keys():
                if k in ("/P", "/Parent", "/AP", "/MK", "/Resources"): continue
                walk(o[k], depth+1)
        elif isinstance(o, pikepdf.Array):
            for x in o: walk(x, depth+1)
    for a in page.get("/Annots", []) or []:
        walk(a)
    for n, data in found.items():
        open(os.path.join(out, f"page{i:02d}__{n}"), "wb").write(data)
        names.append((n, len(data)))
    info.append({"page": i, "mp3": names})
print(json.dumps(info))
subprocess.run(["pdftoppm", "-r", "40", "-png", pdf, os.path.join(out, "pg")], check=True)
