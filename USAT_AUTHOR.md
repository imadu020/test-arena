# USAT-E Banks — Author Report

Authored 8 December 2026 against the verified official pattern in `RESEARCH_USAT_HAT.md`
(HEC / Education Testing Council sources only). All 80 questions are original to Test Arena,
written in the style and at the difficulty of the free official USAT Pre-Engineering sample
paper — no question is copied from that sample or from any published paper.

## Files delivered

| File | Title | Questions | Time | Negative |
|---|---|---|---|---|
| `assets/data/usat-engineering-mock.json` | USAT Mock Test — Pre-Engineering (USAT-E) | 50 | 65 min | 0 |
| `assets/data/usat-past-paper-pattern.json` | USAT Past-Paper Pattern Set (USAT-E) | 30 | 40 min | 0 |

Both intros state honestly: the set covers the MCQ Part I only; the real USAT also has
Part II — two written essays worth 25 of the 100 marks — which no auto-marked mock can
reproduce; the real Part I is 75 MCQs in 100 minutes; and no negative marking is applied
because HEC publishes no negative-marking rule for USAT (per the research file, the rule is
UNCONFIRMED officially — the mocks do not present "no negative marking" as an HEC rule,
only as how the mock itself runs and what HEC does/does not publish).

## Per-bank section counts

### Bank 1 — `usat-engineering-mock` (50 MCQs, scaled from the 75-MCQ Part I)
| Section | Count | Mix inside the section |
|---|---|---|
| Verbal Reasoning | 13 | Analogy 4 · Synonym 2 · Antonym 2 · Sentence completion 3 · Comprehension 2 (one original passage, 2 questions) |
| Quantitative Reasoning | 17 | Arithmetic 5 · Algebra & functions 3 · Geometry 2 · Equations 2 · Statistics/probability 3 · Scenario/mental maths 2 |
| Physics | 7 | Units, speed, gravity, kinetic energy, waves, Ohm's law, momentum |
| Chemistry | 7 | Symbols, pH, atomic number, acids, moles, noble gases, Avogadro's number |
| Mathematics | 6 | Logarithms, derivative, trigonometry, polygon angles, sets, quadratic roots |
| **Total** | **50** | Subject total 20 (Physics 7 / Chemistry 7 / Mathematics 6), the scaled 30-subject block |

### Bank 2 — `usat-past-paper-pattern` (30 MCQs, official sample-paper style/mix)
| Section | Count |
|---|---|
| Verbal Reasoning | 8 (analogy 2, synonym 1, antonym 1, sentence completion 2, comprehension 2 on one original passage) |
| Quantitative Reasoning | 10 |
| Physics | 4 |
| Chemistry | 4 |
| Mathematics | 4 |
| **Total** | **30** |

## Verification methods (all run on the delivered files)

1. **Schema validation** — both JSONs parse; top-level keys exactly
   `{slug, title, minutes, negative, intro, questions}`; every question has exactly
   `{q, options, answer, topic, explain}`, exactly 4 unique options, answer index in 0–3,
   topic in the five allowed values, non-empty explanation. **Pass, 0 errors.**
2. **Count audit** — question totals (50 / 30), minutes (65 / 40), negative = 0, and the
   per-topic counts above verified programmatically against the task spec. **Exact match.**
3. **Independent numerical recomputation** — 37 ground-truth formulas were evaluated in a
   separate script (percentages, averages, equations, areas, SI = Prt, KE = ½mv², V = IR,
   p = mv, moles = mass/M, factorials, slopes, periods T = 1/f, etc.) and 44 keyed-option
   checks (numerical + factual keys such as atomic numbers, units, trig values) were matched
   against the keyed option text. **44/44 pass.** Every numerical was also computed twice
   during drafting (once forward, once by substitution/check in the explanation).
4. **Distractor design** — numerical distractors are common-error values, named in the
   explanations where instructive (e.g. perimeter 34 cm offered for the rectangle-area item;
   profit % divided by selling price = 20%; atomic mass 12 offered for carbon's atomic
   number; area 81 offered for the square's perimeter).
5. **Duplicate check** — normalised question text compared within each bank and across both
   banks: **0 duplicates**. The two comprehension passages and all items are distinct.
6. **Answer-position spread** — after rebalancing (see defects): Bank 1 A/B/C/D =
   13/12/13/12; Bank 2 = 8/7/8/7.
7. **Ambiguity read-through** — every item re-read for a second defensible answer; the
   grammar items rely on rules stated in their explanations (e.g. proximity agreement in
   "Neither Ali nor his friends were…"; "good at"; "since" + point of time).

## Drafting defects caught and fixed (3)

1. **Answer-position skew (both banks).** First pass keyed B/C far too often (Bank 1:
   A8/B16/C16/D10; Bank 2: only 2 keys at A). Fixed by a deterministic rebalancing pass that
   permutes options (key text unchanged) to Bank 1 = 13/12/13/12 and Bank 2 = 8/7/8/7,
   then re-validated all keys against the recomputation checks.
2. **Invented element symbols as distractors.** The sodium item's first draft offered "So"
   and "Sd", which are not element symbols at all and would make the item trivially
   eliminable. Replaced with real symbols of other elements (S, N, K) so all four options
   are plausible.
3. **Duplicated relation in the verbal set.** The first-draft Bank 1 analogy set contained a
   pure-antonym pair (Day : Night) on top of two dedicated antonym items, testing the same
   skill three times. Replaced with a part-whole / function spread (part-whole, satisfier,
   tool, opposite-season) so the four analogies test four different relations.

## Proposed catalogue metadata (for the build wiring step — not yet applied)

### New exam category — `usat` (Pakistan, under University Entry Tests family)

```python
{"slug": "usat", "name": "USAT",
 "title": "USAT Pattern — HEC Undergraduate Studies Admission Test, 75 MCQs + Essays",
 "desc": "HEC's Undergraduate Studies Admission Test (USAT), run by the Education Testing Council: 100 marks — 75 MCQs in Part I plus two written essays in Part II — across six categories, with a 50/100 qualifying score.",
 "lede": "USAT is HEC's standardised admission test for undergraduate programmes, run by the Education Testing Council (ETC) for students with 12 years of education — and it is also the test HEC undergraduate scholarship applicants (e.g. Chinese Government Scholarship, Stipendium Hungaricum) must qualify in at 50 out of 100. Unusually, it is not all multiple choice: Part II is two written essays worth a quarter of the marks, so our mocks train Part I honestly and say so.",
 "facts": [("Conducted by", "Education Testing Council (ETC), Higher Education Commission (HEC), Pakistan — registration at etc.hec.gov.pk"),
           ("Who it is for", "Students with 12 years of education (HSSC or equivalent) seeking undergraduate admission, and applicants for HEC undergraduate scholarships"),
           ("Total marks", "100 — Part I: 75 MCQs (75 marks); Part II: two written essays (25 marks)"),
           ("Pattern", "Part I (100 minutes): Verbal Reasoning 20 · Quantitative Reasoning 25 · Subject 30 by category. Part II (40 minutes): one argument-based essay (15 marks, 1 of 3 topics) and one narrative-based essay (10 marks, 1 of 3), in English or Urdu"),
           ("Categories (6)", "USAT-E Pre-Engineering (Physics 10 · Chemistry 10 · Mathematics 10) · USAT-M Pre-Medical (Physics 8 · Chemistry 8 · Biology 14) · USAT-CS Computer Science (Physics 8 · Computer Science 14 · Mathematics 8) · USAT-A Arts & Humanities (Islamiat/Ethics 10 · Pakistan Studies 10 · General Knowledge 10) · USAT-GS General Science (Mathematics 10 · Statistics 10 · Economics 10) · USAT-COM Commerce (Accounting 10 · Commerce 10 · Economics 10)"),
           ("Qualifying marks", "50 out of 100 (published on HEC scholarship pages; qualifying does not itself guarantee admission — universities apply their own merit criteria)"),
           ("Negative marking", "HEC publishes no negative-marking rule for USAT; our mocks apply none"),
           ("Official sample papers", "ETC publishes one free sample paper per category at https://www.hec.gov.pk/english/services/students/etc/Pages/HAT-Sample-Papers.aspx — a shortened style sample (23 MCQs + the two essay prompts + key), not a full paper. HEC/ETC publishes no past-paper archive; our 'pattern set' is original questions in the sample's style, not recalled questions")],
 "syllabus": ["Verbal Reasoning: analogy, synonym/antonym, sentence completion, reading comprehension",
              "Quantitative Reasoning: arithmetic, algebra & functions, geometry, equations, statistics, scenario-based / mental mathematics",
              "Subject MCQs at intermediate (HSSC) level for the candidate's category — USAT-E: Physics, Chemistry, Mathematics",
              "Part II essays (written, not MCQ): one argument-based and one narrative-based essay, in English or Urdu"],
 "mocks": ["usat-engineering-mock", "usat-past-paper-pattern"]}
```

### Per-mock entries (MOCKS list format)

```python
{"slug": "usat-engineering-mock", "name": "USAT Mock Test — Pre-Engineering (USAT-E)",
 "cat": "usat", "catname": "USAT",
 "blurb": "50 original MCQs scaled from USAT Part I — 13 verbal, 17 quantitative, 20 HSSC subject questions (Physics, Chemistry, Mathematics) — with full working for every answer. Part I only: the real test's essay part cannot be auto-marked.",
 "meta": "50 questions · 65 minutes · no negative marking"},
{"slug": "usat-past-paper-pattern", "name": "USAT Past-Paper Pattern Set (USAT-E)",
 "cat": "usat", "catname": "USAT",
 "blurb": "30 fresh MCQs in the style and mix of ETC's free official USAT-E sample paper — verbal, quantitative and the three engineering subjects — every question original and explained.",
 "meta": "30 questions · 40 minutes · no negative marking"},
```

Notes for the wiring step: the existing `university-entry-tests` category already names
USAT in its facts; the new `usat` category should be cross-linked from it. Do **not**
publish a USAT validity period — official HEC pages conflict (1 year on scholarship pages
vs 2 years in the December 2026 advertisement reporting); see RESEARCH_USAT_HAT.md warnings.
