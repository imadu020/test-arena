# NEET-UG Bank — Blind Verification

**Bank:** `assets/data/neet-mock.json` — 60 questions (Physics 15, Chemistry 15, Biology: Botany 15 + Zoology 15), marking +4/−1 ratio (`negative: 0.25` against +1).

**Method:** Solved blind from question stem + options only, recording my own answer before comparison to the key. Physics/Chemistry numericals recomputed independently with exact arithmetic in Python. Biology items given a hostile NCERT Class 11–12 reading: an item was to fail if its key depended on a contested classification, an outdated NCERT statement, or if a second option was defensible at NCERT level. `NEET_AUTHOR.md` was read only after all solving and comparison were complete.

## Per-item results

| # | Section | My answer | Key | Match |
|---|---|---|---|---|
| 1 | Physics | A — 20 m/s (idx 0) | A — 20 m/s (idx 0) | ✓ |
| 2 | Physics | B — volt metre (V m) (idx 1) | B — volt metre (V m) (idx 1) | ✓ |
| 3 | Physics | C — 10 N (idx 2) | C — 10 N (idx 2) | ✓ |
| 4 | Physics | D — 100 J (idx 3) | D — 100 J (idx 3) | ✓ |
| 5 | Physics | A — (2/5)MR² (idx 0) | A — (2/5)MR² (idx 0) | ✓ |
| 6 | Physics | B — g/4 (idx 1) | B — g/4 (idx 1) | ✓ |
| 7 | Physics | C — 50% (idx 2) | C — 50% (idx 2) | ✓ |
| 8 | Physics | D — become twice the original (idx 3) | D — become twice the original (idx 3) | ✓ |
| 9 | Physics | A — 2 m (idx 0) | A — 2 m (idx 0) | ✓ |
| 10 | Physics | B — 0.40 m (idx 1) | B — 0.40 m (idx 1) | ✓ |
| 11 | Physics | C — one-fourth of its original value (idx 2) | C — one-fourth of its original value (idx 2) | ✓ |
| 12 | Physics | D — 36 W (idx 3) | D — 36 W (idx 3) | ✓ |
| 13 | Physics | A — qvB (idx 0) | A — qvB (idx 0) | ✓ |
| 14 | Physics | B — frequency is increased (idx 1) | B — frequency is increased (idx 1) | ✓ |
| 15 | Physics | C — 7.07 A (idx 2) | C — 7.07 A (idx 2) | ✓ |
| 16 | Chemistry | D — 22 g (idx 3) | D — 22 g (idx 3) | ✓ |
| 17 | Chemistry | A — 8 (idx 0) | A — 8 (idx 0) | ✓ |
| 18 | Chemistry | B — Na (idx 1) | B — Na (idx 1) | ✓ |
| 19 | Chemistry | C — trigonal pyramidal (idx 2) | C — trigonal pyramidal (idx 2) | ✓ |
| 20 | Chemistry | D — negative (idx 3) | D — negative (idx 3) | ✓ |
| 21 | Chemistry | A — shift towards ammonia formation (idx 0) | A — shift towards ammonia formation (idx 0) | ✓ |
| 22 | Chemistry | B — +6 (idx 1) | B — +6 (idx 1) | ✓ |
| 23 | Chemistry | C — CH₂ group (idx 2) | C — CH₂ group (idx 2) | ✓ |
| 24 | Chemistry | D — CₙH₂ₙ (idx 3) | D — CₙH₂ₙ (idx 3) | ✓ |
| 25 | Chemistry | A — 1.0 mol/L (idx 0) | A — 1.0 mol/L (idx 0) | ✓ |
| 26 | Chemistry | B — anode (idx 1) | B — anode (idx 1) | ✓ |
| 27 | Chemistry | C — rate constant only, not initial concentration (idx 2) | C — rate constant only, not initial concentration (idx 2) | ✓ |
| 28 | Chemistry | D — 3 (idx 3) | D — 3 (idx 3) | ✓ |
| 29 | Chemistry | A — hexadentate ligand (idx 0) | A — hexadentate ligand (idx 0) | ✓ |
| 30 | Chemistry | B — carboxyl of one + amino of other, loss of water (idx 1) | B — carboxyl of one + amino of other, loss of water (idx 1) | ✓ |
| 31 | Botany | C — ribosome (idx 2) | C — ribosome (idx 2) | ✓ |
| 32 | Botany | D — stroma of the chloroplast (idx 3) | D — stroma of the chloroplast (idx 3) | ✓ |
| 33 | Botany | A — cytoplasm (cytosol) (idx 0) | A — cytoplasm (cytosol) (idx 0) | ✓ |
| 34 | Botany | B — auxin produced at the shoot apex (idx 1) | B — auxin produced at the shoot apex (idx 1) | ✓ |
| 35 | Botany | C — vessels and tracheids of the xylem (idx 2) | C — vessels and tracheids of the xylem (idx 2) | ✓ |
| 36 | Botany | D — stem (idx 3) | D — stem (idx 3) | ✓ |
| 37 | Botany | A — 9 : 3 : 3 : 1 (idx 0) | A — 9 : 3 : 3 : 1 (idx 0) | ✓ |
| 38 | Botany | B — template read 3′ → 5′, RNA grows 5′ → 3′ (idx 1) | B — template read 3′ → 5′, RNA grows 5′ → 3′ (idx 1) | ✓ |
| 39 | Botany | C — Bacillus thuringiensis (idx 2) | C — Bacillus thuringiensis (idx 2) | ✓ |
| 40 | Botany | D — lichens (idx 3) | D — lichens (idx 3) | ✓ |
| 41 | Botany | A — constituent of the chlorophyll molecule (idx 0) | A — constituent of the chlorophyll molecule (idx 0) | ✓ |
| 42 | Botany | B — one male gamete with the two polar nuclei (idx 1) | B — one male gamete with the two polar nuclei (idx 1) | ✓ |
| 43 | Botany | C — live on land but depend on water for fertilisation (idx 2) | C — live on land but depend on water for fertilisation (idx 2) | ✓ |
| 44 | Botany | D — roots of a higher plant (idx 3) | D — roots of a higher plant (idx 3) | ✓ |
| 45 | Botany | A — large chloroplasts / Kranz anatomy (idx 0) | A — large chloroplasts / Kranz anatomy (idx 0) | ✓ |
| 46 | Zoology | B — liver (idx 1) | B — liver (idx 1) | ✓ |
| 47 | Zoology | C — increase, so air is drawn in (idx 2) | C — increase, so air is drawn in (idx 2) | ✓ |
| 48 | Zoology | D — sino-atrial node (SA node) (idx 3) | D — sino-atrial node (SA node) (idx 3) | ✓ |
| 49 | Zoology | A — glomerulus and Bowman's capsule (idx 0) | A — glomerulus and Bowman's capsule (idx 0) | ✓ |
| 50 | Zoology | B — Schwann cells (idx 1) | B — Schwann cells (idx 1) | ✓ |
| 51 | Zoology | C — Beta (β) cells (idx 2) | C — Beta (β) cells (idx 2) | ✓ |
| 52 | Zoology | D — ampullary region of the fallopian tube (idx 3) | D — ampullary region of the fallopian tube (idx 3) | ✓ |
| 53 | Zoology | A — sex-linked recessive disorder (idx 0) | A — sex-linked recessive disorder (idx 0) | ✓ |
| 54 | Zoology | B — analogous organs, convergent evolution (idx 1) | B — analogous organs, convergent evolution (idx 1) | ✓ |
| 55 | Zoology | C — hermaphrodite (idx 2) | C — hermaphrodite (idx 2) | ✓ |
| 56 | Zoology | D — plasma cells derived from B-lymphocytes (idx 3) | D — plasma cells derived from B-lymphocytes (idx 3) | ✓ |
| 57 | Zoology | A — sporozoite (idx 0) | A — sporozoite (idx 0) | ✓ |
| 58 | Zoology | B — Thermus aquaticus (idx 1) | B — Thermus aquaticus (idx 1) | ✓ |
| 59 | Zoology | C — carrying capacity of the habitat (idx 2) | C — carrying capacity of the habitat (idx 2) | ✓ |
| 60 | Zoology | D — actin filaments slide over myosin, sarcomere shortens (idx 3) | D — actin filaments slide over myosin, sarcomere shortens (idx 3) | ✓ |

**Score: 60/60 matches.**

## Independent numerical recomputation (Python, exact arithmetic)

- #1: √(2·10·20) = √400 = 20.0 m/s ✓
- #3: μₛmg = 0.5 × 2 × 10 = 10.0 N ✓
- #4: ½mv² = 0.5 × 2 × 10² = 100.0 J ✓
- #6: g′/g = (R/2R)² = 0.25 → g/4 ✓
- #7: η = 1 − 300/600 = 0.5 → 50% ✓
- #8: T ∝ √L, √4 = 2.0 → twice ✓
- #9: λ = 100/50 = 2.0 m ✓
- #10: f = 1/2.5 = 0.40 m ✓
- #11: F′/F = 1/2² = 0.25 → one-fourth ✓
- #12: P = 12²/4 = 36.0 W ✓
- #15: I_rms = 10/√2 ≈ 7.071 A → 7.07 A ✓
- #16: M(CO₂) = 12 + 2×16 = 44 g/mol; 0.5 × 44 = 22.0 g ✓
- #17: neutrons = 14 − 6 = 8 ✓
- #22: 2(+1) + x + 4(−2) = 0 → x = +6 ✓
- #25: M = 0.5 mol / 0.500 L = 1.0 mol/L ✓
- #28: pH = −log₁₀(10⁻³) = 3.0 ✓

All other Physics/Chemistry items are qualitative NCERT-standard facts (units of flux, sphere moment of inertia, Lorentz force qvB, photoelectric frequency dependence, periodic radius trend, NH₃ trigonal-pyramidal shape vs tetrahedral electron geometry, exothermic ΔH < 0, Le Chatelier pressure shift to the fewer-mole side, CH₂ homologous difference, alkene CₙH₂ₙ, galvanic anode oxidation, first-order t½ = 0.693/k independent of initial concentration, EDTA hexadentate, peptide-bond condensation) — each key is the sole defensible option.

## Defect analysis

**Key defects: none. No item fails.**

Biology hostile reading, item by item in groups:

- **Botany #31–45:** Every key is stable NCERT Class 11–12 fact — ribosome as protein-synthesis site, Calvin cycle in stroma, glycolysis in cytosol, auxin and apical dominance, xylem water conduction, potato tuber as modified stem (nodes/eyes), 9:3:3:1 dihybrid ratio under independent assortment, template 3′→5′ / RNA 5′→3′, Bt from *Bacillus thuringiensis*, lichens as bare-rock pioneers, Mg at the centre of chlorophyll, triploid endosperm from male gamete + secondary nucleus (two polar nuclei), bryophytes land-dwelling but water-dependent for fertilisation, mycorrhiza = fungus + roots of a higher plant, C₄ Kranz anatomy. No contested classification, no outdated NCERT statement, no second defensible option in any set.
- **Zoology #46–60:** Every key is stable NCERT fact — bile produced by the liver (stored in gall bladder), diaphragm contraction increasing thoracic volume drawing air in, SA node as pacemaker, glomerular filtration at Bowman's capsule, Schwann cells for PNS myelin (oligodendrocytes correctly reserved as the CNS distractor), insulin from β cells, fertilisation in the ampullary region of the fallopian tube, haemophilia as X-linked recessive, bird/insect wings as analogous/convergent, earthworm hermaphroditism, antibodies from B-derived plasma cells, sporozoite as the infective *Plasmodium* stage, Taq from *Thermus aquaticus*, K as carrying capacity, sliding-filament contraction with filament lengths and A-band unchanged. No second defensible option in any set.

Non-blocking observations (do **not** affect any key, no correction required):

1. **#55, distractor B** ("It has a closed circulatory system absent") is grammatically garbled. It is plainly not the correct statement — earthworms do have a closed circulatory system and are hermaphrodite — so the key remains unique and unambiguous. A wording tidy would improve polish only.
2. **#45, key wording** compresses Kranz anatomy as "large chloroplasts arranged in a wreath"; NCERT describes the wreath arrangement of large bundle-sheath cells rich in chloroplasts. The other three options (no chloroplasts, lenticels, night-only starch storage) are unambiguously false, so no second answer is defensible.
3. **#24** uses the standard NCERT acyclic-alkene formula CₙH₂ₙ for one double bond; this is the expected NEET-level reading and none of the other formulae is defensible for the item as set.
4. **Key-position pattern:** keys rotate 0,1,2,3 throughout, giving an exactly balanced 15/15/15/15 distribution. This is a distribution property, not a correctness defect — every key was independently derived before comparison.

Structure check: 60 items confirmed programmatically — Physics 15, Chemistry 15, Botany 15, Zoology 15, matching the stated blueprint and the +4/−1 ratio. The bank JSON was not edited.

## Verdict

**60/60 keys confirmed**
