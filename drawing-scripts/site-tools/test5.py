"""test5.py [site-dir] : headless check of the Picture books 5th site on a desktop and a phone screen.
For every book: it opens from the shelf, every page picture is in place (inline SVG), each card sits inside the
reading area, the words fit their box, tapping the picture and tapping a word play the page's MP3 (it really advances in time), and a
word lights up.  Saves a screenshot of each book's longest page per screen to /home/claude/shots5/.
A missing favicon is ignored, and so are the web-font requests (this machine is offline)."""
import sys, os, json, threading, functools, http.server, time
from playwright.sync_api import sync_playwright

SITE = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/site5"
SHOTS = "/home/claude/shots5"; os.makedirs(SHOTS, exist_ok=True)
PORT = 8765
OFFLINE_HOSTS = ("fonts.googleapis.com", "fonts.gstatic.com")   # this test machine has no internet; the web fonts load on the real site
SCREENS = {"desktop": dict(viewport={"width": 1280, "height": 800}),
           "phone": dict(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True, device_scale_factor=2)}
SPY = """window.__played = [];
const _play = HTMLMediaElement.prototype.play;
HTMLMediaElement.prototype.play = function () {
  const rec = { src: this.src, ok: null, t: 0 }; window.__played.push(rec);
  this.addEventListener("timeupdate", () => { rec.t = this.currentTime; });
  return _play.call(this).then(v => { rec.ok = true; return v; }, e => { rec.ok = String(e); throw e; });
};"""

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

def serve():
    h = functools.partial(Quiet, directory=SITE)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv

def books_in(page):
    return page.evaluate("() => [...document.querySelectorAll('#shelf .cover')].map(c => c.dataset.id)")

def check_book(page, bid, screen, problems):
    page.goto(f"http://127.0.0.1:{PORT}/index.html?all#{bid}")
    page.wait_for_function("() => document.querySelectorAll('#pages .art').length > 0 && [...document.querySelectorAll('#pages .art')].every(a => a.querySelector('svg'))", timeout=15000)
    info = page.evaluate("""() => [...document.querySelectorAll('#pages .pic')].map(p => {
        const w = p.querySelector('.words'), a = p.querySelector('.art svg');
        const box = document.getElementById('pages').getBoundingClientRect(), r = p.getBoundingClientRect();
        return { svg: !!a, parts: a ? a.querySelectorAll('*').length : 0, fits: w.scrollHeight <= w.clientHeight + 1,
                 font: parseFloat(getComputedStyle(w).fontSize), len: w.textContent.trim().length, inside: r.top >= box.top - 1 && r.bottom <= box.bottom + 1 };
    })""")
    for k, d in enumerate(info):
        if not d["svg"] or d["parts"] < 5: problems.append(f"{screen} {bid} page {k + 1}: picture missing")
        if not d["inside"]: problems.append(f"{screen} {bid} page {k + 1}: card runs outside the reading area")
        if not d["fits"]: problems.append(f"{screen} {bid} page {k + 1}: words do not fit ({d['font']}px)")
    longest = max(range(len(info)), key=lambda k: info[k]["len"])
    for k, how in ((0, "picture"), (longest, "word")):
        page.evaluate("k => document.querySelectorAll('#pages .page')[k].scrollIntoView({inline:'center'})", k)
        page.wait_for_timeout(400)
        n0 = page.evaluate("() => window.__played.length")
        target = page.locator(f'.pic[data-i="{k}"] ' + (".art" if how == "picture" else ".w")).first
        target.click()
        lit = 0
        for _ in range(14):              # watch while the clip plays: a short title clip is over in about a second
            page.wait_for_timeout(100)
            lit = lit or page.evaluate(f"() => document.querySelectorAll('.pic[data-i=\"{k}\"] .w.on').length")
        page.wait_for_timeout(400)
        rec = page.evaluate("n => window.__played.slice(n)", n0)
        played = [r for r in rec if r["ok"] is True and r["t"] > 0.2]
        if not played: problems.append(f"{screen} {bid} page {k + 1}: tapping the {how} did not play audio {rec}")
        if not lit: problems.append(f"{screen} {bid} page {k + 1}: no word lit up")
        if k == longest:
            page.screenshot(path=f"{SHOTS}/{screen}_{bid}.png")
    return len(info), info[longest]["font"]

def main():
    srv = serve()
    problems, report = [], []
    with sync_playwright() as p:
        br = p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
        for screen, opts in SCREENS.items():
            ctx = br.new_context(**opts)
            ctx.add_init_script(SPY)
            page = ctx.new_page()
            errs = []
            page.on("console", lambda m: m.type == "error" and errs.append(m.text))
            page.on("pageerror", lambda e: errs.append(str(e)))
            page.on("requestfailed", lambda r: errs.append("failed " + r.url))
            page.on("response", lambda r: r.status >= 400 and errs.append(f"{r.status} {r.url}"))
            page.goto(f"http://127.0.0.1:{PORT}/index.html")
            ids = books_in(page)
            page.screenshot(path=f"{SHOTS}/{screen}_shelf.png", full_page=True)
            for bid in ids:
                n, font = check_book(page, bid, screen, problems)
                report.append(f"{screen:8s} {bid:26s} pages {n:2d}  longest-page font {font:.0f}px")
            errs = [e for e in errs if "favicon" not in e and not any(h in e for h in OFFLINE_HOSTS)]
            problems += [f"{screen} console: {e}" for e in errs]
            report.append(f"{screen}: {len(ids)} books on the shelf")
            ctx.close()
        br.close()
    srv.shutdown()
    print("\n".join(report))
    print("PROBLEMS:" if problems else "no problems found")
    print("\n".join(problems))

main()
