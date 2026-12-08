# VERIFY_act-math-science.md — Blind verification of ACT Math + ACT Science banks

**Verifier:** independent blind pass (house method), 8 Dec 2026.
**Banks:** `assets/data/act-math.json` (40 Q), `assets/data/act-science.json` (35 Q).
**Method:** both banks were stripped to question + options only by script (answer /
explain / topic fields removed to `/tmp/*-blind.json`) before any solving. Every Math
item was recomputed in Python (sympy / fractions / enumeration — no mental arithmetic).
Every Science item was answered only from the data and text printed in its own passage,
with the deciding datum recorded. Blind answers were frozen to a file **before** the
bank keys were loaded for comparison. `ACT_AUTHOR.md` was read only **after** the
comparison. No bank JSON was edited; nothing was committed.

## Verdict summary

| Bank | Keys confirmed | Hard defects | Soft notes |
|---|---|---|---|
| ACT Math (40) | **40 / 40** | **0** | 0 |
| ACT Science (35) | **35 / 35** (all keys match the blind solve) | **1** — Q5 has two defensible answers | 1 — Q24 |

No wrong keys, no missing-answer items, no unit or rounding slips were found in either
bank. Every explanation in both banks was also read after the comparison and checked
against the recomputation: all 75 explanations are arithmetically/factually correct
(the one Science Q5 explanation is correct about the descending ranking but does not
address the defect below).

---

## ACT Math — 40/40 keys confirmed, 0 defects

All 40 items recomputed independently in Python; the recomputed value equals the
keyed option in every case, and in each case exactly one option equals the recomputed
value (distractors were checked, none is accidentally also-correct). Notable hostile
checks that passed: Q8 strict inequality (x = 5 gives 19, **not** < 19, so greatest
integer is 4, not 5); Q11 polynomial remainders of x² − 9 on the three non-keyed
options are 72, 72, −12 (none zero, so x − 3 is the only factor); Q29 median of an
even-count list = (7 + 10)/2 = 8.5, not the mode 7; Q31 dice enumerated over all 36
outcomes (6 sum to 7 → 1/6).

| # | Recomputed value | Keyed option | ✓ |
|---|---|---|---|
| 1 | \|−7\| + 3² = 7 + 9 = 16 | 16 | ✓ |
| 2 | 2.4 × 3 = 7.2; 10^(5−2) = 10³ → 7.2 × 10³ (= 7200) | 7.2 × 10³ | ✓ |
| 3 | √50 = √(25·2) = 5√2 (check (5√2)² = 50) | 5√2 | ✓ |
| 4 | 23 mod 4 = 3 → i²³ = i³ = −i (sympy `I**23 = -I`) | −i | ✓ |
| 5 | 3x = 15 → x = 5 (sympy solve) | 5 | ✓ |
| 6 | Adding equations: 2x = 14 → x = 7 (y = 3) | 7 | ✓ |
| 7 | (x + 3)(x − 5) = x² − 2x − 15 → coefficient −2 | −2 | ✓ |
| 8 | 3x < 15 → x < 5 → greatest integer 4 | 4 | ✓ |
| 9 | (11 − 3)/(6 − 2) = 8/4 = 2 | 2 | ✓ |
| 10 | −3(2) + 4 = −2 | −2 | ✓ |
| 11 | x² − 9 = (x − 3)(x + 3) | x − 3 | ✓ |
| 12 | 64 / 0.80 = 80 | $80 | ✓ |
| 13 | 2(9) − 3(3) + 1 = 10 | 10 | ✓ |
| 14 | \|−2 − 4\| = 6 | 6 | ✓ |
| 15 | Denominator zero at x = 5 | 5 | ✓ |
| 16 | 3a = 15 → a = 5 | 5 | ✓ |
| 17 | g(f(2)) = g(3) = 9 | 9 | ✓ |
| 18 | −b/2a = 6/2 = 3 | 3 | ✓ |
| 19 | 100 × 2³ = 800 | 800 | ✓ |
| 20 | 4 + 9 × 5 = 49 | 49 | ✓ |
| 21 | 180 − 35 − 65 = 80° | 80° | ✓ |
| 22 | 2π(6) = 12π | 12π | ✓ |
| 23 | √(8² + 6²) = √100 = 10 | 10 | ✓ |
| 24 | h = 12 × (2/3) = 8 m | 8 meters | ✓ |
| 25 | ½(6 + 10)(4) = 32 | 32 | ✓ |
| 26 | Negative reciprocal of 2 = −1/2 | −1/2 | ✓ |
| 27 | ((−2 + 6)/2, (4 − 2)/2) = (2, 1) | (2, 1) | ✓ |
| 28 | 45 / 5 = 9 | 9 | ✓ |
| 29 | (7 + 10)/2 = 8.5 | 8.5 | ✓ |
| 30 | 3 / (3 + 5 + 2) = 3/10 | 3/10 | ✓ |
| 31 | 6 of 36 outcomes sum to 7 → 1/6 (enumerated) | 1/6 | ✓ |
| 32 | 60 / 240 = 25% | 25% | ✓ |
| 33 | 2 × 30 / 12 = 5 cups | 5 cups | ✓ |
| 34 | 150 / 2.5 = 60 km/h | 60 | ✓ |
| 35 | 500 × 0.04 × 3 = $60 | $60 | ✓ |
| 36 | 12,000 / 80,000 = 15% | 15% | ✓ |
| 37 | 3.2 × 25 = 80 miles | 80 miles | ✓ |
| 38 | 3 × 18 × 1.08 = $58.32 | $58.32 | ✓ |
| 39 | 450 / (240/8) = 450/30 = 15 min | 15 | ✓ |
| 40 | 8 × 3.5 = 28 liters | 28 liters | ✓ |

Key balance in the shipped file: 10/10/10/10 across positions 0–3 (matches
ACT_AUTHOR.md). Topics: Number & Quantity 4, Algebra 8, Functions 8, Geometry 7,
Statistics & Probability 5, Integrating Essential Skills 8 (matches ACT_AUTHOR.md).

---

## ACT Science — 35/35 keys match the blind solve, 1 defect

### DEFECT — Q5 (seedlings passage): two defensible answers

- **Stem:** "A classmate claims that, in Table 1, the ranking of the light colors by
  average height is the same as their ranking by average number of leaves. Is this
  claim supported by the data?"
- **Keyed answer (index 1):** "Yes; both rankings are white, red, blue, green, in
  that order."
- **Also-defensible option (index 3):** "Yes; both rankings are green, blue, red,
  white, in that order."
- **Recomputed data:** heights — white 18.2 > red 15.6 > blue 12.4 > green 7.9 cm;
  leaves — white 14 > red 12 > blue 11 > green 6. The two orderings are identical in
  **both** directions: descending gives white, red, blue, green (the key), ascending
  gives green, blue, red, white (option 3). Option 3 is therefore also a literally
  true statement — the item never specifies that "ranking" must run largest-first,
  so a candidate cannot rule option 3 false from anything printed in the item.
  The two "No" options are genuinely false (green is last, not second, in leaves;
  blue is third, not second, in height), so the defect is exactly the mirrored
  "Yes" pair.
- **Severity:** item-level ambiguity, not a wrong key — the keyed answer is the
  conventional (descending) ranking and is correct; but the item does not have the
  "exactly one defensible answer" property the author claims. Suggested fix (for
  the author, not applied here): replace option 3 with a reversed order that is
  wrong in one ranking only, e.g. "Yes; both rankings are green, red, blue, white."

### SOFT NOTE — Q24 (catalase): key is best-supported, not strictly entailed

- **Item:** activity at pH 5 **and** 50 °C, keyed "less than 7 mL/min."
- Study 1 gives pH 5 at 37 °C = 8 mL/min; Study 2 gives 50 °C at pH 7 = 7 mL/min.
  No combined pH 5 / 50 °C cell was measured, so the key rests on the (reasonable,
  ACT-style) assumption that two off-optimum conditions compound rather than
  interact antagonistically. The stem says "most likely," the other three options
  (> 15, exactly 15, exactly 8) are each clearly worse, and the key is the unique
  best answer — so this is **not** counted as a defect, only noted against the
  author's blanket claim that every science answer is "derivable solely from the
  data printed in its passage": Q24 additionally needs the compounding assumption.

### Clean items — deciding datum per item (34 items; Q5 key also correct, defect is the extra defensible option)

| # | Deciding datum in the passage | Keyed answer | ✓ |
|---|---|---|---|
| 1 | Heights: white 18.2 is the max of 18.2/15.6/12.4/7.9 | white light | ✓ |
| 2 | 18.2 − 7.9 = 10.3 cm | 10.3 cm | ✓ |
| 3 | Passage: all groups got "12 hours of light per day" (also same soil/water/wattage) | hours of light per day | ✓ |
| 4 | 88% × 50 seeds = 44 | 44 | ✓ |
| 5 | Height order = leaf order (see defect above) | Yes; white, red, blue, green | ✓ key, +1 defensible |
| 6 | Concern is a heat confound → measure/equalize temperature is the only option that removes it | measure temperature, equalize heat | ✓ |
| 7 | KNO3 column, 40 °C row = 64 | 64 g per 100 g water | ✓ |
| 8 | Sucrose 179 → 204 → 238 → 287 → 360: rises at every step | increases at every step | ✓ |
| 9 | 110 (60 °C) − 32 (20 °C) = 78 | 78 g per 100 g water | ✓ |
| 10 | 360 − 169 = 191 at 80 °C | 191 g | ✓ |
| 11 | KNO3 ratios 32/13 ≈ 2.46, 64/32 = 2.00, 110/64 ≈ 1.72, 169/110 ≈ 1.54 — not "exactly doubles"; keyed text's two cited cases both check (13×2 = 26 < 32; 64×2 = 128 > 110) and increments are 19/32/46/59 | No; more than doubles 0→20 °C, less than doubles 40→60 °C | ✓ |
| 12 | Same increments 19 < 32 < 46 < 59 | grows larger at each step | ✓ |
| 13 | Table 1: 0.50 m ↔ 1.42 s | 1.42 s | ✓ |
| 14 | Periods 1.00 → 1.42 → 2.01 → 2.46 with length | increased | ✓ |
| 15 | Study 2 text: length "fixed at 1.00 m", "release angle was the same" | string length and release angle | ✓ |
| 16 | Mass ×8 (0.10→0.80 kg) but periods 2.00/2.01/1.99/2.02 s — no trend; the "Yes" option cherry-picks endpoints | No; stayed at about 2.00 s | ✓ |
| 17 | 2.01 / 1.00 ≈ 2 when length ×4 | 2 | ✓ |
| 18 | Averaging repeated timings is the standard random-error control; other options contradict the design | reduce effect of random timing errors | ✓ |
| 19 | Study 1 max activity 15 at pH 7 | 7 | ✓ |
| 20 | 15 (pH 7) → 9 (pH 9): an in-between value at pH 8 is "consistent with" the trend (stem asks consistency, not certainty) | Yes; between the pH 7 and pH 9 values | ✓ |
| 21 | Study 2 min activity 1 at 65 °C | 65 °C | ✓ |
| 22 | Activity rises 6 → 12 → 15 to 37 °C, then falls to 7 and 1 | No; increased to 37 °C, then decreased | ✓ |
| 23 | Study 1 text: temperature held, "pH of the solution was varied" | pH | ✓ |
| 24 | See soft note above | less than 7 mL/min | ✓ (best-supported) |
| 25 | Scientist 1: "Warm water holds less dissolved oxygen… perch… high oxygen needs" | warmer water holds less dissolved oxygen | ✓ |
| 26 | Scientist 2 sequence: mussels 2012 → plankton halved → decline began 2013, emptier stomachs | mussels 2012; plankton fell; decline from 2013 | ✓ |
| 27 | Framing fact both explain: population "fell by about 60 percent"; 2013 start and mussel feeding are Scientist 2 only, "too low to tolerate" is contradicted by Scientist 2 | perch population has declined substantially | ✓ |
| 28 | Breaks Scientist 1's heat → low-oxygen → harm chain on both links | hottest summer, oxygen stayed high, perch grew | ✓ |
| 29 | Warmed-but-mussel-free lake staying stable isolates mussels as the differing factor | nearby lake, no mussels, stable perch, plentiful plankton | ✓ |
| 30 | Scientist 2's mechanism is a new species eating young perch's food = food-web change | change in the food web caused by a new species | ✓ |
| 31 | Only the multi-lake comparison separates the two confounded factors | compare lakes differing in mussels and warming | ✓ |
| 32 | Water column, 2.0 atm row = 120 | 120 °C | ✓ |
| 33 | 100 − 78 = 22 at 1.0 atm | 22 °C | ✓ |
| 34 | Water 81 → 100 → 120 and ethanol 60 → 78 → 95 as pressure rises | both increase as pressure increases | ✓ |
| 35 | At 2.0 atm water boils at 120 °C vs 100 °C at 1.0 atm — the only option the table supports | water/steam reach about 120 °C | ✓ |

Key balance in the shipped file: 9/9/9/8 (matches ACT_AUTHOR.md). All items have 4
unique options and an in-range key.

---

## ACT_AUTHOR.md — claims vs. findings (read only after comparison)

- **"Math recomputation… all matched"** (author's assert-checked generator + spot
  check of 12 math / 6 science keys): **consistent with this blind pass** — 40/40
  math and all 35 science keys reproduce independently, including every figure the
  author lists (KNO3 increments 19/32/46/59; differences 78 and 191; 88% of 50 = 44;
  white-vs-green 10.3 cm).
- **Counts, minutes, key balance, topic mixes for Math and Science:** all match the
  shipped files exactly (Math 40 Q / 44 min, 10/10/10/10; Science 35 Q / 35 min,
  9/9/9/8).
- **"Each item was written with one defensible key":** **contradicted for Science
  Q5** — the mirrored ascending "Yes" option is also defensible (defect above).
  True for the other 74 items in these two banks.
- **"Every science answer is derivable solely from the data printed in its
  passage":** true for 34/35; **Science Q24** additionally requires the unstated
  compounding assumption (soft note above).

## Bottom line

- **ACT Math: SHIP** — 40/40 keys confirmed blind, 0 defects.
- **ACT Science: SHIP AFTER ONE FIX** — 35/35 keys are the intended/best answers and
  none is wrong, but Q5 has a second defensible option and should have that option
  replaced before the bank is treated as clean. Q24 is acceptable as written
  ("most likely" stem) and is noted for the record only.
