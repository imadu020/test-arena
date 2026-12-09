# VERIFY — UCAT Verbal Reasoning Mock (Blind Verification)

**File verified:** `ucat-verbal-reasoning.json` (44 questions, 11 passages × 4)
**Method:** Stripped copy (questions + options only, no `answer`/`explain`) written to `verify/vr-stripped.json` and solved from the passages alone under the TFCT standard (True = stated or follows directly; False = contradicted; Can't Tell = passage does not settle it). Only after solving were answers script-compared to the bank keys. TFCT keys were scrutinised with extra care given the flagged skew (answer index 1 = 25/44 overall).

## Result

**Agreement: 44/44. Hard key errors: 0.**

Every TFCT key was independently re-derived and holds:
- All 7 True keys are direct passage statements (Q1 duration/distance, Q6 >250 towns, Q14 fiction most borrowed, Q22 milestones "often" — hedge correctly preserved in the statement, Q33 stationary front, Q37 prices fell, Q41 REM paralysis).
- All 8 False keys are genuine contradictions, not mere silences (Q5 "did not become rich"; Q9 "not necessarily dead"; Q13 "did not compel any town"; Q17 right angles = neap, not spring; Q21 "primarily for the army"; Q25 "far less than… in a forest"; Q29 draisine had "no pedals"; Q38 "none succeeded for long" vs "permanently succeeded").
- All 7 Can't Tell keys are genuine silences with no settling text anywhere in the passage (Q2 time of day, Q10 frequency since 1980, Q18 latitude, Q26 house prices, Q30 1895 sales figures, Q34 ice colour, Q42 evolution of sleep stages). None of these is a disguised True/False — each was checked against the full passage text, not just the obvious paragraph.
- All 22 inference/comprehension keys are the single passage-supported option; every distractor is either contradicted by the passage or absent from it. No item requires outside knowledge; no item has a second defensible answer.

## Disagreements

None.

## Concerns (agreement with key, flagged anyway)

### 1. SYSTEMIC — Inference-section key-position bias (exploitable; not a key error)
- Bank key distribution overall: index 0 = 10, index 1 = 25, index 2 = 9, index 3 = 0.
- Within the 22 four-option inference items: index 1 = **17/22**, index 0 = 3, index 2 = 2, index 3 = **0/22**. The fourth option is never correct anywhere in the set.
- The TFCT *label* balance is genuinely good (True 7 · False 8 · Can't Tell 7), so the author's "no exploitable key pattern" claim holds for TFCT — but it does not hold for the inference half. A test-wise candidate who answers option B (index 1) on every inference item scores 17/22 on that half without reading a passage, and option D can be eliminated on sight throughout.
- **Recommendation:** re-shuffle inference options so keys spread across all four positions (roughly 5–6 per position) before this bank ships. Keys themselves need no change.

### 2. Q32 — minor: negative stem resting on a temporal distinction (key correct)
- Stem: "Which feature was NOT part of the safety bicycle of 1885 as described in the passage?" — key index 2, "Pneumatic tyres".
- The passage lists the 1885 features (equal wheels, chain to rear wheel, diamond frame) and then states pneumatic tyres were "introduced a few years later," so the key is defensible and uniquely correct. Flagged only because NOT-questions plus a "few years later" inference are the closest this set comes to a trap; it remains fair and passage-only.

### 3. Q4 — cosmetic: "inferred" wording for a directly stated fact (key correct)
- Stem: "Which of the following can be inferred from the passage about the round dance?" — key index 0, "It is used when food is close to the hive," which the passage states verbatim rather than leaving to inference. Harmless in UCAT style (options are still uniquely settled), noted for completeness only.

## Format fitness
- 22 TFCT (exactly `["True", "False", "Can't Tell"]`) + 22 four-option items, 2 + 2 per passage — matches the stated UCAT pattern.
- All items answerable from the passage alone; no medical or other outside knowledge required. No ambiguous, double-keyed, or format-unfit items found.

## Verdict
Keys: **ship as-is**. Option order in the inference half: **re-balance before shipping** (Concern 1) — the only substantive finding of this verification.
