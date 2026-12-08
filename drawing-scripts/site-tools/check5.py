"""check5.py [book-id ...] : honest, non-listening checks of the site-5 clips against books5.py.
For every page: the clip exists, its speech length, syllables per second of voiced time (pauses left out) (rough vowel-group count;
flags < 2.0 or > 6.5 when the text has at least MIN_SYL syllables - very short texts like a one-word title
are naturally slow), and duplicate clips (md5) inside a book. It cannot tell whether the voice says the right words."""
import sys, os, json, hashlib, re
from books5 import BOOKS
from segs import load, segs
H = os.path.dirname(os.path.abspath(__file__))
SITE5 = "/home/claude/site5/books"
LOW, HIGH, MIN_SYL = 2.0, 6.5, 4
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
def say_number(n):
    """0..999 in words, so numbers printed as digits are counted as they are spoken"""
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + ("" if n % 10 == 0 else " " + ONES[n % 10])
    return ONES[n // 100] + " hundred" + ("" if n % 100 == 0 else " " + say_number(n % 100))
def syllables(text):
    text = re.sub(r"\d+", lambda m: say_number(int(m.group())), text)
    return sum(max(1, len(re.findall(r"[aeiouy]+", w)) - (w.endswith("e") and len(re.findall(r"[aeiouy]+", w)) > 1)) for w in re.findall(r"[a-z]+", text.lower()))
want = set(sys.argv[1:])
bad = 0
for bid, title, pages in BOOKS:
    if want and bid not in want:
        continue
    tm = json.load(open(f"{H}/timing5_{bid}.json"))
    auds = ["title.mp3"] + [f"p{i}.mp3" for i in range(3, 3 + len(pages) - 1)]
    seen = {}
    for (text, _), au in zip(pages, auds):
        f = f"{SITE5}/{bid}/{au}"
        h = hashlib.md5(open(f, "rb").read()).hexdigest()
        dup = seen.get(h); seen[h] = au
        s, e = tm[au]; n = syllables(text); voiced = sum(b - a for a, b in segs(load(f))[0]); rate = n / max(voiced, .1)
        flag = "DUPLICATE of " + dup if dup else ("SUSPECT rate" if n >= MIN_SYL and not LOW <= rate <= HIGH else "ok")
        bad += flag != "ok"
        print(f"{bid:26s} {au:9s} speech {e - s:5.2f}s voiced {voiced:5.2f}s  syllables {n:2d}  {rate:4.2f}/s  {flag}")
    assert len(tm) == len(pages), f"{bid}: {len(tm)} clips for {len(pages)} pages"
print("flags:", bad)
