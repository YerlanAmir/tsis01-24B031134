---
id: 4
date: 2026-12-06
tool: Claude (claude.ai agent mode, same session as exchange-01)
model: Claude Opus 5.5 (claude-opus-5-5)
stage: debugging
---
> Honesty note: the whole project was done in one Claude agent session started by my prompt in exchange-01. In this stage there was no new message typed by me; the "prompt" below is the agent's own working instruction (the step it took and the context it used), and the "response" is the real output of that step. Nothing here is invented.

## Prompt summary

Find out why T-06 (“no phone number on the page”) failed although the page has no phone number.

## Exact prompt

```text
Agent step: T-06 FAIL with actual "links=['https://github.com/YerlanAmir']; phone pattern found=True".
The page has no phone number by design. Find which text matched the regex \+?\d[\d\s()-]{8,}\d and fix the real cause.
```

## Complete response

```text
The regex accepts any 10+ characters of digits, spaces and brackets. It matched the text of the Education card:
"Graduated in 2024 (2023–2024 school year)" -> "2024 (2023" is digits + space + bracket + digits.
So the site is correct and the TEST is wrong (false positive).
Fix: look only for Kazakhstan phone formats: (?:\+7|\b8)[\s(-]*7\d{2}[\s)-]*\d{3}[\s-]*\d{2}[\s-]*\d{2}
Re-run: 20/20 passed.
```

## Output used

New regex in `tools/run_tests.py` (commit 02b4416). Defect D-01 in `docs/04_testing.md`.

## Problems found

The new regex only knows KZ formats; an international number in another format would not be detected. Acceptable because I never publish any number; manual review of the text covers the rest.

## Changes made

`tools/run_tests.py` line with `phone = re.search(...)`.

## Verification sources

Run 2: 20/20 PASS. Manual reading of all text in `src/js/i18n.js` – no phone numbers.
