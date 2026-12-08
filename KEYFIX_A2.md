# KEYFIX A2 — Full Answer-Key Verification (Workstream A2)

Date: 8 Dec 2026 · Worker: A2 · Banks owned: `mdcat-biology.json`, `inter-physics.json`, `matric-maths.json`
Method: every question independently solved/verified. Maths & physics numericals computed with Python/sympy (working shown below), not eyeballed. Uncertain biology facts checked against standard textbook sources via web search (reducing sugars; CO₂ transport shares). Indices below are 1-based question numbers in each bank's `questions` array. No `build.py` run, no commit — coordinator integrates.

## Headline result

| Bank | Checked | CORRECT | WRONG KEY | BAD QUESTION | EXPLANATION WRONG | Fixes applied |
|---|---|---|---|---|---|---|
| mdcat-biology | 50/50 | 47 | 0 | 1 (Q44) | 2 (Q5, Q26) | 3 |
| inter-physics | 50/50 | 48 | 0 | 0 | 2 (Q6, Q15) | 2 |
| matric-maths | 50/50 | 49 | 0 | 1 (Q17) | 0 | 1 |
| **Total** | **150/150** | **144** | **0** | **2** | **4** | **6** |

**No wrong answer keys were found in any of the three banks** — every marked `answer` index points at the genuinely correct option. All 6 defects were in question wording or explanations; no `answer` index was changed, no question needed replacement, and each bank still holds exactly 50 questions with the original JSON schema (`q / options / answer / topic / explain`).

---

## Bank 1 — mdcat-biology.json (50/50 checked)

Counts: CORRECT 47 · WRONG KEY 0 · BAD QUESTION 1 · EXPLANATION WRONG 2. Error rate (any defect): 3/50 = 6%.

### Fixes

1. **Q5 — Cell Structure & Function — EXPLANATION WRONG (minor, fixed)**
   Key (Mitochondrion, idx 2) is correct. The explanation placed both the Krebs cycle and oxidative phosphorylation "on its inner membrane". Fact: the Krebs (citric acid) cycle runs in the mitochondrial **matrix**; only the electron-transport chain / oxidative phosphorylation sits on the inner membrane (cristae). Explanation rewritten accordingly.

2. **Q26 — Gaseous Exchange — EXPLANATION WRONG (fixed)**
   Key (Bicarbonate ions in plasma, idx 2) is correct. The explanation claimed "About 85% of CO₂ travels as bicarbonate". The standard textbook breakdown of CO₂ *transport* (NCERT/FSc level, confirmed by search of CK-12/NCERT-aligned sources) is ≈70% as bicarbonate ions, ≈20–25% as carbamino compounds on haemoglobin, ≈7–10% dissolved. (Higher figures of ~85–88% in some physiology texts refer to bicarbonate's share of total blood CO₂ *content*, a different measure; the bank's sentence was about transport, so 85% was wrong in context.) Explanation rewritten with the ≈70% transport figure and the other two routes named.

3. **Q44 — Genetics — BAD QUESTION (ambiguous/reversed wording; key correct, question repaired)**
   Original: "The DNA base that pairs with adenine in RNA during transcription is:" — as written it asks for a *DNA* base pairing with adenine *in RNA*, which reverses the actual pairing (it is the DNA template's adenine that pairs with uracil in the new RNA strand). The intended key (Uracil, idx 1) was the only sensible answer, but the wording taught the wrong picture. Question minimally rewritten to: "During transcription, the base in the new RNA strand that pairs with adenine in the DNA template is:" — same topic, same options, same key, explanation already stated the correct relationship and was left unchanged.

### Spot-verifications of note (all CORRECT)
- Q3 (reducing sugar = Glucose): verified by search — sucrose is the textbook non-reducing disaccharide, and starch/cellulose are treated as non-reducing (a single reducing end per polysaccharide chain is negligible; starch gives no Benedict's reaction). Key correct.
- Q16 (amylase → maltose), Q18 (CO₂ fixed onto RuBP → PGA, first stable product), Q20 (oxidative phosphorylation = most ATP), Q30 (O⁻ = universal donor: no A, B or Rh(D) antigens), Q43 (Tt × Tt → 1/4 tt dwarf), Q45 (haemophilia = X-linked recessive), Q49 (mutation = ultimate source of new variation), Q50 (appendix = vestigial, standard textbook treatment) — all confirmed against standard facts.
- All remaining questions (Q1–2, 4, 6–15, 17, 19, 21–25, 27–29, 31–42, 46–48) verified CORRECT with correct explanations.

---

## Bank 2 — inter-physics.json (50/50 checked)

Counts: CORRECT 48 · WRONG KEY 0 · BAD QUESTION 0 · EXPLANATION WRONG 2. Error rate: 2/50 = 4%.

### Fixes

1. **Q6 — Electrostatics — EXPLANATION WRONG (fixed)**
   Key (inserting a dielectric increases capacitance, idx 0) is correct: C → κC. But the explanation justified it with "so more charge can be stored at the same voltage" — false for the question as asked, which specifies an **isolated** (disconnected) capacitor: its charge Q is fixed, so the voltage *falls* (V = Q/C). Explanation rewritten to state the isolated case correctly.

2. **Q15 — Electromagnetism — EXPLANATION WRONG (overstatement, fixed)**
   Key (magnetic force does no work, idx 3) is correct: F ⊥ v always. The explanation ended "the particle moves in a circle" — only true when v ⊥ B; with a velocity component parallel to B the path is a helix. Explanation qualified accordingly.

### Numerical / formula working (computed, not eyeballed)
- **Q10 (Current Electricity):** 2 Ω ∥ 4 Ω → 1/R = 1/2 + 1/4 = 3/4 → **R = 4/3 Ω** ✓ (key idx 0).
- **Q23 (AC):** V(rms) = V₀/√2; check of the explanation's example: 220 × √2 = 311.1 V peak ✓ (key idx 3).
- **Q45 (Nuclear):** after 3 half-lives, fraction = (1/2)³ = **1/8** ✓ (key idx 1).
- Formula keys verified symbolically: Q2 (Coulomb inverse-square → 1/4), Q4 (C = ε₀A/d), Q8 (R = ρL/A → doubles), Q13 (V = E − Ir), Q14 (F = BIL sinθ, θ=90°), Q17 (cyclotron f = qB/2πm, independent of v), Q18 (τ = NIAB sinθ max when coil plane ∥ B), Q19 (qE = qvB → v = E/B), Q20 (ε = −N ΔΦ/Δt), Q24 (X_L = 2πfL), Q33 (E = hf), Q34 (hf = φ + KE_max), Q36 (λ = h/mv), Q38 (h unit = J·s), Q39 (mvr = nh/2π), Q41 (ground state −13.6 eV), Q49 (N = N₀e^(−λt)), Q50 (binding-energy peak near iron, A≈56). All CORRECT.
- All remaining conceptual questions (Q1, 3, 5, 7, 9, 11, 12, 16, 21, 22, 25–32, 35, 37, 40, 42–44, 46–48) verified CORRECT with correct explanations.

---

## Bank 3 — matric-maths.json (50/50 checked)

Counts: CORRECT 49 · WRONG KEY 0 · BAD QUESTION 1 · EXPLANATION WRONG 0. Error rate: 1/50 = 2%.

### Fix

1. **Q17 — Variations — BAD QUESTION (two correct options; repaired, key unchanged)**
   Original: "In the proportion a : b = c : d, the product of the extremes **equals**:" with options including both `b × c` (idx 1) and `a × d` (idx 2, the key). Because the proportion rule is exactly a×d = b×c, **both** options are true answers to "equals" — a×d trivially, and b×c by the rule itself. Question minimally rewritten to ask for the expression rather than an equal value: "In the proportion a : b = c : d, **which expression gives the product of the extremes?**" Now `a × d` (extremes = first and last terms) is uniquely correct; `b × c` is the product of the means. Key (idx 2) and explanation unchanged.

### Full numerical working (all computed with Python/sympy)
- Q1: x² − 5x + 6 = (x−2)(x−3) → roots {2, 3} ✓
- Q2: 2x² + 4x − 6 = 0 → roots {1, −3} ✓
- Q3: sum of roots = −b/a = 7/3 ✓ · Q4: product = c/a = −4 ✓
- Q5: roots 4, −5 → sum −1, product −20 → x² + x − 20 = 0 ✓ (check: solving it returns −5, 4)
- Q6: discriminant = (−4)² − 4(1)(4) = 16 − 16 = 0 ✓
- Q7: equal roots → k² − 4(9) = 0 → k = ±6 ✓
- Q8: (x+3)² = x² + 6x + 9 → x² + 6x = (x+3)² − 9 ✓
- Q10: α+β = 3 ✓ · Q11: αβ = 1 ✓
- Q12: 1/α + 1/β = (α+β)/αβ = (−5/2)/(3/2) = −5/3 ✓
- Q13: reciprocal-roots equation via x → 1/x: 2x² + 4x + 1 = 0 ✓ (sympy: its roots are exactly the reciprocals of the original's)
- Q14: discriminant = (−3)² − 4(5)(2) = 9 − 40 = −31 ✓
- Q15: k = 12/4 = 3 → y = 3×7 = 21 ✓ · Q16: xy = 30 → y = 30/10 = 3 ✓
- Q18: 3×20 = 5x → x = 12 ✓ · Q20: componendo-dividendo → (c+d)/(c−d) ✓
- Q21: sympy apart: 1/(x(x+1)) = 1/x − 1/(x+1) ✓
- Q22: sympy apart: (5x+1)/((x+1)(x−2)) = (4/3)/(x+1) + (11/3)/(x−2) — the explanation's A = 4/3, B = 11/3 ✓
- Q25: cover-up at x = 1: A = (3−5)/(1+2) = −2/3 ✓ (full apart confirms −(2/3)/(x−1) + (11/3)/(x+2))
- Q26: A ∩ B = {2, 3} ✓ · Q27: A′ = {1, 3, 5, 7} ✓ · Q29: f(4) = 12 − 2 = 10 ✓ · Q30: domain {1, 3, 5} ✓ · Q31: (A ∪ B)′ = A′ ∩ B′ ✓
- Q33: mean = 108/6 = 18 ✓ · Q34: median = 9 ✓ · Q35: mode = 5 (×3) ✓ · Q36: median = (10+12)/2 = 11 ✓ · Q37: range = 21 − 6 = 15 ✓ · Q38: sum = 12×6 = 72 ✓
- Q40: half-chord = √(5² − 3²) = √16 = 4 → chord = 8 cm ✓ · Q42: external touch → 4 + 6 = 10 cm ✓
- Q45: sin 30° = 1/2 ✓ · Q46: tan 45° = 1 ✓ · Q47: sin²θ + cos²θ = 1 ✓ · Q49: 3-4-5 triangle → cos θ = 4/5 ✓
- Remaining theory questions (Q9, 19, 23, 24, 28, 32, 39, 41, 43, 44, 48, 50) verified CORRECT.

---

## Unverifiable / judgement notes (stated honestly)
- Nothing was left unverified: all 150 keys were decided. Two items rest on textbook convention rather than a single universal figure, and are recorded here so the coordinator can see the judgement:
  - Biology Q26: CO₂-as-bicarbonate share is quoted as ~70% (of transported CO₂, NCERT/FSc convention) up to ~85–88% (of total blood CO₂ content, some physiology texts). The key was never in doubt; the explanation now uses the transport convention, which matches the question's framing.
  - Biology Q50: "appendix is vestigial" is the standard school/MDCAT textbook treatment (some modern literature assigns it immune/gut-flora roles); key retained as CORRECT at this syllabus level.
- Working-tree note: `git diff` also shows edits in `css-english.json`, `fpsc-general-knowledge.json` and `ppsc-general-knowledge.json` — those belong to parallel workstreams, not A2. A2 touched only its three banks plus this log.
