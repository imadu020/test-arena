# Blind Verification — UCAT Quantitative Reasoning (Test Arena candidate bank)

- Bank verified: `~/workspace/ucat-staging/ucat-quantitative-reasoning.json`
- Stripped copy solved from (questions + options only, no answer/explain): `~/workspace/ucat-staging/verify/qr-stripped.json`
- Method: stripped copy written by script first; all 36 solved from the stripped copy only, with explicit arithmetic computed in Python (exact `Fraction` arithmetic for the probability set); script comparison against the original keys performed only after solving.
- **Agreement: 36/36**
- **Hard key errors: 0**
- **Ambiguous / data-insufficient / unfit items: 0**

## Per-question results (my computed answer = bank key in every case)

| # | My computed answer (working) | Bank key | Verdict |
|---|---|---|---|
| 1 | 540 — 1,200 × 0.45 = 540.0 | 540 (idx 2) | Agree |
| 2 | 294 — girls by bus 540×0.30=162; boys 660×0.20=132; 162+132=294 | 294 (idx 0) | Agree |
| 3 | 75.5% — not by bus 1,200−294=906; 906/1,200×100=75.5% | 75.5% (idx 4) | Agree |
| 4 | 54 — 10% of 540 = 54.0 | 54 (idx 1) | Agree |
| 5 | 400 g — parts 5+3+2=10; one part 800/10=80 g; copper 5×80=400 g | 400 g (idx 3) | Agree |
| 6 | 160 g — copper 400 − zinc 3×80=240 → 160 g | 160 g (idx 1) | Agree |
| 7 | 200 g — one part 1,000/10=100 g; tin 2×100=200 g | 200 g (idx 4) | Agree |
| 8 | 50% — 5/10×100 = 50% | 50% (idx 0) | Agree |
| 9 | 60 km/h — 240/4 = 60.0 | 60 km/h (idx 3) | Agree |
| 10 | 63 km/h — 315/5 = 63.0 | 63 km/h (idx 2) | Agree |
| 11 | 2 hours 30 minutes — 150/60 = 2.5 h | 2 hours 30 minutes (idx 2) | Agree |
| 12 | 220.5 km — 63 × 3.5 = 220.5 | 220.5 km (idx 0) | Agree |
| 13 | 78 — sum 72+84+68+90+76=390; 390/5=78.0 | 78 (idx 4) | Agree |
| 14 | 76 — sorted 68, 72, 76, 84, 90; middle value 76 | 76 (idx 1) | Agree |
| 15 | 79 — (390+84)/6 = 474/6 = 79.0 | 79 (idx 3) | Agree |
| 16 | 22 — 90 − 68 = 22 | 22 (idx 1) | Agree |
| 17 | €290 — 250 × 1.16 = 290.0 | €290 (idx 4) | Agree |
| 18 | £500 — 640 / 1.28 = 500.0 | £500 (idx 0) | Agree |
| 19 | £200 — 232 / 1.16 = 200.0 | £200 (idx 3) | Agree |
| 20 | £200 — $128/1.28=£100; €116/1.16=£100; total £200 | £200 (idx 2) | Agree |
| 21 | £60 — 80 × 0.75 = 60.0 (discount first, no VAT, as stated) | £60 (idx 2) | Agree |
| 22 | £54 — 50×0.90=45; 45×1.20=54.0 | £54 (idx 0) | Agree |
| 23 | £60 — saving = 30% of 200 = 60.0 (£140 paid is a distractor, not the saving) | £60 (idx 4) | Agree |
| 24 | £85 — (40+60)×0.85 = 85.0 | £85 (idx 1) | Agree |
| 25 | 96 m² — 12 × 8 = 96 | 96 m² (idx 3) | Agree |
| 26 | 40 m — 2×(12+8) = 40 | 40 m (idx 1) | Agree |
| 27 | 30,000 litres — 5×3×2=30 m³; 30×1,000=30,000 | 30,000 litres (idx 4) | Agree |
| 28 | 96 — floor 6×4=24 m²; tile 0.5×0.5=0.25 m²; 24/0.25=96.0 | 96 (idx 0) | Agree |
| 29 | 1/2 — 5/10 = 1/2 (exact Fraction) | 1/2 (idx 3) | Agree |
| 30 | 7/10 — not blue = (5+2)/10 = 7/10 | 7/10 (idx 2) | Agree |
| 31 | 7/10 — red or green = (5+2)/10 = 7/10 | 7/10 (idx 2) | Agree |
| 32 | 2/9 — without replacement: (5/10)×(4/9) = 20/90 = 2/9 | 2/9 (idx 0) | Agree |
| 33 | 25% — (250−200)/200×100 = 25.0% | 25% (idx 4) | Agree |
| 34 | 20% — (250−200)/250×100 = 20.0% (correct base: Tuesday's 250) | 20% (idx 1) | Agree |
| 35 | 1,300 — 200+250+200+300+350 = 1,300 | 1,300 (idx 3) | Agree |
| 36 | 75% — (350−200)/200×100 = 75.0% (175% is "350 as % of 200", a distractor) | 75% (idx 1) | Agree |

## Disagreements

None. Script comparison after solving: 36 matches, 0 mismatches; no duplicate option strings within any question.

## Concerns / observations (none rise to ambiguous or unfit)

1. **Q30 and Q31 share the same correct value (7/10).** This is arithmetically forced, not an error: "not blue" and "red or green" describe the same 7 marbles in a 5 red / 3 blue / 2 green bag. Each question independently has exactly one defensible key. Noted for awareness only — a candidate answering one can guess the other, a minor test-design softness, not a key or fairness defect.
2. **Q28 introduces its floor dimensions (6 m × 4 m, 0.5 m tiles) inside the question rather than the set's data block** (which covers the garden and tank). The data is fully sufficient within the question text itself, units are consistent, and the key is unique — no action needed.
3. **Q4 ("number of girls increased by 10%")** uses the standard relative-increase reading: 10% of 540 = 54. No competing option corresponds to a percentage-points reading (which would not be well-defined for a headcount anyway), so exactly one defensible key stands.

All other items checked clean: data sufficient in the text of every question, units consistent throughout (g, km/h, m/m²/m³/litres, £/€/$ used consistently with the stated rates), percentage-change bases correct (Q33/Q36 on Monday, Q34 on Tuesday), discount-before-VAT order explicitly stated and correctly keyed (Q21–Q24), and the without-replacement condition in Q32 is stated in the question.

## Verdict

**Fit as keyed: 36/36 correct, 0 hard errors, 0 ambiguous/unfit items.** The two observations above are cosmetic/design notes only and do not require any key or stem change before use.
