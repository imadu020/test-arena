# VERIFY — MDCAT Chemistry bank (11 Dec 2026)

Bank: `assets/data/mdcat-chemistry.json` — 50 original MCQs, 50 minutes,
negative marking 0 (PMDC rule), 11 topic tags (Stoichiometry 6, Atomic
Structure 6, Chemical Bonding 6, States of Matter 4, Thermochemistry 4,
Acids & Bases 4, Periodic Table 4, Organic Chemistry 9, Electrochemistry 3,
Chemical Equilibrium 2, Reaction Kinetics 2).

Method: questions authored with explanations, options rotated so the key
spread is A13 / B12 / C13 / D12, then a blind re-solve pass: the bank was
printed with answers stripped (question + four options only) and every item
solved independently from that list before comparing with the stored keys.

Result: **50/50 agreement** between blind re-solve and stored keys. No item
required correction. Numeric items re-derived in the blind pass include:
8.8/44 = 0.2 mol; 0.5 × 6.02×10²³ = 3.01×10²³; 2 mol H₂ → 36 g H₂O;
empirical formula CH₂O (1:2:1); 0.25/0.5 = 0.5 mol/dm³; 2n² = 18;
23−11 = 12 neutrons; pH 3 → 10⁻³; 0.01 M HCl → pH 2; S in H₂SO₄ = +6.

Own-result: `node tests/ownresult-11dec.mjs` drives this bank (plus Biology
and ECAT Mathematics) through the real UI — all-correct / all-wrong /
half-skipped, timer, score, topic table, full review truth — 48/48 passed.
