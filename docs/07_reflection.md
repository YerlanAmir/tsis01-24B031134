# Reflection (400-600 words)

## From first prompt to launch

My first prompt was not a careful specification: I pasted the assignment text, the form fields and six short facts
about myself (school, subjects, interests, plans, GitHub, name) and asked the AI to do the work. The most important thing
I learned is that the useful result did not come from that prompt directly. It came from turning it into engineering
artifacts first: requirements with IDs, user stories with Given/When/Then criteria, a privacy classification and a
design with two clear decisions (one page with a JavaScript dictionary, and no framework). When these files were given to
the agent as context, the generated code followed them: every section has the required `data-section`, the language
buttons have the required `data-testid`, and all text lives in one dictionary with identical keys for Kazakh, Russian
and English.

Between version 0.1 and the release the site changed in visible ways. The menu got a Privacy link, the logo label is now
translated for screen readers, the focus outline is darker, the server sends HSTS and a strict Content Security Policy,
and several Kazakh and Russian sentences were rewritten because they sounded like translations from English.

## What I verified

I did not trust the generated code just because it looked correct. Automated Playwright tests check every acceptance
criterion and the rules of the submission guide; the final run passed 21 of 21 checks. The tests also taught me
something about testing itself: the first run failed because my test, not my site, was wrong – the “phone number”
pattern matched the years “2024 (2023”. A second lesson came after the review: adding one menu link made the header
wider than the screen between 860 and 1180 pixels in Kazakh and Russian. The 375-pixel test could not see this, so I
added a test for seven widths. An independent review agent gave ten findings; I accepted eight, corrected one (a
one-year HSTS period is risky on free hosting with a certificate that can lapse) and rejected one (removing the English
fallback text would leave visitors without JavaScript with an empty page). I also read every sentence of the three
languages myself and checked that no achievement or skill was invented.

## Remaining limitations

- Automated tests ran only in Chromium; Firefox and Safari must be checked by hand.
- The test with another person was short and informal (a friend used the live site and reported no problems);
  a structured session with tasks and notes would give better evidence.
- The language is chosen with JavaScript, so search engines mostly see the English version.
- There are no teacher supervision checkpoints recorded for this project (see `08_checkpoints.md`).
- The Projects section is short because I do not yet have many public projects; I preferred honesty to filler.

## Next improvement

The next step is to generate separate static pages for `/kk/`, `/ru/` and `/en/` from the same dictionary, so that
each language has its own URL for search engines while keeping one source of text. After that I would add real project
pages with short case studies as my portfolio grows, and run the same test script automatically on every push with
GitHub Actions.
