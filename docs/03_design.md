# Design

## Sitemap and wireframes

- Sitemap: [diagrams/sitemap.mmd](diagrams/sitemap.mmd) (rendered: `sitemap.png`)
- Desktop wireframe: [diagrams/wireframe-desktop.svg](diagrams/wireframe-desktop.svg)
- Mobile wireframe (375 px): [diagrams/wireframe-mobile.svg](diagrams/wireframe-mobile.svg)

The site is one page with eight sections plus a separate 404 page:

```
/ (index.html)
├── header: name, navigation, KK | RU | EN, menu button (mobile)
├── #intro        data-section="intro"
├── #education    data-section="education"
├── #subjects     data-section="subjects"
├── #activities   data-section="activities"
├── #projects     data-section="projects"
├── #plans        data-section="plans"
├── #contact      data-section="contact"
├── #privacy      data-section="privacy"
└── footer
/404.html  (three languages, link back to /)
```

## UML diagrams

All diagrams are editable Mermaid sources in `docs/diagrams/` (PNG renders are next to them):

| Diagram | File | Type |
| --- | --- | --- |
| Use cases of visitor and owner | `usecase.mmd` | use-case (Mermaid flowchart notation) |
| Language switching | `sequence-language-switch.mmd` | sequence diagram |
| Files and their responsibilities | `component.mmd` | class / component diagram |
| Sitemap | `sitemap.mmd` | flowchart |

## Architecture and page structure

A static, client-side site. There is no server code and no database.

| File (in `src/`, uploaded to `htdocs`) | Responsibility |
| --- | --- |
| `index.html` | Semantic structure: `header`, `nav`, `main`, eight `section` elements with `data-section`, `footer`. Every text node that is translated has a `data-i18n="key"` attribute. English text is in the HTML as a no-JavaScript fallback. |
| `404.html` | Not-found page with the same header language buttons and a link home. |
| `css/style.css` | All presentation: CSS custom properties for colours, responsive CSS Grid layout (desktop-first `max-width` breakpoints at 1180, 900, 760, 640 px), focus styles, `prefers-reduced-motion`. |
| `js/i18n.js` | **Content**: one dictionary `I18N = { kk: {...}, ru: {...}, en: {...} }` with identical keys. |
| `js/main.js` | **Behaviour**: choose language, render texts, update `<html lang>`, `<title>`, meta description, `aria-pressed`, save choice, mobile menu, reveal animation. |
| `.htaccess` | Apache (InfinityFree) config: redirect HTTP → HTTPS, `ErrorDocument 404 /404.html`, basic security headers, UTF-8 charset. |
| `favicon.svg`, `robots.txt` | Icon and crawler rules. |

## Navigation

- Desktop (≥ 1180 px): horizontal links in the header, always visible; language buttons on the right.
- Mobile and tablet (< 1180 px): links are inside a drop-down opened by the menu button (`data-testid="menu"`, `aria-expanded`, `aria-controls`). The three language buttons stay visible in the header on every screen width, so a visitor never has to open the menu to change language.
- Choosing a link scrolls to the section and closes the menu; `Escape` also closes it.
- A skip link (“Skip to content”) is the first focusable element.

## Language switching

1. On load `main.js` chooses the language in this order: `?lang=` URL parameter → value saved in `localStorage` → browser language (`kk`, `ru`, otherwise `en`) → `en`.
2. It walks over every `[data-i18n]` element and sets `textContent` from `I18N[lang]` (text only, never `innerHTML`, so a dictionary mistake cannot inject HTML). Attributes such as `aria-label` and `alt` use `data-i18n-attr="attr:key"`.
3. It sets `document.documentElement.lang`, `document.title`, `<meta name="description">` and `aria-pressed` on the active button.
4. When a visitor clicks `lang-kk`, `lang-ru` or `lang-en` the page is re-rendered **without reloading**, the URL is updated with `history.replaceState` (so a shared link keeps the language) and the choice is saved in `localStorage`. Storage access is wrapped in `try/catch` because it can be blocked in private mode.

See the sequence diagram `sequence-language-switch.mmd`.

## Storage

- No server-side storage, no database, no cookies.
- Only one value is stored, in the visitor's own browser: `localStorage["lang"]` = `kk` | `ru` | `en`.
- Source code is stored in the public GitHub repository (backup of all files) and the released copy in InfinityFree `htdocs`.

## Design decisions and trade-offs

**DD-01 – One page with sections instead of separate HTML files per language.**
Chosen: one `index.html` + a JavaScript dictionary.
- ✔ One structure for three languages, so the languages cannot drift apart in layout; adding a language = adding one object.
- ✔ Switching is instant, no reload, and the visitor stays at the same scroll position (never “gets lost”).
- ✘ Search engines mostly see the English fallback text; separate `/kk/`, `/ru/`, `/en/` pages would be better for SEO.
- ✘ Needs JavaScript for kk/ru; without JS the visitor sees English (acceptable fallback).

**DD-02 – Plain HTML/CSS/vanilla JS, no framework and no CSS library.**
- ✔ No build step: `src/` is uploaded to InfinityFree as is; no dependencies to update or license; small page weight (NFR-06); I can explain every line.
- ✘ More hand-written CSS than with Bootstrap/Tailwind; no ready components.

**DD-03 – No contact form and no login.**
- ✔ No personal data of visitors is collected, nothing to secure on the server, no spam; consistent with the privacy goals (NFR-04, NFR-05).
- ✘ Visitors must contact me through GitHub; there is no private area, so no private photos can be shown.

**DD-04 – System font stack instead of web fonts.**
- ✔ No requests to third parties (privacy), fast first render, Kazakh letters (ә, ғ, қ, ң, ө, ұ, ү, һ, і) are supported by default system fonts.
- ✘ The look depends slightly on the operating system.

## Reused components

No third-party components, libraries, fonts, icons or images are reused. All files were generated with Claude for this project and reviewed and edited by me. See `LICENSES.md`.
