---
id: 1
date: 2026-12-06
tool: Claude (claude.ai agent mode, same session as exchange-01)
model: Claude Opus 5.5 (claude-opus-5-5)
stage: planning
---
## Prompt summary

My first request: do TSIS #01 from the assignment PDF, the Submission Guide and the course template, with my personal facts (school, subjects, interests, plans, GitHub, name).

## Exact prompt

```text
TSIS
Due today at 11:59 PM•Multiple submissions allowed
Instructions
You must complete the form provided via the MS Forms link. This is MANDATORY.
Failure to do so will result in a score of 0.
All assignments are graded exclusively based on this form.
First, complete the assignment as described in "Lesson 14 - Software Engineering - TSIS 01.pdf," then format it according to the "TSIS #01 Submission Guide.pdf" for submission and grading.
Read the instructions in the file "TSIS #01 Submission Guide.pdf 1" carefully.
TSIS
Привет, Ерлан. Когда вы отправите эту форму, владелец увидит ваше имя и адрес электронной почты.
Обязательно
1.Student ID
2.Full name
3.Group
Tue, 13 - 16
Tue, 16 - 19
Thu, 14 - 17
4.Website URL
5.Repository URL
6.Commit SHA of v1.0 (40 characters)
7.Vibe-coding platform
Select the main platform where the first version was generated. If it is not in the list, choose "Other" and type its official name (for example "[Bolt.new](http://bolt.new/)"), not a link.
[Bolt.new](http://bolt.new/)
Lovable
v0 (Vercel)
Replit
Cursor
Windsurf
Claude
ChatGPT
Google AI Studio
Gemini
8.Vibe-coding project link
Link to your project on the platform, only if it is shareable (for example a public share link). Leave empty if there is none. Never paste links that give access to your account.
9.Test login
нужно выполнить данную работу

ID: 24B031134
Name : Amir Yerlan
Group: 16:00-19:00
ВТиПО,ШИТиИ

1. Школа интернат имени Дарын год выпуска 2023-2024
2. Calculus,Philosophy,Discrete Structures,Linear algebra for Engineers,statistics,History of Kazakhstan
3. из интересов наверное смотреть на природу или почитать электронные книжки
4. Отучиться и поступить на работу в приличную компанию
5. https://github.com/YerlanAmir
6. Әмір Ерлан
```

Attached: tsis01-template.zip, Lesson 14 - Software Engineering - TSIS 01.pdf, TSIS #01 Submission Guide.pdf.

## Complete response

The agent first read both PDFs and the template, then replied:

```text
Делаю TSIS #01 целиком: сайт на 3 языках + весь репозиторий (docs, диаграммы, CSV, AI-обмены, PDF-отчёты, pptx) по шаблону. В конце дам архив и точную инструкцию: что запушить на GitHub, как залить на InfinityFree и что вписать в форму. GitHub-репо и хостинг за тебя создать не смогу — это 15–20 минут твоих действий, оставь на них время до 23:59.
```

Its plan (visible as its next actions): requirements baseline and backlog (T1) → content/privacy (T2) → sitemap, wireframes, UML, design decisions (T3) → generate the site (T4/T5) → automated tests (T6) → independent agent review (T7) → deployment instructions, reflection, PDFs and presentation (T8), committing after every stage.

## Output used

The stage order and the split of work: the agent cannot create my GitHub repository or InfinityFree account, so those steps stay with me.

## Problems found

- The agent cannot reach GitHub/InfinityFree with my accounts – deployment, tag and form are my manual steps.
- Some facts were missing (no extracurricular activities, no achievements list). The agent must not invent them.

## Changes made

Scope reduced to one page, no login, no form (see `docs/01_requirements.md` exclusions).

## Verification sources

`Lesson 14 - Software Engineering - TSIS 01.pdf` (tasks T1–T8, required content), `TSIS #01 Submission Guide.pdf` (structure, formats, markers).
