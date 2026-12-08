# GRE Banks — Authoring & Verification Record

**Bank files:** `assets/data/gre-quant.json` (slug `gre-quant`) · `assets/data/gre-verbal.json` (slug `gre-verbal`)
**Pattern:** 30 questions each · negative marking 0 · Quant 52 minutes · Verbal 46 minutes
**Originality:** every passage, stimulus, and item is original-authored in GRE style. No ETS item, passage, or wording is reproduced or paraphrased; only the publicly documented format and question-type definitions are modelled.

## Blueprint sources (verified 8 Dec 2026)

- ETS, *GRE General Test Structure* (ets.org/gre/test-takers/general-test/prepare/test-structure.html) — current format in force since 22 September 2023:
  - Analytical Writing: one section, one "Analyze an Issue" task, 30 minutes (always first).
  - Verbal Reasoning: two sections, 12 questions / 18 minutes + 15 questions / 23 minutes = **27 questions, 41 minutes**.
  - Quantitative Reasoning: two sections, 12 questions / 21 minutes + 15 questions / 26 minutes = **27 questions, 47 minutes**.
  - Total testing time ≈ 1 hour 58 minutes; Verbal and Quant are **section-level adaptive**.
- ETS content pages: Verbal and Quant scores are reported on a **130–170** scale (1-point increments); Analytical Writing 0–6.
- Question types per ETS: Quant — Quantitative Comparison, multiple choice (one answer), multiple choice (one or more answers), numeric entry, data interpretation sets. Verbal — Reading Comprehension (incl. select-in-passage), Text Completion, Sentence Equivalence.

Bank pacing follows the real per-question rates: Quant 47 min / 27 Q ≈ 1.74 min/Q → 30 Q = 52 min; Verbal 41 min / 27 Q ≈ 1.52 min/Q → 30 Q = 46 min.

## What this bank covers — and what it honestly cannot

The Test Arena engine is single-answer MCQ, so each bank covers only the single-answer MCQ subset of the GRE, and each bank's `intro` says so in plain language:

- **Excluded from Quant:** multiple-choice items with one-or-more correct answers, and numeric-entry items (type-the-value). Both are real GRE types a static MCQ bank cannot reproduce.
- **Sentence Equivalence is EXCLUDED from Verbal.** In the real test it is inherently multi-select: the candidate must choose **two** answer choices that produce sentences alike in meaning. A single-answer engine cannot represent it without falsifying the type, so it is omitted rather than faked; the 8 slots it might have occupied are filled with single-answer Critical Reasoning items (strengthen / weaken / assumption / must-be-true / flaw / paradox-resolution), a reasoning style the GRE tests inside its Reading Comprehension measure.
- **Excluded from both:** the Analytical Writing essay (separately scored, 0–6) and select-in-passage reading items.
- **No score conversion:** official 130–170 scores come from section-level adaptive equating, so a raw score on these static banks cannot be converted to a scaled GRE score. No conversion table is offered, and both intros state this.

## Topic counts

### gre-quant (30)
| Block | Count | Detail |
|---|---|---|
| Quantitative Comparison | 10 | Options are exactly the canonical four, in canonical order, on every item: "Quantity A is greater" / "Quantity B is greater" / "The two quantities are equal" / "The relationship cannot be determined". Keys: A-greater ×3, B-greater ×3, equal ×2, cannot-be-determined ×2. |
| Problem Solving MCQ | 14 | 5 options each. Algebra 6 (exponents, system, quadratic roots, sequence, exponent laws, integer-count inequality), Arithmetic 3 (successive percents, ratio parts, combined work rate), Geometry 3 (circle area, 5-12-13 hypotenuse, coordinate distance), Data Analysis 2 (probability, mean completion). |
| Data Interpretation set | 6 | One shared stimulus (five courses: enrolments × pass percentages), repeated in full inside each item so every question is self-contained: direct percent, greatest passing count, total enrolment, difference of passing counts, overall pass percentage, projected passing count after a 20% enrolment rise. |

### gre-verbal (30)
| Block | Count | Detail |
|---|---|---|
| Reading Comprehension | 14 | Four original passages: urban tree canopy & heat (4 Q), Rowland Hill's postal reform (4 Q), fidelity in poetry translation (3 Q), hydrothermal-vent chemosynthesis (3 Q). Item types: primary purpose, stated detail, inference/suggestion, function of a mentioned objection/caution, vocabulary-in-context ("compensation"). 5 options each. |
| Text Completion | 8 | Single-blank, single-answer, 5 options each — the MCQ-compatible subset of the real TC type (real TC also has multi-blank and two-answer forms, not reproducible here). Keys: obscure, innovative, effective, ambiguous, solicitous, reproducible, dogmatic, skepticism. |
| Critical Reasoning | 8 | Original short arguments: weaken ×2 (confound; rigged survey), strengthen ×1, necessary assumption ×2, must-be-true ×1, flaw (false dilemma) ×1, paradox resolution ×1. |
| Sentence Equivalence | **0 — excluded by design** | Multi-select in reality; see above. |

## Verification method (depth standard)

Every key was blind-verified **before shipping** by an independent script (`/tmp/verify_gre.py` during authoring) that re-derived each answer from scratch rather than trusting the explanations:

1. **Quant recomputation:** all 20 non-QC items recomputed exactly with `fractions.Fraction` / integer arithmetic (successive percents 100→120→96; roots of x²−5x+6 found by brute scan = {2, 3}; work rate 1/(1/6+1/3) = 2; DI table passing counts all integral: 90/72/96/57/80, total enrolled 520, overall pass share exactly 395/520 ≈ 76%).
2. **QC boundary testing:** each QC item was forced at boundary values — x = 1/2, 1, 2 and x → 1⁺ for the x²/x³ item (relationship flips, so "cannot be determined" is truly forced); a < b < 0 tested at integers, unit fractions and near-zero values for the squares item; 2ⁿ vs n+1 evaluated over the full allowed set n ∈ {0, 1, 2} (equal, equal, A-greater → cannot be determined).
3. **Uniqueness checks:** the DI "greatest number passed" item was asserted to have a **unique** maximum (Chemistry 96; the runner-up is 90 — an early draft tied at 90/90 and the Chemistry enrolment was raised to 160 to break the tie before shipping). Verbal distractors were checked so each wrong option is either contradicted by, or unsupported by, its passage/argument (e.g. the paradox item's competing-closure distractor is dated "the year before last," before the period to be explained).
4. **Schema invariants:** 30 questions per bank, 4 (QC) or 5 distinct options per item, keyed index in range, non-empty explanation for all 60 items, QC option strings byte-identical to the canonical four in order, no explanation references an option letter (positions were rebalanced after drafting, so letter references would have gone stale).

**Result: ALL independent checks PASSED.**

**Correct-answer spread:** Quant A 7 / B 7 / C 6 / D 6 / E 4 (E exists only on the 20 five-option items, which are exactly 4 per position; QC contributes only A–D). Verbal A 6 / B 6 / C 6 / D 6 / E 6 (perfectly balanced). Option order on non-QC items was permuted deterministically after drafting to achieve this spread; explanations contain no option letters, so no explanation changed.

## Drafting defects caught + fixed: 2

1. **DI tie (content defect, caught pre-ship):** the first DI draft had Algebra and Chemistry tied at 90 passing students, making "greatest number passed" ambiguous. Chemistry's enrolment was set to 160 (96 passed) so the key is unique; the verifier asserts uniqueness.
2. **Stale option-letter reference (bank defect, caught by the verifier):** one RC explanation originally read "Option A overstates it…" — false after the key-position rebalancing pass moved that option. Rewritten to describe the claim, not its letter; the verifier now asserts no explanation contains an option-letter reference.

No question was found with two defensible answers. Ambiguity risks were designed out (QC domains stated explicitly, e.g. `x > 1`, `0 < x < 1`, `−1 < n < 3`; RC keys are all anchored to explicit passage statements).

## Registration note

`build.py` was **not** edited, per instructions. The two JSON files follow the exact bank schema of `assets/data/sat-math.json`; wiring the slugs `gre-quant` / `gre-verbal` into `build.py` (exam page, mock list, plan data) is a separate follow-up step for the parent task.
