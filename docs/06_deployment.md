# Deployment and launch

## Hosting platforms (all must use HTTPS)

| Platform | Use | HTTPS |
| --- | --- | --- |
| InfinityFree (free plan, free subdomain) | Hosts the website (`src/` → `htdocs/`) | Free SSL certificate issued in the control panel; `.htaccess` redirects HTTP → HTTPS |
| GitHub | Public source repository `tsis01-24B031134`, tag `v1.0` | https://github.com/YerlanAmir/tsis01-24B031134 |
| Claude (claude.ai) | Vibe-coding platform; no public project link | https://claude.ai (private chat, not shared) |

No host or domain was bought.

## Public URL

The public HTTPS address of the InfinityFree subdomain is recorded in `submission.json` (`site_url`) and
`submission/04_Demo.txt`; it is set in the final commit just before the `v1.0` tag (script `tools/finalize.sh`).

## Release tag

`v1.0` – the full 40-character SHA is given in the MS Form (`git rev-parse v1.0`).
`submission.json` is committed before the tag.

## Launch date

6 December 2026

## Deployment steps

1. InfinityFree → *Create account* (free) → choose a free subdomain → wait until the account is active.
2. Control panel → **SSL certificates** → request the free certificate for the subdomain → install it.
3. Control panel → **Online File Manager** → open `htdocs/` → delete the default `index2.html` →
   upload **the contents** of `src/` (`index.html`, `404.html`, `.htaccess`, `favicon.svg`, `robots.txt`,
   folders `css/`, `js/`, `img/`). The hidden `.htaccess` must be uploaded too.
4. Open `https://<subdomain>/` and check the list below.

## Screenshots

Screenshots of the local release candidate (same files as uploaded): `docs/evidence/local-*.png`
(three languages, mobile menu, 375 px pages in kk/ru/en, 404 page, skip link, desktop).
Screenshots of the deployed site are added to `docs/evidence/deployed-*.png` if `tools/run_tests.py <URL>` is run against the live site.

## Checks on hosted site

To do on the public URL after upload (desktop + phone):

| Check | Result |
| --- | --- |
| `https://` opens with a valid lock icon; `http://` redirects to `https://` | |
| KK / RU / EN switch on the home page and on a wrong URL (404 page); Kazakh letters ә ғ қ ң ө ұ ү һ і shown correctly | |
| Every menu link scrolls to its section; GitHub links open | |
| Phone (375 px): no horizontal scrolling, menu opens and closes | |
| No missing files (browser DevTools → Network: no 404 for css/js/svg) | |

> The checks above are filled in only with what was really done; empty rows mean “not yet checked”.

## Hosting limitations

- InfinityFree free plan: no SSH and no Git deploy – files are uploaded manually through File Manager / FTP.
- Free SSL certificates can take some time to be issued and must be renewed; HSTS is therefore kept short (1 day).
- Free hosting may be slower and has daily hit limits; the site is static and ~50 KB, so it stays far below them.
- Some InfinityFree subdomains are blocked by a few school/corporate filters – the GitHub repository is the backup.
