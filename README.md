# TSIS #01 personal website

## Student

- Amir Yerlan (Әмір Ерлан), student ID 24B031134
- KBTU, School of Information Technology and Engineering, major Computing Systems and Software
- Group: Tue, 16 - 19

## Links

- Website (InfinityFree, HTTPS): see `site_url` in [submission.json](submission.json) and [submission/04_Demo.txt](submission/04_Demo.txt)
- Repository: https://github.com/YerlanAmir/tsis01-24B031134
- Release tag: `v1.0`
- Vibe-coding platform: Claude (claude.ai), model Claude Opus 5.5 – no public share link

## Scope

A one-page personal website in Kazakh, Russian and English with eight sections
(intro, education, subjects, activities, projects, plans, contact, privacy) and a three-language 404 page.
Static HTML/CSS/JavaScript, no framework, no login, no forms, no cookies, no analytics.
Requirements: [docs/requirements.csv](docs/requirements.csv) · Design: [docs/03_design.md](docs/03_design.md).

## How to run

Local preview (any static server):

```bash
cd src
python3 -m http.server 8000
# open http://localhost:8000/?lang=kk
```

Automated tests (Python 3 + Playwright + Chromium):

```bash
pip install playwright && python3 -m playwright install chromium
python3 tools/run_tests.py                       # tests the local copy of src/
python3 tools/run_tests.py https://YOUR-SITE     # tests the deployed site
```

Deploy: upload the **contents** of `src/` (including the hidden `.htaccess`) into `htdocs/` on InfinityFree
with the online File Manager or FTP, then open the HTTPS URL. Details: [docs/06_deployment.md](docs/06_deployment.md).

Render diagrams: `mmdc -i docs/diagrams/sitemap.mmd -o docs/diagrams/sitemap.png` (Mermaid CLI).

## Repository map

```
README.md            this file
AGENTS.md            instructions for AI coding agents
LICENSES.md          sources and licenses
submission.json      machine-readable submission data
src/                 website = contents of InfinityFree htdocs
  index.html  404.html  .htaccess  favicon.svg  robots.txt
  css/style.css  js/i18n.js (all texts kk/ru/en)  js/main.js  img/steppe.svg
tools/run_tests.py   Playwright test script
docs/                T1–T8 documents, requirements.csv, tests.csv
  diagrams/          Mermaid sources (.mmd) + PNG, wireframes (.svg)
  evidence/          initial prompt, first AI output, screenshots, test runs
ai/                  exchange-01.md … exchange-07.md (AI prompts and responses)
submission/          01_Report.pdf 02_Source.txt 03_AI_Evidence.pdf 04_Demo.txt 05_presentation.pptx
```

> This repository is public. Never commit passwords, tokens, test logins or private data.
> Every hosting platform and public URL used in this project must work over HTTPS.

> In submission.json, `group` must be exactly one of: `Tue, 13 - 16`, `Tue, 16 - 19`, `Thu, 14 - 17`.
