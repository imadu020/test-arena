# NEET-UG Practice Bank — Author Notes

**Deliverable:** `assets/data/neet-mock.json` — slug `neet-mock`, title "NEET-UG Practice Mock Test"
**Status:** authored only. `build.py` was NOT edited and nothing was committed. The bank is not wired into the site until the parent adds the slug to `build.py`'s mock list.

## Blueprint applied

Source: `RESEARCH_WORLDWIDE2.md` §6.2 (NTA official pattern, verified substance from the NEET (UG) 2026 Information Bulletin as reproduced by trackers; official site https://neet.nta.nic.in).

- Real NEET-UG: 180 questions / 720 marks / 180 minutes, pen-and-paper (OMR), all compulsory — Physics 45, Chemistry 45, Biology 90 (Botany + Zoology). Marking +4 / −1 / 0 unattempted.
- This bank scales the blueprint by exactly 1/3, preserving proportions: **60 questions / 60 minutes** — Physics 15, Chemistry 15, Biology 30 (Botany 15 + Zoology 15).
- Marking ratio preserved the same way as `assets/data/ecat-mathematics.json`: `negative: 0.25` against +1 per correct answer (= the real +4/−1 ratio). The intro states this explicitly.
- Syllabus level: NCERT Class 11–12 (NEET-UG is NCERT-based) — stated in the intro.

## Honesty / originality

- Every question is **original to Test Arena**, written for this bank. No item is copied from, or presented as, a real NEET question.
- Per RESEARCH_WORLDWIDE2.md §6.2 and §9 (row 9): the NTA does **not** officially publish past-paper question booklets (answer keys only, plus the 2020 exception); third-party "NEET past paper PDFs" are scans/reconstructions and are never endorsed as official. The intro therefore says plainly that nothing here is a real or previous-year NEET question.
- The intro also states that a score on this shortened 60-question practice set **cannot be converted** into an official NEET score, rank, percentile or admission prediction.

## Topic map (60 items, in file order)

| # | Section | Topics |
|---|---|---|
| 1–15 | Physics | Kinematics (free fall), Units/Electrostatics, Friction, Work & Energy, Rotational Motion, Gravitation, Thermodynamics (Carnot), Oscillations (pendulum), Waves, Ray Optics (lens power), Electrostatics (Coulomb), Current Electricity (power), Magnetism (Lorentz force), Dual Nature (photoelectric), Alternating Current (rms) |
| 16–30 | Chemistry | Mole Concept, Atomic Structure, Periodic Table, Chemical Bonding (NH₃ shape), Thermodynamics (ΔH sign), Equilibrium (Le Chatelier), Redox (oxidation number), Organic Basics (homologous series), Hydrocarbons (alkene formula), Solutions (molarity), Electrochemistry (galvanic anode), Kinetics (first-order half-life), Ionic Equilibrium (pH), Coordination Compounds (EDTA), Biomolecules (peptide bond) |
| 31–45 | Biology — Botany | Cell Biology (ribosome), Photosynthesis (Calvin cycle), Respiration in Plants (glycolysis), Plant Hormones (auxin), Transport (xylem), Morphology (potato tuber), Inheritance (dihybrid ratio), Molecular Basis (transcription direction), Biotechnology (Bt cotton), Succession (lichens), Mineral Nutrition (Mg/chlorophyll), Sexual Reproduction (double fertilisation), Plant Kingdom (bryophytes), Mycorrhiza, C₄ Photosynthesis (Kranz anatomy) |
| 46–60 | Biology — Zoology | Digestion (bile), Breathing (diaphragm), Circulation (SA node), Excretion (glomerulus), Neural (Schwann cells), Endocrine (insulin/β cells), Human Reproduction (fertilisation site), Human Genetics (haemophilia), Evolution (analogous organs), Animal Kingdom (earthworm), Immunity (plasma cells), Health & Disease (Plasmodium sporozoite), Biotechnology (Taq polymerase), Populations (carrying capacity K), Locomotion (sliding filament) |

Each item's `topic` field in the JSON carries its section prefix (`Physics —`, `Chemistry —`, `Biology (Botany) —`, `Biology (Zoology) —`), so section membership is machine-checkable from the file itself.

## Self-checks performed

1. **Counts:** 60 questions total; Physics 15, Chemistry 15, Botany 15, Zoology 15 (verified programmatically from the `topic` prefixes and file order).
2. **Format:** valid JSON (`json.tool` passes); every item has exactly 4 distinct options, a 0-based `answer` in 0–3, a non-empty `explain` and `topic`; no duplicate question stems. Top-level fields exactly per spec: `slug`, `title`, `intro`, `minutes: 60`, `negative: 0.25`, `questions`.
3. **Key balance:** overall answer positions are exactly **15 / 15 / 15 / 15** across positions 0–3; each 15-question section is 4/4/4/3 in a rotated pattern, so no section favours one letter.
4. **Numericals recomputed independently:**
   - Physics: free-fall speed √(2·10·20) = 20 m/s; friction 0.5·2·10 = 10 N; KE ½·2·10² = 100 J; Carnot 1 − 300/600 = 50%; λ = 100/50 = 2 m; f = 1/2.5 = 0.40 m; P = 12²/4 = 36 W; Irms = 10/√2 ≈ 7.07 A; g at h = R → g/4 (inverse square).
   - Chemistry: CO₂ mass 0.5 × 44 = 22 g; neutrons in ¹⁴C = 14 − 6 = 8; S in H₂SO₄ = +6 (2(+1) + x + 4(−2) = 0); molarity 0.5 mol / 0.500 L = 1.0 M; pH of 10⁻³ M HCl = 3.
5. **Biology accuracy pass:** facts kept to stable NCERT Class 11–12 content (e.g. SA node as pacemaker, sporozoite as the infective Plasmodium stage, triploid endosperm from male gamete + secondary nucleus, Kranz anatomy, Schwann cells in the PNS). Deliberately avoided contested or reclassified material (no changing-taxonomy traps, no disputed physiology values), and each distractor set leaves exactly one defensible key.
6. **Known judgement calls:** NH₃ is keyed "trigonal pyramidal" (molecular shape) with "tetrahedral" as the electron-geometry distractor — the standard NCERT distinction, and the explanation states it. Earthworm item keys hermaphroditism; its distractors are plainly false statements, so the key is unique.

## Files

- [assets/data/neet-mock.json](sandbox://workspace/test-arena/assets/data/neet-mock.json) — the bank (60 Q)
- This file: `NEET_AUTHOR.md` (repo root)
