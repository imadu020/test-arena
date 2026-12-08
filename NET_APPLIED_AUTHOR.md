# NET Applied Sciences Bank — Authoring & Verification Notes

Authored 8 Dec 2026 for the Test Arena worldwide expansion, from the verified official
pattern in `RESEARCH_WORLDWIDE2.md` §3 (NUST official sources only). All 50 questions are
original to Test Arena, written in the style of NUST's official CBNET demo. No question is
copied from the official demo, any past paper, or any prep source — NUST does not publish
past papers, and the bank intro says so honestly.

## Bank written

| File | Slug | Questions | Minutes | Negative | Sections |
|---|---|---|---|---|---|
| `assets/data/net-applied-mock.json` | `net-applied-mock` | 50 | 45 | 0 | Biology 25 · Chemistry 15 · English 10 |

The real NET-Applied Sciences paper is a **separate** 200-MCQ / 180-minute paper with
**no negative marking**, sat by HSSC Pre-Medical candidates for BS Biotechnology,
Environmental Science, Agriculture, Food Science & Technology, Bioinformatics, Chemistry
and Physics. This bank keeps the official weights (Biology 50% · Chemistry 30% ·
English 20%) at quarter scale and the NET pace (45 minutes for 50 questions). The intro
states the scale note honestly, mirroring the NET-Engineering bank's wording. Topic
values in the JSON are exactly `Biology`, `Chemistry`, `English`.

**Topic emphasis**
- Biology (FSc Pre-Medical level): cell biology (mitochondrion, ribosomes, membrane
  structure, enzymes, DNA base pairing), photosynthesis & respiration sites, mitosis vs
  meiosis, genetics (monohybrid ratio, homozygous recessive), human physiology (heart /
  aorta, synapse, insulin, nephron, digestion & bile, diaphragm, antibodies), plant
  transport (xylem), ecosystems (primary consumers, decomposers) and evolution
  (natural selection), bacteria vs viruses.
- Chemistry: stoichiometry & the mole (moles from mass, Avogadro's number, molar mass
  of CaCO₃, reaction mole ratio, molarity, mass of 2 mol NaCl), atomic structure
  (isotopes), bonding (ionic transfer in NaCl, shape of H₂O), acids/bases (pH from
  [H⁺], neutralisation products), organic basics (alcohol functional group, alkane
  general formula, empirical formula) and redox (oxidation = loss of electrons).
- English (SAT pattern, as in the NET-Engineering bank): vocabulary in context ×3,
  sentence correction ×3 (agreement with *a number of*, collective-noun agreement,
  dangling modifier), parallelism ×1, passage comprehension ×2, antonym ×1.

## How every key was verified

Every key was checked by a **second, independent route in code** (`/tmp/verify_applied.py`
run against the shipped JSON; result: **0 fails**), not by re-reading the draft:

- **Closed-form recomputation** — each numerical was recomputed from its problem
  parameters in Python: 18 g H₂O = 18/18 = 1 mol; 0.5 × 6.02×10²³ = 3.01×10²³ molecules;
  CaCO₃ = 40 + 12 + 3×16 = 100 g/mol; 3 mol O₂ → 6 mol H₂O from the equation ratio;
  molarity via `Fraction` (0.25 mol / 0.500 L = 0.50 mol/L exactly); 2 mol NaCl =
  2 × 58.5 = 117 g; pH = −log₁₀(10⁻⁴) = 4.
- **Algorithmic uniqueness checks** — the alkane item was verified by testing every
  option against CₙH₂ₙ₊₂ (only C₃H₈ fits); the monohybrid phenotypic ratio was
  brute-forced by enumerating all four Aa × Aa allele combinations (3 dominant :
  1 recessive).
- **Biology / conceptual keys** — verified against the FSc-level principle stated in
  each explanation (complementary base pairing, haploid gametes restoring diploidy at
  fertilisation, O-negative as universal red-cell donor, bile emulsifying — not
  digesting — fat).
- **English** — keys rest on the cited grammar rule / passage evidence, quoted or
  paraphrased in each explanation (context clue inside each vocabulary stem; passage
  details support only the keyed inference).
- **Structure** — schema asserted exactly (`slug/title/intro/minutes/negative/questions`;
  per question `q/options/answer/explain/topic`); exactly 4 distinct options per
  question; answer index in 0–3; section counts exact (25/15/10); no duplicated
  question text within the bank **or across any other bank in `assets/data/`**
  (checked programmatically against the whole fleet).
- **Answer-position balance** — A 13 · B 13 · C 12 · D 12, achieved by swapping the
  keyed option with an existing distractor slot (distractor sets and explanations
  unchanged; no explanation references an option letter), then re-verified: all keys
  still match their recomputed values.

## Drafting defects caught and fixed in my own draft — 3

1. **Present-perfect + "yesterday" trap in my own key.** The collective-noun item
   originally keyed "has won the trophy yesterday" — present perfect with a definite
   past-time adverb is itself ungrammatical, which would have made the key
   indefensible. Stem and options rewritten so exactly one option ("has won the
   trophy") is correct.
2. **Duplicated generic stem.** "Choose the grammatically correct sentence:" already
   appears in the NET-Engineering bank. Reworded twice (the first rewording also
   existed in other banks) to "Select the one sentence below that is grammatically
   correct:", confirmed unique across the fleet.
3. **Duplicated antonym item.** "OPPOSITE of SCARCE" already appears in the
   NET-Business bank. Replaced with "OPPOSITE of ANCIENT" (key: modern), keeping the
   same answer position; balance unchanged.

No wrong keys were found: all numerical and genetics keys matched their independent
recomputation on the first verification pass.

## Proposed catalogue metadata

| Slug | Name | One-line blurb | Meta line |
|---|---|---|---|
| `net-applied-mock` | NET Applied Sciences Mock Test (NUST pattern) | A 50-question practice bank in the exact NET-Applied Sciences section weights — the paper NUST uses for Biotechnology, Environmental Science, Agriculture, Food Science, Bioinformatics, Chemistry and Physics admissions. | 50 questions · 45 minutes · no negative marking |

Catalogue note: this belongs under the existing `net` exam category (NUST Entry Test)
alongside `net-engineering-mock` and `net-past-paper-pattern`; NET-Applied Sciences is
one of NUST's five separate NET papers (see `RESEARCH_WORLDWIDE2.md` §3.1). Pattern
facts: https://nust.edu.pk/admissions/undergraduates/subjects-included-in-net-with-weightings/
