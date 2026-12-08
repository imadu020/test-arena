# Blind Verification — USAT-CS Mock Bank (`assets/data/usat-cs-mock.json`)

**Method:** All 50 items were solved blind from question + options only (the author notes in `USAT_CS_AUTHOR.md` were read only *after* solving and comparing). Every numerical was recomputed independently in Python. The three C code-output items (Q39–Q41) were compiled and run with gcc (Ubuntu 13.3.0, `-std=c11`) — hand traces were not trusted. Verbal items were read hostilely: an item fails if a second option is genuinely defensible. Physics/CS factual items were checked for unambiguity at HSSC level. The bank JSON was not edited.

**Composition check:** 50 questions — Verbal Reasoning 13, Quantitative Reasoning 17, Physics 5, Computer Science 9, Mathematics 6 — matching the stated blueprint. Every item has 4 unique options and an in-range key. Key positions: 0/1/2/3 = 13/13/12/12 (no position bias).

## Per-item results

| # | Topic | My answer | Key | Match |
|---|-------|-----------|-----|-------|
| 1 | Verbal | Brick (0) | 0 | ✓ |
| 2 | Verbal | School (1) | 1 | ✓ |
| 3 | Verbal | Swim (2) | 2 | ✓ |
| 4 | Verbal | Swift (3) | 3 | ✓ |
| 5 | Verbal | Careful (2) | 2 | ✓ |
| 6 | Verbal | Contract (3) | 3 | ✓ |
| 7 | Verbal | were (0) | 0 | ✓ |
| 8 | Verbal | since (1) | 1 | ✓ |
| 9 | Verbal | across (3) | 3 | ✓ |
| 10 | Verbal | will have finished (0) | 0 | ✓ |
| 11 | Verbal | Ten machines (1) | 1 | ✓ |
| 12 | Verbal | Attendance rose (2) | 2 | ✓ |
| 13 | Verbal | To see what their children had made (1) | 1 | ✓ |
| 14 | Quantitative | 160 (2) | 2 | ✓ |
| 15 | Quantitative | Rs 540 (3) | 3 | ✓ |
| 16 | Quantitative | 70 (0) | 0 | ✓ |
| 17 | Quantitative | 63 km/h (0) | 0 | ✓ |
| 18 | Quantitative | 72 (1) | 1 | ✓ |
| 19 | Quantitative | Rs 2,250 (2) | 2 | ✓ |
| 20 | Quantitative | 21 (3) | 3 | ✓ |
| 21 | Quantitative | 10 (2) | 2 | ✓ |
| 22 | Quantitative | 5 (3) | 3 | ✓ |
| 23 | Quantitative | 5 (0) | 0 | ✓ |
| 24 | Quantitative | 154 cm² (1) | 1 | ✓ |
| 25 | Quantitative | 10 cm (3) | 3 | ✓ |
| 26 | Quantitative | 7 (0) | 0 | ✓ |
| 27 | Quantitative | 18 (1) | 1 | ✓ |
| 28 | Quantitative | 6 days (2) | 2 | ✓ |
| 29 | Quantitative | 495 (1) | 1 | ✓ |
| 30 | Quantitative | 243 (2) | 2 | ✓ |
| 31 | Physics | Coulomb (3) | 3 | ✓ |
| 32 | Physics | 12 m/s (0) | 0 | ✓ |
| 33 | Physics | Velocity (0) | 0 | ✓ |
| 34 | Physics | Hertz (1) | 1 | ✓ |
| 35 | Physics | 30 J (2) | 2 | ✓ |
| 36 | Computer Science | 1101 (3) | 3 | ✓ |
| 37 | Computer Science | 10 (2) | 2 | ✓ |
| 38 | Computer Science | Both inputs are 1 (3) | 3 | ✓ |
| 39 | Computer Science | 8 (0) | 0 | ✓ |
| 40 | Computer Science | 10 (1) | 1 | ✓ |
| 41 | Computer Science | Odd (3) | 3 | ✓ |
| 42 | Computer Science | Record (0) | 0 | ✓ |
| 43 | Computer Science | HTTP (1) | 1 | ✓ |
| 44 | Computer Science | Bit (2) | 2 | ✓ |
| 45 | Mathematics | 5 (1) | 1 | ✓ |
| 46 | Mathematics | 10x (2) | 2 | ✓ |
| 47 | Mathematics | 1/2 (3) | 3 | ✓ |
| 48 | Mathematics | 29 (0) | 0 | ✓ |
| 49 | Mathematics | 120 (0) | 0 | ✓ |
| 50 | Mathematics | {4, 8} (1) | 1 | ✓ |

## Independent recomputation (Python)

- Q14: 640 × 0.25 = 160 · Q15: 900 × 3/5 = 540 · Q16: 14 × 5 = 70 · Q17: 315/5 = 63 · Q18: 96 × 3/4 = 72 · Q19: 2500 × 0.9 = 2250 · Q20: 25 − 4 = 21 · Q21: 3² + 1 = 10 · Q22: x = 25/5 = 5 · Q23: y = 11 − 6 = 5 · Q24: (22/7) × 49 = 154 · Q25: √(6² + 8²) = 10 · Q26: mode of [5,7,7,9,7,12] = 7 (×3) · Q27: 21 − 3 = 18 · Q28: 60 worker-days / 10 = 6 · Q29: 45 × 11 = 495 · Q30: 81 × 3 = 243
- Q32: v = 0 + 2 × 6 = 12 m/s · Q35: W = 10 × 3 = 30 J
- Q36: bin(13) = 1101 · Q37: hex A = 10 · Q45: log₂32 = 5 · Q47: cos 60° = 0.5 · Q48: 2 + 9×3 = 29 · Q49: 5! = 120 · Q50: {2,4,6,8} ∩ {4,8,12} = {4, 8}

All recomputed values equal the keyed options exactly.

## C code-output items — compiled and run (gcc, not hand-traced)

| # | Snippet | Actual program output | Key | Match |
|---|---------|----------------------|-----|-------|
| 39 | `x=5; x=x+3; printf("%d",x)` | `8` | 8 (0) | ✓ |
| 40 | `for(i=1;i<=4;i++) sum+=i; printf("%d",sum)` | `10` | 10 (1) | ✓ |
| 41 | `a=7; if(a%2==0) "Even" else "Odd"` | `Odd` | Odd (3) | ✓ |

## Defect analysis

**No defects found.**

- **Wrong keys:** none — 0 of 50.
- **Ambiguous items:** none. Hostile reading of the verbal set: Q1 (Brick vs Cement — a page is a discrete constituent unit of a book, as a brick is of a wall; cement is a binding material, not a unit, so Brick is uniquely defensible), Q7 (proximity agreement with the nearer plural subject "students" → "were" is the standard HSSC rule), Q9 ("across" is the only preposition that fits a bridge spanning a river). No second option in any verbal item is genuinely defensible.
- **Physics/CS factual items:** all unambiguous at HSSC level (coulomb, hertz, velocity as the sole vector, AND-gate truth condition, row = record, HTTP, bit). Q38 assumes the standard two-input AND gate taught at HSSC; the keyed statement is true for AND gates generally ("output is 1 only when both inputs are 1").
- **Explanations:** spot-checked against the recomputations — every explanation's arithmetic and reasoning agrees with the independently derived answer; distractors correspond to the named common errors (e.g. Q24's 44 is the circumference, Q50's last option is the union).
- **Post-solve cross-check:** after solving, the author notes (`USAT_CS_AUTHOR.md`) were read; their claimed gcc outputs (`8`, `10`, `Odd`), numerical values, and key balance (13/13/12/12) all agree with this independent verification.

## Verdict

**50/50 keys confirmed**
