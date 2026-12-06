---
id: 2
date: 2026-12-06
tool: Claude (claude.ai agent mode, same session as exchange-01)
model: Claude Opus 5.5 (claude-opus-5-5)
stage: implementation
---
> Honesty note: the whole project was done in one Claude agent session started by my prompt in exchange-01. In this stage there was no new message typed by me; the "prompt" below is the agent's own working instruction (the step it took and the context it used), and the "response" is the real output of that step. Nothing here is invented.

## Prompt summary

Generate the first version of the website from the requirements and the design (context engineering: requirements with IDs + design + markers instead of a vague prompt).

## Exact prompt

The initial prompt is in `docs/evidence/initial-prompt.md` (= exchange-01). The context the agent used for code generation, in this order:

```text
1. docs/requirements.csv      – FR-01…FR-12, NFR-01…NFR-08, US-01…US-08, AC-01…AC-10
2. docs/02_content_privacy.md – which facts are public / omitted (no photo, phone, address, grades)
3. docs/03_design.md          – one page + 404, i18n.js dictionary, main.js behaviour, .htaccess, DD-01…DD-04
4. Submission Guide markers   – data-testid lang-kk/lang-ru/lang-en, menu; data-section ×8; html lang; meta; alt; 375 px; HTTPS
5. Facts from my prompt       – KBTU, ШИТиИ, ВТиПО, Daryn 2023–2024, 6 subjects, nature + e-books, plans, GitHub
Constraint: plain HTML/CSS/JS, no frameworks, no external requests, textContent only, all keys in kk/ru/en.
```

## Complete response

The first usable output is saved unchanged in `docs/evidence/first-output/` (commit "T4: first generated version v0.1 of the site"):
`index.html` (8 sections, header with language buttons and menu button), `404.html`, `css/style.css`,
`js/i18n.js` (76 keys × 3 languages), `js/main.js` (pickLanguage / applyLanguage / setLanguage / menu / reveal),
`.htaccess`, `img/steppe.svg`, `favicon.svg`, `robots.txt`. The full code is the response; it is not repeated here to keep one source.

## Output used

All files became `src/` v0.1.

## Problems found

- The “Outside class” card text (learning programming on my own, publishing on GitHub) was written from the context, not stated by me word for word → I must confirm it (see 07_reflection).
- Problems found later by tests and review: exchange-03, -04, -05, -06.

## Changes made

None at this stage (snapshot kept as evidence).

## Verification sources

Opened the page locally in the browser (`python3 -m http.server`), automated tests in exchange-03.
