# Blind Verification — HAT-II Mock Bank (`assets/data/hat-ii-mock.json`)

**Method:** Every item was solved from question + options only, with the solver's answer recorded before comparison to the bank key. Analytical grouping/ranking/team puzzles were brute-forced in Python (enumeration of all permutations/assignments under the stated clues). Quantitative items were recomputed independently in Python. Verbal items received a hostile reading (strongest wrong option argued; item fails only if that option is genuinely defensible).

**Bank composition checked:** 50 questions — Verbal 1–15 (15), Analytical 16–35 (20), Quantitative 36–50 (15). Matches the stated HAT-II weights (30% / 40% / 30%).

## Per-item results

| # | Section | My answer | Key | Match |
|---|---------|-----------|-----|-------|
| 1 | Verbal | B — practical | B — practical (1) | ✓ |
| 2 | Verbal | D — stable | D — stable (3) | ✓ |
| 3 | Verbal | A — lucid | A — lucid (0) | ✓ |
| 4 | Verbal | D — architect | D — architect (3) | ✓ |
| 5 | Verbal | C — "…was present at the launch." | C (2) | ✓ |
| 6 | Verbal | D — examine closely | D — examine closely (3) | ✓ |
| 7 | Verbal | B — clear | B — clear (1) | ✓ |
| 8 | Verbal | A — benefit | A — benefit (0) | ✓ |
| 9 | Verbal | A — avoid taking sides in a dispute | A (0) | ✓ |
| 10 | Verbal | D — entrepreneur | D — entrepreneur (3) | ✓ |
| 11 | Verbal | B — describing benefits and obstacles of mobile payments… | B (1) | ✓ |
| 12 | Verbal | B — help the retailer qualify for a bank loan | B (1) | ✓ |
| 13 | Verbal | D — handling the practical problems that arise when a payment is made or the network fails | D (3) | ✓ |
| 14 | Verbal | C — had closed | C — had closed (2) | ✓ |
| 15 | Verbal | D — compelling | D — compelling (3) | ✓ |
| 16 | Analytical | B — Bilal | B — Bilal (1) | ✓ |
| 17 | Analytical | B — Areeba sits immediately to the left of Bilal | B (1) | ✓ |
| 18 | Analytical | D — Imran | D — Imran (3) | ✓ |
| 19 | Analytical | C — Thursday | C — Thursday (2) | ✓ |
| 20 | Analytical | D — Noreen | D — Noreen (3) | ✓ |
| 21 | Analytical | A — Mahad — Procurement | A (0) | ✓ |
| 22 | Analytical | C — his cousin | C — his cousin (2) | ✓ |
| 23 | Analytical | B — his maternal uncle | B (1) | ✓ |
| 24 | Analytical | B — Only II follows | B (1) | ✓ |
| 25 | Analytical | C — Both follow | C (2) | ✓ |
| 26 | Analytical | A — Nadia's degree had been verified | A (0) | ✓ |
| 27 | Analytical | B — comparable branch with fixed hours showed no fall | B (1) | ✓ |
| 28 | Analytical | C — other drinks with unchanged labels also rose ~12% | C (2) | ✓ |
| 29 | Analytical | A — firms dissatisfied and willing to move accounts | A (0) | ✓ |
| 30 | Analytical | A — RTQHKV | A — RTQHKV (0) | ✓ |
| 31 | Analytical | C — 5 km | C — 5 km (2) | ✓ |
| 32 | Analytical | C — 43 | C — 43 (2) | ✓ |
| 33 | Analytical | A — Only Argument I is strong | A (0) | ✓ |
| 34 | Analytical | B — Bravo | B — Bravo (1) | ✓ |
| 35 | Analytical | C — Pervez, Sana, Ali | C (2) | ✓ |
| 36 | Quantitative | D — 15% | D — 15% (3) | ✓ |
| 37 | Quantitative | C — 25% | C — 25% (2) | ✓ |
| 38 | Quantitative | A — Rs 24,000 | A — Rs 24,000 (0) | ✓ |
| 39 | Quantitative | B — Rs 12,000 | B — Rs 12,000 (1) | ✓ |
| 40 | Quantitative | A — 20% | A — 20% (0) | ✓ |
| 41 | Quantitative | B — Rs 36,000 | B — Rs 36,000 (1) | ✓ |
| 42 | Quantitative | D — 33.33% | D — 33.33% (3) | ✓ |
| 43 | Quantitative | C — 500 units | C — 500 units (2) | ✓ |
| 44 | Quantitative | A — 100 | A — 100 (0) | ✓ |
| 45 | Quantitative | C — 28% | C — 28% (2) | ✓ |
| 46 | Quantitative | A — Rs 40,000 | A — Rs 40,000 (0) | ✓ |
| 47 | Quantitative | B — Rs 405,000 | B — Rs 405,000 (1) | ✓ |
| 48 | Quantitative | D — 50% | D — 50% (3) | ✓ |
| 49 | Quantitative | A — Rs 24,000 | A — Rs 24,000 (0) | ✓ |
| 50 | Quantitative | C — Rs 10,000 | C — Rs 10,000 (2) | ✓ |

## Brute-force evidence (Analytical puzzles)

All enumerations run in Python over the full search space:

- **Items 16–17 (seating, 120 permutations): exactly 1 solution** — Areeba 1, Bilal 2, Chen 3, Erum 4, Daniyal 5. Seat 2 = Bilal; the only true statement among the options is "Areeba sits immediately to the left of Bilal." Keys confirmed.
- **Items 18–19 (presentation days, 120 permutations): exactly 1 solution** — Javeria Mon, Imran Tue, Fatima Wed, Gohar Thu, Hina Fri. Tuesday = Imran; Gohar = Thursday. Keys confirmed.
- **Items 20–21 (departments, 24 assignments): exactly 1 solution** — Kashif–Budget, Lubna–Compliance, Mahad–Procurement, Noreen–Audit. Audit = Noreen; correct pairing = Mahad — Procurement. Keys confirmed.
- **Item 34 (sales ranking, 120 permutations): exactly 1 solution** — Alpha > Bravo > Delta > Echo > Charlie. Second = Bravo. Key confirmed.
- **Item 35 (team selection):** six 3-person teams in total satisfy the rules, but of the four offered options **only** Pervez–Sana–Ali satisfies all three (Pervez⇒Sana ✓; Rizwan absent so the Rizwan–Sana ban is untouched; Tariq absent). The other three options each violate a stated rule. Since the stem asks "which of the following teams," the item is valid as an MCQ. Key confirmed.
- **Item 30 (code):** MARKET +2 Caesar shift reproduces OCTMGV exactly; PROFIT +2 = RTQHKV, matching option A only (the other options differ by one letter or are the −1 shift). Key confirmed.
- **Item 31:** facing north, a right turn faces east; √(3²+4²) = 5.0 km. Key confirmed.
- **Item 32:** differences 4, 6, 8, 10 → next difference 12 → 31+12 = 43. Key confirmed.

## Syllogism / logic notes (Items 24–26)

- **Item 24:** I does not follow — countermodel: auditors = {a}, graduates = {a, b}, managers = {b} satisfies both premises with no auditor a manager. II follows by the standard conversion-per-accidens convention used in HAT/ETC-style tests ("All auditors are graduates" ⇒ some graduates are auditors). Key (Only II) confirmed under that convention, which the bank applies consistently.
- **Item 25:** I follows by transitivity (contracts ⊆ documents ⊆ recorded); II follows by the same conversion convention as item 24. Both follow. Key confirmed.
- **Item 26:** "Only verified candidates may join" makes verification necessary; Nadia joined ⇒ her degree had been verified. Valid. Key confirmed.

## Quantitative recomputation (independent, in Python)

| # | Recomputation | Result | Key |
|---|---------------|--------|-----|
| 36 | (920−800)/800×100 | 15.0% | 15% ✓ |
| 37 | SP = 2500×0.80 = 2000; (2000−1600)/1600×100 | 25.0% | 25% ✓ |
| 38 | 64,000×3/8 | Rs 24,000 | ✓ |
| 39 | 60,000/5 | Rs 12,000 | ✓ |
| 40 | 9,000/45,000×100 | 20.0% | 20% ✓ |
| 41 | 200,000×0.09×2 | Rs 36,000 | ✓ |
| 42 | 200/600×100 | 33.33% | ✓ |
| 43 | 50,000/(250−150) | 500 units | ✓ |
| 44 | 240×5/12 | 100 | ✓ |
| 45 | 100 − (100×0.80×0.90) | 28.0% | 28% ✓ |
| 46 | (10×30,000 + 5×60,000)/15 | Rs 40,000 | ✓ |
| 47 | 500,000×0.90² | Rs 405,000 | ✓ |
| 48 | (60,000−40,000)/40,000×100 | 50.0% | 50% ✓ |
| 49 | Ratio 60,000×12 : 50,000×6 = 12:5; 34,000×12/17 | Rs 24,000 | ✓ |
| 50 | (300,000−100,000)×5% | Rs 10,000 | ✓ |

All 15 quantitative keys recompute exactly, including the planted-error distractors (wrong-base percentages, simple addition of successive discounts, unweighted mean, full-sales commission), which are all correctly *not* keyed.

## Hostile reading (Verbal) — strongest challenges considered and rejected

- **Item 4 (ledger/blueprint):** strongest wrong option is "builder" — a builder does work from a blueprint. Not genuinely defensible as the key: the blueprint is the architect's own professional plan/document (the document he produces and works from), paralleling the ledger as the accountant's own working record; a builder follows a plan produced by another professional. Standard analogy, architect stands.
- **Item 15:** "compelling" is the only option consistent with "every claim supported by figures"; flimsy/evasive/vague all contradict the colon clause.
- **Item 3:** "lucid" is the only option consistent with a new employee being able to follow a lengthy report; redundant/convoluted/vague all predict difficulty.
- **Items 11–13 (passage set):** each key is either stated verbatim in the passage (item 12) or is the only option covering what the passage actually discusses (items 11, 13); all rival options introduce topics absent from the passage (abolishing cash, loan decisions, internet comparison, marketing, bank charges).
- **Items 27–29 (critical reasoning):** each key is the textbook strengthen/weaken/assumption answer (control-group comparison; parallel rise in untreated products; willingness-to-switch as the necessary bridge), and each rival is either irrelevant or points the wrong way (item 27 option D would weaken, not strengthen).
- **Item 33:** evidence-based Argument I vs. mere managerial preference in Argument II — the standard strong/weak distinction; no defensible reading makes II strong.
- No verbal item has two genuinely defensible answers.

## Defects

None. No wrong keys, no ambiguous puzzles (every constrained puzzle has exactly one solution under its stated clues), no item with two defensible answers, and no quantitative discrepancy.

## Final verdict

**50/50 keys confirmed**
