# UCAT banks — authoring record (9 December 2026)

Four original banks authored for the UCAT family (see REVIEW_ENHANCE_9DEC.md). Each bank was then blind-verified by an independent agent that solved a key-stripped copy before seeing any key (reports: VERIFY_ucat-*.md in this repo).

## Blind-verification outcomes

- Verbal Reasoning: 44/44 agreement, 0 hard key errors. Systemic flag: inference key positions were biased (index 1 = 17/22, index 3 = 0/22) — FIXED by the coordinator before shipping: inference options re-shuffled to a balanced key distribution (6/6/5/5); no key text changed, no explanation cites option positions.
- Decision Making: 30/30 agreement, 0 hard key errors. One ship-blocking ambiguity: Q8's option 'Some feathers belong to birds' was also necessarily true — FIXED: option replaced with 'All feathers belong to birds' (does not follow) and the explanation rewritten to refute it logically. Key positions rebalanced from {8,16,3,3} to {8,8,7,7}; no key text changed.
- Quantitative Reasoning: 36/36 agreement, 0 hard errors, 0 ambiguous. Shipped as authored.
- Situational Judgement: pool of 46 blind-judged; agreement 41/46, 0 hard key errors (all 5 disagreements were single-step calibration calls). Final 40 = the verifier's recommended keep list (pool items 1,4,5,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,44,45,46); dropped 2, 3, 6, 11, 27, 43 as calibration/design drops. Kept key distribution 12/9/8/11 across the four-point scale.

---

## AUTHOR-vr

# AUTHOR — UCAT Verbal Reasoning Mock (Test Arena)

**File:** `ucat-verbal-reasoning.json` · **Slug:** `ucat-verbal-reasoning` · **Title:** UCAT Verbal Reasoning Mock
**Build script:** `build_vr.py` (run `python3 build_vr.py` to regenerate the JSON and re-validate)

## Format (real UCAT VR, 2026 pattern)
- 44 questions, 22 minutes, 11 passages × 4 questions, no negative marking (`negative: 0`).
- Each question's `q` field embeds its full passage followed by the question stem (same convention as the existing SAT Reading & Writing bank), so every item is self-contained and answerable from the passage alone.
- **Split: 22 True/False/Can't Tell + 22 four-option inference/comprehension** (2 + 2 per passage).
- TFCT options are exactly `["True", "False", "Can't Tell"]` on every TFCT item.
- TFCT key balance: **True 7 · False 8 · Can't Tell 7** — no exploitable key pattern.
- Scoring honesty: intro states the result is a raw score out of 44 only, because UCAT's official 300–900 scaled scores come from equating that no practice set can reproduce. No scaled score is offered.

## Originality
All 11 passages and all 44 questions are original, written for Test Arena. No official UCAT material, and no published practice material, was copied or paraphrased. No medical knowledge is required or tested.

## Passages (all 200–300 words)
| # | Topic (`topic` field) | Words |
|---|---|---|
| 1 | Science: Animal Communication (honeybee waggle dance) | 203 |
| 2 | History: Printing and Literacy (Gutenberg) | 209 |
| 3 | Environment: Coral Reefs (bleaching) | 204 |
| 4 | Society: Public Libraries (1850 Act) | 204 |
| 5 | Science: Tides and the Moon | 211 |
| 6 | History: Roman Engineering (roads) | 216 |
| 7 | Environment: Urban Greening (street trees) | 211 |
| 8 | Society: Transport History (bicycle) | 207 |
| 9 | Science: Glaciers and Landscapes | 214 |
| 10 | History: Global Trade (coffee) | 213 |
| 11 | Science: Sleep and Memory | 210 |

## Key-defensibility rules applied
- **True** = passage states it directly (several keys quote the passage verbatim in `explain`).
- **False** = passage contradicts it (including quantifier traps the passage explicitly blocks, e.g. "all glaciers" vs "a minority… remained stable or advanced"; "required every town" vs "did not compel any town").
- **Can't Tell** = passage is silent on the point (time of day for dances, latitude and tides, house prices, ice colour, bleaching frequency since 1980, sales in 1895, evolution of sleep stages) — each CT explanation names the silence explicitly.
- Wording traps were kept fair: where a passage hedges ("often recorded"), the statement preserves the hedge ("often"), so no trick ambiguity.
- Every `explain` cites the passage wording that settles the key; inference distractors are contradicted by, or absent from, the passage rather than merely less plausible.

## Validation output (from `python3 build_vr.py`)
```
VALIDATION PASS
total_questions=44
tfct_count=22 inference_count=22
tfct_key_distribution True=7 False=8 CantTell=7
passages=11 questions_per_passage=[4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4]
passage_word_counts=[203, 209, 204, 204, 211, 216, 211, 207, 214, 213, 210] (all in 200-300: True)
answer_indices_in_range=True duplicate_questions=0 options_counts_ok=True
file_written=/home/hatch/workspace/ucat-staging/ucat-verbal-reasoning.json
```
Checks performed: exactly 44 questions; 11 passages × 4; every answer index within its options range; TFCT items carry exactly the 3 TFCT options and inference items exactly 4 options; no duplicate question texts; slug/minutes/negative match the spec; every passage 200–300 words.

---

## AUTHOR-dm

# UCAT Decision Making — Author Notes

## Deliverable
- File: `~/workspace/ucat-staging/ucat-decision-making.json`
- Build script: `~/workspace/ucat-staging/build_dm.py` (run `python3 build_dm.py` to rebuild + validate)
- Slug: `ucat-decision-making` · Title: "UCAT Decision Making Mock" · 30 questions · 32 minutes · `negative: 0`

## Type split (30 total)
| Topic | Count |
|---|---|
| Logical Puzzle | 6 |
| Syllogism | 5 |
| Probability | 5 |
| Venn Logic | 5 |
| Argument (evaluating arguments) | 5 |
| Assumption (recognising assumptions) | 4 |
| **Total** | **30** |

All items are 4-option single-best-answer MCQs (the schema allows 5 options for probability where natural; none of the probability items needed a fifth option, so all 30 use 4).

## Format honesty (also stated in the bank's `intro`)
- Included only types that work honestly as single-answer MCQs: logical puzzles, syllogisms presented as single items ("which conclusion necessarily follows?"), probability, Venn-diagram logic described in text, evaluating arguments, recognising assumptions.
- **Excluded and disclosed in the intro:** the real UCAT Decision Making section's drag-and-drop types — multi-statement syllogism items and interpreting-information drag items — cannot be reproduced in this engine, so the mock is not a complete replica of the live section.
- Scoring honesty: the intro states raw score only (correct / 30) and explicitly does **not** claim or convert to the official UCAT scaled score.
- All questions are original practice material; no official UCAT material was copied.

## Key discipline
- For logic/syllogism/Venn items the key follows **necessarily**, not probably; each `explain` field shows the full working (chains, elimination, modus tollens, set arithmetic, probability rules, negation test for assumptions).
- Independent key audit after the build: every keyed option text was printed and checked against its working. This audit caught one indexing error during authoring (meetings puzzle — Wednesday is option index 1, not 2), which was fixed in the build script and the bank was rebuilt and re-validated before delivery.

## Validation output (from `python3 build_dm.py`, final run)
```
Wrote /home/hatch/workspace/ucat-staging/ucat-decision-making.json with 30 questions
Type split: {'Logical Puzzle': 6, 'Syllogism': 5, 'Probability': 5, 'Venn Logic': 5, 'Argument': 5, 'Assumption': 4}
Total questions: 30
Answer indexes all in range: True
No duplicate question texts: True
VALIDATION: PASS - no errors
```

Validator checks: exactly 30 questions, slug/minutes match spec, every answer index in range for its options list, 4–5 options per question, no duplicate options within a question, no duplicate question texts, non-empty `explain` and `topic` on every item.

---

## AUTHOR-qr

# UCAT Quantitative Reasoning — Author Notes

## File
- Bank: `~/workspace/ucat-staging/ucat-quantitative-reasoning.json`
- Build script (computes every key, asserts it equals the keyed option): `~/workspace/ucat-staging/build_qr.py`
- Slug: `ucat-quantitative-reasoning` · Title: "UCAT Quantitative Reasoning Mock" · 26 minutes · `negative: 0` · `calculator: true`

## Format
Real UCAT QR pattern: 36 questions, 9 data sets × 4 questions, 5 options per question.
Every set's data is embedded in full in the text of each of its questions (small data block:
school survey figures, alloy ratio, journey distances/times, test scores, exchange rates,
discount/VAT rules, garden/tank dimensions, marble counts, daily sales table in words) — no
images are needed and every answer is computable exactly from the stated data alone.
Intro in the JSON is honest: real pattern, on-screen calculator allowed as in the real test,
raw score out of 36 only — no scaled UCAT score given or implied.

## Set themes (9 × 4)
1. Percentages — school of 1,200, girls/boys split and bus travel
2. Ratios — copper:zinc:tin alloy 5:3:2, 800 g batch
3. Rates and speed — Car A 240 km/4 h, Car B 315 km/5 h
4. Averages — five test scores (mean, median, new mean, range)
5. Currency conversion — £1 = €1.16, £1 = $1.28, no commission
6. Tax and discount — discount first, then 20% VAT where stated
7. Area and volume — 12 m × 8 m garden, 5×3×2 m tank, floor tiles
8. Probability — bag of 5 red / 3 blue / 2 green marbles, incl. without replacement
9. Interpreting change — daily sales Mon–Fri, percentage increase/decrease with correct bases

## Method
- All questions are original; no official UCAT material was copied.
- Every answer key was **computed in Python from the source data** inside `build_qr.py`
  (including `Fraction` arithmetic for the probability set) and asserted equal to the value
  of the keyed option before the question was accepted into the bank.
- Distractors are plausible wrong-method results, e.g. price paid (£140) instead of saving
  (£60) on the discounted coat; percentage decrease worked on Monday's base instead of
  Tuesday's; 350 as "175% of 200" instead of a 75% increase; with-replacement-style and
  wrong-part results in the probability set.
- Answer positions were rebalanced after key assertion (correct options moved, values
  unchanged) so the key is not position-predictable.

## Validation output (actual run of `python3 build_qr.py`)
```
VALIDATION OK: 36 questions, 9 sets x 4, 5 options each, all answer indexes in range, all computed keys asserted equal to keyed options
Topics: {'Percentages': 4, 'Ratios': 4, 'Rates and speed': 4, 'Averages': 4, 'Currency conversion': 4, 'Tax and discount': 4, 'Area and volume': 4, 'Probability': 4, 'Interpreting change': 4}
Answer index distribution: {2: 7, 0: 7, 4: 7, 1: 8, 3: 7}
```
A separate re-load check also passed: JSON parses, slug/minutes/calculator correct
(`ucat-quantitative-reasoning 26 True 36`), and all 36 questions have exactly 5 options.

---

## AUTHOR-sjt

# UCAT Situational Judgement — Author Notes (SJT pool)

Original scenarios only — no official UCAT material copied. Keys follow standard UCAT SJT principles / GMC Good Medical Practice: patient safety first, honesty and probity, escalating when beyond competence, confidentiality, consent, teamwork and raising concerns, never covering up errors.

Pool: 46 items (40 to be selected after independent verification).

## Item keys and deciding principles

| # | Key | Deciding principle |
|---|-----|--------------------|
| 1 | 0 — Very appropriate | Error disclosure and patient safety: Patient safety first and duty of candour |
| 2 | 1 — Appropriate, but not ideal | Escalation and prioritisation: Escalating a non-urgent result the same day is safe and reasonable, but flagging it sooner would have been better practice, so it is appropriate but not ideal. |
| 3 | 2 — Inappropriate, but not awful | Record-keeping: Records should be contemporaneous; writing from memory risks error even though on this occasion the notes were accurate, so it is inappropriate but caused no harm. |
| 4 | 3 — Very inappropriate | Confidentiality: Confidentiality |
| 5 | 0 — Very appropriate | Working within competence: Working within competence |
| 6 | 1 — Appropriate, but not ideal | Consent and communication: Consent must be informed; the FY1 sought consent, but failing to check understanding in plain language makes it appropriate but not ideal. |
| 7 | 2 — Inappropriate, but not awful | Teamwork and professionalism: Correcting the error protects the patient, but criticising a colleague in front of a patient undermines trust and teamwork, so it is inappropriate though not seriously harmful. |
| 8 | 3 — Very inappropriate | Raising concerns and colleague impairment: Patient safety and raising concerns |
| 9 | 0 — Very appropriate | Raising concerns and teamwork: Raising concerns through the proper channel about bullying behaviour protects colleagues and the working environment and is encouraged. |
| 10 | 1 — Appropriate, but not ideal | Prioritisation and communication: Prioritising by clinical need is right, but failing to communicate the delay to the waiting patient is a courtesy and communication shortfall, so it is not ideal. |
| 11 | 2 — Inappropriate, but not awful | Gifts and probity: Small token gifts shared with the team are low risk, but gifts should be declared under local policy; not recording it is inappropriate but not awful. |
| 12 | 3 — Very inappropriate | Honesty and probity: Honesty and probity |
| 13 | 0 — Very appropriate | Consent and autonomy: Consent and autonomy |
| 14 | 1 — Appropriate, but not ideal | Confidentiality and support: Respecting the patient's confidentiality is correct, but not exploring their concerns or offering support misses part of good care, so it is not ideal. |
| 15 | 2 — Inappropriate, but not awful | Confidentiality and social media: Even anonymised cases can sometimes be identifiable and consent or formal approval is best practice; the low identifiability makes it inappropriate but not awful. |
| 16 | 3 — Very inappropriate | Patient safety and prescribing: Patient safety |
| 17 | 0 — Very appropriate | Patient safety and speaking up: Patient safety and speaking up |
| 18 | 1 — Appropriate, but not ideal | Error disclosure and escalation: Being open with the patient and fixing a harmless error is right, but the senior should have been told promptly rather than the next day, so it is not ideal. |
| 19 | 2 — Inappropriate, but not awful | Hierarchy, teamwork and communication: Raising a genuine concern is right, but arguing in front of the patient undermines confidence and should have been done privately, so the manner was inappropriate but the intent was not awful. |
| 20 | 3 — Very inappropriate | Record-keeping and honesty: Honesty in records |
| 21 | 0 — Very appropriate | Confidentiality and public safety: Confidentiality has limits |
| 22 | 1 — Appropriate, but not ideal | Teamwork and organisation: Supporting an exhausted colleague is kind and safe, but rota changes must be communicated so cover is known, so it is appropriate but not ideal. |
| 23 | 2 — Inappropriate, but not awful | Consent: Permission should be sought even for routine examinations; assuming consent is inappropriate, though the examination itself was low-risk and non-intimate. |
| 24 | 3 — Very inappropriate | Honesty, probity and fairness: Probity and fairness |
| 25 | 0 — Very appropriate | Handover and patient safety: Handover |
| 26 | 1 — Appropriate, but not ideal | Communication and working within competence: Staying within competence is right, but deferring everything without arranging senior support leaves the patient's reasonable question largely unanswered, so it is not ideal. |
| 27 | 2 — Inappropriate, but not awful | Professionalism: Personal phone use on duty looks unprofessional and can distract; with no delay or harm it is inappropriate but not awful. |
| 28 | 3 — Very inappropriate | Patient safety and fitness to practise: Patient safety |
| 29 | 0 — Very appropriate | Consent, dignity and chaperoning: Dignity and consent |
| 30 | 1 — Appropriate, but not ideal | Raising concerns proportionately: Raising the concern is legitimate, but for a minor first incident a proportionate first step would usually be an informal conversation, so the formal-first route is not ideal. |
| 31 | 2 — Inappropriate, but not awful | Confidentiality: Even de-identified case discussion in a public place risks being overheard and identified; inappropriate, though the students took some care. |
| 32 | 3 — Very inappropriate | Consent and coercion: Consent must be freely given |
| 33 | 0 — Very appropriate | Record-keeping and honesty: Honesty in records |
| 34 | 1 — Appropriate, but not ideal | Gifts and communication: Declining an expensive gift is correct on probity grounds, but the abrupt manner without explanation or an alternative was unkind, so it is not ideal. |
| 35 | 2 — Inappropriate, but not awful | Professional boundaries and social media: Accepting a current patient into personal social media blurs professional boundaries; inappropriate, though no information has yet been shared. |
| 36 | 3 — Very inappropriate | Confidentiality and record access: Confidentiality |
| 37 | 0 — Very appropriate | Patient safety and speaking up: Patient safety |
| 38 | 1 — Appropriate, but not ideal | Communication and support: Listening with empathy is good care, but not escalating or signposting support leaves the relative's needs partly unmet, so it is not ideal. |
| 39 | 2 — Inappropriate, but not awful | Honesty and probity: Oversleeping and apologising and making up time mitigates the lateness, but lying about the reason is dishonest, so the action overall is inappropriate but not awful. |
| 40 | 3 — Very inappropriate | Record-keeping, honesty and patient safety: Honesty and safety |
| 41 | 0 — Very appropriate | Safeguarding and raising concerns: Safeguarding |
| 42 | 1 — Appropriate, but not ideal | Resource use and organisation: Helping the patient using a genuinely spare slot is reasonable, but failing to update the system risks double-booking and confusion, so it is not ideal. |
| 43 | 2 — Inappropriate, but not awful | Professionalism and infection control policy: Breaking a clear infection-control policy is inappropriate, but it is a low-level breach promptly corrected when raised, so not awful. |
| 44 | 3 — Very inappropriate | Fairness and resource allocation: Fairness |
| 45 | 0 — Very appropriate | Duty of candour and error disclosure: Duty of candour |
| 46 | 2 — Inappropriate, but not awful | Confidentiality: Even confirming that someone is a patient is confidential information that needs the patient's agreement; giving no clinical details limits the breach, so it is inappropriate but not awful. |

## Full deciding principle per item

1. **Key 0 — Very appropriate** — Patient safety first and duty of candour: stopping harm, being open with the patient, escalating and documenting are exactly what Good Medical Practice requires.
2. **Key 1 — Appropriate, but not ideal** — Escalating a non-urgent result the same day is safe and reasonable, but flagging it sooner would have been better practice, so it is appropriate but not ideal.
3. **Key 2 — Inappropriate, but not awful** — Records should be contemporaneous; writing from memory risks error even though on this occasion the notes were accurate, so it is inappropriate but caused no harm.
4. **Key 3 — Very inappropriate** — Confidentiality: patient information may only be shared with those involved in care or with consent; disclosing to a curious friend is a serious breach.
5. **Key 0 — Very appropriate** — Working within competence: recognising limits, protecting the patient from repeated distress and seeking supervision is correct.
6. **Key 1 — Appropriate, but not ideal** — Consent must be informed; the FY1 sought consent, but failing to check understanding in plain language makes it appropriate but not ideal.
7. **Key 2 — Inappropriate, but not awful** — Correcting the error protects the patient, but criticising a colleague in front of a patient undermines trust and teamwork, so it is inappropriate though not seriously harmful.
8. **Key 3 — Very inappropriate** — Patient safety and raising concerns: an impaired colleague is a serious risk; covering for them without reporting leaves other patients at risk and hides the problem.
9. **Key 0 — Very appropriate** — Raising concerns through the proper channel about bullying behaviour protects colleagues and the working environment and is encouraged.
10. **Key 1 — Appropriate, but not ideal** — Prioritising by clinical need is right, but failing to communicate the delay to the waiting patient is a courtesy and communication shortfall, so it is not ideal.
11. **Key 2 — Inappropriate, but not awful** — Small token gifts shared with the team are low risk, but gifts should be declared under local policy; not recording it is inappropriate but not awful.
12. **Key 3 — Very inappropriate** — Honesty and probity: deliberately lying to shift blame for one's own mistake is a serious breach of trust.
13. **Key 0 — Very appropriate** — Consent and autonomy: a capacitous patient's refusal must be respected, documented and escalated appropriately.
14. **Key 1 — Appropriate, but not ideal** — Respecting the patient's confidentiality is correct, but not exploring their concerns or offering support misses part of good care, so it is not ideal.
15. **Key 2 — Inappropriate, but not awful** — Even anonymised cases can sometimes be identifiable and consent or formal approval is best practice; the low identifiability makes it inappropriate but not awful.
16. **Key 3 — Very inappropriate** — Patient safety: signing for something unchecked, especially without an allergy check, risks serious harm and abdicates responsibility.
17. **Key 0 — Very appropriate** — Patient safety and speaking up: politely challenging anyone, regardless of hierarchy, on infection control protects patients and is expected.
18. **Key 1 — Appropriate, but not ideal** — Being open with the patient and fixing a harmless error is right, but the senior should have been told promptly rather than the next day, so it is not ideal.
19. **Key 2 — Inappropriate, but not awful** — Raising a genuine concern is right, but arguing in front of the patient undermines confidence and should have been done privately, so the manner was inappropriate but the intent was not awful.
20. **Key 3 — Very inappropriate** — Honesty in records: falsifying the timing of observations is fabrication and could mislead clinical decisions, a very serious breach.
21. **Key 0 — Very appropriate** — Confidentiality has limits: a serious risk of harm to others justifies minimal disclosure, ideally explained to the patient first.
22. **Key 1 — Appropriate, but not ideal** — Supporting an exhausted colleague is kind and safe, but rota changes must be communicated so cover is known, so it is appropriate but not ideal.
23. **Key 2 — Inappropriate, but not awful** — Permission should be sought even for routine examinations; assuming consent is inappropriate, though the examination itself was low-risk and non-intimate.
24. **Key 3 — Very inappropriate** — Probity and fairness: exaggerating clinical information is dishonest and unfairly disadvantages other patients on the list.
25. **Key 0 — Very appropriate** — Handover: a structured, checked handover of a deteriorating patient is best practice for continuity and safety.
26. **Key 1 — Appropriate, but not ideal** — Staying within competence is right, but deferring everything without arranging senior support leaves the patient's reasonable question largely unanswered, so it is not ideal.
27. **Key 2 — Inappropriate, but not awful** — Personal phone use on duty looks unprofessional and can distract; with no delay or harm it is inappropriate but not awful.
28. **Key 3 — Very inappropriate** — Patient safety: working while significantly unwell risks harming patients and spreading infection; difficulties must be declared so cover can be arranged.
29. **Key 0 — Very appropriate** — Dignity and consent: offering and arranging a chaperone for intimate examinations and documenting it is required good practice.
30. **Key 1 — Appropriate, but not ideal** — Raising the concern is legitimate, but for a minor first incident a proportionate first step would usually be an informal conversation, so the formal-first route is not ideal.
31. **Key 2 — Inappropriate, but not awful** — Even de-identified case discussion in a public place risks being overheard and identified; inappropriate, though the students took some care.
32. **Key 3 — Very inappropriate** — Consent must be freely given: implying that care will suffer if a patient refuses a teaching examination is coercive and very inappropriate.
33. **Key 0 — Very appropriate** — Honesty in records: transparent, signed corrections that preserve the original entry are exactly how record errors should be handled.
34. **Key 1 — Appropriate, but not ideal** — Declining an expensive gift is correct on probity grounds, but the abrupt manner without explanation or an alternative was unkind, so it is not ideal.
35. **Key 2 — Inappropriate, but not awful** — Accepting a current patient into personal social media blurs professional boundaries; inappropriate, though no information has yet been shared.
36. **Key 3 — Very inappropriate** — Confidentiality: accessing records without a care-related reason is a serious breach, whatever the patient's public profile.
37. **Key 0 — Very appropriate** — Patient safety: speaking up immediately about a possible wrong-site error, regardless of hierarchy, can prevent serious harm and is strongly expected.
38. **Key 1 — Appropriate, but not ideal** — Listening with empathy is good care, but not escalating or signposting support leaves the relative's needs partly unmet, so it is not ideal.
39. **Key 2 — Inappropriate, but not awful** — Oversleeping and apologising and making up time mitigates the lateness, but lying about the reason is dishonest, so the action overall is inappropriate but not awful.
40. **Key 3 — Very inappropriate** — Honesty and safety: signing to confirm something not witnessed is falsification and undermines controlled-drug safeguards.
41. **Key 0 — Very appropriate** — Safeguarding: promptly sharing relevant concerns with the safeguarding lead is a duty, and confidentiality does not prevent it.
42. **Key 1 — Appropriate, but not ideal** — Helping the patient using a genuinely spare slot is reasonable, but failing to update the system risks double-booking and confusion, so it is not ideal.
43. **Key 2 — Inappropriate, but not awful** — Breaking a clear infection-control policy is inappropriate, but it is a low-level breach promptly corrected when raised, so not awful.
44. **Key 3 — Very inappropriate** — Fairness: clinical need, not ability to pay, must determine priority; queue-jumping a less urgent paying patient is very inappropriate.
45. **Key 0 — Very appropriate** — Duty of candour: a prompt, honest explanation and apology with senior support after harm is a professional and legal duty.
46. **Key 2 — Inappropriate, but not awful** — Even confirming that someone is a patient is confidential information that needs the patient's agreement; giving no clinical details limits the breach, so it is inappropriate but not awful.

## Validation

```
Validation script output:
items: 46
options per item: all 4, exact UCAT scale order verified
answer indexes in range 0-3: all valid
key distribution:
  0 (Very appropriate): 12
  1 (Appropriate, but not ideal): 11
  2 (Inappropriate, but not awful): 12
  3 (Very inappropriate): 11
total: 46
VALIDATION: PASS
```

---

