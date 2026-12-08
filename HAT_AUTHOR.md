# HAT Banks — Authoring & Verification Record

Authored 8 Dec 2026 for the Test Arena worldwide expansion, from the verified official
pattern in `RESEARCH_USAT_HAT.md` (HEC / Education Testing Council sources only).
All 80 questions are original to Test Arena, written in the style of ETC's free official
sample papers — no published question is copied or paraphrased from a sample paper.

## Bank 1 — `assets/data/hat-i-mock.json`
- Title: **HAT Mock Test — HAT-I (Engineering & IT)** · slug `hat-i-mock`
- 50 MCQs · 60 minutes · negative 0 · scaled to the official HAT-I weights
  (30% Verbal / 30% Analytical / 40% Quantitative of the real 100-MCQ paper)
- Section counts: English / Verbal Reasoning **15** (synonym ×2, antonym ×2, sentence
  completion ×3, grammar ×2, analogy, idiom, one-word substitution, 3-question reading
  comprehension on one original passage) · Analytical Reasoning **15** (3 logic sets × 2
  questions, score-ordering set, syllogism, assumption, strengthen, weaken,
  necessary-condition conclusion, letter coding, direction sense, strong/weak argument) ·
  Quantitative Reasoning **20** (percentage change, ratio division, linear equation,
  AP term, averages, probability ×2, simple interest, speed, work rates, data
  interpretation, median, standard-deviation behaviour, quadratic roots, logarithms,
  sets/Venn, profit percentage, triangle angles, mixture ratio, LCM)

## Bank 2 — `assets/data/hat-past-paper-pattern.json`
- Title: **HAT Past-Paper Pattern Set (Official Sample Style)** · slug `hat-past-paper-pattern`
- 30 MCQs · 36 minutes · negative 0 · mirrors the official sample paper's flat mix —
  the intro states plainly that the sample's 10/10/10 split is a style sampler and does
  **not** match any category's real weightage
- Section counts: English / Verbal Reasoning **10** (synonym, antonym, completion,
  grammar ×2, analogy, idiom, one-word substitution, 2-question comprehension) ·
  Analytical Reasoning **10** (2 logic sets × 2 questions, syllogism ×2, weaken,
  necessary-condition conclusion, series, blood-relation) · Quantitative Reasoning **10**
  (percentage, linear equation, average, speed-time, ratio, probability, geometric
  sequence, perimeter, discount, median)

## Verification methods
1. **Schema validation (scripted):** both JSONs parse; exact key set per question
   (`q/options/answer/topic/explain`); exactly 4 distinct options each; answer index in
   0–3; topic ∈ the three official section names; per-bank section counts, minutes,
   negative and titles match the brief exactly.
2. **Logic-set enumeration (scripted, brute force over all permutations):** every
   ordering/assignment set was enumerated against its printed clues; each admits
   **exactly one** solution and the keyed answers match it:
   - Race chain (Bank 1): 120 orders → 1 solution (Mahnoor, Kamran, Lara, Omar, Nadia)
   - Department floors (Bank 1): 120 assignments → 1 (Budget 1, Audit 2, Data 3, Export 4, Credit 5)
   - Pets & house colours (Bank 1): 36 assignments → 1 (Hira/parrot/blue, Ivan/cat/red, Jia/dog/green)
   - Quiz score ordering (Bank 1): 120 orders → 1 (Victor > Sara > Uma > Tom > Waqar)
   - Fair stalls (Bank 2): 24 orders → 1 (Qasim, Pia, Rida, Sami)
   - Presentation days (Bank 2): 24 orders → 1 (Waleed Mon, Tara Tue, Veena Wed, Umar Thu)
3. **Numerical recomputation (scripted, independent formulas):** all 30 quantitative
   keys (20 + 10) recomputed from first principles (fractions/exact arithmetic) and
   matched to the keyed option; the letter-code (PLANT→QMBOU), direction-sense (4 km)
   and series (42) keys were likewise recomputed programmatically.
4. **Distractor audit (manual):** numerical distractors are common-error values
   (e.g. average-of-times 15 days for the work problem; area 84 for the perimeter
   question; the discount amount Rs 300 for the sale-price question; sum/product of
   roots for the larger-root question); every verbal/analytical distractor was checked
   to be indefensible as a second correct answer.
5. **Duplication check (scripted):** normalised question stems compared within and
   across both banks — 80/80 unique.
6. **Answer spread (scripted):** Bank 1 A/B/C/D = 8/15/15/12; Bank 2 = 8/7/7/8.

## Drafting defects caught and fixed — 6
1. **Cross-bank duplicate stem:** both banks opened a grammar item with the identical
   instruction "Choose the grammatically correct sentence." — the pattern bank's stem
   was reworded ("Choose the sentence that is grammatically correct.").
2. **Key imbalance:** the pattern bank's first draft put 14/30 keys (47%) on option B —
   7 keys redistributed across A/C/D (final 8/7/7/8); Bank 1 trimmed by 2 keys
   (final 8/15/15/12).
3. **Ambiguous floor puzzle:** the department-floors set as first drafted (without the
   "Export is not on floor 1" clue) admitted 2 valid arrangements — clue added;
   enumeration now returns exactly 1.
4. **Ambiguous stall puzzle:** the fair-stalls set as first drafted admitted 2
   arrangements (the Qasim–Pia–Rida block at positions 1–3 or 2–4) — fixed by pinning
   Qasim to position 1; enumeration now returns exactly 1.
5. **Double-correct follow-up:** the race set's second question originally asked for an
   adjacent pair, but two options (Kamran–Lara and Omar–Nadia) were both adjacent in the
   forced order — rewritten as a single-true-statement item.
6. **Arguable verbal distractor:** "linguist" in the polyglot item could be defended as
   correct — replaced with an unambiguous distractor set (orator / bilingual / polyglot /
   verbose).

## Proposed catalogue metadata

### New exam category: `hat`
- **Name:** HAT — Higher Education Aptitude Test
- **Conducted by:** Education Testing Council (ETC), Higher Education Commission (HEC), Pakistan
- **For:** admission to MS/MPhil and PhD programmes, and HEC postgraduate scholarships
  (candidates with 16 years of education or equivalent)
- **Official pattern:** 100 MCQs, 100 marks, 120 minutes, all MCQ (no written part);
  three sections — English / Verbal Reasoning, Analytical Reasoning, Quantitative Reasoning
- **Category weights (Verbal / Analytical / Quantitative):** HAT-I Engineering & IT
  30/30/40 · HAT-II Management Sciences 30/40/30 · HAT-III Arts & Social Sciences
  40/35/25 · HAT-IV Agriculture, Biological & Medical Sciences 40/30/30 · HAT-General
  40/30/30
- **Qualifying:** 50/100 · **Validity:** 2 years
- **Negative marking:** HEC publishes no deduction rule for HAT — Test Arena mocks run
  negative 0 and say so in their intros; do not present any deduction as HEC-official
- **Official free sample papers (credit line for the category page):** "Pattern modelled
  on the free official HEC/ETC HAT sample papers —
  https://www.hec.gov.pk/english/services/students/etc/Pages/HAT-Sample-Papers.aspx —
  all practice questions on Test Arena are original."
- **Announced change (label as announced, not current):** HEC has announced that from
  Fall 2027, Level 7 (MS/MPhil) admission will use GRE/HAT-General and Level 8 (PhD)
  the new HAAT-Subject via ETC. Current sittings still use the five-category HAT above.

### Per-mock catalogue lines
1. **HAT-I mock** — name: "HAT Mock Test — HAT-I (Engineering & IT)" · blurb: "50
   original MCQs at HAT-I's official 30/30/40 weights — verbal, analytical and a
   heavier quantitative section for engineering, IT, maths, statistics and physics
   graduates, at the real test's pace." · meta: "Free HAT-I mock test with answers and
   explanations — 50 MCQs in 60 minutes, no negative marking, built to HEC's official
   HAT-I pattern for MS/MPhil and PhD admission."
2. **Pattern set** — name: "HAT Past-Paper Pattern Set (Official Sample Style)" ·
   blurb: "30 original MCQs in the flat 10/10/10 mix of ETC's free official HAT sample
   papers — the fastest way to learn the question style before a full mock." · meta:
   "HAT sample-paper pattern practice — 30 MCQs in 36 minutes with full explanations,
   modelled on HEC/ETC's official free HAT sample papers; all questions original."
