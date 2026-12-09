# Blind Verification — UCAT Decision Making (30 items)

- Bank: `~/workspace/ucat-staging/ucat-decision-making.json`
- Stripped copy solved from (questions + options only, no answer/explain): `~/workspace/ucat-staging/verify/dm-stripped.json`
- Method: stripped copy written by script first; all 30 solved independently from it (probability/set arithmetic recomputed in Python); only then script-compared against the original keys.
- **Agreement: 30/30**
- **Hard key errors: 0**
- **Ambiguous / multi-defensible / format-unfit items flagged: 1 item (Q8), plus 1 bank-level design concern (key-position skew) and 2 low-level notes (Q28, Q29).**

## Independent working (logic / probability / Venn)

- Q1: Elif 5th; chain Dev > Amara > Ben > Chloe (Ben immediately ahead of Chloe) fills 1–4 in that order → 2nd = Amara (idx 0).
- Q2: Rosa = 2; Sam < Quinn < Priya over remaining floors {1,3,4} forces Sam 1, Quinn 3, Priya 4 → Priya = 4 (idx 2).
- Q3: A=1, E=6, B=5 (immediately left of E). C,F consecutive (F right of C) in positions 2–4 with D left of F: C=2,F=3 leaves no room for D; C=3,F=4,D=2 works uniquely → A, D, C, F, B, E (idx 0).
- Q4: Tom = dog. Leo excluded from fish and rabbit, dog taken → Leo = cat (idx 3). Consistent completion exists (Maya rabbit, Aisha fish).
- Q5: Zara Knight ⇒ Yusuf Knave, and his "same type" claim is then false — consistent. Zara Knave ⇒ Yusuf Knight, but his "same type" claim would be false for a Knight — contradiction. Yusuf = Knave (idx 1).
- Q6: L=Fri, K=Thu, J=Mon; M,N take Tue/Wed with M before N → N = Wednesday (idx 1).
- Q7: "No researcher is a surgeon" converts validly (No X is Y ⇔ No Y is X) → "No surgeon is a researcher" (idx 3).
- Q8: Some pets are sparrows; all sparrows are birds; all birds have feathers → those pets have feathers → "Some pets have feathers" (idx 1). See concern below re option 3.
- Q9: Some pets are reptiles; no reptile is a mammal → those pets are not mammals → "Some pets are not mammals" (idx 0).
- Q10: "Some reviewed documents were contracts" converts (some-conversion is valid) → "Some contracts were reviewed" (idx 1). First statement not needed.
- Q11: Modus tollens: contaminated ⇒ repeated; not repeated ⇒ not contaminated (idx 1).
- Q12: (4/10)×(3/9) = 12/90 = 2/15 (idx 0). Recomputed in Python with fractions: 2/15 ✓.
- Q13: C(3,2)/2³ = 3/8 (idx 1) ✓.
- Q14: 0.5 + 0.4 − 0.2 = 0.7 (idx 1) ✓.
- Q15: Primes on a die = {2,3,5} (1 is not prime) → 3/6 = 1/2 (idx 2) ✓.
- Q16: Independent: 0.3 × 0.4 = 0.12 (idx 1) ✓.
- Q17: At least one = 60 + 45 − 25 = 80; neither = 100 − 80 = 20 (idx 0) ✓.
- Q18: Football only = 38 − 11 = 27 (idx 0) ✓.
- Q19: Both = 30 + 20 − 40 = 10 (idx 0) ✓.
- Q20: Tournament circle ⊂ Club members circle; Sara ∈ Tournament ⇒ Sara ∈ Club members (idx 1).
- Q21: At least one language = 18 + 22 − 8 = 32; total = 32 + 12 = 44 (idx 0) ✓.
- Q22–Q26 (arguments): in each item the keyed option is the only one supplying relevant, proposal-specific evidence (Q22 ward trial with measured outcomes; Q23 same learning outcomes without compulsion; Q24 quantified pollution cut + feasibility; Q25 verified one-off cause + strongest credentials; Q26 comparative CPR/survival outcomes). All distractors are popularity, tradition, vested interest, weak preference, or feasibility-only. Keys stand.
- Q27–Q30 (assumptions): negation test passes for each key (Q27 natural⇒safe; Q29 leaflets caused the rise; Q30 exam performance predicts clinical excellence). Keys stand; Q28/Q29 see low-level notes below.

## Extra-care check: under-used key indexes (2 and 3)

Key distribution in the bank: idx 0 = 8, **idx 1 = 16**, idx 2 = 3, idx 3 = 3. Every item keyed 2 or 3 was re-derived from scratch:

- **Idx 2 — Q2** (Priya floor 4): forced by the strict chain over {1,3,4}; no alternative assignment exists. Key correct.
- **Idx 2 — Q15** (prime on a die = 1/2): primes are 2, 3, 5 only; 1/3 and 2/3 would require 2 or 4 primes. Key correct.
- **Idx 2 — Q28** (motorway assumption): "expensive" is not assumed; "nobody uses the old road" is contradicted by "fallen by half"; motorway traffic volume is irrelevant. Only the on-balance-benefit option bridges evidence → "right decision". Key correct.
- **Idx 3 — Q4** (Leo owns the cat): forced by elimination (see Q4 working). Key correct.
- **Idx 3 — Q7** (No surgeon is a researcher): direct valid conversion of a stated premise. Key correct.
- **Idx 3 — Q26** (first-aid, countries/CPR evidence): the only outcome-evidence option; enjoyment, free posters, and timetable space are all weaker categories. Key correct.

No error found in any under-used-index item.

## Disagreements

None. 30/30 agreement.

## Concerns (flagged even where I agree with the key)

### 1. Q8 — AMBIGUOUS / multi-defensible (agree with key, item should be fixed)
- Stem (first ~60 chars): "Statements: All sparrows are birds. All birds have feathers"
- My answer: idx 1 ("Some pets have feathers") — Bank key: idx 1 — same.
- Problem: option 3, "Some feathers belong to birds", is **also necessarily true** on the given statements. Existence is supplied ("Some pets are sparrows" ⇒ at least one bird exists), and every bird has feathers, so there are feathers that belong to a bird. The bank's `explain` dismisses it only as "not in the required form", which is not a logical refutation — the question asks which conclusion necessarily follows, and two options do. A strong candidate could defend idx 3. Recommend replacing option 3 with a genuinely non-following statement (e.g. "All feathers belong to birds") before this item is used scored.

### 2. Bank-level — key-position skew (format/design concern, not a key error)
- 16/30 keys (53%) sit at index 1; indexes 2 and 3 carry only 3 each. A candidate who notices the pattern gains free marks by defaulting to option 2 (the second option) on guesses. All individual keys are correct, but the bank should be rebalanced (options re-shuffled) before live use.

### 3. Q28 — low-level note (key stands)
- Stem (first ~60 chars): "Argument: 'Since the new motorway opened, traffic on the old"
- My answer: idx 2 — Bank key: idx 2.
- Note: the keyed assumption is worded broadly ("on balance, a good outcome that justifies the decision"). It is still the only option that bridges the evidence to the evaluative conclusion, and the negation test works. Acceptable, but the phrasing bundles two assumptions (reduction is good; it outweighs other costs) — worth a light rewrite for precision, not a re-key.

### 4. Q29 — low-level note (key stands)
- Stem (first ~60 chars): "Argument: 'Our clinic's leaflet campaign worked — after the l"
- My answer: idx 1 — Bank key: idx 1.
- Note: option 2 ("Vaccination is beneficial for the community") is a background presupposition of calling the campaign a success, but it is not the load-bearing assumption — the argument's inference from sequence to "worked" fails without causation (idx 1) even if vaccination is beneficial. Key is clearly the best answer; no change required.

## Format-honesty check
- The intro's disclosure matches the bank: drag-and-drop UCAT types (multi-statement syllogisms, interpreting-information drag items) are excluded and disclosed; raw-score-only scoring with no scaled-score conversion is stated. No format misrepresentation found.
- All syllogism keys follow **necessarily**, not probably (Q7–Q11 re-derived above), subject only to the Q8 second-defensible-option issue.

## Verdict
30/30 keys correct. Ship-blocking item issue: **Q8 only** (replace option 3). Strongly recommended: rebalance key positions (16/30 at index 1). Q28/Q29 notes are optional polish.
