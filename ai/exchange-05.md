---
id: 5
date: 2026-12-06
tool: Claude (claude.ai agent mode) – separate review sub-agent (general-purpose)
model: Claude Opus 5.5 (claude-opus-5-5)
stage: review
---
## Prompt summary

Agentic code review of the whole site against requirements, security, accessibility, maintainability and Kazakh/Russian
language quality. Read-only. Context: repository map, requirements file, design doc and the mandatory test markers.

## Exact prompt

```text
You are reviewing a student's static personal website for a Software Engineering assignment. Do NOT edit any files. Only read and report.

Repository: /home/claude/tsis01-24B031134
- Requirements with IDs: docs/requirements.csv (FR, NFR, US, AC)
- Design: docs/03_design.md
- Website files (uploaded as-is to Apache shared hosting InfinityFree htdocs): src/index.html, src/404.html, src/css/style.css, src/js/i18n.js, src/js/main.js, src/.htaccess, src/img/steppe.svg, src/favicon.svg
- Mandatory automated-check markers: language buttons data-testid="lang-kk|lang-ru|lang-en" on every main page; mobile menu button data-testid="menu"; switching language changes <html lang>; sections marked data-section = intro, education, subjects, activities, projects, plans, contact, privacy; meta charset utf-8, viewport, meaningful title; every image has alt; no horizontal scroll at 375 px; HTTPS only, no http:// assets.

Review the code against: (1) the requirements and the markers above, (2) security (HTTPS, CSP in .htaccess, link targets, injection), (3) accessibility (WCAG 2.1 AA: landmarks, focus, aria, contrast, reduced motion, keyboard), (4) maintainability (i18n key consistency between kk/ru/en, duplication, dead code), (5) quality of the Kazakh and Russian text (grammar, naturalness).

Output a numbered list of 6 to 10 concrete findings. For each: ID (R-01...), file and line or selector, the problem, a concrete suggested fix, severity (high/medium/low). Be specific and verify each claim by reading the code; do not invent problems. Keep the whole answer under 700 words.
```

## Complete response

I read every file in src/ and the requirements. I also ran a script that loads the i18n file and compares the keys. Things that are already correct, so they are left out of the findings: all three languages have the same 76 keys. Text goes in with `textContent` only. `?lang=` is checked against an allow-list. Every `target="_blank"` link has `rel="noopener noreferrer"`. Nothing inline breaks the CSP. All required `data-testid`/`data-section` markers, charset, viewport and title are present, and the one `<img>` has a translated alt. Reduced motion is handled in both CSS and JS. Total size of the site files is about 46 KB.

**Findings**

**R-01** — `src/index.html` lines 22–31 (`#site-nav ul`)
Problem: the menu has no link to `#privacy` (or `#intro`). FR-11 says the menu must reach every section, so Privacy is only reachable by scrolling. NFR-02 is weakened too.
Fix: add `<li><a href="#privacy" data-i18n="nav.privacy">Privacy</a></li>` and add `nav.privacy` to kk/ru/en ("Құпиялылық" / "Конфиденциальность" / "Privacy").
Severity: medium

**R-02** — `src/index.html:17` and `src/404.html:16` (`.brand` with `aria-label="Amir Yerlan"`)
Problem: this label is hard-coded and never translated. In KK/RU the visible text is "Әмір Ерлан"/"Амир Ерлан", but screen readers still say "Amir Yerlan". That breaks WCAG 2.5.3 (Label in Name) and AC-01/02 ("all text").
Fix: add `data-i18n-attr="aria-label:intro.name"`, or drop the aria-label and hide `.brand-name` below 420 px with a visually-hidden class instead of `display:none`.
Severity: medium

**R-03** — `src/.htaccess` lines 19–25
Problem: HTTPS is forced only by a 301 redirect. There is no HSTS header, so the first request can still be downgraded. NFR-05 says HTTPS only.
Fix: add `Header always set Strict-Transport-Security "max-age=31536000"` and add `upgrade-insecure-requests` to the CSP.
Severity: medium

**R-04** — `src/js/i18n.js` lines 37–39, 57–60, 63 (kk)
Problems:
- The degree is written "Есептеуіш техника және бағдарламалық қамтамасыз ету". The usual official form is "Есептеу техникасы және бағдарламалық қамтамасыз ету"; please check it against KBTU's official programme name.
- `act.hobby.d`: "тамашалағанды … оқығанды ұнатамын" is colloquial; "табиғатты тамашалауды және электронды кітап оқуды ұнатамын" is more natural.
Severity: medium

**R-05** — `src/js/i18n.js:87` (`privacy.p3`, kk), `:94` (`nf.text`), `:85`
Problems:
- "…көрсетемін: телефон нөмірі, мекенжай, бағалар және құжаттар жоқ" — the list after the colon does not connect grammatically to the first half.
- "басқа жерге көшірілген" sounds odd for a web page.
- "бөгде скрипттер" is less common than "үшінші тарап скрипттері".
Fix: "…: мұнда телефон нөмірі, мекенжай, бағалар мен құжаттар жоқ", "басқа мекенжайға көшірілген", "үшінші тарап скрипттері".
Severity: low

**R-06** — `src/js/i18n.js` lines 116, 147 (ru)
Problems:
- `intro.text` says "Я учусь … Учусь создавать" — the same verb twice.
- `act.hobby.d`: "смотреть на природу" is a word-for-word copy of the English, and "отдохнуть и находить" mixes verb aspects.
Fix: "…Сейчас осваиваю создание надёжных программ."; "Люблю бывать на природе и читать электронные книги — это помогает отдохнуть и найти новые идеи."
Severity: low

**R-07** — `src/css/style.css:41` (`:focus-visible`, outline `#c4772c`)
Problem: by my calculation the focus outline is about 3.3:1 on `--bg` and only about 3.0:1 on `.section-alt` (`#f1efe8`). That is barely at the WCAG 1.4.11 minimum of 3:1.
Fix: use a darker outline such as `#9a5a1c` (about 5:1), or `var(--accent)` with a white inner `box-shadow`.
Severity: low

**R-08** — `src/js/i18n.js:14,103,192` and `main.js:32–35`
Problems:
- The `menu.label` key is never used (dead code).
- `t()` quietly falls back to English when a key is missing, so a missing kk/ru string would not be noticed.
Fix: delete `menu.label`. Add a `console.warn` in `t()` when a key is missing, or a small key-parity test in `docs/04_testing.md`.
Severity: low

**R-09** — `src/index.html` (all English text) and `src/404.html:7`
Problem: every English string exists twice, once in the HTML (no-JS fallback) and once in `I18N.en`. That is two sources to keep in sync, against NFR-07. Also, the 404 page reuses the home page's meta description.
Fix: either keep the HTML text as minimal placeholders or add a check that HTML text matches `I18N.en`. Give the 404 page its own `nf.description` key.
Severity: low

**R-10** — `docs/03_design.md:45` vs `src/css/style.css` lines 98, 121, 145–146
Problem: the design doc says "mobile-first layout", but the CSS is desktop-first (all breakpoints are `max-width`). Also, a possible risk: if the "no http:// assets" check is just a text search, it will also match the `xmlns="http://www.w3.org/2000/svg"` line in `img/steppe.svg` and `favicon.svg`. That line is a label, not a download.
Fix: correct the doc, or switch the CSS to `min-width` breakpoints. Note in the testing doc that the SVG `xmlns` line is a namespace, not an asset.
Severity: low

Nothing was edited.

## Output used

Findings R-01 … R-10 as the review backlog. Decisions and reasons: `docs/05_ai_review.md`.

## Problems found

- R-03: the suggested one-year HSTS is risky on free hosting whose certificate can lapse → corrected to one day.
- R-09: removing the English HTML fallback would break the no-JavaScript experience (design decision DD-01) → rejected.
- The agent did not notice that adding a 7th menu link (its own R-01) would overflow the header at 860–1180 px (found by me, D-02).

## Changes made

Commit d84e366: privacy nav link, translated brand `aria-label`, HSTS (1 day) + `upgrade-insecure-requests`,
focus colour `#9a5a1c`, kk/ru wording, removed `menu.label`, console warning in `t()`, corrected design doc,
nav breakpoint 1180 px, new test T-21.

## Verification sources

- Re-run of `tools/run_tests.py`: 21/21 PASS (`docs/evidence/test-run-3-local.json`).
- Measured `document.documentElement.scrollWidth` at 860–1280 px in all languages (found D-02).
- WCAG 2.1 success criteria 1.4.11 (non-text contrast) and 2.5.3 (label in name), https://www.w3.org/TR/WCAG21/
- MDN: Strict-Transport-Security, https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Strict-Transport-Security
