# FAST-NUCES Banks — Authoring Record

Authored 8 Dec 2026 from the verified official pattern in `RESEARCH_NET_FAST.md` (official source: https://nu.edu.pk/admissions/testpattern). All questions are original to Test Arena. FAST publishes **no sample paper and no past papers** — both banks model the widely reported past-paper style and are honestly labelled as original in their intros; neither bank states the prep-consensus ~120 MCQs / ~120 min as official anywhere.

## Banks written

| File | Title | Questions | Minutes | Negative |
|---|---|---|---|---|
| `assets/data/fast-nuces-mock.json` | FAST-NUCES Admission Test Mock (Computing) | 50 | 50 | 0 |
| `assets/data/fast-past-paper-pattern.json` | FAST-NUCES Past-Paper Pattern Set (Computing) | 30 | 30 | 0 |

Both intros carry the required disclosure verbatim in substance: *"the real FAST test deducts marks for wrong answers (the amount is not published by FAST), so this mock does not deduct — treat your score as an upper bound."* Both also state the honest scale (scaled practice set / original reconstruction, not the full test, not a reproduced paper).

## Section counts (mirror the official weights 50 / 20 / 20 / 10)

| Section | Mock (50) | Pattern set (30) |
|---|---|---|
| Advanced Mathematics | 25 | 15 |
| Basic Mathematics | 10 | 6 |
| Analytical Skills & IQ | 10 | 6 |
| English | 5 | 3 |

Pattern-set topic mix: calculus + algebra dominant in Advanced Mathematics, per the reported past-paper distribution. No physics/chemistry/CS section anywhere — the FAST Computing paper is 70% mathematics. No question text is duplicated between the two banks (asserted programmatically).

**Answer-position spread** (correct key by option slot): Mock — A 13 / B 13 / C 12 / D 12. Pattern set — A 8 / B 8 / C 7 / D 7.

## Verification methods (every key independently recomputed before writing)

- **Calculus & algebra (sympy):** all derivatives, limits and definite integrals recomputed symbolically (product/chain rules, sin(3x)/x limit, ∫x³, ∫(3x²+2x), ∫sin x, ∫1/x = ln 2, limit at ∞); local-maximum question verified via f′ roots and f″ sign.
- **Matrices & complex numbers:** determinants recomputed with sympy `Matrix.det()` (2×2 = 10; 3×3 = 1); complex arithmetic checked in Python complex arithmetic ((1+i)² = 2i; (2+3i)(2−3i) = 13; |3+4i| = 5).
- **Combinatorics / series / arithmetic (exact rational arithmetic):** binomial coefficients and combinations via `sympy.binomial` (C(6,3) = 20, C(8,3) = 56, P(6,3) = 120); AP/GP sums, percentages, ratios, averages, profit/loss %, simple interest, LCM, work-rate and the age equation all recomputed with `fractions.Fraction` / integer arithmetic and asserted equal to the keyed option.
- **Trigonometry & conics:** values recomputed with sympy (cos π/3 + sin π/6 = 1; tan π/4 + cot π/4 = 2; sec²(π/4) = 2); circle radius/centre by completing the square in the script; ellipse eccentricity and hyperbola axis from a²/b² arithmetic asserted in code.
- **Logic puzzles (brute force):** both arrangement puzzles were enumerated over all 120 permutations of the five people in Python; the script asserts **exactly one** arrangement satisfies all clues before the bank is written. Series/coding items verified by recomputing the rule (letter positions, shift cipher, Fibonacci, multiplier patterns).
- **English:** keys checked against the governing rule stated in each explanation (singular 'neither', 'since' for a point in time, 'good at', double-comparative error, collective-noun agreement with 'its').
- **Schema validation:** a validator re-checked both files after writing — exact key set per bank and per question, exactly 4 unique options per question, answer index in 0–3, topic ∈ the four official section names, section counts as tabled above, minutes/negative as specified, disclosure present in both intros, and zero cross-bank duplicate question texts. Both files were also re-parsed from disk with a fresh `json.load` check.

## Drafting defects caught and fixed (3)

1. **B1 Advanced #13 (composite function):** the first-draft explanation attached distractor 19 to the wrong-order composition g(f(2)), which actually equals 49. Removed the unverified distractor-origin claim; the explanation now shows only the verified working (g(2) = 4 → f(4) = 11).
2. **B1 Analytical seating puzzle:** brute-force enumeration found **two** arrangements satisfying the first-draft clues (D and E could swap in seats 4–5). Seat 2 was B in both, but the explanation overclaimed a forced arrangement. Added the clue "E sits at the right-hand end of the row" — enumeration now yields exactly one arrangement — and rewrote the explanation to match.
3. **Verification harness (not a question defect):** two percentage checks (Bank 1 profit %, Bank 2 loss %) initially compared a computed number against key text including the "%" sign and failed the run. Fixed to compare numerically; both question keys were correct as drafted.

## Proposed catalogue metadata (for the wiring pass — not yet wired)

### New exam category: `fast`

- **Category slug / label:** `fast` — "FAST-NUCES Admission Test"
- **Conducting body:** National University of Computer and Emerging Sciences (FAST-NUCES / FAST-NU), Pakistan
- **Programmes covered by these banks:** BS Computer Science, BS Software Engineering, BS Artificial Intelligence, BS Data Science, BS Cyber Security (the same official paper also serves FAST Engineering programmes)
- **Official pattern (weights, from nu.edu.pk/admissions/testpattern):** Advanced Mathematics 50% · Basic Mathematics 20% · Analytical Skills & IQ 20% · English 10% — 70% mathematics, no Physics/Chemistry section
- **Negative marking:** Yes — the real test deducts marks for wrong answers; **the amount is not published by FAST** (state it exactly this way; do not print −0.25 as official)
- **Calculators:** Not allowed in the real test
- **Official sample paper:** None published by FAST — these banks are original Test Arena questions in the reported past-paper style
- **Total questions / duration:** Not officially published (prep consensus ~120 MCQs / ~120 min — if shown at all, label as reported, never official)
- **Country category:** Pakistan · University Entry Tests

### Per-mock catalogue lines (existing card format)

**FAST-NUCES Admission Test Mock (Computing)** — slug `fast-nuces-mock`
- Blurb: "50 original MCQs in FAST-NUCES' official weight pattern for Computing programmes — half the paper is FSc advanced mathematics, with basic maths, analytical IQ and English, and no calculators, just like the real test."
- Meta line: "50 questions · 50 minutes · no negative marking in this mock (the real FAST test deducts — amount unpublished) — start →"

**FAST-NUCES Past-Paper Pattern Set (Computing)** — slug `fast-past-paper-pattern`
- Blurb: "30 original MCQs modelled on the style of past FAST-NUCES papers — calculus and algebra dominate, in the official 50/20/20/10 section weights. FAST never publishes its papers, so this is an honest reconstruction of the pattern, not a leaked paper."
- Meta line: "30 questions · 30 minutes · no negative marking in this mock (the real FAST test deducts — amount unpublished) — start →"
