# AI workflow and agentic review

## Context given to the agent

Tool: Claude (claude.ai agent mode), model Claude Opus 5.5. The review was done by a **separate sub-agent** that had not
written the code, so the code was not grading itself. The exact prompt and complete answer are in
[`ai/exchange-05.md`](../ai/exchange-05.md).

Context engineering – instead of “review my site”, the agent received:
- the repository path and a **repository map** (which file does what, what is uploaded to `htdocs`);
- the requirements file with IDs (`docs/requirements.csv`) and the design document;
- the **mandatory test markers** from the Submission Guide (`data-testid`, `data-section`, `<html lang>`, 375 px, HTTPS);
- five review dimensions: requirements, security, accessibility (WCAG 2.1 AA), maintainability, Kazakh/Russian text quality;
- constraints: read-only, verify every claim in the code, 6–10 findings, file + line + fix + severity.

I verified every finding myself (opened the file and line, re-ran the tests, measured widths in the browser)
before deciding.

## Review findings

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | Add a menu link to `#privacy` (FR-11: menu must reach every section) | accepted | Verified: Privacy was reachable only by scrolling | commit d84e366; `src/index.html` nav; T-11, T-15 PASS |
| R-02 | Translate the logo `aria-label` (“Amir Yerlan” stayed English in kk/ru, WCAG 2.5.3) | accepted | Verified in DOM; screen readers read the English name | `data-i18n-attr="aria-label:intro.name"` in `index.html`, `404.html`; T-01, T-02 PASS |
| R-03 | Add HSTS `max-age=31536000` and `upgrade-insecure-requests` | corrected | `upgrade-insecure-requests` accepted. HSTS accepted but **max-age reduced to 86400 (1 day)**: the free InfinityFree certificate may be re-issued or lapse; a 1-year HSTS would lock visitors out of the site for a year if HTTPS breaks | `src/.htaccess` lines 20–26 |
| R-04 | Kazakh major name should be “Есептеу техникасы және бағдарламалық қамтамасыз ету”; more natural hobby sentence | accepted | Checked: this is the established Kazakh name of the programme “Вычислительная техника и программное обеспечение”; I agree the hobby sentence was colloquial | `src/js/i18n.js` kk; T-15 PASS |
| R-05 | Kazakh wording in privacy / 404 text (“мұнда … жоқ”, “басқа мекенжайға”, “үшінші тарап скрипттерін”) | accepted | Grammar of the original sentence was broken after the colon | `src/js/i18n.js` kk |
| R-06 | Russian: repeated “учусь”, calque “смотреть на природу”, mixed aspects | accepted | Read aloud – the suggested text is more natural | `src/js/i18n.js` ru |
| R-07 | Focus outline `#c4772c` has only ~3:1 contrast on grey sections; use `#9a5a1c` | accepted | Checked with a contrast calculator: 3.0:1 on `#f1efe8`, at the very edge of WCAG 1.4.11 | `src/css/style.css` `:focus-visible`; T-10 PASS |
| R-08 | Remove unused key `menu.label`; warn in console when a key is missing | accepted | Verified: key not used anywhere | `i18n.js`, `main.js` `t()`; T-15 PASS (75→ 76 keys after adding `nav.privacy`) |
| R-09 | Remove the duplicated English text from the HTML (keep placeholders) | rejected | The English text in HTML is the **no-JavaScript and crawler fallback** (design decision DD-01). Removing it would leave an empty page without JS. Drift risk is controlled: T-03 compares every `data-i18n` element with `I18N.en` after switching | `docs/03_design.md` DD-01; T-03 PASS |
| R-10 | Design doc says “mobile-first” but CSS uses `max-width` breakpoints; SVG `xmlns="http://…"` may trigger a naive http:// check | accepted (doc) | The doc was wrong – corrected to “desktop-first breakpoints”. The `xmlns` note is correct but not a problem: T-14 only checks `src=`/`href=` attributes, and a namespace is not a request | `docs/03_design.md`; T-14 PASS |

Summary: 8 accepted, 1 corrected (R-03), 1 rejected (R-09).

While checking R-01 I added a new link to the header, so I re-measured the header width myself and found an
additional defect the agent did not report (D-02: horizontal scroll at 860–1180 px in kk/ru). It was fixed and
covered by the new test T-21 – see `04_testing.md`.
