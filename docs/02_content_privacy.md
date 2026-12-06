# Content, privacy and ethics

## Content inventory (kk, ru, en)

All text lives in `src/js/i18n.js` (one object per language, identical keys). English text is also written in `src/index.html` as a fallback for visitors without JavaScript.

| Section (`data-section`) | Content | kk | ru | en | Source / owner |
| --- | --- | --- | --- | --- | --- |
| intro | Name, “student of KBTU”, one-sentence summary | ✔ | ✔ | ✔ | Written by me |
| education | KBTU, School of IT and Engineering, major “Computing Systems and Software” (ВТиПО), Daryn specialized boarding school, graduated 2024 | ✔ | ✔ | ✔ | Facts from me |
| subjects | Calculus, Philosophy, Discrete Structures, Linear Algebra for Engineers, Statistics, History of Kazakhstan + one-line description each | ✔ | ✔ | ✔ | Course names from my study plan; descriptions written by me with AI help, checked by me |
| activities | Interests (nature, e-books), activities, achievements | ✔ | ✔ | ✔ | Facts from me |
| projects | This website (TSIS #01), GitHub profile | ✔ | ✔ | ✔ | My own work |
| plans | Finish university, work in a strong company | ✔ | ✔ | ✔ | Facts from me |
| contact | GitHub link | ✔ | ✔ | ✔ | My public profile |
| privacy | What the site collects (nothing) and stores (only language choice in the browser) | ✔ | ✔ | ✔ | Written by me |
| navigation, buttons, page title, meta description, 404 page, skip link, menu labels | UI text | ✔ | ✔ | ✔ | Written by me |

Images and icons:

| Item | Source | Owner | License |
| --- | --- | --- | --- |
| Favicon `src/favicon.svg` (letters “AY”) | Drawn in SVG code for this project | Amir Yerlan | MIT (as the rest of the code) |
| Section icons (inline SVG, simple geometric shapes) | Written in SVG code for this project | Amir Yerlan | MIT |
| Photographs | **None used** | – | – |
| Certificates / documents | **None used** | – | – |

No external font, framework, library or image is used (see `LICENSES.md`).

## Public / private / omitted

| Personal detail | Classification | Reason |
| --- | --- | --- |
| Full name (Amir Yerlan / Әмір Ерлан) | Public | Needed to identify the site owner |
| University, school, major | Public | Required content |
| Previous high school name (Daryn) and graduation year | Public | Required content; no exact address or class given |
| Completed subject names | Public | Required content |
| Grades / GPA | Omitted | Forbidden by the brief |
| Interests and plans | Public | Required content; general, not sensitive |
| GitHub profile link | Public | Professional contact method |
| Student ID (24B031134) | Private on the website | It is in the repository name and on the form because the course requires it, but it is not shown on the website itself |
| E-mail address | Omitted | Not needed; GitHub profile is enough and avoids spam |
| Phone number, home address, date of birth, city of residence | Omitted | Private identifiers |
| Personal photos | Omitted | No login area, so no private photos are possible |
| Information about other people | Omitted | Nobody else is named or shown, so no permission is needed |

## Permissions

No other person is named, quoted or photographed on the site, so no permission was required. The names of KBTU and Daryn school are used only as factual references to my education; no logos are used.

## Risk assessment: oversharing, copyright, false claims, bias, account security

| Risk | What could go wrong | What I did |
| --- | --- | --- |
| Oversharing | Publishing data that helps someone find or impersonate me | Only name, education, interests and GitHub are public. No photo, phone, address, e-mail, birth date, ID number on the site. |
| Copyright | Copying a template, a photo or icons without a license | All code and SVG icons were generated for this project and reviewed by me; no photos; no third-party libraries. Sites of Mihail Eric, Lex Fridman and Andrej Karpathy were studied only for ideas (simple navigation, restrained design), nothing was copied. |
| False claims | AI writes achievements, awards or skills I do not have | I gave the facts myself. The AI was told not to invent achievements; every sentence was checked. Where I have nothing to show yet, the site says so honestly (e.g. projects list is short). |
| Bias in generated text | AI text that is boastful, stereotyped, or sounds different per language | Kept the tone neutral and modest; compared the three languages line by line so that they say the same thing. |
| Account security | Losing GitHub or InfinityFree account; leaking a password in the public repo | Unique passwords for GitHub and InfinityFree, GitHub two-factor authentication; no credentials, FTP passwords or tokens in the repository or its history; `.gitignore` excludes `.env` and FTP config files. |
| Visitor privacy | Tracking visitors | No analytics, cookies, forms, external scripts or fonts. Only the chosen language is saved in the visitor's own browser (`localStorage`). |

## Contact method

The only contact method is my public GitHub profile: <https://github.com/YerlanAmir>. It lets recruiters and classmates see my code and reach me through GitHub without publishing an e-mail address or phone number. There is no contact form, so the site does not receive or store any visitor data.
