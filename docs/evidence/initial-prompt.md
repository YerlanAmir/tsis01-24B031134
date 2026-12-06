# Exact initial prompt

- Date: 2026-12-06 (21:44, UTC+5)
- Tool: Claude (claude.ai, agent mode with file tools)
- Model: Claude Opus 5.5 (`claude-opus-5-5`)
- Attached context: `tsis01-template.zip` (course repository template), `Lesson 14 - Software Engineering - TSIS 01.pdf` (assignment), `TSIS #01 Submission Guide.pdf` (submission rules).

The prompt below is copied exactly as I sent it (the first part is the text of the MS Teams assignment, then my request and my personal facts):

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

(The MS Forms field list was shortened with `[...]` only here, because it is the form itself, not part of the request. The full form text is in `ai/exchange-01.md`.)

The requirements (`docs/requirements.csv`) and design (`docs/03_design.md`) written from this prompt were given back to the agent as context before the code was generated – see `ai/exchange-02.md`.
