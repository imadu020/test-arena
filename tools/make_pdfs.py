#!/usr/bin/env python3
"""
Test Arena — PDF pipeline (tools/make_pdfs.py)

Generates print-quality A4 PDFs with a consistent Test Arena brand treatment:
  * crimson #DC143C header band on every page (exam name + document title,
    "Test Arena — free practice material")
  * footer on every page: page numbers, the honest label of the document
    type, and "Checked 8 December 2026"

Tooling: ReportLab (Platypus) with embedded DejaVu fonts (broad Unicode
coverage — the question banks use maths symbols, Greek letters and
superscripts that the built-in Helvetica cannot render).

Setup (this VM manages Python externally, so use the project venv):
    python3 -m venv tools/.venv
    tools/.venv/bin/pip install -r tools/requirements.txt

Usage:
    # one bank -> downloads/<known-or-generic-name>.pdf
    tools/.venv/bin/python tools/make_pdfs.py sat-math
    tools/.venv/bin/python tools/make_pdfs.py net-engineering-mock --out downloads/net-model-paper.pdf
    # any other bank slug in assets/data/ works the same way
    tools/.venv/bin/python tools/make_pdfs.py mdcat-biology

    # the first batch (4 model papers) / the authored documents / everything
    tools/.venv/bin/python tools/make_pdfs.py --first-batch
    tools/.venv/bin/python tools/make_pdfs.py --authored
    tools/.venv/bin/python tools/make_pdfs.py --all-banks

Every model paper is generated FROM the bank JSON in assets/data/:
all questions in bank order, clean exam layout, and the answer key +
explanations on separate pages at the END of the document.

Honest labelling: model/study material produced by Test Arena is labelled
"Test Arena model/study material — not an official paper" on the cover
and in the footer of every page. Nothing here reproduces an official paper.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as pdfcanvas
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    KeepTogether,
    PageBreak,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

# ---------------------------------------------------------------- constants

REPO = Path(__file__).resolve().parent.parent
DATA_DIR = REPO / "assets" / "data"
DOWNLOADS = REPO / "downloads"

CRIMSON = colors.HexColor("#DC143C")
CRIMSON_DARK = colors.HexColor("#A50E2D")
INK = colors.HexColor("#1A1A2E")
GREY = colors.HexColor("#555560")
LIGHT = colors.HexColor("#FDF0F2")   # pale crimson tint for boxes / zebra rows
RULE = colors.HexColor("#D9D9DE")
CHECKED = "Checked 8 December 2026"
BRAND_LINE = "Test Arena — free practice material"
MODEL_LABEL = "Test Arena model/study material — not an official paper"

PAGE_W, PAGE_H = A4
MARGIN = 42  # pt (~14.8 mm)

# Known first-batch banks: slug -> (output filename, exam name for the band)
KNOWN = {
    "sat-math": ("sat-model-paper-math.pdf", "SAT"),
    "sat-reading-writing": ("sat-model-paper-rw.pdf", "SAT"),
    "net-engineering-mock": ("net-model-paper.pdf", "NET — NUST Entry Test"),
    "usat-engineering-mock": ("usat-model-paper-e.pdf", "USAT-E"),
}
FIRST_BATCH = list(KNOWN.keys())

LETTERS = "ABCDEFGH"

# ---------------------------------------------------------------- fonts

_FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")


def register_fonts() -> None:
    if "TA" in pdfmetrics.getRegisteredFontNames():
        return
    # This VM's DejaVu set ships no Sans oblique faces, so the oblique names
    # are mapped onto the upright faces (glyph coverage matters more here than
    # slanted italics — the banks use maths symbols Helvetica cannot render).
    pdfmetrics.registerFont(TTFont("TA", str(_FONT_DIR / "DejaVuSans.ttf")))
    pdfmetrics.registerFont(TTFont("TA-Bold", str(_FONT_DIR / "DejaVuSans-Bold.ttf")))
    pdfmetrics.registerFont(TTFont("TA-Oblique", str(_FONT_DIR / "DejaVuSans.ttf")))
    pdfmetrics.registerFont(TTFont("TA-BoldOblique", str(_FONT_DIR / "DejaVuSans-Bold.ttf")))
    pdfmetrics.registerFontFamily("TA", normal="TA", bold="TA-Bold",
                                  italic="TA-Oblique", boldItalic="TA-BoldOblique")
    from reportlab.lib.fonts import addMapping
    addMapping("TA", 0, 0, "TA")
    addMapping("TA", 1, 0, "TA-Bold")
    addMapping("TA", 0, 1, "TA-Oblique")
    addMapping("TA", 1, 1, "TA-BoldOblique")


def styles() -> dict:
    # ReportLab 5 parses Paragraph markup at construction time, so the fonts
    # (and their family mappings) must be registered before any story is built.
    register_fonts()
    return {
        "h1": ParagraphStyle("h1", fontName="TA-Bold", fontSize=19, leading=24,
                             textColor=INK, spaceAfter=4),
        "h2": ParagraphStyle("h2", fontName="TA-Bold", fontSize=13.5, leading=17,
                             textColor=CRIMSON_DARK, spaceBefore=12, spaceAfter=5),
        "h3": ParagraphStyle("h3", fontName="TA-Bold", fontSize=11, leading=14,
                             textColor=INK, spaceBefore=8, spaceAfter=3),
        "body": ParagraphStyle("body", fontName="TA", fontSize=9.8, leading=14.2,
                               textColor=INK, spaceAfter=5),
        "small": ParagraphStyle("small", fontName="TA", fontSize=8.6, leading=12,
                                textColor=GREY, spaceAfter=4),
        "q": ParagraphStyle("q", fontName="TA", fontSize=10.2, leading=14.8,
                            textColor=INK, spaceAfter=2),
        "opt": ParagraphStyle("opt", fontName="TA", fontSize=10, leading=14,
                              textColor=INK, leftIndent=16, spaceAfter=1),
        "bullet": ParagraphStyle("bullet", fontName="TA", fontSize=9.8, leading=14.2,
                                 textColor=INK, leftIndent=13, bulletIndent=2, spaceAfter=2),
        "formula": ParagraphStyle("formula", fontName="TA", fontSize=9.8, leading=14.6,
                                  textColor=INK, leftIndent=10, spaceAfter=2),
        "cell": ParagraphStyle("cell", fontName="TA", fontSize=9.2, leading=12.6, textColor=INK),
        "cellb": ParagraphStyle("cellb", fontName="TA-Bold", fontSize=9.2, leading=12.6, textColor=INK),
        "coverlabel": ParagraphStyle("coverlabel", fontName="TA-Bold", fontSize=9.5,
                                     leading=13, textColor=CRIMSON_DARK, alignment=TA_CENTER),
    }


# ---------------------------------------------------------------- canvas

class BrandCanvas(pdfcanvas.Canvas):
    """Two-pass canvas: draws the crimson header band and the footer
    (with the true total page count) on every page at save time."""

    exam_name = ""
    doc_title = ""
    footer_label = MODEL_LABEL

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved = []
        if self.doc_title:
            self.setTitle(f"{self.doc_title} — Test Arena")
            self.setAuthor("Test Arena")
            self.setSubject(BRAND_LINE)

    def showPage(self):
        self._saved.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        total = len(self._saved)
        for state in self._saved:
            self.__dict__.update(state)
            self._draw_brand(total)
            super().showPage()
        super().save()

    def _draw_brand(self, total: int):
        # ---- header band
        self.setFillColor(CRIMSON)
        self.rect(0, PAGE_H - 54, PAGE_W, 54, stroke=0, fill=1)
        self.setFillColor(colors.white)
        self.setFont("TA-Bold", 12.5)
        self.drawString(MARGIN, PAGE_H - 26, self.exam_name)
        self.setFont("TA", 8.6)
        self.drawString(MARGIN, PAGE_H - 43, self.doc_title)
        self.setFont("TA-Bold", 11)
        self.drawRightString(PAGE_W - MARGIN, PAGE_H - 26, "TEST ARENA")
        self.setFont("TA", 8.2)
        self.drawRightString(PAGE_W - MARGIN, PAGE_H - 43, "free practice material")
        # ---- footer
        self.setStrokeColor(RULE)
        self.setLineWidth(0.6)
        self.line(MARGIN, 40, PAGE_W - MARGIN, 40)
        self.setFillColor(GREY)
        self.setFont("TA", 6.9)
        self.drawString(MARGIN, 29, self.footer_label)
        self.drawRightString(PAGE_W - MARGIN, 29,
                             f"Page {self._pageNumber} of {total}  •  {CHECKED}")


def build_pdf(out_path: Path, story: list, *, exam_name: str, doc_title: str,
              footer_label: str) -> Path:
    register_fonts()
    out_path.parent.mkdir(parents=True, exist_ok=True)

    class _Canvas(BrandCanvas):
        pass
    _Canvas.exam_name = exam_name
    _Canvas.doc_title = doc_title
    _Canvas.footer_label = footer_label

    doc = BaseDocTemplate(str(out_path), pagesize=A4,
                          leftMargin=MARGIN, rightMargin=MARGIN,
                          topMargin=68, bottomMargin=52,
                          title=doc_title, author="Test Arena")
    frame = Frame(MARGIN, 52, PAGE_W - 2 * MARGIN, PAGE_H - 68 - 52, id="main")
    from reportlab.platypus import PageTemplate
    doc.addPageTemplates([PageTemplate(id="page", frames=[frame])])
    doc.build(story, canvasmaker=_Canvas)
    return out_path


# ---------------------------------------------------------------- helpers

def esc(text: str) -> str:
    """Escape text for ReportLab paragraph markup; keep line breaks."""
    return escape(str(text)).replace("\n", "<br/>")


def label_box(st: dict, label: str = MODEL_LABEL) -> Table:
    t = Table([[Paragraph(label, st["coverlabel"])]], colWidths=[PAGE_W - 2 * MARGIN])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT),
        ("BOX", (0, 0), (-1, -1), 0.9, CRIMSON),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
    ]))
    return t


def cover(st: dict, *, exam_name: str, title: str, meta_lines: list[str],
          intro: str | None, fields: bool = True) -> list:
    story = [
        Paragraph(esc(exam_name), ParagraphStyle(
            "exam", fontName="TA-Bold", fontSize=11, leading=14, textColor=CRIMSON)),
        Paragraph(esc(title), st["h1"]),
        Paragraph(BRAND_LINE, st["small"]),
        label_box(st),
        Spacer(1, 8),
    ]
    for line in meta_lines:
        story.append(Paragraph(line, st["body"]))
    if not fields:
        if intro:
            story.append(Paragraph("<b>About this document</b>", st["h3"]))
            story.append(Paragraph(esc(intro), st["body"]))
        return story
    # candidate fields
    fields = Table(
        [[Paragraph("<b>Name:</b>", st["cell"]), "", Paragraph("<b>Date:</b>", st["cell"]), ""],
         [Paragraph("<b>Score:</b>", st["cell"]), "", Paragraph("<b>Time taken:</b>", st["cell"]), ""]],
        colWidths=[62, 168, 78, 168])
    fields.setStyle(TableStyle([
        ("LINEBELOW", (1, 0), (1, 0), 0.5, GREY), ("LINEBELOW", (3, 0), (3, 0), 0.5, GREY),
        ("LINEBELOW", (1, 1), (1, 1), 0.5, GREY), ("LINEBELOW", (3, 1), (3, 1), 0.5, GREY),
        ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    story += [Spacer(1, 2), fields, Spacer(1, 6)]
    if intro:
        story.append(Paragraph("<b>About this paper</b>", st["h3"]))
        story.append(Paragraph(esc(intro), st["body"]))
    return story


def instructions(st: dict, n_q: int, minutes, negative) -> list:
    neg = ("There is <b>no negative marking</b> in this model paper — attempt every question."
           if not negative else
           f"Negative marking: <b>{negative} mark</b> is deducted for each wrong answer "
           "in this model paper, as in the pattern it follows.")
    items = [
        f"This paper contains <b>{n_q} multiple-choice questions</b>. Every question has four options (A–D); only one is correct.",
        f"Suggested time: <b>{minutes} minutes</b>. Work under timed conditions for an honest score.",
        neg,
        "Write your chosen letter in the margin or circle it — do not look at the answer key until you have finished the whole paper.",
        "The <b>answer key and explanations are on separate pages at the end</b> of this document.",
        "This is original Test Arena practice material written to the published pattern of the exam. It is not an official paper and no question is copied from a real exam paper.",
    ]
    story = [Paragraph("Instructions", st["h2"])]
    for it in items:
        story.append(Paragraph(it, st["bullet"], bulletText="•"))
    return story


# ---------------------------------------------------------------- model papers

def load_bank(slug: str) -> dict:
    path = DATA_DIR / f"{slug}.json"
    if not path.exists():
        raise SystemExit(f"Bank not found: {path}")
    return json.loads(path.read_text(encoding="utf-8"))


def model_paper_story(st: dict, bank: dict, exam_name: str) -> list:
    qs = bank["questions"]
    title = bank["title"]
    story = cover(
        st, exam_name=exam_name, title=title,
        meta_lines=[
            f"<b>Questions:</b> {len(qs)} &nbsp;&nbsp;•&nbsp;&nbsp; "
            f"<b>Suggested time:</b> {bank.get('minutes', '—')} minutes &nbsp;&nbsp;•&nbsp;&nbsp; "
            f"<b>Format:</b> multiple choice, four options each",
        ],
        intro=bank.get("intro"))
    story += instructions(st, len(qs), bank.get("minutes", "—"), bank.get("negative", 0))
    story.append(PageBreak())

    story.append(Paragraph("Questions", st["h2"]))
    for i, q in enumerate(qs, 1):
        topic = q.get("topic", "")
        block = [Paragraph(f"<b>Q{i}.</b> &nbsp;{esc(q['q'])}"
                           + (f" &nbsp;<i>({esc(topic)})</i>" if topic else ""), st["q"])]
        for j, opt in enumerate(q["options"]):
            block.append(Paragraph(f"<b>{LETTERS[j]}.</b> &nbsp;{esc(opt)}", st["opt"]))
        block.append(Spacer(1, 7))
        text_len = len(q["q"]) + sum(len(o) for o in q["options"])
        # Keep short questions intact; let long passage questions flow.
        story.append(KeepTogether(block) if text_len < 950 else block[0])
        if text_len >= 950:
            story.extend(block[1:])

    # ---- answer key on its own pages at the END
    story.append(PageBreak())
    story.append(Paragraph("Answer Key", st["h2"]))
    story.append(Paragraph(
        "Check your answers only after you have finished the whole paper under timed "
        "conditions. The letter and the full correct option are given for every question.",
        st["body"]))
    rows = [[Paragraph("<b>No.</b>", st["cellb"]),
             Paragraph("<b>Answer</b>", st["cellb"]),
             Paragraph("<b>Topic</b>", st["cellb"])]]
    for i, q in enumerate(qs, 1):
        ans = q["answer"]
        rows.append([
            Paragraph(str(i), st["cell"]),
            Paragraph(f"<b>{LETTERS[ans]}</b> — {esc(q['options'][ans])}", st["cell"]),
            Paragraph(esc(q.get("topic", "")), st["cell"]),
        ])
    key = Table(rows, colWidths=[38, 300, 138], repeatRows=1)
    style = [
        ("BACKGROUND", (0, 0), (-1, 0), LIGHT),
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]
    for r in range(1, len(rows)):
        if r % 2 == 0:
            style.append(("BACKGROUND", (0, r), (-1, r), colors.HexColor("#FAFAFA")))
    key.setStyle(TableStyle(style))
    story.append(key)

    # ---- explanations on their own pages at the END
    story.append(PageBreak())
    story.append(Paragraph("Explanations", st["h2"]))
    story.append(Paragraph(
        "One explanation per question, in paper order. Rework every question you "
        "missed — or guessed — before you try another paper.", st["body"]))
    for i, q in enumerate(qs, 1):
        ans = q["answer"]
        story.append(Paragraph(
            f"<b>Q{i}.</b> &nbsp;Correct answer: <b>{LETTERS[ans]} — {esc(q['options'][ans])}</b>",
            st["q"]))
        if q.get("explain"):
            story.append(Paragraph(esc(q["explain"]), st["body"]))
        story.append(Spacer(1, 3))
    story.append(Spacer(1, 8))
    story.append(label_box(st))
    return story


def make_model_paper(slug: str, out_name: str | None = None,
                     exam_name: str | None = None) -> Path:
    st = styles()
    bank = load_bank(slug)
    default_name, default_exam = KNOWN.get(slug, (f"{slug}-model-paper.pdf", bank["title"]))
    out = DOWNLOADS / (out_name or default_name)
    exam = exam_name or default_exam
    story = model_paper_story(st, bank, exam)
    return build_pdf(out, story, exam_name=exam, doc_title=bank["title"],
                     footer_label=MODEL_LABEL)


# ---------------------------------------------------------------- authored docs

def section(st: dict, title: str, lines: list[str]) -> list:
    out = [Paragraph(esc(title), st["h2"])]
    for ln in lines:
        out.append(Paragraph(esc(ln), st["formula"]))
    return out


def authored_cover(st: dict, *, exam_name: str, title: str, blurb: str) -> list:
    story = cover(st, exam_name=exam_name, title=title,
                  meta_lines=[f"<b>Type:</b> original Test Arena study material, written for this site."],
                  intro=blurb, fields=False)
    return story


def formula_sheet_net_fast(st: dict) -> list:
    story = authored_cover(
        st, exam_name="NET / FAST-NUCES", title="Mathematics Formula Sheet — NET & FAST Level",
        blurb="Every formula on this sheet was written out and checked by Test Arena on "
              "8 December 2026. It covers the algebra, trigonometry, calculus basics, "
              "coordinate geometry and sequences that NUST (NET) and FAST-NUCES entry-test "
              "mathematics is built on, at SSC + HSSC textbook level. Notation: aⁿ means "
              "a to the power n; √ means square root; log is any fixed base unless shown.")
    story += section(st, "1. Algebra — identities", [
        "(a + b)² = a² + 2ab + b²",
        "(a − b)² = a² − 2ab + b²",
        "a² − b² = (a − b)(a + b)",
        "(a + b)³ = a³ + 3a²b + 3ab² + b³",
        "(a − b)³ = a³ − 3a²b + 3ab² − b³",
        "a³ + b³ = (a + b)(a² − ab + b²)",
        "a³ − b³ = (a − b)(a² + ab + b²)",
        "(a + b + c)² = a² + b² + c² + 2ab + 2bc + 2ca",
    ])
    story += section(st, "2. Exponents, roots and logarithms", [
        "aᵐ × aⁿ = aᵐ⁺ⁿ        •        aᵐ ÷ aⁿ = aᵐ⁻ⁿ        •        (aᵐ)ⁿ = aᵐⁿ",
        "(ab)ⁿ = aⁿbⁿ        •        (a/b)ⁿ = aⁿ/bⁿ        •        a⁰ = 1 (a ≠ 0)",
        "a⁻ⁿ = 1/aⁿ        •        a^(1/n) = ⁿ√a        •        ⁿ√(ab) = ⁿ√a × ⁿ√b",
        "log(xy) = log x + log y        •        log(x/y) = log x − log y",
        "log(xⁿ) = n log x        •        logₐ a = 1        •        logₐ 1 = 0",
        "Change of base: logₐ b = (log b) ÷ (log a) = (ln b) ÷ (ln a)",
        "If aˣ = aʸ then x = y;  if log x = log y (same base) then x = y.",
    ])
    story += section(st, "3. Quadratic equations", [
        "ax² + bx + c = 0  →  x = [ −b ± √(b² − 4ac) ] ÷ (2a)",
        "Discriminant D = b² − 4ac:  D > 0 two distinct real roots;  D = 0 two equal real roots;  D < 0 no real roots.",
        "Sum of roots = −b/a        •        Product of roots = c/a",
        "Equation with roots α, β:  x² − (α + β)x + αβ = 0",
        "Completing the square: x² + bx = (x + b/2)² − (b/2)²",
    ])
    story += section(st, "4. Binomial theorem and combinations", [
        "(a + b)ⁿ = Σ (r = 0…n)  C(n, r) aⁿ⁻ʳ bʳ",
        "C(n, r) = n! ÷ [ r! (n − r)! ]        •        P(n, r) = n! ÷ (n − r)!",
        "C(n, r) = C(n, n − r)        •        C(n, 0) = C(n, n) = 1        •        C(n, 1) = n",
        "General term: T(r+1) = C(n, r) aⁿ⁻ʳ bʳ        •        n! = n × (n−1) × … × 1,  0! = 1",
    ])
    story += section(st, "5. Complex numbers", [
        "i² = −1;  i³ = −i;  i⁴ = 1 (powers of i repeat every 4)",
        "For z = a + bi:  conjugate z̄ = a − bi;  modulus |z| = √(a² + b²)",
        "z × z̄ = a² + b² = |z|²        •        (a + bi) + (c + di) = (a + c) + (b + d)i",
    ])
    story += section(st, "6. Trigonometry — identities", [
        "sin²θ + cos²θ = 1        •        1 + tan²θ = sec²θ        •        1 + cot²θ = csc²θ",
        "sin(A + B) = sin A cos B + cos A sin B        •        sin(A − B) = sin A cos B − cos A sin B",
        "cos(A + B) = cos A cos B − sin A sin B        •        cos(A − B) = cos A cos B + sin A sin B",
        "tan(A + B) = (tan A + tan B) ÷ (1 − tan A tan B)",
        "tan(A − B) = (tan A − tan B) ÷ (1 + tan A tan B)",
        "sin 2A = 2 sin A cos A        •        tan 2A = 2 tan A ÷ (1 − tan²A)",
        "cos 2A = cos²A − sin²A = 2cos²A − 1 = 1 − 2sin²A",
        "sin(−θ) = −sin θ;  cos(−θ) = cos θ;  tan(−θ) = −tan θ",
        "Complementary: sin(90° − θ) = cos θ;  cos(90° − θ) = sin θ;  tan(90° − θ) = cot θ",
    ])
    story += section(st, "7. Trigonometry — standard values", [
        "θ = 0°:   sin = 0,  cos = 1,  tan = 0",
        "θ = 30°:  sin = 1/2,  cos = √3/2,  tan = 1/√3",
        "θ = 45°:  sin = √2/2,  cos = √2/2,  tan = 1",
        "θ = 60°:  sin = √3/2,  cos = 1/2,  tan = √3",
        "θ = 90°:  sin = 1,  cos = 0,  tan = undefined",
        "Radians: 180° = π rad;  1 rad ≈ 57.3°;  degrees → radians multiply by π/180.",
    ])
    story += section(st, "8. Trigonometry — triangles", [
        "Sine rule: a ÷ sin A = b ÷ sin B = c ÷ sin C = 2R  (R = circumradius)",
        "Cosine rule: c² = a² + b² − 2ab cos C  (cyclic for the other sides)",
        "Area of a triangle = ½ ab sin C = ½ bc sin A = ½ ca sin B",
        "Right triangle: sin θ = opposite/hypotenuse;  cos θ = adjacent/hypotenuse;  tan θ = opposite/adjacent",
    ])
    story.append(PageBreak())
    story += section(st, "9. Calculus — derivatives", [
        "d/dx (xⁿ) = n xⁿ⁻¹        •        d/dx (constant) = 0",
        "d/dx (eˣ) = eˣ        •        d/dx (aˣ) = aˣ ln a        •        d/dx (ln x) = 1/x",
        "d/dx (sin x) = cos x        •        d/dx (cos x) = −sin x        •        d/dx (tan x) = sec²x",
        "Product rule: (uv)′ = u′v + uv′",
        "Quotient rule: (u/v)′ = (u′v − uv′) ÷ v²",
        "Chain rule: dy/dx = (dy/du) × (du/dx)",
        "A function increases where f′(x) > 0 and decreases where f′(x) < 0; stationary points have f′(x) = 0.",
    ])
    story += section(st, "10. Calculus — integrals and limits", [
        "∫ xⁿ dx = xⁿ⁺¹ ÷ (n + 1) + C  (n ≠ −1)        •        ∫ (1/x) dx = ln|x| + C",
        "∫ eˣ dx = eˣ + C        •        ∫ sin x dx = −cos x + C        •        ∫ cos x dx = sin x + C",
        "∫ sec²x dx = tan x + C        •        ∫ (constant k) dx = kx + C",
        "Definite integral: ∫ₐᵇ f(x) dx = F(b) − F(a), where F′ = f.",
        "Standard limit: as x → 0, (sin x) ÷ x → 1  (x in radians)",
        "Standard limit: as n → ∞, (1 + 1/n)ⁿ → e ≈ 2.71828",
        "Area under a curve from a to b = ∫ₐᵇ y dx (for y ≥ 0).",
    ])
    story += section(st, "11. Coordinate geometry", [
        "Distance between (x₁, y₁) and (x₂, y₂):  √[ (x₂ − x₁)² + (y₂ − y₁)² ]",
        "Midpoint: ( (x₁ + x₂)/2 , (y₁ + y₂)/2 )",
        "Slope of a line: m = (y₂ − y₁) ÷ (x₂ − x₁)",
        "Line forms: y = mx + c;  point–slope y − y₁ = m(x − x₁);  general Ax + By + C = 0 (slope = −A/B)",
        "Parallel lines: m₁ = m₂.   Perpendicular lines: m₁ × m₂ = −1.",
        "Distance from point (x₀, y₀) to line Ax + By + C = 0:  |A x₀ + B y₀ + C| ÷ √(A² + B²)",
        "Circle, centre (h, k), radius r: (x − h)² + (y − k)² = r²",
        "Circle x² + y² + 2gx + 2fy + c = 0: centre (−g, −f), radius √(g² + f² − c)",
        "Parabola y² = 4ax: focus (a, 0), directrix x = −a, vertex (0, 0)",
        "Ellipse x²/a² + y²/b² = 1 (a > b): c² = a² − b², foci (±c, 0), eccentricity e = c/a",
        "Hyperbola x²/a² − y²/b² = 1: c² = a² + b², foci (±c, 0), asymptotes y = ±(b/a)x",
    ])
    story += section(st, "12. Sequences and series", [
        "Arithmetic progression: nth term aₙ = a + (n − 1)d",
        "AP sum: Sₙ = (n/2) × [ 2a + (n − 1)d ] = (n/2) × (first term + last term)",
        "Geometric progression: nth term aₙ = a rⁿ⁻¹",
        "GP sum (r ≠ 1): Sₙ = a (rⁿ − 1) ÷ (r − 1) = a (1 − rⁿ) ÷ (1 − r)",
        "Infinite GP (|r| < 1): S∞ = a ÷ (1 − r)",
        "1 + 2 + … + n = n(n + 1) ÷ 2",
        "1² + 2² + … + n² = n(n + 1)(2n + 1) ÷ 6",
        "1³ + 2³ + … + n³ = [ n(n + 1) ÷ 2 ]²",
        "For positive numbers: Arithmetic Mean ≥ Geometric Mean, i.e. (x + y)/2 ≥ √(xy).",
    ])
    story += [Spacer(1, 8), label_box(st)]
    return story


def formula_sheet_sat_act(st: dict) -> list:
    story = authored_cover(
        st, exam_name="SAT / ACT", title="SAT & ACT Maths — Formula & Facts Sheet",
        blurb="The digital SAT gives you a short reference sheet in the test app; the ACT "
              "gives you none — so these facts must be in your head for the ACT and fast "
              "to use for the SAT. Every formula and fact on this sheet was written out "
              "and checked by Test Arena on 8 December 2026. It is original Test Arena "
              "study material, not a College Board or ACT document.")
    story += section(st, "1. Lines and slope", [
        "Slope between (x₁, y₁) and (x₂, y₂): m = (y₂ − y₁) ÷ (x₂ − x₁)  (rise over run)",
        "Slope–intercept form: y = mx + b  (m = slope, b = y-intercept)",
        "Point–slope form: y − y₁ = m(x − x₁)",
        "Standard form: Ax + By = C  (slope = −A/B)",
        "Parallel lines have equal slopes. Perpendicular lines have slopes whose product is −1.",
        "Midpoint: ( (x₁ + x₂)/2 , (y₁ + y₂)/2 )",
        "Distance: √[ (x₂ − x₁)² + (y₂ − y₁)² ]  (this is Pythagoras in disguise)",
    ])
    story += section(st, "2. Quadratics and algebra", [
        "Quadratic formula: for ax² + bx + c = 0,  x = [ −b ± √(b² − 4ac) ] ÷ (2a)",
        "Discriminant b² − 4ac: positive → 2 real solutions; zero → 1 (repeated); negative → no real solutions.",
        "Vertex of y = ax² + bx + c is at x = −b ÷ (2a).",
        "Difference of squares: a² − b² = (a − b)(a + b)",
        "(a + b)² = a² + 2ab + b²        •        (a − b)² = a² − 2ab + b²",
        "Sum of the roots of ax² + bx + c = 0 is −b/a; product of the roots is c/a.",
        "Exponent rules: xᵃ × xᵇ = xᵃ⁺ᵇ;  (xᵃ)ᵇ = xᵃᵇ;  x⁻ᵃ = 1/xᵃ;  x⁰ = 1 (x ≠ 0);  x^(1/2) = √x",
        "Inequalities: multiplying or dividing both sides by a negative number reverses the sign.",
        "Function notation: f(a) means the output of f when the input is a — substitute and simplify.",
    ])
    story += section(st, "3. Geometry — areas and lengths", [
        "Rectangle: area = length × width.   Triangle: area = ½ × base × height.",
        "Circle: area = πr²;  circumference = 2πr = π × diameter.",
        "Trapezoid: area = ½ × (sum of the two parallel sides) × height.",
        "Equilateral triangle: area = (s²√3) ÷ 4, where s is the side length.",
        "Pythagoras: a² + b² = c² for a right triangle (c = hypotenuse).",
        "Common triples: 3-4-5, 5-12-13, 8-15-17, 7-24-25 (and any multiple of them).",
        "45°-45°-90° triangle: sides x, x, x√2.   30°-60°-90° triangle: sides x, x√3, 2x (short leg x).",
        "Sum of interior angles of an n-sided polygon = (n − 2) × 180°. Each angle of a regular n-gon = that sum ÷ n.",
        "Arc length = (central angle ÷ 360°) × 2πr.   Sector area = (central angle ÷ 360°) × πr².",
        "In radians: arc length = rθ; a full circle is 2π radians = 360°; convert degrees → radians by × π/180.",
        "Volume: box = l × w × h;  cylinder = πr²h;  sphere = (4/3)πr³;  cone = (1/3)πr²h.",
        "Circle equation, centre (h, k), radius r: (x − h)² + (y − k)² = r².",
    ])
    story += section(st, "4. Trigonometry (mainly ACT)", [
        "SOHCAHTOA: sin θ = opposite/hypotenuse;  cos θ = adjacent/hypotenuse;  tan θ = opposite/adjacent.",
        "sin²θ + cos²θ = 1",
        "sin θ = cos(90° − θ) and cos θ = sin(90° − θ).",
        "On the SAT, most trigonometry questions use these facts plus the special triangles in section 3.",
    ])
    story += section(st, "5. Averages, percent and probability", [
        "Mean (average) = sum of values ÷ number of values, so sum = mean × count.",
        "Median = middle value when ordered (average of the two middle values if the count is even). Mode = most frequent value. Range = largest − smallest.",
        "Percent change = (new − old) ÷ old × 100%. A rise of p% then a fall of p% does NOT return to the start.",
        "Part = percent × whole.  x% of y = y% of x (a useful swap for mental maths).",
        "Probability = favourable outcomes ÷ total equally likely outcomes. Probabilities of all outcomes sum to 1.",
        "Expected count = probability × number of trials.",
        "Counting principle: if one choice has m options and an independent second choice has n, together they have m × n outcomes.",
        "Simple interest: I = P × r × t (principal × rate × time, rate as a decimal).",
    ])
    story += section(st, "6. Number facts worth knowing", [
        "Integers: …, −2, −1, 0, 1, 2, … (0 is an integer but neither positive nor negative; 0 is even).",
        "Prime numbers start 2, 3, 5, 7, 11, 13, 17, 19, 23, 29 — 2 is the only even prime; 1 is not prime.",
        "Divisibility: by 3 or 9 if the digit sum is divisible by 3 or 9; by 4 if the last two digits form a multiple of 4.",
        "Remainder questions: write number = divisor × quotient + remainder, with 0 ≤ remainder < divisor.",
        "Absolute value |x| is the distance from 0, so |x| ≥ 0 always; |−a| = |a|.",
        "Direct proportion: y = kx (doubling x doubles y). Inverse proportion: xy = k (doubling x halves y).",
    ])
    story += [Spacer(1, 8), label_box(st)]
    return story


def study_plan_template(st: dict) -> list:
    story = authored_cover(
        st, exam_name="Any Exam", title="4-Week Study Plan & Checklist — Template",
        blurb="A generic four-week plan you fill in by hand for any entry test or board "
              "exam. Print it, write your exam name and date at the top, then work one "
              "week at a time: learn in Week 1–2, practise under time in Week 3, and sit "
              "full mock papers in Week 4. Tick (✓) each box as you finish the task — a "
              "box only counts if you actually did the work, not just read about it.")
    story.append(Paragraph("How to use this plan", st["h2"]))
    for txt in [
        "Write your <b>exam name</b> and <b>exam date</b> here: ______________________________",
        "List your subjects/topics in the tracker below and rate each one honestly: <b>W</b> = weak, <b>M</b> = medium, <b>S</b> = strong.",
        "Study in focused blocks of 40–50 minutes with a 10-minute break. Two honest blocks beat six distracted hours.",
        "Every practice session ends with an <b>error log</b> entry: what went wrong and the rule that fixes it.",
        "One full timed mock paper every week from Week 2 onwards — always under real exam timing.",
    ]:
        story.append(Paragraph(txt, st["bullet"], bulletText="•"))

    def week_table(week: str, focus: str, tasks: list[str]):
        rows = [[Paragraph(f"<b>{esc(week)} — {esc(focus)}</b>", st["cellb"]),
                 Paragraph("<b>Done ✓</b>", st["cellb"])]]
        for t in tasks:
            rows.append([Paragraph(esc(t), st["cell"]), Paragraph("☐", st["cell"])])
        t = Table(rows, colWidths=[426, 50], repeatRows=1)
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), LIGHT),
            ("GRID", (0, 0), (-1, -1), 0.4, RULE),
            ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ("LEFTPADDING", (0, 0), (-1, -1), 7), ("RIGHTPADDING", (0, 0), (-1, -1), 7),
            ("ALIGN", (1, 0), (1, -1), "CENTER"),
        ]))
        return [Spacer(1, 4), t]

    for blk in week_table("Week 1", "Learn the syllabus", [
        "Write out the full topic list for every subject (use the tracker below).",
        "Study the weakest topic first, every day, before anything else.",
        "Make one page of notes per topic — formulas, rules and one worked example.",
        "Do 20 untimed practice questions per topic; check every answer and log every error.",
        "End of week: re-rate every topic (W / M / S) in the tracker.",
    ]):
        story.append(blk)
    for blk in week_table("Week 2", "Build speed", [
        "Repeat Week 1 for the remaining topics until none is untouched.",
        "Start timed sets: 10 questions in the time the real exam allows per 10 questions.",
        "Sit one full timed mock paper this week; record the score in the mock log.",
        "Rework every mock-paper mistake the same day — never leave errors overnight.",
        "Revise your Week 1 notes pages; add the rules from your error log to them.",
    ]):
        story.append(blk)
    story.append(PageBreak())
    for blk in week_table("Week 3", "Practise under pressure", [
        "Two timed mock papers this week, on different days, under full exam conditions.",
        "Drill only your W and M topics between mocks — no new topics after this week.",
        "Practise your exam routine: order of sections, when to skip, when to guess.",
        "Cut careless errors: write the check you skipped (units, sign, rereading the question) in the error log.",
        "End of week: your mock scores should be rising or stable — if not, shrink the topic list and drill the highest-weight topics only.",
    ]):
        story.append(blk)
    for blk in week_table("Week 4", "Exam week", [
        "Two final mock papers early in the week; after that, revision only — no new material.",
        "Re-read all notes pages and the full error log once, slowly.",
        "Prepare everything the night before: admit card/ID, pens, watch, water, route to the centre.",
        "Sleep properly the night before. Stop studying at least 2 hours before bed.",
        "Exam day: arrive early, read each question twice, skip and return rather than stall.",
    ]):
        story.append(blk)

    story.append(Paragraph("Topic tracker", st["h2"]))
    rows = [[Paragraph("<b>Topic</b>", st["cellb"]), Paragraph("<b>Wk 1</b>", st["cellb"]),
             Paragraph("<b>Wk 2</b>", st["cellb"]), Paragraph("<b>Wk 3</b>", st["cellb"]),
             Paragraph("<b>Wk 4</b>", st["cellb"])]]
    for _ in range(8):
        rows.append([Paragraph("&nbsp;", st["cell"])] + [Paragraph("☐ &nbsp;W / M / S", st["cell"])] * 4)
    t = Table(rows, colWidths=[196, 70, 70, 70, 70], repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), LIGHT), ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
    ]))
    story.append(t)

    story.append(Paragraph("Mock test log", st["h2"]))
    rows = [[Paragraph("<b>Date</b>", st["cellb"]), Paragraph("<b>Paper</b>", st["cellb"]),
             Paragraph("<b>Score</b>", st["cellb"]), Paragraph("<b>Time used</b>", st["cellb"]),
             Paragraph("<b>Main lesson</b>", st["cellb"])]]
    for _ in range(6):
        rows.append([Paragraph("&nbsp;", st["cell"])] * 5)
    t = Table(rows, colWidths=[70, 110, 60, 70, 166], repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), LIGHT), ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
    ]))
    story.append(t)

    story.append(Paragraph("Error log (the page that raises your score)", st["h2"]))
    story.append(Paragraph(
        "For every mistake write three things: the topic, what you did wrong, and the rule "
        "that prevents it next time. Review this page before every mock paper.", st["body"]))
    rows = [[Paragraph("<b>Topic</b>", st["cellb"]), Paragraph("<b>What went wrong</b>", st["cellb"]),
             Paragraph("<b>The rule that fixes it</b>", st["cellb"])]]
    for _ in range(6):
        rows.append([Paragraph("&nbsp;", st["cell"])] * 3)
    t = Table(rows, colWidths=[110, 183, 183], repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), LIGHT), ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("TOPPADDING", (0, 0), (-1, -1), 9), ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
    ]))
    story.append(t)
    story += [Spacer(1, 10), label_box(st)]
    return story


AUTHORED = {
    "formula-sheet-net-fast.pdf": ("NET / FAST-NUCES", "Mathematics Formula Sheet — NET & FAST Level",
                                   formula_sheet_net_fast),
    "formula-sheet-sat-act.pdf": ("SAT / ACT", "SAT & ACT Maths — Formula & Facts Sheet",
                                  formula_sheet_sat_act),
    "study-plan-template.pdf": ("Any Exam", "4-Week Study Plan & Checklist — Template",
                                study_plan_template),
}


def make_authored(name: str) -> Path:
    st = styles()
    exam, title, fn = AUTHORED[name]
    return build_pdf(DOWNLOADS / name, fn(st), exam_name=exam, doc_title=title,
                     footer_label=MODEL_LABEL)


# ---------------------------------------------------------------- CLI

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Test Arena PDF generator")
    ap.add_argument("slugs", nargs="*", help="bank slug(s) from assets/data/, e.g. sat-math")
    ap.add_argument("--out", help="output filename inside downloads/ (single bank only)")
    ap.add_argument("--exam", help="exam name for the header band (single bank only)")
    ap.add_argument("--first-batch", action="store_true", help="build the 4 first-batch model papers")
    ap.add_argument("--authored", action="store_true", help="build the formula sheets + study plan")
    ap.add_argument("--all-banks", action="store_true", help="build a model paper for every bank")
    args = ap.parse_args(argv)

    made: list[Path] = []
    if args.first_batch:
        for slug in FIRST_BATCH:
            made.append(make_model_paper(slug))
    if args.authored:
        for name in AUTHORED:
            made.append(make_authored(name))
    if args.all_banks:
        for path in sorted(DATA_DIR.glob("*.json")):
            made.append(make_model_paper(path.stem))
    for slug in args.slugs:
        made.append(make_model_paper(slug, out_name=args.out, exam_name=args.exam))
    if not made:
        ap.print_help()
        return 2
    for p in made:
        print(f"built {p.relative_to(REPO)}  ({p.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
