# USAT-M Banks — Author Report

Authored 8 December 2026 against the verified official pattern in `RESEARCH_USAT_HAT.md`
(HEC / Education Testing Council sources only), re-verified live against the official HEC
"Content Weightages for USAT" PDF on the authoring date. All 80 questions are original to
Test Arena, written in the style and at the difficulty of the free official USAT Pre-Medical
sample paper — no question is copied from that sample or from any published paper, and a
normalised-text scan confirms **0 duplicated question stems** against every other bank in
this repo.

## Files delivered

| File | Title | Questions | Time | Negative |
|---|---|---|---|---|
| `assets/data/usat-medical-mock.json` | USAT Mock Test — Pre-Medical (USAT-M) | 50 | 65 min | 0 |
| `assets/data/usat-medical-pattern.json` | USAT Past-Paper Pattern Set (USAT-M) | 30 | 40 min | 0 |

Both intros state honestly: the set covers the MCQ Part I only; the real USAT also has
Part II — two written essays worth 25 of the 100 marks — which no auto-marked mock can
reproduce; the real Part I is 75 MCQs in 100 minutes (140 minutes for the whole test); and
no negative marking is applied because HEC publishes no negative-marking rule for USAT
(the mocks do not present "no negative marking" as an HEC rule, only as how the mock runs
and what HEC does/does not publish).

## Blueprint (official, HEC-ETC)

USAT Part I = 75 MCQs in 100 minutes (whole test 140 minutes incl. the 40-minute essay
Part II): Verbal Reasoning 20 (Analogy 5 · Synonym/Antonym 4 · Sentence Completion 6 ·
Comprehension 5) · Quantitative Reasoning 25 (Arithmetic 6 · Algebra & Functions 4 ·
Geometry 3 · Equations 3 · Statistics 3 · Scenario/Mental Maths 6) · Subject 30 by category.

**USAT-M subject split — officially published, so the task's fallback split was NOT used.**
The HEC content-weightages PDF gives the USAT-M subject 30 as **Biology 14 · Chemistry 8 ·
Physics 8** (verified in `RESEARCH_USAT_HAT.md` and re-checked live on hec.gov.pk during
this authoring pass). The official USAT-M sample paper is a shortened style sampler
(23 MCQs: Verbal 9, Quantitative 7, Physics 2, Chemistry 2, Biology 3, + the two essay
prompts + key), not a full paper — the banks are therefore scaled from the weightages,
following the same approach as the USAT-E siblings.

### Scaling used

- **Mock (50 Q)** scales Part I proportionally as tasked: Verbal 13, Quantitative 17,
  Subject 20. Inside the subject block the tasked split **Biology 8 · Chemistry 6 ·
  Physics 6** is used: Biology stays the largest subject (as in the official 14/30) and
  Chemistry/Physics stay equal (as in the official 8/8); the exact proportional values
  (9.3 / 5.3 / 5.3) do not divide into whole questions at this bank size.
- **Pattern set (30 Q)** follows the USAT-E sibling's sample-style scaling: Verbal 8,
  Quantitative 10, Subject 12 — with the subject 12 split proportionally to the official
  weightage: **Biology 6 · Chemistry 3 · Physics 3**.

## Per-bank section counts

### Bank 1 — `usat-medical-mock` (50 MCQs)
| Section | Count | Mix inside the section |
|---|---|---|
| Verbal Reasoning | 13 | Analogy 4 · Synonym 2 · Antonym 2 · Sentence completion 3 · Comprehension 2 (one original passage on bees/pollination, 2 questions) |
| Quantitative Reasoning | 17 | Percentages/averages/ratio 4 · Algebra & functions 3 · Speed & work-rate scenarios 3 · Geometry 2 · Probability/series/fractions & money 5 |
| Biology | 8 | Cell (mitochondrion, chlorophyll) · Physiology (insulin/pancreas, heart chambers) · Genetics (DNA base pairing) · Botany (xylem) · Blood (O-negative universal donor) · Digestion (salivary amylase) |
| Chemistry | 6 | Molar mass of CO₂ · Moles of NaOH · Covalent bonding · Oxidation = loss of electrons · CaCl₂ formula · Alkanes (methane) |
| Physics | 6 | Work · Density · Wave speed v = fλ · Acceleration · Electric power P = VI · Refraction |
| **Total** | **50** | Subject total 20 (Biology 8 / Chemistry 6 / Physics 6) |

### Bank 2 — `usat-medical-pattern` (30 MCQs)
| Section | Count | Mix |
|---|---|---|
| Verbal Reasoning | 8 | Analogy 2 · Synonym 1 · Antonym 1 · Sentence completion 2 · Comprehension 2 (one original passage on boiling drinking water) |
| Quantitative Reasoning | 10 | Percentages, equations, series, profit, perimeter, mean, probability, indices, unit conversion |
| Biology | 6 | Ribosomes · Haemoglobin · Vaccination/immunity · Aerobic respiration · Mendel/genetics · Kidney |
| Chemistry | 3 | Acid + carbonate → CO₂ · pH 3 = acidic · Atom count in glucose C₆H₁₂O₆ (24) |
| Physics | 3 | Pascal (pressure) · GPE = mgh · Speed of light |
| **Total** | **30** | Subject total 12 (Biology 6 / Chemistry 3 / Physics 3) |

## Verification methods (all run on the delivered files)

1. **Schema validation** — both JSONs parse; top-level keys exactly
   `{slug, title, minutes, negative, intro, questions}`; every question has exactly
   `{q, options, answer, topic, explain}`, exactly 4 unique options, answer index in 0–3,
   non-empty explanation. **Pass, 0 errors.**
2. **Count audit** — totals (50 / 30), minutes (65 / 40), negative = 0, and the per-topic
   counts above verified programmatically against the task spec. **Exact match.**
3. **Independent numerical recomputation** — every numerical was recomputed in a separate
   verification script (percentages, averages, equations, areas incl. circle area with
   π = 22/7, SI = Prt, moles = mass/M, molar masses, work, density, v = fλ, a = Δv/t,
   P = VI, GPE = mgh, series rules) and **35/35 keyed-option checks matched** the keyed
   option text, including factual keys (base pairing A–T, CaCl₂, Avogadro-style facts at
   FSc level, units).
4. **Distractor design** — numerical distractors are common-error values, named in the
   explanations where instructive (e.g. circumference 44 cm offered for the circle-area
   item; one-year interest Rs 400 offered for the 3-year SI item; (a + b)² = 49 offered
   for a² + b²; area 84 offered for the rectangle's perimeter).
5. **Duplicate check** — normalised question text compared within each bank, across both
   banks, and against **every other bank JSON in the repo: 0 duplicates** for the two new
   banks (see drafting defects — five generic stems found in older fleet banks were
   replaced to reach zero).
6. **Answer-position spread** — Bank 1 A/B/C/D = 13/12/13/12; Bank 2 = 7/8/7/8.
   No position exceeds 35% in either bank.
7. **Ambiguity read-through** — every item re-read for a second defensible answer.
   Deliberate care points: "universal donor" is specified as *for red blood cells*
   (O negative); the GPE item states g = 10 m/s² in the stem; the vaccination item keys
   the mechanism (antibodies + memory cells) rather than a slogan; grammar items rely on
   rules stated in their explanations (proximity agreement, past perfect, "for" + duration
   vs "since" + point of time, "each" + singular verb).

## Drafting defects caught and fixed (2)

1. **Generic stems already present in older fleet banks.** The first-pass duplicate scan
   flagged five stems that also appear (as generic item types) in older banks
   (css-english, army-initial-test, nts-gat-general, fast-nuces-mock): an ABUNDANT synonym,
   a base-10/height-6 triangle-area item, a Clock–Thermometer analogy, an ACCEPT antonym,
   a 2, 5, 11, 23, 47 series, and (on the second pass) an EXPAND antonym. All were replaced
   with fresh items (ANXIOUS synonym; circle area r = 7; Scale–Ruler analogy; ADVANCE
   antonym; 1, 4, 10, 22, 46 series), keys re-verified, final scan = **0 cross-bank
   duplicates**.
2. **Subject-split instruction vs official record.** The task brief offered a fallback
   split (Biology 12 / Chemistry 9 / Physics 9) *only if* the official split was not
   published. It **is** published (Biology 14 / Chemistry 8 / Physics 8, HEC weightages
   PDF), so the fallback was not used; the mock keeps the tasked 8/6/6 scaled split and
   this note records the reasoning, per the brief.

## Proposed catalogue metadata (for the build wiring step — not yet applied)

Add to the existing `usat` category's `mocks` list (created for the USAT-E banks — do not
create a second USAT category):

```python
"usat-medical-mock", "usat-medical-pattern"
```

### Per-mock entries (MOCKS list format)

```python
{"slug": "usat-medical-mock", "name": "USAT Mock Test — Pre-Medical (USAT-M)",
 "cat": "usat", "catname": "USAT",
 "blurb": "50 original MCQs scaled from USAT Part I — 13 verbal, 17 quantitative, 20 HSSC subject questions (Biology, Chemistry, Physics) — with full working for every answer. Part I only: the real test's essay part cannot be auto-marked.",
 "meta": "50 questions · 65 minutes · no negative marking"},
{"slug": "usat-medical-pattern", "name": "USAT Past-Paper Pattern Set (USAT-M)",
 "cat": "usat", "catname": "USAT",
 "blurb": "30 fresh MCQs in the style and mix of ETC's free official USAT-M sample paper — verbal, quantitative and the three medical subjects, Biology first — every question original and explained.",
 "meta": "30 questions · 40 minutes · no negative marking"},
```

Notes for the wiring step: build.py was **not** edited in this authoring pass, per the
brief. The `usat` category facts in `USAT_AUTHOR.md` already record the USAT-M subject
split (Physics 8 · Chemistry 8 · Biology 14), so no category-fact changes are needed —
only the two mock entries above.
