# SAT Math Bank — Authoring & Verification Record

**Bank file:** `assets/data/sat-math.json`
**Slug:** `sat-math` · **Title:** "SAT Math Mock (Digital SAT Pattern)"
**Pattern:** 44 questions · 70 minutes · negative marking 0
**Blueprint source:** `RESEARCH_SAT_GLOBAL.md` §1 (College Board *Assessment Framework for the Digital SAT Suite*, v4, Sept 2026, and the Specifications Overview). All 44 questions are **original-authored** in digital-SAT style — no College Board item is reproduced or paraphrased, per the licensing posture documented in the research file §2.3.

## Domain counts (vs official share of operational Math questions)

| Domain | Official share | This bank | Coverage |
|---|---|---|---|
| Algebra | ≈35% (13–15) | **15** | Linear equations in 1 variable (incl. fractional and bracketed forms), linear inequalities (incl. sign-flip on dividing by a negative), systems of two linear equations (algebraic + ticket-pricing context), linear functions (evaluation, slope from two points, slope-intercept form, parallel lines, y-intercept), slope/intercept in context (taxi fare, draining tank) |
| Advanced Math | ≈35% (13–15) | **16** | Equivalent expressions (expansion, difference of polynomials, perfect square), quadratic equations (factoring, discriminant/repeated root), polynomial/exponent rules, rational exponents, radicals (simplifying √50, radical equation with check), exponential growth (doubling) and exponential equation, nonlinear functions (quadratic evaluation, vertex form, projectile maximum), system of linear + quadratic (intersection count) |
| Problem-Solving & Data Analysis | ≈15% (5–7) | **7** | Ratios/scale (map), percent discount, unit conversion (km/h → m/s), two-way table probability, mean, scatterplot line of best fit prediction, margin-of-error concept |
| Geometry & Trigonometry | ≈15% (5–7) | **6** | Circle area (diameter given — radius/diameter swap is the key distractor), cylinder volume, similar triangles (shadow problem), right-triangle trigonometry (sin = opposite/hypotenuse), circle equation (center from standard form), triangle angle sum |
| **Total** | 100% | **44** | |

Note: the bank runs 1 question above the official operational range top for Advanced Math (16 vs 13–15 of 40 operational) because the bank is 44 administered-style questions, not 40 operational ones; the proportions (34% / 36% / 16% / 14%) track the official ≈35 / ≈35 / ≈15 / ≈15 split.

## Honesty disclosures built into the bank intro

- The real digital SAT is **module-adaptive** (Module 1 performance routes Module 2 difficulty); this bank is a single static, non-adaptive set.
- About **25% of real SAT Math questions are student-produced responses** (type-the-answer, no options); this bank is multiple choice throughout because the Test Arena engine is MCQ-only.
- A **calculator is allowed**, as on the real test (built-in Desmos there).
- Official section scores (200–800) come from adaptive equating, so a raw score on this set **cannot be converted** to an official scaled score. No conversion table is offered.

## Verification method (depth standard)

Every question was computed **twice by independent routes**:

1. **Route 1 — worked solution** written into each question's `explain` field, landing exactly on the keyed option; equation items include an explicit substitution check (e.g. Q1, Q5, Q7, Q11, Q29 show the "Check: … ✓").
2. **Route 2 — Python verification script** (`/tmp/verify_sat.py` during authoring; results below): all 44 keys re-derived independently of the explanations using `sympy` solvers/expansions/discriminant, `fractions.Fraction` exact arithmetic, boundary-value tests for the inequalities (Q2, Q8), a brute-force grid maximisation for the projectile vertex (Q31), and exact π-arithmetic for the circle/cylinder items (Q39, Q40). The script also asserted schema invariants: 44 questions, exactly 4 **distinct** options each, answer index in range, topic in the allowed set, non-empty explanation.

**Result: ALL 44 independent checks PASSED.** Domain counts re-counted from the file: Algebra 15, Advanced Math 16, PSDA 7, Geometry & Trigonometry 6. **Correct-answer spread: A 11 / B 11 / C 11 / D 11** (perfectly balanced).

Distractors were authored as classic error values, e.g.: percent-of-wrong-base / discount-amount-instead-of-price (Q33: $20), radius–diameter swap (Q39: 100π), forgetting to flip the inequality sign (Q8), forgetting to distribute the minus sign (Q25), (x−2)² = x²−4 sign slip (Q30), mean-vs-sum (Q36: 35), centre sign errors in the circle equation (Q43).

Difficulty: questions are grouped by domain, and within each domain block they run broadly easier → harder (module-style ramp within blocks; mixed across the bank as a whole).

## Drafting defects caught + fixed: 3

1. **Answer-position imbalance (bank defect, fixed):** first pass keyed A/B/C/D = 9/14/11/10. Three items (Q1, Q5, Q9) had their option orders rotated so the final spread is exactly 11/11/11/11. Explanations contain no option letters, so no explanation changed.
2. **Planning slip on the y-intercept item (content defect, caught pre-write):** an early mental draft keyed the y-intercept of 4x + 2y = 12 as 3 — that is the *x*-intercept. Caught during the double-computation pass before the file was written; the bank keys 6, and 3 is retained as a distractor (it is the classic intercept-swap error). Verified independently in Route 2 (4·0 + 2·6 = 12).
3. **Verification-tooling defect (not a bank defect, fixed):** the Route-2 check for 27^(2/3) used exact `Fraction` exponentiation, which returns a float approximation (9.000000000000002) and falsely failed. The check was rewritten to verify via the cube-root definition (3³ = 27, so 27^(2/3) = 3² = 9); the bank's key (9) was correct throughout.

No question was found with two defensible answers; ambiguous-reading risks were designed out (e.g. Q22 states x < 0 to select between ±7; Q27 asks for *distinct* real solutions; Q35 states both group sizes and glass-wearer counts explicitly).

## Proposed metadata for the SAT exam page (Math half)

- **Exam page section:** SAT (United States / worldwide) — Math
- **Mock name:** SAT Math Mock (Digital SAT Pattern)
- **Blurb:** "A full-length, original 44-question SAT Math practice set built on the College Board digital SAT blueprint — Algebra, Advanced Math, Problem-Solving & Data Analysis, and Geometry & Trigonometry — at real-test timing. Static practice set: the real test is module-adaptive and includes type-the-answer questions; this mock is multiple choice throughout and cannot produce an official 200–800 score."
- **Meta line:** `44 questions · 70 minutes · calculator allowed · no negative marking`
- **Pattern facts (Math):**
  - 44 questions, 70 minutes — 2 modules × 22 questions / 35 minutes each in the real test
  - Calculator allowed on all Math questions (built-in Desmos in Bluebook, or an approved handheld)
  - Formula reference sheet provided on screen throughout the real Math section
  - No negative marking — a wrong answer scores the same as a blank (0); answer every question
  - Domains: Algebra ≈35% · Advanced Math ≈35% · Problem-Solving & Data Analysis ≈15% · Geometry & Trigonometry ≈15%
  - ≈75% multiple choice / ≈25% student-produced response in the real test
  - Section score 200–800 via adaptive equating (not convertible from a static raw score)
- **Credit line (required posture):** "SAT is a trademark of the College Board, which does not endorse this product. All questions are original to Test Arena. Free official practice: Bluebook practice tests and Khan Academy — see RESEARCH_SAT_GLOBAL.md §2 for links."
