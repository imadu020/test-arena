# SAT Math — Independent Key Verification (Blind Second Solver)

Bank: `assets/data/sat-math.json` — 44 questions
Method: bank copied to `/tmp`, `answer` and `explain` fields stripped, all 44 questions solved independently from question text alone. Every computational question was verified with Python (sympy / exact `Fraction` arithmetic): the equation/problem was solved independently and, where feasible, each option was substituted back to confirm exactly one option satisfies the question. Algebraic-equivalence items (Q17, Q18, Q23, Q25, Q30) were checked by symbolic simplification / numeric evaluation (e.g. Q17 at a=2: target 64, only a⁶ matches; Q18: √50 ≈ 7.071, only 5√2 matches). Inequality items (Q2, Q8) were solved with `solve_univariate_inequality` and probed with boundary/interior test values. Explanation fields were then audited line-by-line against the keyed option, and distractors checked for accidental correctness under any reasonable reading.

## Per-question results

| Q# | Topic | My answer (independent) | Bank key | Match? |
|---|---|---|---|---|
| 1 | Algebra | 6 (idx 0) | 6 (idx 0) | ✅ |
| 2 | Algebra | x > 7 (idx 2) | x > 7 (idx 2) | ✅ |
| 3 | Algebra | 7 (idx 0) | 7 (idx 0) | ✅ |
| 4 | Algebra | 2 (idx 3) | 2 (idx 3) | ✅ |
| 5 | Algebra | 10 miles (idx 3) | 10 miles (idx 3) | ✅ |
| 6 | Algebra | 17 (idx 0) | 17 (idx 0) | ✅ |
| 7 | Algebra | 24 (idx 3) | 24 (idx 3) | ✅ |
| 8 | Algebra | x ≥ −4 (idx 2) | x ≥ −4 (idx 2) | ✅ |
| 9 | Algebra | 3 (idx 0) | 3 (idx 0) | ✅ |
| 10 | Algebra | y = 3x − 2 (idx 0) | y = 3x − 2 (idx 0) | ✅ |
| 11 | Algebra | 14 (idx 2) | 14 (idx 2) | ✅ |
| 12 | Algebra | 10 minutes (idx 3) | 10 minutes (idx 3) | ✅ |
| 13 | Algebra | 6 (idx 1) | 6 (idx 1) | ✅ |
| 14 | Algebra | −2/3 (idx 1) | −2/3 (idx 1) | ✅ |
| 15 | Algebra | 19 (idx 2) | 19 (idx 2) | ✅ |
| 16 | Advanced Math | x = 2 and x = 3 (idx 2) | x = 2 and x = 3 (idx 2) | ✅ |
| 17 | Advanced Math | a⁶ (idx 1) | a⁶ (idx 1) | ✅ |
| 18 | Advanced Math | 5√2 (idx 0) | 5√2 (idx 0) | ✅ |
| 19 | Advanced Math | 13 (idx 3) | 13 (idx 3) | ✅ |
| 20 | Advanced Math | (3, 4) (idx 1) | (3, 4) (idx 1) | ✅ |
| 21 | Advanced Math | 1,600 (idx 2) | 1,600 (idx 2) | ✅ |
| 22 | Advanced Math | −7 (idx 1) | −7 (idx 1) | ✅ |
| 23 | Advanced Math | x² − x − 20 (idx 3) | x² − x − 20 (idx 3) | ✅ |
| 24 | Advanced Math | 9 (idx 0) | 9 (idx 0) | ✅ |
| 25 | Advanced Math | −x² + 8x (idx 2) | −x² + 8x (idx 2) | ✅ |
| 26 | Advanced Math | 4 (idx 3) | 4 (idx 3) | ✅ |
| 27 | Advanced Math | 1 (idx 1) | 1 (idx 1) | ✅ |
| 28 | Advanced Math | 2 (idx 2) | 2 (idx 2) | ✅ |
| 29 | Advanced Math | 16 (idx 0) | 16 (idx 0) | ✅ |
| 30 | Advanced Math | x² − 4x + 4 (idx 3) | x² − 4x + 4 (idx 3) | ✅ |
| 31 | Advanced Math | 20 meters (idx 1) | 20 meters (idx 1) | ✅ |
| 32 | Problem-Solving & Data | 70 miles (idx 1) | 70 miles (idx 1) | ✅ |
| 33 | Problem-Solving & Data | $60 (idx 2) | $60 (idx 2) | ✅ |
| 34 | Problem-Solving & Data | 25 meters per second (idx 0) | 25 meters per second (idx 0) | ✅ |
| 35 | Problem-Solving & Data | 0.40 (idx 3) | 0.40 (idx 3) | ✅ |
| 36 | Problem-Solving & Data | 7 (idx 1) | 7 (idx 1) | ✅ |
| 37 | Problem-Solving & Data | 80 (idx 2) | 80 (idx 2) | ✅ |
| 38 | Problem-Solving & Data | 45% to 51% (idx 0) | 45% to 51% (idx 0) | ✅ |
| 39 | Geometry & Trig | 25π (idx 1) | 25π (idx 1) | ✅ |
| 40 | Geometry & Trig | 36π (idx 2) | 36π (idx 2) | ✅ |
| 41 | Geometry & Trig | 30 feet (idx 1) | 30 feet (idx 1) | ✅ |
| 42 | Geometry & Trig | 3/5 (idx 3) | 3/5 (idx 3) | ✅ |
| 43 | Geometry & Trig | (2, −3) (idx 0) | (2, −3) (idx 0) | ✅ |
| 44 | Geometry & Trig | 70° (idx 3) | 70° (idx 3) | ✅ |

Spot-check derivations (all confirmed in Python):
- Q4: (11−3)/(6−2) = 8/4 = 2 exactly.
- Q16: sympy roots of x²−5x+6 are {2, 3}; only that option pair satisfies the equation.
- Q24: 27^(2/3) = 9 exactly (rational arithmetic).
- Q27: discriminant 4²−4·1·4 = 0 and x²+4x+4 = (x+2)² → exactly 1 distinct real solution.
- Q28: x² = x+2 → x ∈ {−1, 2} → 2 intersection points, (2, 4) and (−1, 1).
- Q31: vertex at t = 2, h(2) = −20+40 = 20.
- Q34: 90,000 m / 3,600 s = 25 m/s exactly.
- Q35: (25+15)/100 = 2/5 = 0.40.
- Q41: 20 × (6/4) = 30 exactly.

## Discrepancies

**None.** No mismatches, no ambiguous questions, no question with two defensible options, no question with no defensible option, and no mis-stated problem was found. Full-detail discrepancy sections are therefore not required for any question.

Notes on the closest calls (checked and cleared, not defects):
- Q2: "x > 2" is a weaker statement that is *implied by* the solution set but is not the solution to the inequality (e.g. x = 5 satisfies "x > 2" but not 2x − 5 > 9). Only "x > 7" is equivalent. Not ambiguous under the standard "which is the solution" reading.
- Q8: boundary x = −4 satisfies −3x ≤ 12 (12 ≤ 12), so the non-strict "x ≥ −4" is uniquely correct; "x ≤ −4" fails for interior values such as x = 0.
- Q13: the y-intercept is asked as a value and all options are scalars; 6 is correct (the explanation also states the point (0, 6)).
- Q38: "most plausible range" with ±3 pp margin of error gives 45%–51% uniquely; the ±6 pp distractor (42%–54%) has no reasonable reading that makes it correct.
- Q41: distractors 26.7 and 13.3 are rounded decimals; neither equals the exact similar-triangles result (30), and 13.3 is only the (rounded) inverted-ratio error value — it is not defensibly correct.

## Explanation audit

**All 44 `explain` fields pass.** Each worked solution was re-derived independently and lands on the keyed option with no arithmetic slip in the explanation itself. Verified in detail, including: Q1 (3·6+7=25 ✓ as printed), Q9 (4a+40=52 → a=3; check 36+16=52 ✓), Q11 (check 38 = 38 ✓), Q16 (both root checks give 0 ✓), Q19 (4+8+1=13 ✓), Q27 (discriminant computation 16−16=0 ✓), Q28 (intersection points (2, 4) and (−1, 1) both verified ✓), Q31 (t = −20/(2·−5) = 2; h(2) = 20 ✓), Q34 (90,000 ÷ 3,600 = 25 ✓), Q43 (center (2, −3) and radius 5 both stated correctly ✓). No explanation contradicts, overshoots, or undershoots its key.

## Distractor audit

**All distractors pass.** Each wrong option is a plausible error value (sign slip, inverted ratio, forgotten fee/step, diameter-for-radius, discriminant miscount, etc.) and none is accidentally correct under a reasonable reading. Equivalence items (Q17, Q18, Q23, Q25, Q30) were confirmed symbolically/numerically to have exactly one option equal to the target expression. Inequality distractors (Q2, Q8) are strictly weaker, stronger, or reversed — never equivalent.

## Final verdict

**VERIFIED 44/44**
