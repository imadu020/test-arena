# Independent Key Verification — FAST-NUCES Banks (Blind Second Solver)

Verified: 8 Dec 2026 · Verifier: independent second solver (keys/explanations stripped before solving)
Banks: `assets/data/fast-nuces-mock.json` (50 Q) · `assets/data/fast-past-paper-pattern.json` (30 Q)

## Method

1. Both banks were copied to `/tmp`, with `answer` and `explain` stripped from every question, and all 80 questions were solved from the question text alone.
2. Every numerical/calculus item was recomputed independently in Python (sympy symbolic differentiation, limits and definite integrals; exact `fractions.Fraction` arithmetic for percentages, ratios, interest, series and work-rates; `sympy.Matrix.det()` for both determinants; Python complex arithmetic for the complex-number items). Computed values were substituted back against the option sets — in each case exactly one option equals the computed value, and every question has 4 unique options with a valid answer index.
3. Both arrangement/ordering puzzles were brute-forced over **all 120 permutations** of their five elements (details below).
4. Every `explain` field was then re-read against the independently derived working (audit below).
5. English items were checked for a single defensible answer under the governing grammar/vocabulary rule.

## Bank 1 — FAST-NUCES Admission Test Mock (Computing), 50 questions

| Q# | My answer (blind) | Bank key | Match? |
|---|---|---|---|
| 1 | 4e | 4e | ✅ |
| 2 | 4 | 4 | ✅ |
| 3 | 2 | 2 | ✅ |
| 4 | 1 | 1 | ✅ |
| 5 | 10 | 10 | ✅ |
| 6 | 5 | 5 | ✅ |
| 7 | 2i | 2i | ✅ |
| 8 | 3/4 | 3/4 | ✅ |
| 9 | 1 | 1 | ✅ |
| 10 | 5 | 5 | ✅ |
| 11 | (2, 0) | (2, 0) | ✅ |
| 12 | 4/5 | 4/5 | ✅ |
| 13 | 11 | 11 | ✅ |
| 14 | 2x + 1 | 2x + 1 | ✅ |
| 15 | 820 | 820 | ✅ |
| 16 | 3/2 | 3/2 | ✅ |
| 17 | 20 | 20 | ✅ |
| 18 | 56 | 56 | ✅ |
| 19 | 2 | 2 | ✅ |
| 20 | x = −1 | x = −1 | ✅ |
| 21 | ln 2 | ln 2 | ✅ |
| 22 | 3 | 3 | ✅ |
| 23 | 2 × 4 | 2 × 4 | ✅ |
| 24 | 2 | 2 | ✅ |
| 25 | 12 | 12 | ✅ |
| 26 | 36 | 36 | ✅ |
| 27 | Rs 360 | Rs 360 | ✅ |
| 28 | 26 | 26 | ✅ |
| 29 | 15% | 15% | ✅ |
| 30 | 6 | 6 | ✅ |
| 31 | Rs 600 | Rs 600 | ✅ |
| 32 | 35 cm² | 35 cm² | ✅ |
| 33 | Rs 1,200 | Rs 1,200 | ✅ |
| 34 | 36 | 36 | ✅ |
| 35 | 4 days | 4 days | ✅ |
| 36 | 95 | 95 | ✅ |
| 37 | 13 | 13 | ✅ |
| 38 | U | U | ✅ |
| 39 | 190 | 190 | ✅ |
| 40 | 4157 | 4157 | ✅ |
| 41 | Maternal uncle | Maternal uncle | ✅ |
| 42 | 3 km | 3 km | ✅ |
| 43 | B | B | ✅ |
| 44 | S | S | ✅ |
| 45 | Some graduates are engineers | Some graduates are engineers | ✅ |
| 46 | Frank | Frank | ✅ |
| 47 | Abundant | Abundant | ✅ |
| 48 | has | has | ✅ |
| 49 | since | since | ✅ |
| 50 | She is smarter than her sister. | She is smarter than her sister. | ✅ |

**Discrepancies: none.** All 50 blind solutions agree with the bank keys.

Puzzle brute force — Q43 (seating): enumerating all 120 permutations of A–E and applying the clues literally (C in seat 3; A at an end; B immediately next to A; D right of C; E in seat 5) yields **exactly one** arrangement — (A, B, C, D, E) — so seat 2 is B, as keyed. Q44's ordering chain R > P > Q > S is likewise forced, giving S as shortest, as keyed.

## Bank 2 — FAST-NUCES Past-Paper Pattern Set (Computing), 30 questions

| Q# | My answer (blind) | Bank key | Match? |
|---|---|---|---|
| 1 | 2x sin x + x² cos x | 2x sin x + x² cos x | ✅ |
| 2 | 3 | 3 | ✅ |
| 3 | 4 | 4 | ✅ |
| 4 | tan x + C | tan x + C | ✅ |
| 5 | 1 | 1 | ✅ |
| 6 | 13 | 13 | ✅ |
| 7 | −12/13 | −12/13 | ✅ |
| 8 | 8 | 8 | ✅ |
| 9 | (−4, 3) | (−4, 3) | ✅ |
| 10 | 8 | 8 | ✅ |
| 11 | 41 | 41 | ✅ |
| 12 | 242 | 242 | ✅ |
| 13 | 120 | 120 | ✅ |
| 14 | 3e^(3x) | 3e^(3x) | ✅ |
| 15 | 4 | 4 | ✅ |
| 16 | 105 | 105 | ✅ |
| 17 | 5.5 | 5.5 | ✅ |
| 18 | 8 | 8 | ✅ |
| 19 | 10% | 10% | ✅ |
| 20 | 48 cm | 48 cm | ✅ |
| 21 | 20 years | 20 years | ✅ |
| 22 | 2160 | 2160 | ✅ |
| 23 | R | R | ✅ |
| 24 | 100 | 100 | ✅ |
| 25 | Bricks | Bricks | ✅ |
| 26 | Q | Q | ✅ |
| 27 | EPH | EPH | ✅ |
| 28 | Unwilling | Unwilling | ✅ |
| 29 | has | has | ✅ |
| 30 | at | at | ✅ |

**Discrepancies: none.** All 30 blind solutions agree with the bank keys.

Puzzle brute force — Q26 (ranking): enumerating all 120 permutations of P–T and applying the clues literally (R 3rd; S 5th; T immediately above S, i.e. 4th; P above Q) yields **exactly one** arrangement — (P, Q, R, T, S) — so 2nd place is Q, as keyed. (Worth stating explicitly because the intuitive first guess is P: P takes 1st, not 2nd.)

## Explanation audit

All 80 explanations were checked line by line against the independent working. **Every explanation lands on its keyed option with correct arithmetic and no false claims.** Spot-verified in full: both determinant expansions (Mock Q5: 12 − 2 = 10; Pattern Q5 first-row expansion −24 + 40 − 15 = 1), the circle completions (Mock Q10: 12 + 9 + 4 = 25, r = 5; Pattern Q9 centre (−4, 3)), the local-maximum second-derivative test (Mock Q20: f″(−1) = −6 < 0), the age equation with back-substitution (Pattern Q21: 60 = 2 × 30 ✓), the GP sum by both term-addition and formula (Pattern Q12: 242 both ways), and every distractor-origin claim (e.g. Mock Q18's "336 = permutation count", Pattern Q19's "11.1% uses the selling price", Mock Q25's "32 ignores the negative sign") — each distractor claim was recomputed and is true.

Three cosmetic notes only — none is an error, none changes any key, no fix required:

1. **Pattern Q15** writes the vertex as "x = −b/2a = 6/2 = 3", suppressing the two minus signs (−6/−2). The value is correct; the shorthand could momentarily puzzle a student who substitutes a = −1 literally.
2. **Pattern Q12**'s formula line "2 × 242/2 = 242" is loosely grouped typography for 2(3⁵ − 1)/(3 − 1); the arithmetic is correct.
3. **Mock Q45**'s "converts validly" is conversion by limitation (all E are G → some G are E), which holds under the existential-import convention standard in admission-test syllogisms; the keyed conclusion is the only one of the four that follows, and the explanation correctly rules out the teacher conclusions.

## English audit

All 8 English items (Mock Q46–Q50, Pattern Q28–Q30) have exactly one defensible answer: CANDID = Frank; SCARCE ↔ Abundant; RELUCTANT = Unwilling; singular "Neither … has"; "since" + point in time; the sole non-double-comparative sentence; "good at". Pattern Q29 ("The committee ___ submitted its report" → "has") is the only item where a variant exists in the wild — plural "have" is possible in British usage when a committee acts as individuals — but the sentence's own "its report" forces the single-unit reading, the explanation says exactly this, and "has" is the only defensible key in context. Not a defect.

## Final verdicts

**fast-nuces-mock: VERIFIED 50/50**
**fast-past-paper-pattern: VERIFIED 30/30**

No fixes required in either bank. No bank JSON was edited by this verification.
