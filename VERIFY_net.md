# Independent Key Verification — NET (NUST) Banks

**Verifier role:** Blind second solver. Both banks were copied to `/tmp`, stripped of `answer` and `explain`, and solved from question text alone. Every mathematics/physics numerical was recomputed independently in Python (sympy / exact fractions / finite-difference checks for calculus) and each option set was checked by substitution so that exactly one option satisfies the question. English items were judged on whether the keyed answer is the *only* defensible one, with comprehension keys required to be directly supported by the passage in the question. Physics conceptual keys were checked against standard FSc physics.

- Bank A: `assets/data/net-engineering-mock.json` — 50 questions (Mathematics 25, Physics 15, English 10)
- Bank B: `assets/data/net-past-paper-pattern.json` — 30 questions (Mathematics 15, Physics 9, English 6)

**Result: No mismatches, no ambiguous keys, no explanation errors found in either bank.**

---

## Bank A — NET Engineering & Computing Mock Test (50 Q)

Answer notation: option index (0-based, as in the JSON) + option text. "Your answer" is the blind solve; "Bank key" is the key in the JSON.

| Q# | Your answer | Bank key | Match? |
|---|---|---|---|
| 1 | 1 — 7/2 | 1 — 7/2 | ✅ |
| 2 | 0 — 59 | 0 — 59 | ✅ |
| 3 | 2 — 728 | 2 — 728 | ✅ |
| 4 | 0 — 80 | 0 — 80 | ✅ |
| 5 | 3 — 8 | 3 — 8 | ✅ |
| 6 | 0 — 3/5 | 0 — 3/5 | ✅ |
| 7 | 3 — (√6 + √2)/4 | 3 — (√6 + √2)/4 | ✅ |
| 8 | 2 — 4 | 2 — 4 | ✅ |
| 9 | 3 — −4 | 3 — −4 | ✅ |
| 10 | 3 — 3cos(3x) | 3 — 3cos(3x) | ✅ |
| 11 | 0 — 1 | 0 — 1 | ✅ |
| 12 | 1 — x⁴ − x² + C | 1 — x⁴ − x² + C | ✅ |
| 13 | 2 — 2 | 2 — 2 | ✅ |
| 14 | 3 — 7 | 3 — 7 | ✅ |
| 15 | 1 — 6 | 1 — 6 | ✅ |
| 16 | 3 — 90° | 3 — 90° | ✅ |
| 17 | 0 — 5 | 0 — 5 | ✅ |
| 18 | 0 — (3, −4) | 0 — (3, −4) | ✅ |
| 19 | 3 — 4/5 | 3 — 4/5 | ✅ |
| 20 | 2 — 5 − i | 2 — 5 − i | ✅ |
| 21 | 1 — 5 | 1 — 5 | ✅ |
| 22 | 2 — 8 | 2 — 8 | ✅ |
| 23 | 1 — [2, 5) ∪ (5, ∞) | 1 — [2, 5) ∪ (5, ∞) | ✅ |
| 24 | 2 — 1/x − 1/(x + 1) | 2 — 1/x − 1/(x + 1) | ✅ |
| 25 | 3 — 4 | 3 — 4 | ✅ |
| 26 | 0 — 40 m | 0 — 40 m | ✅ |
| 27 | 2 — 25 m | 2 — 25 m | ✅ |
| 28 | 0 — 5 m/s² | 0 — 5 m/s² | ✅ |
| 29 | 1 — 200 J | 1 — 200 J | ✅ |
| 30 | 0 — 2 m/s | 0 — 2 m/s | ✅ |
| 31 | 2 — 20 m/s² | 2 — 20 m/s² | ✅ |
| 32 | 1 — 20 m/s | 1 — 20 m/s | ✅ |
| 33 | 1 — Higher in pitch | 1 — Higher in pitch | ✅ |
| 34 | 3 — 2 Ω | 3 — 2 Ω | ✅ |
| 35 | 2 — 36 W | 2 — 36 W | ✅ |
| 36 | 1 — 1.33 µF | 1 — 1.33 µF | ✅ |
| 37 | 0 — 8.0 × 10⁻¹⁴ N | 0 — 8.0 × 10⁻¹⁴ N | ✅ |
| 38 | 1 — 4.0 × 10⁻¹⁹ J | 1 — 4.0 × 10⁻¹⁹ J | ✅ |
| 39 | 2 — −3.4 eV | 2 — −3.4 eV | ✅ |
| 40 | 3 — 4g | 3 — 4g | ✅ |
| 41 | 0 — careful in spending | 0 — careful in spending | ✅ |
| 42 | 0 — frank and honest | 0 — frank and honest | ✅ |
| 43 | 1 — Neither … has submitted his homework. | 1 — Neither … has submitted his homework. | ✅ |
| 44 | 1 — running | 1 — running | ✅ |
| 45 | 3 — was | 3 — was | ✅ |
| 46 | 3 — how farmers responded to repeated drought | 3 — how farmers responded to repeated drought | ✅ |
| 47 | 0 — students welcomed the chance to study longer at the library | 0 — students welcomed the chance to study longer at the library | ✅ |
| 48 | 1 — open to more than one interpretation | 1 — open to more than one interpretation | ✅ |
| 49 | 2 — he was caught in a heavy shower | 2 — he was caught in a heavy shower | ✅ |
| 50 | 3 — opaque | 3 — opaque | ✅ |

### Independent recomputation notes (Bank A)

- **Q1:** −b/a = 7/2; roots 3 and 1/2 confirm. **Q2:** 3 + 14·4 = 59. **Q3:** direct sum 2+6+18+54+162+486 = 728 (sympy/formula agree). **Q4:** sympy expansion of (2x+1)⁵ gives x³ coefficient 80. **Q5:** 5 + 3 = 8. **Q6:** 3-4-5 triangle → sin = 3/5. **Q7:** (√6+√2)/4 = 0.96593 = sin 75° numerically. **Q8:** sympy limit = 4. **Q9:** f′(x)=3x²−8x, f′(2)=−4; finite-difference −3.999999 confirms. **Q10:** sympy derivative 3cos(3x); finite-difference confirms. **Q11:** ∫₀¹3x²dx = 1. **Q12:** differentiating x⁴−x²+C returns 4x³−2x; the other options differentiate to different integrands. **Q13:** 12−10 = 2. **Q14:** (A²)₁₁ = 1·1+2·3 = 7 (full matrix product checked). **Q15:** 3·4·cos60° = 6. **Q16:** dot = 0 → 90°. **Q17:** centre (3,−2), r² = 9+4+12 = 25 → r = 5. **Q18:** vertex x=3, y=−4. **Q19:** √(1−9/25) = 4/5. **Q20:** sympy: (3+2i)(1−i) = 5−i. **Q21:** √25 = 5. **Q22:** g(1)=3, f(3)=8. **Q23:** x≥2 from the root, x≠5 from the denominator (radical read in its standard scope, over x−2 only, as the explanation states). **Q24:** 1/x − 1/(x+1) simplifies identically to 1/[x(x+1)] (sympy difference = 0); option 0 gives (2x+1)/[x(x+1)], option 1 is its negative. **Q25:** cos x = ±1/√2 at π/4, 3π/4, 5π/4, 7π/4 — exactly 4 solutions, each verified cos²x = 1/2.
- **Physics Q26–40:** R = 400·1/10 = 40 m; s = ½·2·25 = 25 m; a = 20/4 = 5; W = 400·cos60° = 200 J; v = 12/6 = 2 m/s; a_c = 100/5 = 20; v = 50·0.4 = 20 m/s; parallel R = 2 Ω; P = 144/4 = 36 W; series C = 8/6 ≈ 1.33 µF; F = qvB = 8.0×10⁻¹⁴ N; E = hf = 3.98×10⁻¹⁹ ≈ 4.0×10⁻¹⁹ J; E₂ = −13.6/4 = −3.4 eV; g ∝ 1/R² → ×4. All match exactly one option.
- **Q33 (Doppler, conceptual):** Approaching source → observed frequency/pitch higher. Standard FSc; no contestable convention.
- **English Q41–50:** Each key is the only defensible option. Notes on the two closest calls: Q43 — option 3 ("has submitted their homeworks") fails independently on the uncountable "homeworks," so the key is unique regardless of the his/their style question. Q50 — "opaque" is the canonical antonym of transparent in its physical sense and the standard NET/SAT-pattern key; "obvious" is a synonym in the figurative sense, not an antonym, so no second defensible answer. Q46/Q47 comprehension keys are directly supported by the passages (responses to failed rains; desks filling once hours were extended); all distractors are unsupported by the text.

### Discrepancies (Bank A)

None. No mismatches, no ambiguities, no keys resting on a contestable convention.

### Explanation audit (Bank A)

All 50 explanations were checked line by line: every derivation lands on the keyed option, with no arithmetic slips and no false claims. Spot-verified in full: Q1 (root check 3 + 1/2 = 7/2 ✓), Q3 (formula and term-by-term sum both 728 ✓), Q7 (angle-sum expansion correct, ≈0.966 ✓), Q24 (cover-up values A=1, B=−1 correct ✓), Q25 (all four angles listed correctly ✓), Q36 (series formula applied correctly ✓), Q38 (3.98×10⁻¹⁹ correctly rounded to 4.0×10⁻¹⁹ ✓).

**VERIFIED 50/50**

---

## Bank B — NET Past-Paper Pattern Set (30 Q)

| Q# | Your answer | Bank key | Match? |
|---|---|---|---|
| 1 | 0 — Two equal real roots | 0 — Two equal real roots | ✅ |
| 2 | 2 — 1 < x < 5 | 2 — 1 < x < 5 | ✅ |
| 3 | 1 — 13.5 | 1 — 13.5 | ✅ |
| 4 | 0 — 3 | 0 — 3 | ✅ |
| 5 | 1 — √3/2 | 1 — √3/2 | ✅ |
| 6 | 2 — 45° | 2 — 45° | ✅ |
| 7 | 1 — 5 | 1 — 5 | ✅ |
| 8 | 2 — eˣ(x + 1) | 2 — eˣ(x + 1) | ✅ |
| 9 | 3 — 4 | 3 — 4 | ✅ |
| 10 | 0 — 7/3 | 0 — 7/3 | ✅ |
| 11 | 2 — 1 | 2 — 1 | ✅ |
| 12 | 1 — 24 | 1 — 24 | ✅ |
| 13 | 3 — (3/5)i + (4/5)j | 3 — (3/5)i + (4/5)j | ✅ |
| 14 | 2 — 8 | 2 — 8 | ✅ |
| 15 | 3 — −1 | 3 — −1 | ✅ |
| 16 | 0 — 30 m/s | 0 — 30 m/s | ✅ |
| 17 | 1 — 5 N·s | 1 — 5 N·s | ✅ |
| 18 | 2 — 100 J | 2 — 100 J | ✅ |
| 19 | 3 — 10 N·m | 3 — 10 N·m | ✅ |
| 20 | 0 — 2 A | 0 — 2 A | ✅ |
| 21 | 2 — 24 Ω | 2 — 24 Ω | ✅ |
| 22 | 1 — 5000 N/C | 1 — 5000 N/C | ✅ |
| 23 | 2 — 4 A | 2 — 4 A | ✅ |
| 24 | 0 — produces no changing magnetic flux in the core | 0 — produces no changing magnetic flux in the core | ✅ |
| 25 | 0 — hardworking and careful | 0 — hardworking and careful | ✅ |
| 26 | 1 — The number … is increasing every year. | 1 — The number … is increasing every year. | ✅ |
| 27 | 1 — She is smarter than her sister. | 1 — She is smarter than her sister. | ✅ |
| 28 | 3 — the streets felt cooler and more people walked | 3 — the streets felt cooler and more people walked | ✅ |
| 29 | 3 — unwilling | 3 — unwilling | ✅ |
| 30 | 3 — begin | 3 — begin | ✅ |

### Independent recomputation notes (Bank B)

- **Q1:** discriminant 16−16 = 0, and x²−4x+4 = (x−2)² → two equal real roots. **Q2:** −2 < x−3 < 2 → 1 < x < 5 (option 1, −1 < x < 5, is the classic slip and is wrong). **Q3:** 9/(1−1/3) = 13.5. **Q4:** (17−5)/4 = 3. **Q5:** cos²15°−sin²15° = cos30° = √3/2 (numeric check 0.86603 both ways). **Q6:** tan(A+B) = (5/6)/(5/6) = 1; A+B ∈ (0°,180°) for two acute angles, so A+B = 45° uniquely (the other tan⁻¹ branch, 225°, is outside the range). **Q7:** sympy limit sin(5x)/x → 5. **Q8:** product rule → eˣ(x+1); finite-difference at x=1 agrees (5.43656…). **Q9:** vertex x=3, f(3)=4, downward parabola → maximum 4 (option 2, "3," is the x-coordinate, correctly not keyed). **Q10:** 8/3−1/3 = 7/3. **Q11:** [−cos x]₀^{π/2} = 1. **Q12:** 2A = diag(4,6), det = 24; cross-check k²·det A = 4·6 = 24. **Q13:** |3i+4j| = 5 → (3/5)i+(4/5)j (option 2 swaps the components and is wrong). **Q14:** a=4 → transverse axis 2a = 8. **Q15:** 2026 mod 4 = 2 → i²⁰²⁶ = i² = −1 (sympy confirms).
- **Physics Q16–23:** v = 10·3 = 30 m/s; impulse = 10·0.5 = 5 N·s; KE = ½·2·100 = 100 J; τ = 20·0.5 = 10 N·m; I = 12/(5+1) = 2 A; R ∝ L/A → factor 2/(1/2) = 4 → 24 Ω; E = 100/0.02 = 5000 N/C; parallel pair → R_eq = 2 Ω, I = 8/2 = 4 A. All match exactly one option.
- **Q24 (transformer, conceptual):** Steady DC → constant core flux → no induced secondary EMF (after switch-on transient). This is the standard FSc statement; the keyed option is the only physically correct one and the explanation states the transient caveat correctly.
- **English Q25–30:** Each key is the only defensible option. Q28's key restates two effects stated verbatim in the passage ("felt noticeably cooler"; "more customers were willing to walk"); all distractors contradict or add to the passage. Q26: subject "the number" is singular → "is." Q27: "smarter" alone is the correct comparative.

### Discrepancies (Bank B)

None. No mismatches, no ambiguities, no keys resting on a contestable convention.

### Explanation audit (Bank B)

All 30 explanations were checked line by line: every derivation lands on the keyed option, with no arithmetic slips and no false claims. Spot-verified in full: Q6 (the range argument 0°–180° correctly excludes the 225° branch ✓), Q12 (both the direct determinant and the k² det A cross-check are stated correctly ✓), Q23 (both the per-branch current sum and the equivalent-resistance route give 4 A ✓), Q24 (correctly notes the switch-on moment ✓).

**VERIFIED 30/30**

---

## Final verdict

- Bank A (`net-engineering-mock.json`): **VERIFIED 50/50**
- Bank B (`net-past-paper-pattern.json`): **VERIFIED 30/30**
- Combined: **VERIFIED 80/80** — no fixes required. No bank JSONs were edited; this report only.
