# Blind Verification — JEE Main Practice Bank (`assets/data/jee-main-mock.json`)

**Method:** All 60 items were solved blind from question + options only (the author
notes in `JEE_AUTHOR.md` were not read until after every item was solved and recorded).
Every numerical item was then recomputed independently with exact/symbolic arithmetic
(Python + SymPy via exec) — integrals, limits, probability, mechanics, electrostatics,
thermodynamics, equilibrium and stoichiometry included — and units and sign conventions
were checked. Conceptual items were read hostilely: an item fails if a second option is
defensible under any standard interpretation. The bank JSON was not edited.

## Per-item results

| # | Topic | My answer | Key | Match |
|---|-------|-----------|-----|-------|
| 1 | Physics — Kinematics (projectile range) | 38.4 m (opt 0) | 38.4 m (opt 0) | ✓ |
| 2 | Physics — Laws of Motion (incline friction) | 2.0 m/s² (opt 1) | 2.0 m/s² (opt 1) | ✓ |
| 3 | Physics — Work, Energy and Power (spring) | 2.0 m/s (opt 2) | 2.0 m/s (opt 2) | ✓ |
| 4 | Physics — Rotational Motion (disc KE) | 12.5 J (opt 3) | 12.5 J (opt 3) | ✓ |
| 5 | Physics — Gravitation (orbital speed) | v₀/2 (opt 1) | v₀/2 (opt 1) | ✓ |
| 6 | Physics — Oscillations (SHM a_max) | 0.99 m/s² (opt 2) | 0.99 m/s² (opt 2) | ✓ |
| 7 | Physics — Waves (Doppler) | 531 Hz (opt 3) | 531 Hz (opt 3) | ✓ |
| 8 | Physics — Thermodynamics (Carnot) | 25% (opt 0) | 25% (opt 0) | ✓ |
| 9 | Physics — Electrostatics (dipole axial field) | 4.5 × 10⁴ N/C (opt 2) | 4.5 × 10⁴ N/C (opt 2) | ✓ |
| 10 | Physics — Capacitance (series energy) | 60 μJ (opt 3) | 60 μJ (opt 3) | ✓ |
| 11 | Physics — Current Electricity | 3 A (opt 0) | 3 A (opt 0) | ✓ |
| 12 | Physics — Magnetism (proton radius) | 2.1 mm (opt 1) | 2.1 mm (opt 1) | ✓ |
| 13 | Physics — Electromagnetic Induction | 4.0 V (opt 3) | 4.0 V (opt 3) | ✓ |
| 14 | Physics — Alternating Current (resonance) | 159 Hz (opt 0) | 159 Hz (opt 0) | ✓ |
| 15 | Physics — Ray Optics (lens) | 60 cm (opt 1) | 60 cm (opt 1) | ✓ |
| 16 | Physics — Dual Nature (photoelectric) | 1.0 eV (opt 2) | 1.0 eV (opt 2) | ✓ |
| 17 | Physics — Atoms (Balmer-α) | 656 nm (opt 0) | 656 nm (opt 0) | ✓ |
| 18 | Physics — Fluids (Bernoulli) | 6000 Pa (opt 1) | 6000 Pa (opt 1) | ✓ |
| 19 | Physics — Units and Measurement (errors) | 7% (opt 2) | 7% (opt 2) | ✓ |
| 20 | Physics — Solids (Young's modulus) | 1.0 mm (opt 3) | 1.0 mm (opt 3) | ✓ |
| 21 | Chemistry — Stoichiometry (limiting reagent) | 34 g (opt 2) | 34 g (opt 2) | ✓ |
| 22 | Chemistry — Atomic Structure (de Broglie) | 0.73 nm (opt 0) | 0.73 nm (opt 0) | ✓ |
| 23 | Chemistry — Periodicity (IE order) | Na < Al < Mg < Si (opt 3) | Na < Al < Mg < Si (opt 3) | ✓ |
| 24 | Chemistry — Bonding (MO bond order O₂⁺) | 2.5 (opt 1) | 2.5 (opt 1) | ✓ |
| 25 | Chemistry — Gases (CO₂ density at STP) | 1.96 g/L (opt 0) | 1.96 g/L (opt 0) | ✓ |
| 26 | Chemistry — Thermodynamics (Hess) | −110 kJ/mol (opt 3) | −110 kJ/mol (opt 3) | ✓ |
| 27 | Chemistry — Equilibrium (buffer pH) | 5.74 (opt 1) | 5.74 (opt 1) | ✓ |
| 28 | Chemistry — Redox (Cr in K₂Cr₂O₇) | +6 (opt 2) | +6 (opt 2) | ✓ |
| 29 | Chemistry — Solutions (osmotic pressure) | 2.46 atm (opt 3) | 2.46 atm (opt 3) | ✓ |
| 30 | Chemistry — Electrochemistry (E°cell) | +1.10 V (opt 1) | +1.10 V (opt 1) | ✓ |
| 31 | Chemistry — Kinetics (first-order t½) | 30 min (opt 2) | 30 min (opt 2) | ✓ |
| 32 | Chemistry — Solid State (fcc) | 4 (opt 0) | 4 (opt 0) | ✓ |
| 33 | Chemistry — Coordination (spin-only μ, Fe²⁺ HS) | 4.90 BM (opt 1) | 4.90 BM (opt 1) | ✓ |
| 34 | Chemistry — Organic acids (strongest acid) | Acetic acid (opt 2) | Acetic acid (opt 2) | ✓ |
| 35 | Chemistry — Hydrocarbons (HBr + propene) | 2-Bromopropane (opt 0) | 2-Bromopropane (opt 0) | ✓ |
| 36 | Chemistry — Haloalkanes (SN1 fastest) | tert-Butyl chloride (opt 3) | tert-Butyl chloride (opt 3) | ✓ |
| 37 | Chemistry — Phenols (Br₂ water) | 2,4,6-Tribromophenol (opt 2) | 2,4,6-Tribromophenol (opt 2) | ✓ |
| 38 | Chemistry — Aldehydes (Cannizzaro) | Benzyl alcohol and potassium benzoate (opt 0) | Benzyl alcohol and potassium benzoate (opt 0) | ✓ |
| 39 | Chemistry — Amines (strongest base, aq.) | Diethylamine (opt 3) | Diethylamine (opt 3) | ✓ |
| 40 | Chemistry — Biomolecules (non-reducing sugar) | Sucrose (opt 1) | Sucrose (opt 1) | ✓ |
| 41 | Mathematics — Complex Numbers (principal arg) | −2π/3 (opt 3) | −2π/3 (opt 3) | ✓ |
| 42 | Mathematics — Quadratics (distinct roots) | k < 25/4 (opt 2) | k < 25/4 (opt 2) | ✓ |
| 43 | Mathematics — Sequences (AP sum) | 155 (opt 1) | 155 (opt 1) | ✓ |
| 44 | Mathematics — Binomial (coefficient of x³) | 40 (opt 0) | 40 (opt 0) | ✓ |
| 45 | Mathematics — Combinations (≥1 woman) | 74 (opt 2) | 74 (opt 2) | ✓ |
| 46 | Mathematics — Probability (Bayes) | 0.60 (opt 1) | 0.60 (opt 1) | ✓ |
| 47 | Mathematics — Determinants (triangular) | 24 (opt 0) | 24 (opt 0) | ✓ |
| 48 | Mathematics — Limits ((1−cos 2x)/x²) | 2 (opt 3) | 2 (opt 3) | ✓ |
| 49 | Mathematics — Application of Derivatives (local max) | 2 (opt 1) | 2 (opt 1) | ✓ |
| 50 | Mathematics — Definite Integration (∫₀¹ xeˣ dx) | 1 (opt 0) | 1 (opt 0) | ✓ |
| 51 | Mathematics — Definite Integration (∫₀¹ dx/(1+x²)) | π/4 (opt 3) | π/4 (opt 3) | ✓ |
| 52 | Mathematics — Application of Integrals (area) | 1/6 (opt 2) | 1/6 (opt 2) | ✓ |
| 53 | Mathematics — Differential Equations | y = 2e^(3x) (opt 0) | y = 2e^(3x) (opt 0) | ✓ |
| 54 | Mathematics — Vectors (angle) | 60° (opt 3) | 60° (opt 3) | ✓ |
| 55 | Mathematics — 3D Geometry (point–plane distance) | √3 (opt 2) | √3 (opt 2) | ✓ |
| 56 | Mathematics — Circle (radius) | 5 (opt 1) | 5 (opt 1) | ✓ |
| 57 | Mathematics — Ellipse (eccentricity) | √7/4 (opt 3) | √7/4 (opt 3) | ✓ |
| 58 | Mathematics — Trigonometric Equations (count in [0, 2π]) | 4 (opt 2) | 4 (opt 2) | ✓ |
| 59 | Mathematics — Statistics (variance of 1–5) | 2 (opt 1) | 2 (opt 1) | ✓ |
| 60 | Mathematics — Relations and Functions (inverse) | (2x − 1)/(x − 1) (opt 0) | (2x − 1)/(x − 1) (opt 0) | ✓ |

## Independent recomputation (SymPy, exact/symbolic)

Spot values returned by the independent recomputation, all agreeing with the keyed options:
range 38.4 m; incline a = 2.0 m/s²; spring v = 2.0 m/s; disc KE = 12.5 J; orbital factor 1/2;
SHM a_max = π²·0.1 = 0.987 ≈ 0.99 m/s²; Doppler 531.25 Hz; Carnot η = 0.25; dipole
E = 2kp/r³ = 4.5 × 10⁴ N/C; series-capacitor U = 60 μJ; circuit I = 3 A; proton
r = 2.09 mm ≈ 2.1 mm; induced emf = 4.0 V; resonance f = 159.15 Hz; lens v = +60 cm
(1/v = 1/20 − 1/30 = 1/60, Cartesian sign convention); photoelectron KE = 3.1 − 2.1 = 1.0 eV;
Balmer-α λ = 1240/1.889 = 656.5 nm; Bernoulli Δp = 6000 Pa; max error 2(1)+2+3 = 7%;
wire extension 1.0 mm; NH₃ = 34 g (N₂ limiting: 1 mol N₂ vs 5 mol H₂, only 3 mol H₂ needed);
de Broglie λ = 0.728 nm; CO₂ density 44/22.4 = 1.964 g/L; ΔH_f(CO) = −393 − (−283) = −110 kJ/mol;
buffer pH = 4.74 + log 10 = 5.74; Cr oxidation number solves 2 + 2x − 14 = 0 → +6;
π = 0.10 × 0.0821 × 300 = 2.463 atm; E°cell = 0.34 − (−0.76) = +1.10 V; t½ = 0.693/0.0231 = 30 min;
μ = √(4·6) = 4.899 BM; AP sum 155; binomial coefficient C(5,3)·2² = 40;
committees C(9,3) − C(5,3) = 84 − 10 = 74; Bayes posterior (½·3/5)/[(½·3/5)+(½·2/5)] = 0.60;
det = 1·4·6 = 24; limit (1 − cos 2x)/x² → 2 (SymPy `limit`); f(−1) = 2 with f″(−1) = −6 < 0;
∫₀¹ xeˣ dx = 1; ∫₀¹ dx/(1+x²) = π/4; ∫₀¹ (x − x²) dx = 1/6 (all SymPy `integrate`);
ODE solution C₁e^(3x) with y(0) = 2 → 2e^(3x) (SymPy `dsolve`); cos θ = 1/2 → 60°;
distance |6 − 9|/√3 = √3; circle radius √(4+9+12) = 5; ellipse e = √(1 − 9/16) = √7/4;
2cos²x − 1 = 0 on [0, 2π] → {π/4, 3π/4, 5π/4, 7π/4} = 4 solutions (SymPy `solveset`);
variance of 1–5 = 10/5 = 2; inverse solves to (2y − 1)/(y − 1); arg(−1 − i√3) = −2π/3 (SymPy `arg`).

## Hostile-reading checks on the trap items (all pass)

- **Q9 (dipole):** the exact two-charge field at r = 0.20 m, half-separation 0.01 m, is
  kq[1/(r−a)² − 1/(r+a)²] = 45,226 N/C, versus 45,000 N/C from the standard point-dipole
  formula 2kp/r³ — a 0.5% difference, and 4.5 × 10⁴ N/C remains the unique nearest option
  (the next option is a factor of 2 away). The JEE-standard formula is the defensible key. Not a defect.
- **Q23 (ionisation energy):** actual first IEs (kJ/mol) Na 496 < Al 578 < Mg 738 < Si 787 —
  the Mg > Al anomaly (filled 3s² vs shielded 3p¹) makes opt 3 uniquely correct.
- **Q24 (O₂⁺):** MO count (10 bonding − 5 antibonding)/2 = 2.5. The loose adjective
  "superoxide-like" in the stem does not create a second defensible key: the species is
  written explicitly as O₂⁺, and superoxide (O₂⁻, bond order 1.5) is a different species.
  Optional wording tidy only; the key is unambiguous.
- **Q34 (strongest acid):** pKa — acetic acid ≈ 4.76 < phenol ≈ 10 < water ≈ 15.7 < ethanol ≈ 16. Unique.
- **Q39 (strongest base, aqueous):** aqueous basicity peaks at the secondary amine here
  (pKb: diethylamine ≈ 3.0 < ethylamine ≈ 3.35 < ammonia ≈ 4.75 ≪ aniline ≈ 9.4). Unique.
- **Q40 (Fehling's):** fructose reduces Fehling's (α-hydroxy ketone, tautomerises in alkali);
  sucrose has both anomeric carbons locked in the glycosidic bond and does not. Unique.
- **Q42:** "distinct real roots" correctly forces strict discriminant > 0, so k = 25/4 (equal roots) is excluded. Unique.
- **Q49:** asks for the local maximum *value*, f(−1) = 2 (not the point x = −1). Unique.
- **Q58:** endpoints 0 and 2π are not solutions, so inclusivity of [0, 2π] does not change the count of 4. Unique.

## Defect analysis

No defects found. No item has a wrong key, a second defensible option, a unit error, or a
sign-convention error. No corrections are recommended to any key. (One non-defect observation
only: the adjective "superoxide-like" in Q24 is loose — O₂⁺ is the dioxygenyl cation — but the
explicit formula makes the intended species, and therefore the key, unambiguous.)

## Verdict

**60/60 keys confirmed**
