# JEE Main Practice Bank — Author Notes

**Bank:** `assets/data/jee-main-mock.json` — slug `jee-main-mock`, 60 questions, 72 minutes, `negative: 0.25`.
**Status:** Authored, not committed (per brief). `build.py` was not edited.

## Blueprint sources

- `RESEARCH_WORLDWIDE2.md` §6.1 (this repo), checked 8 December 2026 against NTA's published pattern as reproduced from the official Information Bulletin; official site: https://jeemain.nta.nic.in (and https://nta.ac.in).
- Verified pattern used: JEE Main Paper 1 (B.E./B.Tech) = 75 questions / 300 marks / 180 minutes, computer-based. Per subject (Physics, Chemistry, Mathematics): 20 MCQ (Section A) + 5 numerical-value questions (Section B), all compulsory (the COVID-era Section B choice was discontinued from 2025). Marking +4 correct / −1 incorrect / 0 unattempted for MCQs. The research file flags "−1 on Section B numericals" as UNVERIFIED against the live bulletin PDF, so this bank makes no claim about Section B marking.
- Marking-ratio presentation follows the house style of `assets/data/ecat-mathematics.json`: the engine stores +1 per correct answer, so `negative` is 0.25 and the intro states the real +4/−1 scheme and that the mock applies exactly the same ratio.

## Honest-format disclosure (in the bank's intro)

The intro states plainly that:

1. The real paper also contains 5 numerical-value questions per subject (15 total), which are part of the real paper and cannot be reproduced in this MCQ-only format.
2. This bank is therefore the 60-question MCQ portion only. Its 72-minute limit is the time set for this bank in the authoring brief (1.2 min/question) — a brisker training pace than the real paper's overall average of 180 min / 75 questions; candidates should not treat the timing as a replica of a full Paper 1 sitting.
3. Scores here are out of the MCQ portion only and cannot be converted into an official percentile or NTA score.
4. All questions are original to Test Arena; no actual JEE question has been copied or paraphrased.

## Per-subject topic map

### Physics (Q1–20)
Kinematics (projectile range) · Laws of Motion (friction on an incline) · Work, Energy and Power (spring energy) · Rotational Motion (disc KE) · Gravitation (orbital speed scaling) · Oscillations (SHM maximum acceleration) · Waves (Doppler effect) · Thermodynamics (Carnot efficiency) · Electrostatics (dipole axial field) · Capacitance (series combination, stored energy) · Current Electricity (series–parallel circuit) · Magnetism (proton cyclotron radius) · Electromagnetic Induction (Faraday's law) · Alternating Current (LC resonance) · Ray Optics (lens formula) · Dual Nature of Radiation (photoelectric equation) · Atoms (Bohr/Balmer transition) · Mechanical Properties of Fluids (Bernoulli) · Units and Measurement (error propagation) · Mechanical Properties of Solids (Young's modulus).

### Chemistry (Q21–40)
Mole Concept and Stoichiometry (limiting reagent) · Atomic Structure (de Broglie wavelength) · Periodic Table and Periodicity (ionisation-energy anomaly Mg > Al) · Chemical Bonding (MO bond order of O₂⁺) · States of Matter (gas density at STP) · Thermodynamics (Hess's law) · Equilibrium (buffer pH, Henderson–Hasselbalch) · Redox Reactions (oxidation number) · Solutions (osmotic pressure) · Electrochemistry (standard cell emf) · Chemical Kinetics (first-order half-life) · Solid State (fcc unit cell) · Coordination Compounds (spin-only magnetic moment, high-spin Fe²⁺) · Organic Acids and Bases (pKa ordering) · Hydrocarbons (Markovnikov addition) · Haloalkanes (SN1 reactivity) · Alcohols, Phenols and Ethers (bromination of phenol) · Aldehydes and Ketones (Cannizzaro reaction) · Amines (aqueous basicity order) · Biomolecules (reducing vs non-reducing sugars).

### Mathematics (Q41–60)
Complex Numbers (principal argument) · Quadratic Equations (discriminant condition) · Sequences and Series (AP sum) · Binomial Theorem (coefficient extraction) · Permutations and Combinations (committee with a restriction) · Probability (Bayes' theorem) · Matrices and Determinants (triangular determinant) · Limits (standard trigonometric limit) · Application of Derivatives (local maximum) · Definite Integration (integration by parts; ∫ dx/(1+x²)) · Application of Integrals (area between curves) · Differential Equations (separable, with initial condition) · Vector Algebra (angle between vectors) · Three-Dimensional Geometry (point-to-plane distance) · Conic Sections (circle radius; ellipse eccentricity) · Trigonometric Equations (solution count in [0, 2π]) · Statistics (variance) · Relations and Functions (inverse function).

## Self-check notes

- **Counts:** 60 questions total — exactly 20 Physics, 20 Chemistry, 20 Mathematics, matching the MCQ (Section A) counts of the real Paper 1 blueprint.
- **Key balance:** verified programmatically — each subject has exactly 5 keys at each position (0, 1, 2, 3). No subject favours a position.
- **Numerical verification:** every numerical item was solved exactly by hand during authoring and the full working is shown in its `explain` field. Spot values: projectile range 38.4 m; incline acceleration 2.0 m/s²; spring launch speed 2.0 m/s; disc KE 12.5 J; dipole field 4.5 × 10⁴ N/C; series-capacitor energy 60 μJ; proton radius ≈ 2.1 mm; induced emf 4.0 V; resonant frequency ≈ 159 Hz; photoelectron KE 1.0 eV; Balmer-α wavelength ≈ 656 nm; Bernoulli pressure drop 6000 Pa; extension 1.0 mm; NH₃ yield 34 g (N₂ limiting); de Broglie wavelength ≈ 0.73 nm; ΔHf(CO) = −110 kJ/mol; buffer pH 5.74; osmotic pressure ≈ 2.46 atm; E°cell = +1.10 V; t½ = 30 min; μ(Fe²⁺, high-spin) ≈ 4.90 BM; Bayes posterior 0.60; committee count 74; ∫₀¹ x·eˣ dx = 1; area between curves 1/6; point-to-plane distance √3; circle radius 5; ellipse e = √7/4; variance 2.
- **Single-key check:** each item was checked for exactly one defensible answer. Known trap items were designed so distractors fail on a stated ground (e.g. Mg/Al ionisation-energy order, fructose reducing Fehling's solution while sucrose does not, aqueous basicity peaking at the secondary amine, sign/discriminant conditions for distinct roots).
- **Originality:** all items were written from the syllabus topics, not adapted from any past JEE paper; standard textbook-style numerical setups use fresh numbers and combinations.
- **Format check:** JSON validates; every question has exactly 4 options, a 0-based `answer`, a non-empty `explain`, and a `topic`. Top-level fields match the required format: `slug`, `title`, `intro`, `minutes` (72), `negative` (0.25), `questions`.
- **Known limitation (disclosed in the intro, not hidden):** the real paper's 15 numerical-value questions are absent by engine design, so this bank cannot predict a percentile or NTA score.
