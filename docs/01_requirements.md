# Requirements baseline

Student: Amir Yerlan (24B031134), KBTU, School of Information Technology and Engineering.
The full list of requirements with stable IDs is in [requirements.csv](requirements.csv).

## Target audience

1. **Teachers of the Software Engineering course** – check the content, the engineering evidence and the three languages.
2. **Classmates and university staff** – want to know who I am, what I study and what I am interested in.
3. **Future employers and internship recruiters** – want a short professional overview and a link to my code (GitHub).
4. Visitors who prefer **Kazakh, Russian or English**, on a phone or on a computer.

## User goals

| Audience | Goal | Requirements |
| --- | --- | --- |
| Teacher | Find education, subjects and plans fast; check languages | FR-01, FR-03, FR-04, FR-07 |
| Recruiter | See skills and a safe way to reach me | FR-06, FR-08 |
| Any visitor | Read in own language, on any device | FR-01, FR-10, FR-11, NFR-01, NFR-08 |
| Any visitor | Trust that the site is safe and does not track | FR-09, NFR-04, NFR-05 |

## Scope

In scope (release v1.0):

- One-page personal website with sections: intro, education, subjects, activities, projects, plans, contact, privacy.
- Full Kazakh, Russian and English versions of all text, navigation, buttons, page titles and meta description.
- Language selector on every page (main page and 404 page), language remembered in `localStorage` and settable via `?lang=`.
- Responsive layout (desktop and mobile with a menu button), keyboard accessibility, light animations that respect `prefers-reduced-motion`.
- Static hosting on InfinityFree over HTTPS, `.htaccess` that forces HTTPS and serves the custom 404 page.

## Constraints

- Free tools only: InfinityFree free subdomain, no paid hosting, no paid domain, no paid AI subscription.
- Static files only (HTML, CSS, vanilla JavaScript). No build step, so the `src/` folder is uploaded to `htdocs` as is.
- Public GitHub repository – nothing private may be committed.
- Individual work; hard deadline 6 December 2026, 23:59 (UTC+5).

## Risks

| ID | Risk | Likelihood | Impact | Mitigation |
| --- | --- | --- | --- | --- |
| RK-01 | Oversharing personal data | Medium | High | Content classification in 02_content_privacy.md; no photo, phone, address or grades |
| RK-02 | Wrong or unnatural machine translation (especially Kazakh) | Medium | Medium | All text in one file `js/i18n.js`, reviewed by me (native speaker) |
| RK-03 | AI-generated text contains invented achievements | Medium | High | Every claim checked against facts I gave; invented items removed |
| RK-04 | InfinityFree free plan limits (no SSH, ads injection on some plans, slow SSL activation) | Medium | Medium | Static site, free SSL activated in the control panel, `.htaccess` HTTPS redirect |
| RK-05 | Time: short deadline | High | High | Small scope, one page, no backend, no login |

## Exclusions

- No login / authentication (`has_auth: false`) and therefore no private area and no private photos.
- No contact form and no server-side code: no personal data of visitors is collected or stored.
- No phone number, home address, e-mail address, grades, documents or photos of other people.
- No analytics, cookies, ads or third-party scripts and fonts.

## Backlog and iterations

| Priority | Item | Requirements | Iteration |
| --- | --- | --- | --- |
| 1 | Page skeleton with all eight `data-section` blocks | FR-02…FR-08 | 1 |
| 2 | Three-language dictionary and switcher (`data-testid="lang-*"`) | FR-01, NFR-07, NFR-08 | 1 |
| 3 | Responsive layout and mobile menu (`data-testid="menu"`) | FR-11, NFR-01 | 1 |
| 4 | Accessibility: skip link, focus, contrast, alt text | NFR-03 | 1 → 2 |
| 5 | Remember language, `?lang=` parameter | FR-10 | 2 |
| 6 | Privacy section, 404 page, `.htaccess` | FR-09, FR-12, NFR-05 | 2 |
| 7 | Automated tests + agentic review + fixes | NFR-01…NFR-08 | 2 |
| 8 | Deployment to InfinityFree, tag v1.0 | – | 2 |

**Iteration 1** (6 Dec 2026, first part): requirements, design, first generated version (v0.1) with all sections and the language switcher.

**Iteration 2** (6 Dec 2026, second part): automated tests, fixes found by tests and by the agentic review, privacy section, 404 page, language memory, deployment.

What changed after teacher supervision checkpoints is recorded honestly in [08_checkpoints.md](08_checkpoints.md).
