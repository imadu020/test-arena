# Blind Verification — NET Applied Sciences Mock Bank

**Bank:** `assets/data/net-applied-mock.json` (50 Q — Biology 25, Chemistry 15, English 10)
**Method:** Solved blind from question + options only, answers recorded before comparison with the keys. Chemistry numericals recomputed independently in Python (exact `Fraction` arithmetic where applicable). Biology judged at FSc Pre-Medical level — an item fails if it depends on a contested fact or has a defensible second option. English judged by hostile reading — a grammar item fails if more than one option is grammatically defensible. `NET_APPLIED_AUTHOR.md` was read only after all 50 items were solved and compared. The bank JSON was not edited.

## Per-item results

| # | Section | My answer | Key | Match |
|---|---|---|---|---|
| 1 | Biology | B — Mitochondrion | B | ✓ |
| 2 | Biology | A — Ribosomes | A | ✓ |
| 3 | Biology | C — Phospholipid bilayer with embedded proteins | C | ✓ |
| 4 | Biology | D — Starch | D | ✓ |
| 5 | Biology | A — Thymine | A | ✓ |
| 6 | Biology | B — Chloroplasts | B | ✓ |
| 7 | Biology | D — Cytoplasm | D | ✓ |
| 8 | Biology | C — Two genetically identical cells | C | ✓ |
| 9 | Biology | C — Haploid gametes | C | ✓ |
| 10 | Biology | D — 3 : 1 | D | ✓ |
| 11 | Biology | A — aa | A | ✓ |
| 12 | Biology | B — O negative | B | ✓ |
| 13 | Biology | D — Aorta | D | ✓ |
| 14 | Biology | C — Neurotransmitters | C | ✓ |
| 15 | Biology | B — Pancreas, and it lowers blood glucose | B | ✓ |
| 16 | Biology | A — Nephron | A | ✓ |
| 17 | Biology | B — Xylem, as water and minerals from the roots to the leaves | B | ✓ |
| 18 | Biology | D — Herbivores that feed on producers | D | ✓ |
| 19 | Biology | A — Decomposers | A | ✓ |
| 20 | Biology | C — Natural selection | C | ✓ |
| 21 | Biology | A — DNA free in the cytoplasm, with no membrane-bound nucleus | A | ✓ |
| 22 | Biology | C — Genetic material inside a protein coat, with no cytoplasm | C | ✓ |
| 23 | Biology | D — Bile, which emulsifies fats into small droplets | D | ✓ |
| 24 | Biology | B — Contracts and flattens | B | ✓ |
| 25 | Biology | C — B lymphocytes | C | ✓ |
| 26 | Chemistry | A — 1 mol | A | ✓ |
| 27 | Chemistry | B — 3.01 × 10²³ | B | ✓ |
| 28 | Chemistry | D — 100 g/mol | D | ✓ |
| 29 | Chemistry | D — 6 mol | D | ✓ |
| 30 | Chemistry | B — 0.50 mol/L | B | ✓ |
| 31 | Chemistry | C — 117 g | C | ✓ |
| 32 | Chemistry | A — Protons but different numbers of neutrons | A | ✓ |
| 33 | Chemistry | A — Transfer of electrons from sodium to chlorine | A | ✓ |
| 34 | Chemistry | D — 4 | D | ✓ |
| 35 | Chemistry | B — NaCl and H₂O | B | ✓ |
| 36 | Chemistry | C — –OH (hydroxyl) | C | ✓ |
| 37 | Chemistry | B — C₃H₈ | B | ✓ |
| 38 | Chemistry | C — Loss of electrons | C | ✓ |
| 39 | Chemistry | A — CH₂ | A | ✓ |
| 40 | Chemistry | D — Bent (V-shaped) | D | ✓ |
| 41 | English | D — unwilling and hesitant | D | ✓ |
| 42 | English | A — endured | A | ✓ |
| 43 | English | C — "A number of students were absent from the class yesterday." | C | ✓ |
| 44 | English | B — a ruler | B | ✓ |
| 45 | English | C — has won the trophy | C | ✓ (key is best answer — but see Defect 1) |
| 46 | English | B — the banyan tree was valued as a pleasant meeting place | B | ✓ |
| 47 | English | D — customers were attracted by the lower price | D | ✓ |
| 48 | English | A — without any foundation | A | ✓ |
| 49 | English | A — modern | A | ✓ |
| 50 | English | B — Bilal went out to play | B | ✓ (key is best answer — but see Defect 2) |

**Key agreement: 50/50.** Every keyed answer is the correct/best answer, and every blind answer matched the key.

## Independent recomputation (Chemistry numericals)

Recomputed from the problem parameters only, in Python with exact fractions:

- Q26: 18 g ÷ 18 g/mol = **1 mol** exactly ✓
- Q27: ½ × 6.02 × 10²³ = 301/100 × 10²³ = **3.01 × 10²³** ✓
- Q28: CaCO₃ = 40 + 12 + 3×16 = **100 g/mol** ✓
- Q29: 3 mol O₂ × (2 mol H₂O / 1 mol O₂) = **6 mol** ✓
- Q30: (1/4 mol) ÷ (1/2 L) = **1/2 = 0.50 mol/L** exactly ✓
- Q31: 2 × (23 + 35.5) = 2 × 58.5 = **117 g** ✓
- Q34: −log₁₀(1 × 10⁻⁴) = **4** ✓
- Q37: CₙH₂ₙ₊₂ with n = 3 gives H = 8 → **C₃H₈**; no other option fits the alkane formula for any n ✓
- Q39: C₂H₄ ÷ gcd(2,4)=2 → **CH₂** ✓
- Q10 (Biology, numerical-adjacent): Aa × Aa enumeration gives 3 dominant : 1 recessive phenotype ✓

All Biology facts checked as unambiguous at FSc Pre-Medical level (mitochondrion/ATP, base pairing, O-negative universal red-cell donor, bile emulsifies rather than digests, nephron, xylem, natural selection, prokaryote/virus structure, etc.). No Biology item depends on a contested fact and none has a defensible second option. All Chemistry conceptual keys (isotopes, ionic transfer, oxidation = loss of electrons, –OH, neutralisation products, bent H₂O) are likewise unique.

## Defect analysis — 2 defects (both English, both uniqueness failures under hostile reading; neither is a wrong key)

### Defect 1 — Q45 (collective-noun agreement): distractor "have won the trophy" is grammatically defensible in British English
Stem: *"After a close match, the team ___ ."* Key: **C — "has won the trophy."** The key is the expected FSc answer, but option **A — "have won the trophy"** is also defensible: British English (the standard Pakistani FSc teaching follows) permits plural agreement with collective nouns, and "the team have won…" is routine in British usage and sports reporting. Under the hostile-reading standard — a grammar item must have exactly one grammatically defensible option — this item fails, because a strong candidate can defend A.
**Recommended correction:** remove the singular/plural collective-noun contrast from the distractor set. E.g. replace option A with an unambiguously wrong form such as "have win the trophy" or "has winning the trophy", keeping C as the sole defensible completion. (Alternatively change the subject to an unambiguously singular noun, e.g. "the captain ___ the trophy" → "has won".)

### Defect 2 — Q50 (dangling modifier): distractor "out to play he went happily" also completes the sentence without a dangling modifier
Stem: *"Having finished his homework, ___."* Key: **B — "Bilal went out to play."** The key is correct, but option **C — "out to play he went happily"** is also a grammatically valid completion: the subject of the main clause is "he", and "he" is exactly the person who finished his homework, so the introductory participle phrase attaches to the subject and does **not** dangle. The fronted phrase "out to play" is stylistically awkward but does not change the subject or break the modifier rule. Under hostile reading the item therefore has two defensible completions and fails the uniqueness standard.
**Recommended correction:** replace option C with a completion whose subject genuinely cannot be the homework-finisher, e.g. "the dinner was served on the table" or "playtime was announced by his mother", so B is the only non-dangling completion.

### Non-defect observation (no action required)
- Q42 keys "endure" → "endured", the same lexeme in a different tense. The key is unambiguous and correct, but the item is trivially answerable by word-form matching alone. Not counted as a defect.

## Verdict

**NOT a clean 50/50.** All 50 keys are correct as best answers (50/50 key agreement, all numericals independently recomputed exact), but **2 items are defective** under the site's hostile-reading uniqueness standard and should be fixed before shipping:

1. **Q45** — replace distractor A ("have won the trophy") with an unambiguously ungrammatical form (BrE plural collective agreement makes A defensible).
2. **Q50** — replace distractor C ("out to play he went happily") with a completion whose subject cannot be the homework-finisher (C also completes the sentence without a dangling modifier).

No other defects. Biology 25/25 and Chemistry 15/15 fully confirmed; English keys 10/10 correct, with the 2 item-quality defects above.
