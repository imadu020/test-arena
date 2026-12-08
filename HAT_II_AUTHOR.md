# HAT-II Bank — Authoring & Verification Record

Authored 8 Dec 2026 for Test Arena. All 50 questions are original to Test Arena,
written in the style of ETC's free official sample papers — no published question
is copied or paraphrased from a sample paper.

## Bank — `assets/data/hat-ii-mock.json`
- Title: **HAT Mock Test — HAT-II (Management Sciences & Business Education)** · slug `hat-ii-mock`
- 50 MCQs · 60 minutes · negative 0 · scaled to the official HAT-II weights at half scale

## Blueprint sources
- **HEC / Education Testing Council (ETC), hec.gov.pk** — HAT category table and
  approved content weightages: HAT-II is the category for candidates with 16 years
  of education in **Management Sciences** and **Business Education**; the real test
  has **100 MCQs in 120 minutes** weighted **English/Verbal 30% · Analytical 40% ·
  Quantitative 30%**. Cross-checked against HEC's HAT notices and the ETC sample-paper
  page already cited in `HAT_AUTHOR.md`
  (https://www.hec.gov.pk/english/services/students/etc/Pages/HAT-Sample-Papers.aspx).
- The analytical section is the heaviest for HAT-II (40%) — the reverse emphasis of
  HAT-I (30/30/40) — and the bank's intro states this explicitly.
- HEC publishes no negative-marking rule for HAT, so the mock runs negative 0 and
  says so in its intro, matching the house honesty wording of `hat-i-mock.json`.

## Topic counts (50)
- **English / Verbal Reasoning — 15** (30%): synonym ×2 (PRAGMATIC, SCRUTINISE),
  antonym ×2 (VOLATILE, AMBIGUOUS), sentence completion ×3, grammar ×2 (subject–verb
  agreement with an intervening phrase; past perfect), analogy ×1, idiom ×1
  ("sit on the fence"), one-word substitution ×1 (entrepreneur), reading
  comprehension ×3 on one original passage (mobile payments and small retailers:
  main idea, stated detail, inference).
- **Analytical Reasoning — 20** (40%): three logic sets × 2 questions (executive
  seating row; presentation-day scheduling; department assignment), blood
  relations ×2, syllogism / statement–conclusion ×2, necessary-condition
  conclusion ×1, strengthen ×1, weaken ×1, assumption ×1, letter coding ×1 (+2
  Caesar shift), direction sense ×1 (3–4–5 triangle), number series ×1,
  strong/weak argument ×1, sales-ranking chain ×1, rule-based team selection
  (logical grouping) ×1.
- **Quantitative Reasoning — 15** (30%), all business-flavoured: profit % on cost,
  discount-then-profit %, ratio profit share, average daily sales, salary %
  increase, simple interest on a business loan, quarterly-sales data
  interpretation, break-even units, employee ratio, successive discounts,
  weighted-average earnings, two-year depreciation, percentage-more comparison,
  time-weighted partnership share, threshold commission.

## Self-check notes
1. **Schema validation (scripted):** JSON parses; exact house key set per question
   (`q/options/answer/explain/topic`); exactly 4 distinct options each; answer
   index in 0–3; topics limited to the three official section names; counts
   15/20/15, minutes 60, negative 0 confirmed.
2. **Puzzle uniqueness (scripted brute force over all permutations):** every
   arrangement/assignment puzzle was enumerated against its printed clues; each
   admits **exactly one** solution and the keyed answers match it:
   - Seating row: 120 seatings → 1 (Areeba 1, Bilal 2, Chen 3, Erum 4, Daniyal 5)
   - Presentation days: 120 orders → 1 (Javeria Mon, Imran Tue, Fatima Wed, Gohar Thu, Hina Fri)
   - Department assignment: 24 assignments → 1 (Kashif–Budget, Lubna–Compliance, Mahad–Procurement, Noreen–Audit)
   - Sales-ranking chain: 120 orders → 1 (Alpha > Bravo > Delta > Echo > Charlie)
   - Team selection: all 20 possible 3-person teams enumerated against the three
     rules — 6 teams are rule-valid in the abstract, but of the four printed
     options exactly one (Pervez, Sana, Ali) satisfies every rule; the other
     three each break a named rule, checked option by option.
   Each puzzle's explanation reproduces the forced deduction chain.
3. **Numerical recomputation (scripted, independent formulas):** all 15
   quantitative keys recomputed from first principles and matched to the keyed
   option (e.g. profit 120/800 = 15%; break-even 50,000 ÷ 100 = 500 units;
   depreciation 500,000 × 0.9² = Rs 405,000; partnership 34,000 × 12/17 =
   Rs 24,000). The letter code (PROFIT → RTQHKV under +2) and the direction-sense
   distance (√(3²+4²) = 5 km) were likewise recomputed programmatically.
4. **Distractor audit (manual):** numerical distractors are common-error values
   (percentage taken on the wrong base; simple mean instead of weighted mean;
   commission charged on full sales instead of sales above the threshold;
   discount amount vs. discounted price). Verbal/analytical distractors were each
   checked to be indefensible as a second correct answer; the analogy item's
   explanation explicitly rules out the nearest rival (builder vs. architect).
5. **Duplication check (scripted):** normalised stems compared within the bank
   (50/50 unique) and against `hat-i-mock.json` and `hat-past-paper-pattern.json`
   — no overlap. One drafting defect was caught by this check: the grammar item
   originally used the stem "Choose the grammatically correct sentence.", identical
   to HAT-I's — reworded to "Which of the following sentences is grammatically
   correct?" (also distinct from the pattern bank's wording).
6. **Answer spread (scripted):** A/B/C/D = **13/13/13/11**. The first draft ran
   8/17/21/4; 16 items had option positions swapped (answer index updated to
   follow the keyed option; no explanation references an option letter) to reach
   the balanced spread, and every swapped item was re-read to confirm the key
   still sits on the correct option text.

## Proposed catalogue line
- **HAT-II mock** — name: "HAT Mock Test — HAT-II (Management Sciences & Business
  Education)" · blurb: "50 original MCQs at HAT-II's official 30/40/30 weights —
  the analytical-heaviest HAT category, for management sciences and business
  education graduates, at the real test's pace." · meta: "Free HAT-II mock test
  with answers and explanations — 50 MCQs in 60 minutes, no negative marking,
  built to HEC's official HAT-II pattern for MS/MPhil and PhD admission."
- Category metadata (weights, qualifying, validity, sample-paper credit line) is
  already recorded in `HAT_AUTHOR.md`; HAT-II slots into the existing `hat`
  category alongside the HAT-I mock and the pattern set.
