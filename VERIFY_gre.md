# Blind Verification — GRE Banks

**Banks:** `assets/data/gre-quant.json` (30 Q) · `assets/data/gre-verbal.json` (30 Q)
**Method:** Solved blind from question + options only, before reading `GRE_AUTHOR.md`. Quant recomputed independently with exact arithmetic (Python `fractions.Fraction` / integer arithmetic via exec); every Quantitative Comparison item stress-tested at boundary values (0, ±1, fractions, negatives, equality cases). Verbal read hostilely — the strongest wrong option was argued for every RC/CR item; Text Completion keys tested as the only word fitting both clue and logic. Bank JSONs were NOT edited.

---

## Bank 1 — gre-quant (30 Q)

QC canonical options: A = Quantity A is greater · B = Quantity B is greater · C = The two quantities are equal · D = The relationship cannot be determined.

| # | Type | My answer (blind) | Key | Match |
|---|---|---|---|---|
| 1 | QC, x>1: x² vs x | A — A greater (x=1.1→1.21>1.1; x=2→4>2) | A (0) | ✓ |
| 2 | QC, 0<x<1: x² vs x | B — B greater (x=½→¼<½; x=0.99→0.9801<0.99) | B (1) | ✓ |
| 3 | QC, x=4: (x+2)/2 vs x−1 | C — equal (3 vs 3) | C (2) | ✓ |
| 4 | QC, x>0: x² vs x³ | D — cannot be determined (x=½: ¼>⅛; x=1: equal; x=2: 4<8 — relationship flips) | D (3) | ✓ |
| 5 | QC: △ perimeter (side 6) vs square perimeter (side 5) | B — B greater (18 vs 20) | B (1) | ✓ |
| 6 | QC: 15% of 90 vs 80% of 15 | A — A greater (27/2 = 13.5 vs 12) | A (0) | ✓ |
| 7 | QC, a<b<0: a² vs b² | A — A greater (−3,−1→9>1; −½,−¼→¼>1/16; a always farther from 0) | A (0) | ✓ |
| 8 | QC, k=−5: k+10 vs −k+1 | B — B greater (5 vs 6) | B (1) | ✓ |
| 9 | QC, integer −1<n<3: 2ⁿ vs n+1 | D — cannot be determined (full allowed set: n=0→1=1 equal; n=1→2=2 equal; n=2→4>3 A greater — relationship changes) | D (3) | ✓ |
| 10 | QC: slope vs y-intercept, line through (0,2),(4,10) | C — equal (slope (10−2)/4 = 2; intercept 2) | C (2) | ✓ |
| 11 | Problem Solving: +20% then −20% | C — 96% (100→120→96) | C (2) | ✓ |
| 12 | Problem Solving: 2^(x+1)=32 | A — 4 (32=2⁵, x+1=5) | A (0) | ✓ |
| 13 | Problem Solving: sum 30, difference 6, larger | B — 18 ((30+6)/2) | B (1) | ✓ |
| 14 | Problem Solving: circle area, r=6 | D — 36π (π·6²) | D (3) | ✓ |
| 15 | Problem Solving: legs 5, 12 hypotenuse | C — 13 (√(25+144)=√169) | C (2) | ✓ |
| 16 | Problem Solving: P(red), 4 red / 6 blue | B — 2/5 (4/10) | B (1) | ✓ |
| 17 | Problem Solving: mean 12 ×5, four known | E — 12 (60−48) | E (4) | ✓ |
| 18 | Problem Solving: larger root x²−5x+6=0 | D — 3 (roots 2, 3) | D (3) | ✓ |
| 19 | Problem Solving: distance (1,2)–(4,6) | E — 5 (√(9+16)=√25) | E (4) | ✓ |
| 20 | Problem Solving: ratio 3:5, 40 students, girls | A — 25 (40×5/8) | A (0) | ✓ |
| 21 | Problem Solving: 10th term 3,7,11,15,… | E — 39 (3+9×4) | E (4) | ✓ |
| 22 | Problem Solving: pipes 6 h + 3 h together | A — 2 hours (1/(1/6+1/3)=2) | A (0) | ✓ |
| 23 | Problem Solving: (3⁴·3²)/3³ | B — 27 (3³) | B (1) | ✓ |
| 24 | Problem Solving: integers −2<x≤3 | D — 5 (−1,0,1,2,3) | D (3) | ✓ |
| 25 | DI: Algebra passed | D — 90 (0.75×120) | D (3) | ✓ |
| 26 | DI: greatest number passed | C — Chemistry (90 / 72 / **96** / 57 / 80 — unique maximum, runner-up 90) | C (2) | ✓ |
| 27 | DI: total enrolled | B — 520 (120+80+160+60+100) | B (1) | ✓ |
| 28 | DI: Biology passed − Drama passed | C — 15 (72−57) | C (2) | ✓ |
| 29 | DI: overall % passed | E — ≈76% (395/520 = 0.7596…) | E (4) | ✓ |
| 30 | DI: Economics +20% enrolment, 80% pass | A — 96 (120×0.80) | A (0) | ✓ |

**Quant recomputation notes:** All DI passing counts are integral (90/72/96/57/80, total passed 395, total enrolled 520). QC items 4 and 9 are genuinely indeterminate — both flip/equalise inside their stated domains, so D is forced, not merely plausible. No QC key fails at any boundary value tested (0, ±1, unit fractions, negatives, equality cases x=1 / n=0,1). QC option strings are the canonical four, in canonical order, on all 10 items.

## Bank 2 — gre-verbal (30 Q)

| # | Type | My answer (blind) | Key | Match |
|---|---|---|---|---|
| 1 | RC — Trees: primary purpose | E — describe how trees cool neighbourhoods and discuss a debate over where new trees should be planted | E (4) | ✓ |
| 2 | RC — Trees: cooling mechanism | E — shade surfaces and release water vapor (stated verbatim) | E (4) | ✓ |
| 3 | RC — Trees: extra tree in well-treed district | D — yield a smaller benefit than one in a heat-stressed neighbourhood | D (3) | ✓ |
| 4 | RC — Trees: critics' objection | C — may leave higher-taxpaying districts with a worsening tree canopy | C (2) | ✓ |
| 5 | RC — Postal reform: primary purpose | C — describe a pricing reform and the unexpected growth in use that followed it | C (2) | ✓ |
| 6 | RC — Postal: pre-reform system | B — usually paid by the recipient, depended on distance and number of sheets | B (1) | ✓ |
| 7 | RC — Postal: critics' prediction | D — the proposed penny rate was far below the old average charge | D (3) | ✓ |
| 8 | RC — Postal: historians' caution | C — suggest that the penny rate was not the only cause of the growth in mail | C (2) | ✓ |
| 9 | RC — Translation: "compensation" | B — introducing an effect at one point to make up for an effect that could not be reproduced at another point | B (1) | ✓ |
| 10 | RC — Translation: purists' assumption | A — fidelity in translation is properly judged line by line | A (0) | ✓ |
| 11 | RC — Translation: locally free rendering | A — be the most faithful rendering available, if faithfulness is owed to the whole work | A (0) | ✓ |
| 12 | RC — Vents: discovery as evidence | D — an ecosystem can be based on chemical energy rather than on sunlight (B "sunlight is unimportant" is the overstatement the passage explicitly warns against) | D (3) | ✓ |
| 13 | RC — Vents: tube worms sustained by | B — bacteria that obtain energy from hydrogen sulfide in the vent water | B (1) | ✓ |
| 14 | RC — Vents: caution against overstating | C — vent ecosystems are unusual local cases, while most of Earth's biomass still depends on solar energy | C (2) | ✓ |
| 15 | Text Completion | E — obscure (only word contradicted by "a model of clarity"; lengthy/controversial/hasty can all be clear) | E (4) | ✓ |
| 16 | Text Completion | B — innovative (contrast with "derivative"; "conventional" repeats the early fault) | B (1) | ✓ |
| 17 | Text Completion | D — effective ("Although" + "weigh its benefits" requires a benefit in the blank) | D (3) | ✓ |
| 18 | Text Completion | A — ambiguous (each side can read it as support; "candid" is the opposite) | A (0) | ✓ |
| 19 | Text Completion | A — solicitous (anticipating unexpressed needs = attentive concern) | A (0) | ✓ |
| 20 | Text Completion | D — reproducible (same procedure, same measurements, three times) | D (3) | ✓ |
| 21 | Text Completion | A — dogmatic (refusing any approach not her own) | A (0) | ✓ |
| 22 | Text Completion | B — skepticism ("though" requires an initial reception contrasting with present acceptance) | B (1) | ✓ |
| 23 | CR — Weaken (red-light cameras) | D — city also resurfaced roads and installed brighter lighting at those same intersections that year (direct alternative cause). Hostile case for A (cameras at highest-rate intersections / regression to the mean) considered: A alone does not state rates were anomalously high or would have fallen anyway, so it is weaker than D; C's 2% citywide dip cannot explain a 20% fall | D (3) | ✓ |
| 24 | CR — Strengthen (walk / concentration) | B — the two groups were similar in age, type of work, and morning workload (rules out confounders) | B (1) | ✓ |
| 25 | CR — Assumption (lower prices → profit) | A — increase in units sold will be large enough to offset the lower price per unit (negation collapses the plan) | A (0) | ✓ |
| 26 | CR — Must be true (German→French) | E — Marta speaks French (German speakers all speak French; Spanish is only "some", so A is not forced) | E (4) | ✓ |
| 27 | CR — Flaw (raise taxes or close library) | E — treats two options as if they were the only possibilities, when other possibilities may exist (false dilemma) | E (4) | ✓ |
| 28 | CR — Paradox (prices +15%, customers rose) | C — featured in a widely watched TV programme shortly before the price increase (new diners outweigh price losses). Hostile case for A rejected: rival closures were "the year before last", before the period to be explained | C (2) | ✓ |
| 29 | CR — Weaken (dentist survey) | C — dentists chose among three brands, all made by BrightSmile's maker (survey never compared the wider market) | C (2) | ✓ |
| 30 | CR — Assumption (new seed variety) | E — switchers did not also change other practices, such as irrigation or fertilizer use, that could account for the higher yields | E (4) | ✓ |

**Verbal hostile-reading notes:** Every RC key is anchored to an explicit passage statement; the strongest distractors are the overstatements (Vents Q12 B, Trees Q3 A/E which reverse the passage's comparison) and the reversed-system options in Postal Q6. Every TC key is the sole option satisfying both the clue and the sentence logic. Every CR key survives the negation / alternative-cause tests above; no second option is defensible on any item.

---

## Defect analysis

**Key defects: 0.** No wrong key, no ambiguous key, no item with two defensible answers in either bank. All 60 blind answers agree with the keys.

**Non-key defect found: 1 (minor, explanation only — does not affect any key or any student's score):**

- **gre-verbal Q6, explanation text is factually wrong about the options.** It reads: *"Options A and B describe Hill's new system, not the old one."* Option B **is** the keyed correct answer describing the *old* system; the two options describing Hill's new system are **A** ("Postage was a low, uniform charge based on weight alone") and **E** ("Senders prepaid postage using adhesive stamps"). Recommended correction (explanation only, JSON not edited by this verification): change to *"Options A and E describe Hill's new system, not the old one."*

No other defects: quant arithmetic, DI table values, QC domains, option distinctness, key ranges, and answer-position spread (Quant A7/B7/C6/D6/E4; Verbal 6/6/6/6/6) all check out.

## Final verdicts

- **gre-quant: 30/30 keys confirmed**
- **gre-verbal: 30/30 keys confirmed** (with the one minor explanation-text correction at Q6 recommended above; the Q6 key itself is correct)
