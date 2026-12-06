"""Build submission/01_Report.pdf and submission/03_AI_Evidence.pdf from the Markdown/CSV sources.

Usage: python3 tools/build_pdfs.py   (needs: pip install markdown playwright; playwright install chromium)
"""
import csv
import html
import os
import pathlib

import markdown
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"

CSS = """
@page { size: A4; margin: 18mm 16mm; }
body { font-family: 'DejaVu Sans', Arial, sans-serif; font-size: 10pt; line-height: 1.45; color: #1d2325; }
h1 { font-size: 18pt; color: #0f5257; border-bottom: 2px solid #0f5257; padding-bottom: 4px; margin-top: 0; }
h2 { font-size: 13pt; color: #0f5257; margin-top: 18px; }
h3 { font-size: 11pt; }
table { border-collapse: collapse; width: 100%; margin: 8px 0; font-size: 8.3pt; }
th, td { border: 1px solid #bbb; padding: 3px 5px; vertical-align: top; text-align: left; }
th { background: #e6efee; }
code { font-family: 'DejaVu Sans Mono', monospace; font-size: 8.3pt; background: #f2f2f2; padding: 0 2px; }
pre { background: #f5f5f2; border: 1px solid #ddd; padding: 6px 8px; white-space: pre-wrap; word-break: break-word; font-size: 7.8pt; }
pre code { background: none; }
blockquote { border-left: 3px solid #c4772c; margin: 6px 0; padding: 2px 10px; color: #444; }
.part { page-break-before: always; }
.cover { text-align: center; padding-top: 70mm; }
.cover h1 { border: none; font-size: 26pt; }
.cover p { font-size: 12pt; }
img.diagram { max-width: 100%; max-height: 120mm; display: block; margin: 8px auto; border: 1px solid #ddd; }
.small { font-size: 8pt; color: #555; }
"""


def md(path):
    text = (ROOT / path).read_text(encoding="utf-8")
    return markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])


def csv_table(path, title):
    rows = list(csv.reader((ROOT / path).open(encoding="utf-8")))
    out = [f"<h2>{html.escape(title)}</h2><table><tr>" + "".join(f"<th>{html.escape(c)}</th>" for c in rows[0]) + "</tr>"]
    for r in rows[1:]:
        out.append("<tr>" + "".join(f"<td>{html.escape(c)}</td>" for c in r) + "</tr>")
    out.append("</table>")
    return "".join(out)


def img(rel, caption):
    uri = (ROOT / rel).resolve().as_uri()
    return f'<p class="small">{html.escape(caption)} — <code>{rel}</code></p><img class="diagram" src="{uri}" alt="{html.escape(caption)}">'


def page(title, body):
    return f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>{title}</title><style>{CSS}</style></head><body>{body}</body></html>"


def cover(title, subtitle):
    return (f"<div class='cover'><h1>{title}</h1><p>{subtitle}</p><p>Amir Yerlan (Әмір Ерлан) · 24B031134<br>"
            "KBTU · School of Information Technology and Engineering<br>Software Engineering · Group Tue, 16 - 19<br>"
            "6 December 2026</p><p class='small'>Repository: https://github.com/YerlanAmir/tsis01-24B031134 · tag v1.0</p></div>")


def report():
    parts = [cover("TSIS #01 — Report", "Vibe-coded personal website")]
    parts.append("<div class='part'><h1>Contents</h1><ol><li>Requirements baseline and Agile plan (T1)</li>"
                 "<li>Content, privacy and ethics (T2)</li><li>Software design and UML (T3)</li>"
                 "<li>Testing, security and quality (T6)</li><li>AI workflow and agentic review (T7)</li>"
                 "<li>Deployment and launch (T8)</li><li>Reflection</li><li>Supervision checkpoints</li>"
                 "<li>Appendix: requirements.csv and tests.csv</li></ol>"
                 "<p>This PDF is built from the Markdown and CSV files in <code>docs/</code> by <code>tools/build_pdfs.py</code>; "
                 "the content is the same.</p></div>")
    for f in ["01_requirements.md", "02_content_privacy.md"]:
        parts.append(f"<div class='part'>{md('docs/' + f)}</div>")
    parts.append(f"<div class='part'>{md('docs/03_design.md')}</div>")
    parts.append("<div class='part'><h1>Diagrams</h1>"
                 + img("docs/diagrams/sitemap.png", "Sitemap")
                 + img("docs/diagrams/wireframe-desktop.svg", "Desktop wireframe")
                 + "</div><div class='part'>"
                 + img("docs/diagrams/wireframe-mobile.svg", "Mobile wireframe (375 px)")
                 + img("docs/diagrams/usecase.png", "Use-case diagram")
                 + "</div><div class='part'>"
                 + img("docs/diagrams/sequence-language-switch.png", "Sequence diagram: language switching")
                 + img("docs/diagrams/component.png", "Component / class diagram")
                 + "</div>")
    parts.append(f"<div class='part'>{md('docs/04_testing.md')}</div>")
    parts.append("<div class='part'><h1>Test evidence (screenshots)</h1>"
                 + img("docs/evidence/local-t-01-kk.png", "T-01 Kazakh, desktop")
                 + img("docs/evidence/local-t05-menu-open.png", "T-05 mobile menu open, 375 px")
                 + "</div><div class='part'>"
                 + img("docs/evidence/local-t09-404-kk.png", "T-09 404 page in Kazakh")
                 + img("docs/evidence/local-t-02-ru.png", "T-02 Russian, desktop") + "</div>")
    for f in ["05_ai_review.md", "06_deployment.md", "07_reflection.md", "08_checkpoints.md"]:
        parts.append(f"<div class='part'>{md('docs/' + f)}</div>")
    parts.append("<div class='part'><h1>Appendix</h1>" + csv_table("docs/requirements.csv", "docs/requirements.csv")
                 + "</div><div class='part'>" + csv_table("docs/tests.csv", "docs/tests.csv") + "</div>")
    return page("TSIS #01 Report", "".join(parts))


def ai_evidence():
    parts = [cover("TSIS #01 — AI Evidence", "Exact prompts, complete responses and my evaluation")]
    parts.append("<div class='part'><h1>Overview</h1><p>Tool: Claude (claude.ai, agent mode). Model: Claude Opus 5.5 "
                 "(<code>claude-opus-5-5</code>). Vibe-coding platform: Claude. The exchanges below are copied from "
                 "<code>ai/exchange-NN.md</code>.</p>" + md("docs/evidence/initial-prompt.md") + "</div>")
    for f in sorted((ROOT / "ai").glob("exchange-*.md")):
        text = f.read_text(encoding="utf-8")
        meta, body = "", text
        if text.startswith("---"):
            _, meta, body = text.split("---", 2)
        parts.append(f"<div class='part'><h1>{f.stem}</h1><pre>{html.escape(meta.strip())}</pre>"
                     + markdown.markdown(body, extensions=["tables", "fenced_code", "sane_lists"]) + "</div>")
    parts.append(f"<div class='part'>{md('docs/05_ai_review.md')}</div>")
    return page("TSIS #01 AI Evidence", "".join(parts))


def main():
    out = ROOT / "submission"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        for name, builder in (("01_Report.pdf", report), ("03_AI_Evidence.pdf", ai_evidence)):
            tmp = ROOT / "submission" / ("_" + name + ".html")
            tmp.write_text(builder(), encoding="utf-8")
            pg.goto(tmp.as_uri())
            pg.wait_for_timeout(300)
            pg.pdf(path=str(out / name), format="A4", print_background=True,
                   display_header_footer=True, header_template="<span></span>",
                   footer_template="<div style='font-size:7pt;width:100%;text-align:center;color:#777'>"
                                   "Amir Yerlan · TSIS #01 · <span class='pageNumber'></span>/<span class='totalPages'></span></div>",
                   margin={"top": "16mm", "bottom": "16mm", "left": "14mm", "right": "14mm"})
            tmp.unlink()
            print("built", name)
        b.close()


if __name__ == "__main__":
    main()
