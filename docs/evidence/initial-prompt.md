# Exact initial prompt

- Date: 2026-12-06 (21:44, UTC+5)
- Tool: Claude (claude.ai, agent mode with file tools)
- Model: Claude Opus 5.5 (`claude-opus-5-5`)
- Attached context: `tsis01-template.zip` (course repository template), `Lesson 14 - Software Engineering - TSIS 01.pdf` (assignment), `TSIS #01 Submission Guide.pdf` (submission rules).

The prompt below is copied exactly as I sent it (the first part is the text of the MS Teams assignment, then my request and my personal facts):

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
[... text of the MS Forms page: fields 1-9 (Student ID, Full name, Group, Website URL, Repository URL, Commit SHA of v1.0, Vibe-coding platform, Vibe-coding project link, Test login) ...]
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

(The MS Forms field list was shortened with `[...]` only here, because it is the form itself, not part of the request. The full form text is in `ai/exchange-01.md`.)

The requirements (`docs/requirements.csv`) and design (`docs/03_design.md`) written from this prompt were given back to the agent as context before the code was generated – see `ai/exchange-02.md`.
