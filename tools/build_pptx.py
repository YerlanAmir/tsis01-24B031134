"""Build submission/05_presentation.pptx (python-pptx)."""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
TEAL = RGBColor(0x0F, 0x52, 0x57); WARM = RGBColor(0xC4, 0x77, 0x2C); DARK = RGBColor(0x1D, 0x23, 0x25); BG = RGBColor(0xFB, 0xFA, 0xF7)
prs = Presentation(); prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5)
blank = prs.slide_layouts[6]

def base(title):
    s = prs.slides.add_slide(blank)
    s.background.fill.solid(); s.background.fill.fore_color.rgb = BG
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.12)); bar.fill.solid(); bar.fill.fore_color.rgb = TEAL; bar.line.fill.background()
    tb = s.shapes.add_textbox(Inches(0.6), Inches(0.35), Inches(12), Inches(0.9)).text_frame
    tb.text = title; p = tb.paragraphs[0]; p.font.size = Pt(32); p.font.bold = True; p.font.color.rgb = TEAL
    acc = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.62), Inches(1.2), Inches(0.8), Inches(0.07)); acc.fill.solid(); acc.fill.fore_color.rgb = WARM; acc.line.fill.background()
    ft = s.shapes.add_textbox(Inches(0.6), Inches(7.0), Inches(12), Inches(0.3)).text_frame
    ft.text = "Amir Yerlan · 24B031134 · TSIS #01 Software Engineering"; ft.paragraphs[0].font.size = Pt(10); ft.paragraphs[0].font.color.rgb = RGBColor(0x77,0x77,0x77)
    return s

def bullets(s, items, x=0.6, y=1.5, w=12.1, h=5.3, size=20):
    tf = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)).text_frame; tf.word_wrap = True
    for i, it in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        sub = it.startswith("  "); p.text = ("– " if sub else "• ") + it.strip()
        p.font.size = Pt(size - 4 if sub else size); p.font.color.rgb = DARK; p.level = 1 if sub else 0; p.space_after = Pt(8)
    return tf

def pic(s, path, x, y, h=None, w=None):
    kw = {}
    if h: kw["height"] = Inches(h)
    if w: kw["width"] = Inches(w)
    s.shapes.add_picture(str(ROOT / path), Inches(x), Inches(y), **kw)

# 1 title
s = prs.slides.add_slide(blank); s.background.fill.solid(); s.background.fill.fore_color.rgb = TEAL
tf = s.shapes.add_textbox(Inches(0.9), Inches(2.2), Inches(11.5), Inches(3)).text_frame
tf.text = "Vibe-coded personal website"; tf.paragraphs[0].font.size = Pt(44); tf.paragraphs[0].font.bold = True; tf.paragraphs[0].font.color.rgb = RGBColor(255,255,255)
for t, sz in (("TSIS #01 · Software Engineering", 24), ("Amir Yerlan (Әмір Ерлан) · 24B031134 · KBTU, School of IT and Engineering", 18), ("Group Tue, 16 - 19 · 6 December 2026", 18)):
    p = tf.add_paragraph(); p.text = t; p.font.size = Pt(sz); p.font.color.rgb = RGBColor(0xD8,0xEB,0xE9)

s = base("Development history")
bullets(s, ["Prompt → requirements: 12 FR, 8 NFR, 8 user stories, 10 acceptance criteria (stable IDs)",
            "Privacy classification: public / private / omitted; no photo, phone, address, grades",
            "Design: sitemap, wireframes, use-case, sequence and component diagrams (Mermaid)",
            "v0.1 generated with Claude (Opus 5.5) from requirements + design as context",
            "Tests (Playwright) → defects → independent AI review → fixes → v1.0",
            "Git history: one commit per stage; release tag v1.0; deploy to InfinityFree over HTTPS"])

s = base("Key features")
bullets(s, ["Kazakh, Russian and English – switch on every page, no reload",
            "  <html lang>, title and meta description change too; choice remembered; ?lang= links",
            "8 sections: intro, education, subjects, activities, projects, plans, contact, privacy",
            "Responsive: menu button below 1180 px, no horizontal scroll from 320 to 1920 px",
            "Accessible: skip link, visible focus, translated alt and aria labels, reduced motion",
            "Private by design: no cookies, analytics, forms or third-party code; strict CSP + HTTPS"], w=6.6, size=18)
pic(s, "docs/evidence/local-t05-menu-open.png", 8.6, 1.4, h=5.4)

s = base("Architecture")
bullets(s, ["index.html – structure only (data-i18n keys)", "js/i18n.js – all text, 3 languages, same keys",
            "js/main.js – language choice, menu, animation", "css/style.css – presentation",
            ".htaccess – HTTPS, HSTS, CSP, 404", "No framework, no build step (DD-01, DD-02)"], w=5.2, size=18)
pic(s, "docs/diagrams/sequence-language-switch.png", 5.9, 1.4, w=7.0)

s = base("Testing and quality")
bullets(s, ["21 automated browser tests, every acceptance criterion traced (requirements.csv → tests.csv)",
            "Run 1: 19/20 – test defect D-01 (regex matched “2024 (2023”)",
            "D-02: header overflow at 860–1180 px in kk/ru → new breakpoint + test T-21",
            "Final run: 21/21 PASS (local); same script runs against the deployed URL",
            "Security: HTTPS redirect, HSTS, CSP, textContent only, allow-listed ?lang=, no secrets in git"])

s = base("AI workflow and agentic review")
bullets(s, ["Context engineering: requirements, repository map, markers, constraints instead of vague prompts",
            "Separate review agent: 10 findings on requirements, security, accessibility, maintainability, language",
            "  8 accepted (Privacy link, translated aria-label, focus contrast, kk/ru wording …)",
            "  1 corrected: HSTS 1 day instead of 1 year – free SSL can lapse",
            "  1 rejected: keep English HTML fallback for visitors without JavaScript",
            "Every finding verified by me in code, browser and tests"])

s = base("Challenges")
bullets(s, ["Very short time before the deadline → small scope, one page, no login or form",
            "Natural Kazakh and Russian text – AI drafts sounded translated; rewritten and reviewed",
            "Not inventing facts: achievements and projects kept short and true",
            "Tests can be wrong too (D-01); one width is not enough (D-02)",
            "Free hosting: manual upload, SSL activation, no Git deploy"])

s = base("Summary of the report")
bullets(s, ["Requirements → design → code → tests → review → deployment are linked by IDs",
            "Website complete in kk / ru / en, desktop and mobile, HTTPS",
            "Honest limits: Chromium-only automated tests, manual test with another person and teacher checkpoints recorded only if done",
            "Next: separate /kk /ru /en pages for SEO, project case studies, tests in GitHub Actions",
            "Repository: github.com/YerlanAmir/tsis01-24B031134 · tag v1.0"])
prs.save(ROOT / "submission" / "05_presentation.pptx"); print("pptx ok")
