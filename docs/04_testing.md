# Testing, security and quality

Traceability: every acceptance criterion in `requirements.csv` is covered by at least one test in [tests.csv](tests.csv).

| AC | Requirement | Test(s) | Result |
| --- | --- | --- | --- |
| AC-01 | FR-01 / US-01 kk | T-01, T-15 | PASS |
| AC-02 | FR-01 / US-02 ru | T-02 | PASS |
| AC-03 | FR-01 / US-03 en | T-03 | PASS |
| AC-04 | FR-03 / US-04 | T-04 | PASS |
| AC-05 | FR-11 / US-05, NFR-01 | T-05, T-17 | PASS |
| AC-06 | FR-08 / US-06, NFR-04 | T-06 | PASS (after test fix) |
| AC-07 | FR-10 / US-07 | T-07 | PASS |
| AC-08 | FR-10 / US-07 | T-08 | PASS |
| AC-09 | FR-12 / US-08 | T-09 | PASS |
| AC-10 | NFR-03 / US-05 | T-10 | PASS |
| – | NFR-01 responsive | T-17, T-20, T-21 | PASS |
| – | NFR-03 accessibility | T-13, T-19 | PASS |
| – | NFR-05 security | T-14 | PASS |
| – | NFR-07 maintainability | T-15 | PASS |
| – | NFR-08 / structure | T-11, T-12 | PASS |
| – | error handling | T-09, T-16, T-18 | PASS |

## Automated checks

Script: `tools/run_tests.py` (Python + Playwright, Chromium 1.63 headless). It starts a local server for `src/`
that answers missing pages with `404.html` like Apache does, and runs 21 checks: three-language switching,
`<html lang>`, title, `data-section` markers, meta tags, alt text, no `http://` references, i18n key parity,
console errors, mobile menu at 375 px, horizontal scrolling at 7 widths × 3 languages, 404 page, keyboard skip link,
blocked `localStorage`, reduced motion. Screenshots go to `docs/evidence/`.

| Run | Date | Result | Raw output |
| --- | --- | --- | --- |
| 1 | 2026-12-06 | 19/20 PASS – T-06 FAIL | `evidence/test-run-1-local.json` |
| 2 | 2026-12-06 | 20/20 PASS after fixing the test (D-01) | – |
| 3 | 2026-12-06 | 21/21 PASS after review fixes and D-02 fix | `evidence/test-run-3-local.json` |
| 4 | 2026-12-06 | 5/5 manual checks on the deployed site PASS (T-22…T-26) | `tests.csv` |

Limitations of the automated checks (honest):
- Only the Chromium engine was available in the test environment (Firefox and WebKit could not be installed there).
  The mobile test uses an iPhone user agent and a 375 px touch viewport in Chromium, not a real Safari.
- These runs were against the local copy. Running the script against the deployed URL from the AI agent's
  environment failed: InfinityFree's anti-bot protection blocks automated requests (`ERR_TUNNEL_CONNECTION_FAILED`).
  The deployed site was therefore checked manually by me (T-22…T-25, `06_deployment.md`).

## Manual user testing

Manual testing with another person is **required** and must be done by me on the deployed site.
Protocol (5 minutes, on the tester's own phone):

1. Open the URL, without help, find: (a) where I study, (b) my major, (c) how to contact me.
2. Switch to Kazakh, then Russian, then English. Is all text translated? Anything strange?
3. Open the menu, go to “Plans”, then come back to the top.
4. Open a wrong address (`/abc`) – can you get back?

| ID | Tester (first name only, with consent) | Device / browser | Tasks done | Problems found | Fix |
| --- | --- | --- | --- | --- | --- |
| MT-01 | A friend (name not published) | Opened the deployed site on his own device (model not recorded) | Opened the site and used it on 6 Dec 2026 | None reported – he told me everything works | – |
| MT-02 | Me (Amir Yerlan) | Own computer and own phone, deployed site | All four protocol tasks + HTTPS lock check | None | – |

Honest note: the session with my friend was short and informal. I did not record his device model or time each
task, so MT-01 shows only that another person used the live site without problems. A structured session with
the protocol above is the next improvement.

## Defects and corrections

| ID | Found by | Defect | Correction | Verified by |
| --- | --- | --- | --- | --- |
| D-01 | Automated run 1 (T-06) | Test defect: the “phone number” regex matched the years “2024 (2023” on the page – false alarm | Regex restricted to Kazakhstan phone formats (+7 / 8 7xx …) | T-06 PASS in run 2 |
| D-02 | My own check at 860–1180 px after the review | Header (7 links + language buttons) was wider than the screen in kk/ru between 860 and ~1130 px → horizontal scrolling | Breakpoint for the collapsed menu moved from 860 to 1180 px; new test T-21 checks 7 widths in 3 languages | T-21 PASS |
| D-03 | Agentic review R-01 | Menu had no link to the Privacy section (FR-11) | Added “Privacy” link with translations | T-15, T-11 PASS |
| D-04 | Agentic review R-02 | Logo `aria-label` stayed English in kk/ru | Translated via `data-i18n-attr` | T-01/T-02 PASS |
| D-05 | Agentic review R-07 | Focus outline contrast only ~3:1 on the grey sections | Darker outline colour `#9a5a1c` (~5:1) | T-10 PASS, visual check |

## HTTPS, input validation, secrets, authentication, failure handling, backup

- **HTTPS**: `.htaccess` redirects every HTTP request to HTTPS (301), sends a short HSTS header and a CSP with
  `upgrade-insecure-requests`. All links and assets are relative or `https://` (T-14). The InfinityFree free SSL
  certificate must be issued and installed in the control panel before launch.
- **Input validation**: the only input is the `?lang=` parameter and the stored language. Both are checked against
  the allow-list `["kk","ru","en"]`; anything else is ignored. Text is inserted with `textContent`, never `innerHTML`,
  so no HTML/JS injection is possible through the dictionary or the URL.
- **Secrets**: the site has no API keys, passwords or tokens. FTP / hosting passwords are never stored in the repo
  (`.gitignore` excludes `.env`, FTP config files). The commit history was checked with `git log -p | grep -i -E "pass|token|secret"` – nothing found.
- **Authentication**: not implemented (`has_auth: false`), so there is no private area and no test login.
- **Content Security Policy**: `default-src 'self'`, no inline scripts or styles, no third-party origins.
- **Graceful failure**: blocked `localStorage` does not break the page (T-18); without JavaScript the English text
  is shown; unknown URLs show the 404 page (T-09); missing translation keys fall back to English with a console warning.
- **Backup**: complete source in the public GitHub repository (tag `v1.0`) plus a local copy; the hosting only
  holds a copy of `src/`.
