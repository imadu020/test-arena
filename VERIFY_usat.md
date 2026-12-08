# USAT Banks — Independent Key Verification (blind second solve)

**Date:** 8 Dec 2026 · **Verifier:** independent second solver (this pass)
**Method:** Both banks were copied to `/tmp/usat-verify/`, stripped of `answer` and `explain`
(`*-blind.json`), and all 80 questions solved from the question text alone. Every numerical
(quantitative / physics / chemistry / maths) was recomputed in Python and, for equation-type
items, every option was substituted back — in each case exactly ONE option satisfies the
question. Verbal items were judged for a single defensible answer; comprehension keys were
checked word-for-word against the passage text. Chemistry/physics facts were checked against
standard HSSC-level science. Bank JSONs were NOT edited.

## Bank 1 — usat-engineering-mock.json (50 questions)

| Q# | Topic | My answer (blind solve) | Bank key | Match? |
|---|---|---|---|---|
| 1 | Verbal Reasoning | B — Foot | B — Foot | ✅ |
| 2 | Verbal Reasoning | C — Hunger | C — Hunger | ✅ |
| 3 | Verbal Reasoning | D — Pen | D — Pen | ✅ |
| 4 | Verbal Reasoning | A — End | A — End | ✅ |
| 5 | Verbal Reasoning | C — Clear | C — Clear | ✅ |
| 6 | Verbal Reasoning | B — Unwilling | B — Unwilling | ✅ |
| 7 | Verbal Reasoning | D — Modern | D — Modern | ✅ |
| 8 | Verbal Reasoning | A — Stingy | A — Stingy | ✅ |
| 9 | Verbal Reasoning | C — went | C — went | ✅ |
| 10 | Verbal Reasoning | B — at | B — at | ✅ |
| 11 | Verbal Reasoning | C — postpone | C — postpone | ✅ |
| 12 | Verbal Reasoning | B — Two bulbs and a mobile phone | B — Two bulbs and a mobile phone | ✅ |
| 13 | Verbal Reasoning | C — Sunlight is free, so they no longer buy kerosene | C — Sunlight is free, so they no longer buy kerosene | ✅ |
| 14 | Quantitative Reasoning | C — 36 | C — 36 | ✅ |
| 15 | Quantitative Reasoning | B — 25% | B — 25% | ✅ |
| 16 | Quantitative Reasoning | D — 21 | D — 21 | ✅ |
| 17 | Quantitative Reasoning | A — 5 | A — 5 | ✅ |
| 18 | Quantitative Reasoning | B — 55 | B — 55 | ✅ |
| 19 | Quantitative Reasoning | D — 60 km/h | D — 60 km/h | ✅ |
| 20 | Quantitative Reasoning | B — 60 cm² | B — 60 cm² | ✅ |
| 21 | Quantitative Reasoning | C — 55° | C — 55° | ✅ |
| 22 | Quantitative Reasoning | B — 8 | B — 8 | ✅ |
| 23 | Quantitative Reasoning | A — 10 | A — 10 | ✅ |
| 24 | Quantitative Reasoning | D — 9 | D — 9 | ✅ |
| 25 | Quantitative Reasoning | B — 2/5 | B — 2/5 | ✅ |
| 26 | Quantitative Reasoning | C — Rs 600 | C — Rs 600 | ✅ |
| 27 | Quantitative Reasoning | B — 80 | B — 80 | ✅ |
| 28 | Quantitative Reasoning | C — 16 | C — 16 | ✅ |
| 29 | Quantitative Reasoning | D — 42 | D — 42 | ✅ |
| 30 | Quantitative Reasoning | A — 20 litres | A — 20 litres | ✅ |
| 31 | Physics | C — Newton | C — Newton | ✅ |
| 32 | Physics | A — 20 m/s | A — 20 m/s | ✅ |
| 33 | Physics | D — 9.8 m/s² | D — 9.8 m/s² | ✅ |
| 34 | Physics | B — 9 J | B — 9 J | ✅ |
| 35 | Physics | C — Sound waves | C — Sound waves | ✅ |
| 36 | Physics | B — 10 V | B — 10 V | ✅ |
| 37 | Physics | D — 20 kg·m/s | D — 20 kg·m/s | ✅ |
| 38 | Chemistry | A — Na | A — Na | ✅ |
| 39 | Chemistry | C — 7 | C — 7 | ✅ |
| 40 | Chemistry | A — 6 | A — 6 | ✅ |
| 41 | Chemistry | D — Sulphuric acid | D — Sulphuric acid | ✅ |
| 42 | Chemistry | A — 2 mol | A — 2 mol | ✅ |
| 43 | Chemistry | A — Neon | A — Neon | ✅ |
| 44 | Chemistry | D — 6.02 × 10²³ | D — 6.02 × 10²³ | ✅ |
| 45 | Mathematics | A — 100 | A — 100 | ✅ |
| 46 | Mathematics | D — 3x² | D — 3x² | ✅ |
| 47 | Mathematics | D — 1/2 | D — 1/2 | ✅ |
| 48 | Mathematics | A — 540° | A — 540° | ✅ |
| 49 | Mathematics | A — 8 | A — 8 | ✅ |
| 50 | Mathematics | C — 2 and 3 | C — 2 and 3 | ✅ |

## Bank 2 — usat-past-paper-pattern.json (30 questions)

| Q# | Topic | My answer (blind solve) | Bank key | Match? |
|---|---|---|---|---|
| 1 | Verbal Reasoning | B — Swim | B — Swim | ✅ |
| 2 | Verbal Reasoning | C — Write | C — Write | ✅ |
| 3 | Verbal Reasoning | C — Short | C — Short | ✅ |
| 4 | Verbal Reasoning | B — Defeat | B — Defeat | ✅ |
| 5 | Verbal Reasoning | D — since | D — since | ✅ |
| 6 | Verbal Reasoning | B — were | B — were | ✅ |
| 7 | Verbal Reasoning | C — More than ten litres | C — More than ten litres | ✅ |
| 8 | Verbal Reasoning | B — Fix leaking taps | B — Fix leaking taps | ✅ |
| 9 | Quantitative Reasoning | C — 80 | C — 80 | ✅ |
| 10 | Quantitative Reasoning | B — 15 | B — 15 | ✅ |
| 11 | Quantitative Reasoning | D — 6 days | D — 6 days | ✅ |
| 12 | Quantitative Reasoning | A — 7 | A — 7 | ✅ |
| 13 | Quantitative Reasoning | C — 12 | C — 12 | ✅ |
| 14 | Quantitative Reasoning | B — 13 | B — 13 | ✅ |
| 15 | Quantitative Reasoning | D — 36 cm | D — 36 cm | ✅ |
| 16 | Quantitative Reasoning | B — Rs 2,250 | B — Rs 2,250 | ✅ |
| 17 | Quantitative Reasoning | D — 80 | D — 80 | ✅ |
| 18 | Quantitative Reasoning | A — 8 | A — 8 | ✅ |
| 19 | Physics | A — Watt | A — Watt | ✅ |
| 20 | Physics | C — 4 m/s² | C — 4 m/s² | ✅ |
| 21 | Physics | D — 0.02 s | D — 0.02 s | ✅ |
| 22 | Physics | A — Speed | A — Speed | ✅ |
| 23 | Chemistry | C — NaCl | C — NaCl | ✅ |
| 24 | Chemistry | A — Nitrogen | A — Nitrogen | ✅ |
| 25 | Chemistry | D — 8 | D — 8 | ✅ |
| 26 | Chemistry | A — HCl | A — HCl | ✅ |
| 27 | Mathematics | A — 42 | A — 42 | ✅ |
| 28 | Mathematics | D — 3 | D — 3 | ✅ |
| 29 | Mathematics | A — 1/2 | A — 1/2 | ✅ |
| 30 | Mathematics | C — 5 | C — 5 | ✅ |

## Discrepancies (keys)

**None. Zero key mismatches, zero ambiguous keys, zero contestable-fact keys across all 80 questions.**

Spot detail on the items most likely to trap a second solver — all confirmed sound:

- **B1 Q3 (Painter:Brush :: Writer:Pen vs Ink):** pen is the working *tool*, exactly parallel to
  brush; ink is a consumable material, not the tool. Pen is the only defensible key.
- **B1 Q9 ("the match ___ on as scheduled"):** "went" is the only defensible option — the
  sentence reports a specific scheduled event that proceeded despite rain (past narrative);
  "goes" would need a habitual reading the sentence does not support.
- **B1 Q12 (comprehension):** passage says a panel can "power two bulbs and charge a mobile
  phone"; keyed option "Two bulbs and a mobile phone" is directly supported.
- **B2 Q2 (Knife:Cut :: Pen:Write vs Draw):** the relation is tool-to-*main* action (the
  explanation states this explicitly); a pen can incidentally draw, but its main action —
  parallel to a knife's cutting — is writing. Only defensible key.
- **B2 Q6 (Neither Ali nor his friends ___):** proximity rule — plural nearer subject
  "his friends" + past tense → "were". Correct and unambiguous.
- **B2 Q26 (Which is an acid?):** HCl only. NH₃ is a (weak) base, NaOH a base/alkali, NaCl a
  neutral salt — no second defensible answer at HSSC level.
- **Numerical uniqueness (Python-verified):** B1 Q17 only x=5 satisfies 3x+7=22; Q22 only x=8
  satisfies 2(x−3)=10; Q27 only 80 satisfies ×1.2=96; Q50 only (2,3) zeroes x²−5x+6 (all three
  distractor pairs give non-zero residuals: 2/12, 20/30, 6/12). B2 Q12 only x=7 satisfies
  4x−8=20; Q30 only x=5 gives 2ˣ=32; Q13 only 12²=144 among the options. All other numericals
  (percentages, averages, SI = Rs 600, KE = 9 J, V = IR = 10 V, p = mv = 20, moles of water =
  36/18 = 2, T = 1/50 = 0.02 s, 7!/5! = 42, slopes, trig values) recompute exactly to the key,
  with no second option equal to the computed value.
- **Science facts (all standard HSSC, none contestable):** g ≈ 9.8 m/s²; sound is the only
  listed wave needing a medium; Na from *natrium*; pH 7 neutral at 25 °C (temperature is stated
  in the question — good); carbon Z = 6; Avogadro 6.02×10²³; N₂ ≈ 78% of air; neutral O atom
  has 8 electrons; speed is the scalar among velocity/force/acceleration; SI units (newton,
  watt) correct.

## Explanation audit

Every `explain` was re-derived. 78 of 80 land on the keyed option with correct working and no
false claims (including all distractor-callouts, which were each checked: e.g. B1 Q14 "48 would
be 20%", Q15 the divide-by-selling-price trap, Q20 perimeter 34, Q26 "Rs 300 is one year",
Q34 "6 J from mv", Q36 "2.5 V is R÷I", B2 Q10 "25 is the larger number", Q15 "81 cm² is the
area", Q18 "10 from adding 1", Q20 "100 from multiplying" — all arithmetically true).

**Two explanation defects — neither changes any key, both should be fixed before/with shipping:**

1. **B1 Q46 (derivative of x³) — FALSE claim in the explanation.** The working (power rule →
   3x²) is correct and lands on the key, but the parenthetical *"(x³/3 would be its integral)"*
   is mathematically wrong: ∫x³ dx = x⁴/4 (verified symbolically). x³/3 is the integral of x².
   Fix: change the parenthetical to e.g. "(x³/3 is what you get by integrating x² — the reverse
   operation, not this one)" or simply delete it.
2. **B1 Q42 (noble gas) — imprecise group label.** Key (Neon) is unambiguous and "complete
   outer shell" is correct, but the explanation calls neon a "Group 8 (noble) gas". Under the
   modern IUPAC numbering the noble gases are **Group 18** (Group 8 is the iron group); older
   texts use Group 0. Fix: write "a Group 18 / Group 0 (noble) gas".

No other explanation contains a slip or false claim. (B2 Q26's "NH₃ are bases/alkalis" is loose
wording — ammonia is a weak base — but is the standard HSSC classification and does not mislead
on the key; not counted as a defect.)

## Final verdicts

- **usat-engineering-mock.json — VERIFIED 50/50** (all keys correct and unique; 2 explanation-text fixes listed above, neither affects a key)
- **usat-past-paper-pattern.json — VERIFIED 30/30** (all keys correct and unique; explanations fully clean)
