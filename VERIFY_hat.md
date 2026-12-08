# Independent Key Verification — HAT Banks (Blind Second Solver)

Method followed exactly as assigned:
1. Both banks copied to `/tmp` (`hat1_orig.json`, `hat2_orig.json`); stripped copies (`/tmp/hat-i-mock-stripped.json`, `/tmp/hat-past-paper-pattern-stripped.json`) were made with `answer` and `explain` removed. All 80 questions were then solved from question text + options alone, before comparison with the bank keys.
2. Analytical Reasoning permutation sets: brute-force enumeration of ALL permutations in Python (see counts below).
3. Quantitative: every item recomputed independently in Python (exact / `Fraction` arithmetic where applicable); equation / option substitution performed to confirm exactly one option satisfies each question.
4. Verbal: key checked as the *only* defensible answer (vocabulary nuance, grammar rule, passage support).
5. Keys compared; every `explain` audited line-by-line for slips / false claims.

Answer notation: index (0-based, as in the JSON) + option text. "Mine" = blind solution from the stripped copy.

---

## Bank 1 — hat-i-mock.json (50 questions)

### Brute-force logic sets (Analytical)

| Set | Enumeration | Result |
|---|---|---|
| Q16–17 Race (Mahnoor/Kamran/Lara/Omar/Nadia, 120 perms) | Kamran+1=Lara, Mahnoor+1=Kamran, Omar+1=Nadia, Lara+1=Omar | **Exactly 1 solution:** Mahnoor 1, Kamran 2, Lara 3, Omar 4, Nadia 5 |
| Q18–19 Floors (Audit/Budget/Credit/Data/Export, 120 perms) | Data=3, Audit=Budget+1, Credit>Export, Export≠1 | **Exactly 1 solution:** Budget 1, Audit 2, Data 3, Export 4, Credit 5 |
| Q20–21 Pets/houses (3 people × pet perms × colour perms) | Ivan=cat, parrot-owner=blue, Jia=green, Hira≠dog | **Exactly 1 solution:** Hira=parrot/blue, Ivan=cat/red, Jia=dog/green |
| Q29 Ranking (Victor/Sara/Uma/Tom/Waqar, 120 perms) | Sara>Tom, Sara>Uma>Tom, Victor>Sara, Waqar<Tom | **Exactly 1 solution:** Victor, Sara, Uma, Tom, Waqar — 2nd = Sara |

No logic set admits ≠1 solutions. No defect of that type.

### Quantitative recomputation (Python, exact where applicable)

Q31: 100×1.20×0.80 = 96 → 4% less. Q32: 8400×5/12 = 3500. Q33: x=12 (29=29 on substitution; 8/14/16 fail). Q34: 5+6×4 = 29. Q35: (8×15−5×12)/3 = 20. Q36: 6/10 = 3/5. Q37: 50000×0.08×3 = 12000. Q38: 180/2.5 = 72. Q39: 1/(1/12+1/18) = 36/5 = 7.2. Q40: 65/200 = 32.5%. Q41: sorted 4th value = 9. Q43: roots of x²−5x+6 are 2, 3 → larger 3. Q44: 5+2 = 7. Q45: 40−(25+18−10) = 7. Q46: 0.4/1.6 = 25%. Q47: 180×4/9 = 80°. Q48: milk 21 L, target water 21×5/7 = 15 L, add 15−9 = 6 L. Q49: lcm(12,18,20) = 180. Q50: 6 of 36 pairs sum to 7 → 1/6. In every case exactly one listed option equals the recomputed value.

### Per-question table

| Q# | My answer | Bank key | Match? |
|---|---|---|---|
| 1 | 1 frank | 1 frank | ✓ |
| 2 | 2 abundant | 2 abundant | ✓ |
| 3 | 0 undermined | 0 undermined | ✓ |
| 4 | 1 …engineers were… | 1 | ✓ |
| 5 | 2 pressure | 2 pressure | ✓ |
| 6 | 1 could have been | 1 could have been | ✓ |
| 7 | 0 lessen | 0 lessen | ✓ |
| 8 | 3 work or study late into the night | 3 | ✓ |
| 9 | 1 have | 1 have | ✓ |
| 10 | 2 polyglot | 2 polyglot | ✓ |
| 11 | 2 describing how a dependable source created a new problem, and responses | 2 | ✓ |
| 12 | 0 cannot afford to deepen their wells | 0 | ✓ |
| 13 | 3 crop-shift payments appear more effective when combined with metering | 3 | ✓ |
| 14 | 1 negligent | 1 negligent | ✓ |
| 15 | 2 meticulous | 2 meticulous | ✓ |
| 16 | 2 Lara | 2 Lara | ✓ |
| 17 | 2 Lara finished between Kamran and Omar | 2 | ✓ |
| 18 | 0 Credit | 0 Credit | ✓ |
| 19 | 1 4th floor | 1 4th floor | ✓ |
| 20 | 1 Jia | 1 Jia | ✓ |
| 21 | 2 Red | 2 Red | ✓ |
| 22 | 3 Neither follows | 3 Neither follows | ✓ |
| 23 | 1 the rise in borrowing was caused by the longer opening hours | 1 | ✓ |
| 24 | 0 Before the course, the two groups had nearly identical error rates | 0 | ✓ |
| 25 | 3 Accidents fell similarly in a comparable city with no cameras | 3 | ✓ |
| 26 | 2 Ali submitted the form by Friday | 2 | ✓ |
| 27 | 0 QMBOU (+1 shift, verified in Python) | 0 QMBOU | ✓ |
| 28 | 1 4 km (6E, 4N, 6W → net 4N) | 1 4 km | ✓ |
| 29 | 3 Sara | 3 Sara | ✓ |
| 30 | 0 Only Argument I is strong | 0 | ✓ |
| 31 | 1 4% less than the original | 1 | ✓ |
| 32 | 2 Rs 3,500 | 2 Rs 3,500 | ✓ |
| 33 | 1 12 | 1 12 | ✓ |
| 34 | 3 29 | 3 29 | ✓ |
| 35 | 0 20 | 0 20 | ✓ |
| 36 | 1 3/5 | 1 3/5 | ✓ |
| 37 | 3 Rs 12,000 | 3 Rs 12,000 | ✓ |
| 38 | 2 72 km/h | 2 72 km/h | ✓ |
| 39 | 3 7.2 days | 3 7.2 days | ✓ |
| 40 | 2 32.5% | 2 32.5% | ✓ |
| 41 | 3 9 | 3 9 | ✓ |
| 42 | 2 It remains unchanged | 2 | ✓ |
| 43 | 3 3 | 3 3 | ✓ |
| 44 | 1 7 | 1 7 | ✓ |
| 45 | 3 7 | 3 7 | ✓ |
| 46 | 1 25% | 1 25% | ✓ |
| 47 | 2 80° | 2 80° | ✓ |
| 48 | 1 6 litres | 1 6 litres | ✓ |
| 49 | 2 180 | 2 180 | ✓ |
| 50 | 3 1/6 | 3 1/6 | ✓ |

### Discrepancies / ambiguities — Bank 1
**None.** Verbal spot-notes (all resolved in favour of the key as the sole defensible answer): Q4 proximity agreement with nearer plural subject "engineers" → *were*; Q9 relative pronoun *who* refers to plural "students" → *have*; Q13 is carefully worded ("on the evidence given") and is the only inference the passage supports — the three distractors each contradict or overstate the passage ("every district", "exactly … everywhere", paddy as less thirsty); Q22 neither conclusion is forced from All S are D + Some D are W; Q26/Q30 follow standard necessary-condition and strong/weak-argument conventions with no competing defensible option.

### Explanation audit — Bank 1
All 50 explanations audited: every working lands on its key, no arithmetic slips, no false claims. Specifically re-derived: Q18 elimination argument (the (2,3) pair clashes with Data on 3; the Budget 4 / Audit 5 case forces Export to floor 1, which is forbidden — leaving Budget 1 / Audit 2) is sound; Q20–21, Q27 (+1 Caesar shift), Q28 (net displacement), Q39 ("rates add, times do not"), Q46 (base = original 1.6, not 2.0), Q48 and Q49 (prime-factor LCM 2²×3²×5 = 180) are all correct as written.

**VERIFIED 50/50**

---

## Bank 2 — hat-past-paper-pattern.json (30 questions)

### Brute-force logic sets (Analytical)

| Set | Enumeration | Result |
|---|---|---|
| Q11–12 Stalls (Pia/Qasim/Rida/Sami, 24 perms) | Qasim=1, Pia=Qasim+1, Rida=Pia+1 | **Exactly 1 solution:** Qasim 1, Pia 2, Rida 3, Sami 4 |
| Q13–14 Presentations (Tara/Umar/Veena/Waleed, Mon–Thu, 24 perms) | Veena=Tara+1, Waleed<Tara, Umar=Thu | **Exactly 1 solution:** Waleed Mon, Tara Tue, Veena Wed, Umar Thu |

No logic set admits ≠1 solutions. Series Q18 also verified: differences 4, 6, 8, 10 → next difference 12 → 42 (unique among options under the standard increasing-difference pattern).

### Quantitative recomputation (Python, exact where applicable)

Q21: 240×15/100 = 36. Q22: x=5 (9=9 on substitution; 4/6/10 fail). Q23: 56/4 = 14. Q24: 90×(1/3) = 30 km. Q25: 40×3/8 = 15. Q26: 1/4 (HH of HH/HT/TH/TT). Q27: 24×2 = 48. Q28: 2×(12+7) = 38 cm. Q29: 2000×0.85 = Rs 1,700. Q30: (15+16)/2 = 15.5. In every case exactly one listed option equals the recomputed value.

### Per-question table

| Q# | My answer | Bank key | Match? |
|---|---|---|---|
| 1 | 0 forsake | 0 forsake | ✓ |
| 2 | 2 modern | 2 modern | ✓ |
| 3 | 0 tedious | 0 tedious | ✓ |
| 4 | 3 has | 3 has | ✓ |
| 5 | 1 bricks | 1 bricks | ✓ |
| 6 | 0 He did not know the answer. | 0 | ✓ |
| 7 | 3 farming guides | 3 farming guides | ✓ |
| 8 | 2 the most distant villages | 2 | ✓ |
| 9 | 0 reveal a secret | 0 reveal a secret | ✓ |
| 10 | 1 illegible | 1 illegible | ✓ |
| 11 | 3 Sami | 3 Sami | ✓ |
| 12 | 2 Both Pia and Rida | 2 | ✓ |
| 13 | 0 Waleed | 0 Waleed | ✓ |
| 14 | 3 Wednesday | 3 Wednesday | ✓ |
| 15 | 0 Only I follows | 0 Only I follows | ✓ |
| 16 | 2 Students who manage their time well both sleep longer and score higher | 2 | ✓ |
| 17 | 1 Sana had an admit card | 1 | ✓ |
| 18 | 2 42 | 2 42 | ✓ |
| 19 | 3 his sister | 3 his sister | ✓ |
| 20 | 1 Only II follows | 1 Only II follows | ✓ |
| 21 | 2 36 | 2 36 | ✓ |
| 22 | 3 5 | 3 5 | ✓ |
| 23 | 0 14 | 0 14 | ✓ |
| 24 | 2 30 km | 2 30 km | ✓ |
| 25 | 0 15 | 0 15 | ✓ |
| 26 | 1 1/4 | 1 1/4 | ✓ |
| 27 | 3 48 | 3 48 | ✓ |
| 28 | 1 38 cm | 1 38 cm | ✓ |
| 29 | 3 Rs 1,700 | 3 Rs 1,700 | ✓ |
| 30 | 1 15.5 | 1 15.5 | ✓ |

### Discrepancies / ambiguities — Bank 2
**None.** Notes: Q15 is a clean Barbara syllogism (I follows necessarily, II contradicts it). Q20 is correct under standard test logic — "All pens are books" entails "Some books are pens" (II), while the "some books" that are chairs need not include any pens, so I does not follow. Q19 uses the standard aptitude-test convention ("my grandfather's only son" = the man's father; his daughter = the man's sister) and no other option is defensible under that convention. Q7–Q8 are stated verbatim in the passage.

### Explanation audit — Bank 2
All 30 explanations audited: every working lands on its key, no slips, no false claims. Specifically re-derived: Q13 elimination (Tara Mon → no day left before Tara for Waleed; Tara Wed → Veena clashes with Umar on Thu) is sound; Q18 differences, Q22 substitution check (9 = 9), Q25 (boys = 25 correctly flagged as the distractor), Q28 (84 correctly flagged as the area trap), Q29 (Rs 300 correctly flagged as the discount itself) and Q30 (even-count median) are all correct as written.

**VERIFIED 30/30**

---

## Overall

- hat-i-mock: **VERIFIED 50/50**
- hat-past-paper-pattern: **VERIFIED 30/30**
- Total: **80/80 keys verified, 0 mismatches, 0 ambiguous items, 0 explanation defects.** No fixes required. No bank JSON was edited (report only, as instructed).
