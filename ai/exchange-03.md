---
id: 3
date: 2026-12-06
tool: Claude (claude.ai agent mode, same session as exchange-01)
model: Claude Opus 5.5 (claude-opus-5-5)
stage: testing
---
> Honesty note: the whole project was done in one Claude agent session started by my prompt in exchange-01. In this stage there was no new message typed by me; the "prompt" below is the agent's own working instruction (the step it took and the context it used), and the "response" is the real output of that step. Nothing here is invented.

## Prompt summary

Write automated browser tests that map to every acceptance criterion and the Submission Guide checks, run them, save screenshots.

## Exact prompt

```text
Agent step: write tools/run_tests.py (Playwright, Chromium) covering AC-01…AC-10 plus checks for
data-section markers, meta charset/viewport/title, alt text, http:// references, i18n key parity, console errors,
375 px horizontal scroll in kk/ru/en, 404 page, blocked localStorage, reduced motion, desktop layout.
Serve src/ locally and answer unknown URLs with 404.html like Apache ErrorDocument. Write screenshots to docs/evidence/.
```

## Complete response

The script `tools/run_tests.py` (20 checks in the first version) and its first run:

```text
T-01,PASS,html lang=kk; title='Әмір Ерлан — ҚБТУ студенті'; mismatched keys=0
T-02,PASS,html lang=ru; title='Амир Ерлан — студент КБТУ'; mismatched keys=0
T-03,PASS,html lang=en; title='Amir Yerlan — KBTU student'; mismatched keys=0
T-04,PASS,KBTU, major and Daryn school found
T-05,PASS,hidden before=True; closed after=True; plans top=102px
T-06,FAIL,links=['https://github.com/YerlanAmir']; phone pattern found=True
T-07,PASS,html lang=ru
T-08,PASS,html lang=kk; h1=Әмір Ерлан
T-09,PASS,status=404; title='Бет табылмады — Әмір Ерлан'
T-10,PASS,focused=skip-link; outline=solid 3px
T-11,PASS,intro, education, subjects, activities, projects, plans, contact, privacy
T-12,PASS,{"cs": true, "vp": true, "cset": "UTF-8", "title": "Amir Yerlan — KBTU student"}
T-13,PASS,images without alt: 0
T-14,PASS,insecure references: 0
T-15,PASS,76 keys each; differing=0; empty=0; unknown=0
T-16,PASS,errors: []
T-17,PASS,kk: 375px buttons=True; ru: 375px buttons=True; en: 375px buttons=True
T-18,PASS,page errors=0; lang=ru
T-19,PASS,opacity=1
T-20,PASS,nav visible=True

19/20 passed
```

## Output used

The test script and run 1 results (`docs/evidence/test-run-1-local.json`).

## Problems found

T-06 FAIL – investigated in exchange-04.
Firefox and WebKit could not be installed in the agent environment – only Chromium was tested.

## Changes made

See exchange-04.

## Verification sources

Playwright documentation (https://playwright.dev/python/), screenshots in `docs/evidence/local-*.png`.
