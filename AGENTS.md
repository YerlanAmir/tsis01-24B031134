# Agent instructions

## Scope

- You are editing a static personal website of Amir Yerlan (KBTU student) in `src/`.
- Languages: Kazakh (`kk`), Russian (`ru`), English (`en`). All three must always be complete.
- Out of scope: login, forms, backend code, databases, analytics, cookies, third-party scripts, fonts or CDNs.
- Never invent facts about the owner (achievements, awards, grades, jobs). Only use facts in `docs/02_content_privacy.md`.
- Never add phone numbers, addresses, e-mail addresses, grades, documents or photos.

## Commands

```bash
cd src && python3 -m http.server 8000         # preview
python3 tools/run_tests.py                     # all automated tests must PASS
python3 tools/run_tests.py https://SITE        # same tests on the deployed site
```

## Conventions

- Text lives only in `src/js/i18n.js`; HTML elements reference it with `data-i18n="key"` (text) or
  `data-i18n-attr="attr:key;attr2:key2"` (attributes). Add every new key to **all three** languages.
- English text is also written in the HTML as a no-JavaScript fallback; keep it identical to `I18N.en`.
- Insert text with `textContent` only, never `innerHTML`.
- Required test markers must not be renamed: `data-testid="lang-kk|lang-ru|lang-en"`, `data-testid="menu"`,
  `data-section="intro|education|subjects|activities|projects|plans|contact|privacy"`.
- CSS: custom properties in `:root`, mobile-first, no `!important`, keep contrast ≥ 4.5:1, keep visible `:focus-visible`.
- Every `<img>` needs a translated `alt` (`data-i18n-attr="alt:key"`). Decorative inline SVG uses `aria-hidden="true"`.
- Only `https://` URLs. External links use `rel="noopener noreferrer"`.
- Commits: small, imperative messages prefixed with the task (`T4: …`, `T6: …`).

## Acceptance criteria

The change is done only when:

1. `python3 tools/run_tests.py` prints `N/N passed` (covers AC-01 … AC-10, see `docs/tests.csv`).
2. The keys of `I18N.kk`, `I18N.ru`, `I18N.en` are identical and none is empty (test T-15).
3. No horizontal scroll at 375 px in any language (test T-17).
4. No console errors (T-16) and no `http://` references (T-14).
5. `docs/requirements.csv`, `docs/tests.csv` and the docs are updated if behaviour changed.

- Public repository: no secrets or private data.
- All hosting platforms, URLs and assets use HTTPS.
