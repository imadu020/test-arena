# Test Arena — Downloadable Materials

All PDFs in `downloads/` are **original Test Arena material**. Every document is
labelled on its cover and in the footer of every page:

> **Test Arena model/study material — not an official paper**

No PDF here is, or claims to be, an official exam paper. Model papers are generated
from Test Arena's own question banks (`assets/data/*.json`); formula sheets and the
study plan were written for Test Arena and checked on 8 December 2026.

## How the PDFs are made

- Tooling: **ReportLab 5.1.3** (Platypus) in the project venv, with embedded
  DejaVu Sans fonts (the banks use maths symbols the built-in PDF fonts cannot render).
- Generator: `tools/make_pdfs.py` — data-driven: **any bank slug** in `assets/data/`
  produces a model paper with the same brand treatment (crimson `#DC143C` header
  band, exam name + document title, "Test Arena — free practice material", footer
  with page numbers, the honest document-type label and "Checked 8 December 2026").
- Setup and usage:

```bash
python3 -m venv tools/.venv
tools/.venv/bin/pip install -r tools/requirements.txt

tools/.venv/bin/python tools/make_pdfs.py sat-math            # one bank, by slug
tools/.venv/bin/python tools/make_pdfs.py <any-bank-slug>     # any other bank works too
tools/.venv/bin/python tools/make_pdfs.py --first-batch       # the 4 model papers below
tools/.venv/bin/python tools/make_pdfs.py --authored          # formula sheets + study plan
tools/.venv/bin/python tools/make_pdfs.py --all-banks         # a model paper per bank
```

- Model-paper layout: cover + instructions, all questions in bank order in a clean
  exam layout, then the **answer key and the explanations on separate pages at the
  end** of the document.

## Inventory (first batch, 8 December 2026)

| File | Type | Source | Pages | Bytes | Verified open — `pdfinfo` |
|---|---|---|---|---|---|
| `downloads/sat-model-paper-math.pdf` | Model paper (44 questions, key + explanations at end) | bank `sat-math` | 13 | 72,950 | `Pages: 13` · `Page size: 595.276 x 841.89 pts (A4)` · `File size: 72950 bytes` |
| `downloads/sat-model-paper-rw.pdf` | Model paper (54 questions, key + explanations at end) | bank `sat-reading-writing` | 26 | 107,640 | `Pages: 26` · `Page size: 595.276 x 841.89 pts (A4)` · `File size: 107640 bytes` |
| `downloads/net-model-paper.pdf` | Model paper (50 questions, key + explanations at end) | bank `net-engineering-mock` | 14 | 78,446 | `Pages: 14` · `Page size: 595.276 x 841.89 pts (A4)` · `File size: 78446 bytes` |
| `downloads/usat-model-paper-e.pdf` | Model paper (50 questions, key + explanations at end) | bank `usat-engineering-mock` | 14 | 74,049 | `Pages: 14` · `Page size: 595.276 x 841.89 pts (A4)` · `File size: 74049 bytes` |
| `downloads/formula-sheet-net-fast.pdf` | Formula sheet (authored: algebra, trig identities, calculus basics, coordinate geometry, sequences) | authored | 4 | 55,168 | `Pages: 4` · `Page size: 595.276 x 841.89 pts (A4)` · `File size: 55168 bytes` |
| `downloads/formula-sheet-sat-act.pdf` | Formula & facts sheet (authored: SAT/ACT maths) | authored | 2 | 50,858 | `Pages: 2` · `Page size: 595.276 x 841.89 pts (A4)` · `File size: 50858 bytes` |
| `downloads/study-plan-template.pdf` | 4-week study plan + checklists (authored template: weekly checklists, topic tracker, mock log, error log) | authored | 3 | 50,773 | `Pages: 3` · `Page size: 595.276 x 841.89 pts (A4)` · `File size: 50773 bytes` |

## Inventory — worldwide wave (8 December 2026)

Model papers for every new bank of the worldwide restructure, generated with the
same pipeline (`tools/make_pdfs.py <bank-slug> --out <file>`):

| File | Type | Source | Pages | Bytes |
|---|---|---|---|---|
| `downloads/usat-medical-mock-model-paper.pdf` | Model paper (50 Q, key + explanations) | bank `usat-medical-mock` | 14 | 75,217 |
| `downloads/usat-cs-mock-model-paper.pdf` | Model paper (50 Q, key + explanations) | bank `usat-cs-mock` | 14 | 72,838 |
| `downloads/hat-ii-mock-model-paper.pdf` | Model paper (50 Q, key + explanations) | bank `hat-ii-mock` | 16 | 84,174 |
| `downloads/net-business-mock-model-paper.pdf` | Model paper (50 Q, key + explanations) | bank `net-business-mock` | 15 | 77,103 |
| `downloads/net-applied-mock-model-paper.pdf` | Model paper (50 Q, key + explanations) | bank `net-applied-mock` | 14 | 79,372 |
| `downloads/gre-quant-model-paper.pdf` | Model paper (30 Q, key + explanations) | bank `gre-quant` | 11 | 65,844 |
| `downloads/gre-verbal-model-paper.pdf` | Model paper (30 Q, key + explanations) | bank `gre-verbal` | 15 | 82,436 |
| `downloads/jee-main-mock-model-paper.pdf` | Model paper (60 Q, key + explanations) | bank `jee-main-mock` | 19 | 91,756 |
| `downloads/neet-mock-model-paper.pdf` | Model paper (60 Q, key + explanations) | bank `neet-mock` | 19 | 92,297 |
| `downloads/act-english-model-paper.pdf` | Model paper (40 Q, key + explanations) | bank `act-english` | 17 | 86,624 |
| `downloads/act-math-model-paper.pdf` | Model paper (40 Q, key + explanations) | bank `act-math` | 13 | 71,365 |
| `downloads/act-reading-model-paper.pdf` | Model paper (35 Q, key + explanations) | bank `act-reading` | 34 | 139,004 |
| `downloads/act-science-model-paper.pdf` | Model paper (35 Q, key + explanations) | bank `act-science` | 28 | 100,517 |

**Wave verification (scripted, all 17 model papers):** for every PDF —
`pdfinfo` opens cleanly; the bank's Q1 text is present; the answer-key table is
complete (entry count == question count); the first, middle and last key entries
match the bank's keyed letter AND keyed option text; the honest label
("not an official paper") is present. 17/17 passed. (GRE papers carry 5-option
Select-One items — key letters run A–E there.)

## Verification performed (8 December 2026)

For **every** PDF above:

- `pdfinfo` opens it cleanly and reports Pages > 0, A4 page size (evidence in the table).
- `pdftotext` spot-checks passed:
  - the document title text is present in the extracted text;
  - the brand footer ("Page 1 of N • Checked 8 December 2026") and the honest label
    ("not an official paper") are present;
  - for each **model paper**: the first question's text in the PDF matches the bank's
    first question, the last question is present, the first entry on the answer-key
    pages matches the bank's key (SAT Math Q1 = A — 6; SAT R&W Q1 = A — striking;
    NET Q1 = B — 7/2; USAT-E Q1 = B — Foot), and the first explanation matches the bank;
  - for the **formula sheets**: known-correct identities were string-checked in the
    extracted text (e.g. sin²θ + cos²θ = 1, the quadratic formula, the cosine rule,
    the sum of squares formula, πr², a² + b² = c², the equilateral-triangle area).
- The generic pipeline was also exercised on a bank outside the first batch
  (`ecat-mathematics`, which carries 0.25 negative marking) and produced a valid
  73,225-byte paper; that test file was deleted after the check.
- Cover and question pages of the SAT Math paper and the NET/FAST formula sheet
  were rendered to images and inspected visually (header band, label box,
  instructions, question layout and footer all render as designed).

Nothing in this batch was committed — files are in the working tree only.
