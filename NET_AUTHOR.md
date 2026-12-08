# NET Banks — Authoring & Verification Notes

Authored 8 Dec 2026 for the Test Arena worldwide expansion, from the verified official
pattern in `RESEARCH_NET_FAST.md` (NUST official sources only). All 80 questions are
original to Test Arena, written in the style of NUST's official CBNET demo and the topic
emphasis of past NET papers. No question is copied from the official demo, any past paper,
or any prep source — NUST does not publish past papers, and both bank intros say so honestly.

## Banks written

| File | Slug | Questions | Minutes | Negative | Sections |
|---|---|---|---|---|---|
| `assets/data/net-engineering-mock.json` | `net-engineering-mock` | 50 | 45 | 0 | Mathematics 25 · Physics 15 · English 10 |
| `assets/data/net-past-paper-pattern.json` | `net-past-paper-pattern` | 30 | 27 | 0 | Mathematics 15 · Physics 9 · English 6 |

Both keep the real NET-Engineering section weights (50% / 30% / 20%) at practice scale.
The real paper is 200 MCQs / 180 minutes / no negative marking and serves **all**
Engineering **and** Computing admissions (incl. BS CS) — both intros state this scale
note honestly. Topic values in the JSON are exactly `Mathematics`, `Physics`, `English`.

**Topic emphasis**
- Mock — Mathematics: quadratics & root relations, AP/GP (term, sum, infinite-sum style),
  binomial theorem, logarithms, trigonometric values/identities/equations, limits,
  derivatives (incl. chain rule), integrals (indefinite + definite), matrices &
  determinants, vectors (dot product, angle), conic sections (circle, parabola, ellipse),
  complex numbers, functions & domain, partial fractions. Physics: projectile range,
  kinematics, Newton's 2nd law, work, momentum conservation, circular motion, waves,
  Doppler effect, parallel resistance, electrical power, series capacitance, magnetic
  force on a charge, photon energy, Bohr model, gravitation scaling. English (SAT
  pattern): vocabulary in context ×3, sentence correction ×3 (agreement, parallelism,
  dangling modifier), passage comprehension ×2, antonym ×1.
- Past-Paper Pattern — deliberately heavier where past NET papers are heavy: algebra,
  trigonometry and calculus dominate Mathematics (root nature, absolute-value
  inequality, GP sum, AP, double-angle identity, tan(A+B), standard limits, product
  rule, optimisation, two definite integrals, det(kA) trap, unit vector, hyperbola,
  powers of i); Physics leans on mechanics (free fall, impulse, KE, torque) and
  electricity (EMF with internal resistance, resistivity scaling, E = V/d, parallel
  circuits) plus one induction concept question. English: vocabulary in context ×2,
  sentence correction ×2, comprehension ×1, synonym ×1.

## How every key was verified

Every key was checked by a **second, independent route in code** (`/tmp/verify_net.py`
run against the shipped JSONs; result: **0 fails**), not by re-reading the draft:

- **Closed-form recomputation** — each numerical was recomputed from its problem
  parameters in Python using exact arithmetic where possible: `fractions.Fraction`
  (sum of roots −b/a, GP sum by direct term addition as a cross-check, infinite GP,
  tan(A+B) = 1 exactly, ∫x² = 7/3), `math.comb` (binomial coefficient), complex
  arithmetic ((3+2i)(1−i) = 5−i, |3−4i| = 5, i²⁰²⁶ via mod-4 cycle), matrix entry
  multiplication (A²) and determinants (incl. det(2A) = 24 computed from the scaled
  matrix itself).
- **Numeric/algorithmic routes for calculus & trig** — derivatives checked by central
  finite differences against *every* option's formula (the keyed option is the unique
  match); the antiderivative question checked the same way; limits evaluated
  numerically at x → target; sin 75° and cos²15° − sin²15° matched numerically against
  all four options; the trig-equation solution count (4) was brute-forced by scanning
  20,001 points of [0, 2π) for sign changes; the absolute-value inequality was verified
  by sampling points inside/outside the keyed interval.
- **Physics** — every value recomputed from the stated data (range, s = ½at², W = Fd
  cos θ, momentum conservation, v²/r, fλ, parallel/series combinations, P = V²/R,
  F = qvB = 8.0×10⁻¹⁴ N, E = hf = 3.978×10⁻¹⁹ J ≈ keyed 4.0×10⁻¹⁹ J, E₂ = −13.6/4 eV,
  E = V/d, I = EMF/(R+r), resistivity ×4 scaling). Conceptual keys (Doppler,
  transformer/DC flux) verified against the underlying principle stated in each
  explanation.
- **English** — keys rest on the cited grammar rule / passage evidence, quoted or
  paraphrased in each explanation (subject–verb agreement with *neither/each/the
  number*, parallelism of gerunds, dangling-modifier subject match, vocabulary fixed
  by the context clue inside each stem).
- **Structure** — schema asserted exactly (`slug/title/minutes/negative/intro/questions`;
  per question `q/options/answer/topic/explain`); exactly 4 distinct options per
  question; answer index in 0–3; section counts exact; no duplicated question text
  within or across the two banks; both files parse as JSON.
- **Answer-position balance** (final, after the fix in §below) — Mock: A 13 · B 13 ·
  C 11 · D 13. Pattern set: A 7 · B 8 · C 8 · D 7.

## Drafting defects caught and fixed in my own draft — 2

1. **Answer-position skew (both banks).** The first full draft keyed 20/50 answers at
   position B and 18/50 at C in the mock (A/D only 6 each), and 15/30 at B, 12/30 at C
   in the pattern set (A 2, D 1) — a guessable pattern. Fixed by swapping the keyed
   option with an existing distractor slot in 25 questions (14 mock + 11 pattern set);
   distractor sets and explanations unchanged (no explanation references an option
   letter). Re-verified after the swap: all keys still match their recomputed values,
   final distribution above.
2. **Triplicated question stem.** The generic stem "Choose the grammatically correct
   sentence:" appeared three times across the banks (the sentence-correction items
   themselves were all different). The duplicate-text check flagged it; two stems were
   reworded ("Which of the following sentences is grammatically correct?" / "Choose
   the sentence that is grammatically correct:") so no question text repeats anywhere
   in either bank.

No wrong keys were found: all 80 keys matched their independent recomputation on the
first verification pass. (Three initial verifier alarms — fraction options "7/2"/"7/3",
Unicode minus signs, and float error in `(1j)**2026` — were faults in the checker, not
in the banks; the checker was fixed, the banks were not touched for them.)

## Proposed catalogue metadata

### New exam category: `net` — NET (NUST Entry Test)

| Field | Entry |
|---|---|
| Conducting body | National University of Sciences & Technology (NUST), Islamabad — conducted by NUST itself |
| Who it is for | Applicants to NUST undergraduate programmes. The NET-Engineering paper serves **all Engineering & Technology and Computing & IT** admissions, including BS Computer Science, BS Software Engineering, BS AI and BS Data Science (there is no separate CS paper). Sibling papers: NET-Applied Sciences, NET-Business Studies & Social Sciences, NET-Architecture, NET-Natural Sciences |
| Paper pattern | 200 MCQs · 200 marks · 180 minutes. NET-Engineering weights: Mathematics 50% (100 Q), Physics 30% (60 Q), English 20% (40 Q). Syllabus = SSC + HSSC (Matric/FSc) textbooks; English follows the SAT pattern. Computer-based (CBNET) at Islamabad & Quetta; paper-based (PBNET) at Karachi & Gilgit |
| Marking | **No negative marking.** Merit = NET 75% + HSSC 15% + SSC 10%; best score across attempts counts |
| Sessions | 4 series per admission cycle (Series-1 to Series-4); one attempt per discipline per series, repeat attempts allowed |
| Official sample source | NUST's official CBNET demo, "Sample for CBNET" — https://ugadmissions.nust.edu.pk/demo/index.htm (free; an interface/question-style demo, **not** a full paper; NUST publishes no past papers). Pattern facts: https://nust.edu.pk/admissions/undergraduates/subjects-included-in-net-with-weightings/ and https://nust.edu.pk/faqs/ |

### Mock entries

| Slug | Name | One-line blurb | Meta line |
|---|---|---|---|
| `net-engineering-mock` | NET Engineering & Computing Mock Test (NUST pattern) | A 50-question practice bank in the exact NET-Engineering section weights — the same paper NUST uses for Engineering and BS Computer Science admissions. | 50 questions · 45 minutes · no negative marking |
| `net-past-paper-pattern` | NET Past-Paper Pattern Set (NUST) | A 30-question set weighted to the topics past NET papers emphasise — heavy algebra, trig and calculus, mechanics and electricity — all questions original (NUST publishes no past papers). | 30 questions · 27 minutes · no negative marking |
