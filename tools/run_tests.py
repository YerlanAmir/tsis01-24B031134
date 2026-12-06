"""Automated browser tests for the TSIS #01 website (Playwright, Chromium).

Usage:
    python3 tools/run_tests.py                 # serves ./src locally on http://127.0.0.1:8765
    python3 tools/run_tests.py https://site    # runs the same checks against the deployed site

Writes one line per test to stdout (CSV-like) and screenshots to docs/evidence/.
"""
import csv
import datetime
import functools
import http.server
import json
import os
import re
import sys
import threading

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
EVID = os.path.join(ROOT, "docs", "evidence")
TODAY = datetime.date.today().isoformat()
SECTIONS = ["intro", "education", "subjects", "activities", "projects", "plans", "contact", "privacy"]


class Handler(http.server.SimpleHTTPRequestHandler):
    """Static server that serves 404.html like Apache ErrorDocument."""

    def log_message(self, *args):
        pass

    def send_error(self, code, message=None, explain=None):
        if code == 404:
            body = open(os.path.join(SRC, "404.html"), "rb").read()
            self.send_response(404)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            super().send_error(code, message, explain)


def serve():
    handler = functools.partial(Handler, directory=SRC)
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 8765), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return "http://127.0.0.1:8765"


def load_dict(page):
    return page.evaluate("() => I18N")


results = []


def record(test_id, ac_id, category, steps, expected, ok, actual, evidence=""):
    results.append({
        "test_id": test_id, "ac_id": ac_id, "category": category, "steps": steps,
        "expected": expected, "actual": actual, "result": "PASS" if ok else "FAIL",
        "date": TODAY, "evidence": evidence, "fix": "",
    })
    print(f"{test_id},{'PASS' if ok else 'FAIL'},{actual}")


def visible_texts_match(page, lang):
    """Every [data-i18n] element shows the dictionary text of `lang`."""
    return page.evaluate(
        """(lang) => {
            const bad = [];
            document.querySelectorAll('[data-i18n]').forEach(el => {
              const k = el.getAttribute('data-i18n');
              if (I18N[lang][k] !== el.textContent) bad.push(k);
            });
            return bad;
        }""",
        lang,
    )


def main():
    base = sys.argv[1].rstrip("/") if len(sys.argv) > 1 else serve()
    tag = "deployed" if len(sys.argv) > 1 else "local"
    with sync_playwright() as p:
        browser = p.chromium.launch()
        desk = browser.new_context(viewport={"width": 1280, "height": 860}, locale="en-US")
        page = desk.new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.goto(base + "/")

        # T-01..T-03 language switching
        for tid, ac, lang in (("T-01", "AC-01", "kk"), ("T-02", "AC-02", "ru"), ("T-03", "AC-03", "en")):
            page.click(f'[data-testid="lang-{lang}"]')
            bad = visible_texts_match(page, lang)
            html_lang = page.evaluate("document.documentElement.lang")
            title = page.title()
            d = load_dict(page)
            ok = not bad and html_lang == lang and title == d[lang]["meta.title"]
            shot = f"docs/evidence/{tag}-{tid.lower()}-{lang}.png"
            page.screenshot(path=os.path.join(ROOT, shot))
            record(tid, ac, "language", f"Open home and click {lang.upper()}",
                   f"All texts and title in {lang}; html lang={lang}", ok,
                   f"html lang={html_lang}; title='{title}'; mismatched keys={len(bad)}", shot)

        # T-04 education content
        page.click('[data-testid="lang-en"]')
        edu = page.inner_text('[data-section="education"]')
        ok = all(s in edu for s in ("KBTU", "Computing Systems and Software", "Daryn"))
        record("T-04", "AC-04", "content", "Open Education section (EN)",
               "KBTU, major and previous school visible", ok,
               "KBTU, major and Daryn school found" if ok else "missing text")

        # T-06 contact: https link and no private data
        hrefs = page.eval_on_selector_all('[data-section="contact"] a', "els => els.map(e => e.href)")
        body = page.inner_text("body")
        # Kazakhstan phone formats: +7 / 8 followed by 10 digits with optional separators
        phone = re.search(r"(?:\+7|\b8)[\s(-]*7\d{2}[\s)-]*\d{3}[\s-]*\d{2}[\s-]*\d{2}", body)
        ok = bool(hrefs) and all(h.startswith("https://github.com/") for h in hrefs) and not phone
        record("T-06", "AC-06", "privacy", "Read Contact section links and search page for phone patterns",
               "GitHub link over HTTPS; no phone number", ok,
               f"links={hrefs}; phone pattern found={bool(phone)}")

        # T-07 remembered language after reload
        page.goto(base + "/")
        page.click('[data-testid="lang-ru"]')
        page.goto(base + "/")  # new load without ?lang
        ok = page.evaluate("document.documentElement.lang") == "ru"
        record("T-07", "AC-07", "language", "Select RU, open the home URL again without ?lang",
               "Page opens in Russian", ok, f"html lang={page.evaluate('document.documentElement.lang')}")

        # T-08 ?lang=kk
        page.goto(base + "/?lang=kk")
        ok = page.evaluate("document.documentElement.lang") == "kk" and "Әмір" in page.inner_text("h1")
        record("T-08", "AC-08", "language", "Open /?lang=kk",
               "Page opens in Kazakh", ok, f"html lang={page.evaluate('document.documentElement.lang')}; h1={page.inner_text('h1')}")

        # T-10 keyboard: skip link first, focus visible
        page.goto(base + "/?lang=en")
        page.keyboard.press("Tab")
        info = page.evaluate("""() => { const a = document.activeElement; const cs = getComputedStyle(a);
            return {cls: a.className, outline: cs.outlineStyle + ' ' + cs.outlineWidth, top: a.getBoundingClientRect().top}; }""")
        ok = info["cls"] == "skip-link" and info["outline"] != "none 0px" and info["top"] >= 0
        page.screenshot(path=os.path.join(ROOT, f"docs/evidence/{tag}-t10-skiplink.png"))
        record("T-10", "AC-10", "accessibility", "Load page and press Tab once",
               "Visible skip link with focus outline", ok, f"focused={info['cls']}; outline={info['outline']}",
               f"docs/evidence/{tag}-t10-skiplink.png")

        # T-11 sections
        found = page.eval_on_selector_all("[data-section]", "els => els.map(e => e.dataset.section)")
        ok = all(s in found for s in SECTIONS)
        record("T-11", "", "structure", "List all [data-section] blocks",
               "intro, education, subjects, activities, projects, plans, contact, privacy", ok, ", ".join(found))

        # T-12 meta
        meta = page.evaluate("""() => ({cs: !!document.querySelector('meta[charset="utf-8"]'),
            vp: !!document.querySelector('meta[name="viewport"]'), cset: document.characterSet, title: document.title})""")
        ok = meta["cs"] and meta["vp"] and meta["cset"] == "UTF-8" and len(meta["title"]) > 5
        record("T-12", "", "html", "Inspect head of index.html", "meta charset utf-8, viewport, meaningful title",
               ok, json.dumps(meta, ensure_ascii=False))

        # T-13 alt text on every image (all languages)
        missing = []
        for lang in ("kk", "ru", "en"):
            page.click(f'[data-testid="lang-{lang}"]')
            missing += page.eval_on_selector_all("img", "els => els.filter(e => !e.alt || !e.alt.trim()).map(e => e.src)")
        record("T-13", "", "accessibility", "Check alt of every <img> in kk, ru, en", "No image without alt",
               not missing, f"images without alt: {len(missing)}")

        # T-14 no insecure http:// assets or links
        html = page.content()
        insecure = [u for u in re.findall(r'(?:src|href)="(http://[^"]+)"', html)]
        record("T-14", "", "security", "Search HTML for src/href starting with http://", "No http:// references",
               not insecure, f"insecure references: {len(insecure)}")

        # T-15 i18n key parity
        d = load_dict(page)
        keys = {k: set(v.keys()) for k, v in d.items()}
        diff = (keys["kk"] ^ keys["en"]) | (keys["ru"] ^ keys["en"])
        empty = [f"{l}:{k}" for l, v in d.items() for k, s in v.items() if not s.strip()]
        used = set(page.eval_on_selector_all("[data-i18n]", "els => els.map(e => e.dataset.i18n)"))
        unknown = used - keys["en"]
        ok = not diff and not empty and not unknown
        record("T-15", "AC-01", "maintainability", "Compare keys of I18N.kk, I18N.ru, I18N.en and keys used in HTML",
               "Same keys, no empty strings, no unknown keys", ok,
               f"{len(keys['en'])} keys each; differing={len(diff)}; empty={len(empty)}; unknown={len(unknown)}")

        # T-16 console errors
        record("T-16", "", "error handling", "Load and use the page, collect console errors", "No JavaScript errors",
               not errors, f"errors: {errors[:3]}")
        desk.close()

        # Mobile context
        mob = browser.new_context(viewport={"width": 375, "height": 812}, device_scale_factor=2, is_mobile=True, has_touch=True,
                                  user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
        m = mob.new_page()
        m.goto(base + "/?lang=en")

        # T-05 mobile menu
        nav_hidden = not m.is_visible("#site-nav a[href='#plans']")
        m.click('[data-testid="menu"]')
        m.wait_for_timeout(150)
        m.screenshot(path=os.path.join(ROOT, f"docs/evidence/{tag}-t05-menu-open.png"))
        m.click("#site-nav a[href='#plans']")
        m.wait_for_timeout(900)
        closed = m.get_attribute('[data-testid="menu"]', "aria-expanded") == "false"
        top = m.evaluate("document.getElementById('plans').getBoundingClientRect().top")
        ok = nav_hidden and closed and -5 < top < 140
        record("T-05", "AC-05", "navigation", "375 px: tap menu, tap Plans",
               "Menu opens, page scrolls to Plans, menu closes", ok,
               f"hidden before={nav_hidden}; closed after={closed}; plans top={round(top)}px",
               f"docs/evidence/{tag}-t05-menu-open.png")

        # T-17 no horizontal scroll at 375 px in each language + language buttons visible
        res = []
        for lang in ("kk", "ru", "en"):
            m.goto(base + f"/?lang={lang}")
            sw = m.evaluate("document.documentElement.scrollWidth")
            vis = all(m.is_visible(f'[data-testid="lang-{x}"]') for x in ("kk", "ru", "en"))
            res.append((lang, sw, vis))
            m.screenshot(path=os.path.join(ROOT, f"docs/evidence/{tag}-t17-mobile-{lang}.png"), full_page=True)
        ok = all(sw <= 375 and vis for _, sw, vis in res)
        record("T-17", "AC-05", "responsive", "Open page at 375 px in kk, ru, en; measure scrollWidth",
               "scrollWidth <= 375 and language buttons visible", ok,
               "; ".join(f"{l}: {sw}px buttons={v}" for l, sw, v in res), f"docs/evidence/{tag}-t17-mobile-kk.png")

        # T-09 404 page
        m.goto(base + "/no-such-page-xyz")
        r = m.request.get(base + "/no-such-page-xyz")
        ok = r.status == 404 and m.is_visible("a[href='/']") and m.is_visible('[data-testid="lang-kk"]')
        m.click('[data-testid="lang-kk"]')
        m.screenshot(path=os.path.join(ROOT, f"docs/evidence/{tag}-t09-404-kk.png"))
        ok = ok and m.evaluate("document.documentElement.lang") == "kk"
        record("T-09", "AC-09", "error handling", "Open /no-such-page-xyz and switch to KK",
               "404 status, page in Kazakh with link to /", ok, f"status={r.status}; title='{m.title()}'",
               f"docs/evidence/{tag}-t09-404-kk.png")
        mob.close()

        # T-18 storage blocked -> page still works
        ctx = browser.new_context(viewport={"width": 1280, "height": 800})
        ctx.add_init_script("Object.defineProperty(window, 'localStorage', {get() { throw new Error('blocked'); }});")
        pg = ctx.new_page()
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(base + "/")
        pg.click('[data-testid="lang-ru"]')
        ok = not errs and pg.evaluate("document.documentElement.lang") == "ru"
        record("T-18", "", "error handling", "Block localStorage, load page, click RU",
               "No errors, language still switches", ok, f"page errors={len(errs)}; lang={pg.evaluate('document.documentElement.lang')}")
        ctx.close()

        # T-19 reduced motion: content visible without animation
        ctx = browser.new_context(viewport={"width": 1280, "height": 800}, reduced_motion="reduce")
        pg = ctx.new_page()
        pg.goto(base + "/")
        op = pg.evaluate("getComputedStyle(document.querySelector('#plans .reveal')).opacity")
        record("T-19", "", "accessibility", "Emulate prefers-reduced-motion and check a below-the-fold card",
               "Card fully visible (opacity 1) without scrolling animation", op == "1", f"opacity={op}")
        ctx.close()

        # T-20 desktop layout 1280 px: nav visible, menu button hidden
        ctx = browser.new_context(viewport={"width": 1280, "height": 860})
        pg = ctx.new_page()
        pg.goto(base + "/?lang=en")
        ok = pg.is_visible("#site-nav a[href='#education']") and not pg.is_visible('[data-testid="menu"]')
        pg.screenshot(path=os.path.join(ROOT, f"docs/evidence/{tag}-t20-desktop.png"))
        record("T-20", "", "responsive", "Open page at 1280 px", "Navigation links visible, menu button hidden", ok,
               f"nav visible={pg.is_visible('#site-nav a[href=\"#education\"]')}", f"docs/evidence/{tag}-t20-desktop.png")
        ctx.close()

        # T-21 no horizontal overflow at intermediate widths (defect D-02)
        ctx = browser.new_context()
        pg = ctx.new_page()
        over = []
        for w in (320, 768, 860, 1024, 1180, 1440, 1920):
            pg.set_viewport_size({"width": w, "height": 800})
            for lang in ("kk", "ru", "en"):
                pg.goto(base + f"/?lang={lang}")
                sw = pg.evaluate("document.documentElement.scrollWidth")
                if sw > w:
                    over.append(f"{lang}@{w}:{sw}")
        record("T-21", "", "responsive", "Open page at 320, 768, 860, 1024, 1180, 1440, 1920 px in kk, ru, en",
               "No horizontal scrolling at any width", not over, "overflow: " + (", ".join(over) or "none"))
        ctx.close()
        browser.close()

    out = os.path.join(ROOT, "docs", f"tests-{tag}-run.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(sorted(results, key=lambda r: r["test_id"]), f, ensure_ascii=False, indent=1)
    fails = [r for r in results if r["result"] == "FAIL"]
    print(f"\n{len(results) - len(fails)}/{len(results)} passed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
