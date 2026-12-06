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
I will provide you with the assignment instructions, the following PDF files, and my personal information.
My personal information:
Student ID: 24B031134
Full Name: Amir Yerlan
Group: Tuesday, 16:00–19:00
Department: ВТиПО, ШИТиИ
School: Daryn Boarding School
Graduation year: 2023–2024
Studied subjects: Calculus, Philosophy, Discrete Structures, Linear Algebra for Engineers, Statistics, History of Kazakhstan
Interests: Enjoying nature and reading electronic books
Career goal: To graduate and get a job at a reputable company
GitHub profile: https://github.com/YerlanAmir
Name: Әмір Ерлан
Your task:
First, carefully analyze all the provided PDF files. Follow the requirements from Lesson 14 and strictly follow the TSIS #01 Submission Guide.
Help me complete the entire TSIS #01 assignment step by step. Create a clear task list based on the assignment requirements, explain what needs to be developed, and then help me implement the project.
The final result must be ready for submission and must meet all grading requirements.
Pay special attention to:
All technical requirements.
Website development and functionality.
GitHub repository setup.
Version control and creating the v1.0 release.
Website deployment and public URL.
Preparing all links and information required by the MS Forms submission.
Do not skip any requirements from the PDFs. If something is unclear or missing, ask me before making assumptions. Explain each step in simple language.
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
