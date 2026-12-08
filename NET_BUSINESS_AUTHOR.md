# NET Business Studies & Social Sciences Bank — Authoring Notes

Authored 8 Dec 2026 for Test Arena, from the verified official pattern in
`RESEARCH_WORLDWIDE2.md` §3 (NUST official weightings page). All 50 questions are
original to Test Arena, written in the style of NUST's official CBNET demo. No
question is copied from the demo, any past paper, or any prep source — NUST
publishes no past papers, and the bank intro says so honestly.

## Bank written

| File | Slug | Questions | Minutes | Negative | Sections |
|---|---|---|---|---|---|
| `assets/data/net-business-mock.json` | `net-business-mock` | 50 | 45 | 0 | Quantitative Mathematics 25 · English 25 |

The real NET-Business Studies & Social Sciences paper is a **separate** 200-MCQ
paper (180 minutes, no negative marking) split **50% Quantitative Mathematics /
50% English**, used for BBA, BS Public Administration, Mass Communication,
Economics, Psychology, Accounting & Finance, LLB, Tourism & Hospitality
Management, Liberal Arts & Humanities and International Relations admissions
(NBS / S3H). This bank keeps the same 50/50 weights and no-penalty marking at
quarter scale (50 Q / 45 min). Topic values in the JSON are exactly
`Quantitative Mathematics` and `English`.

**Coverage**
- Quantitative Mathematics (HSSC level, business-flavoured): percentages and
  percentage change (incl. the successive +10%/−10% trap), discount, profit %,
  simple interest, ratio and chained ratios, partnership profit sharing,
  averages / mean-from-total, median, mode, basic probability (pens, not dice),
  linear equations and simultaneous equations, quadratic roots, AP term,
  polynomial expansion coefficient, function evaluation, inverse-proportion
  work, and three data-interpretation items (five-day sales total, 30% of a
  workforce, quarterly-profit percentage comparison).
- English: vocabulary in context ×3 (cautious, reluctant, inevitable),
  synonym (essential) ×1, antonym (scarce) ×1, grammar correction ×6
  (subject–verb agreement ×2 — *the number* / *each* — past perfect,
  parallelism, dangling modifier, pronoun case, comparative form),
  sentence completion ×6 (concession, first conditional, third conditional,
  *Hardly had … when*, vocabulary-in-context completion), analogies ×3
  (tool–function, person–workplace, part–whole), and one short original
  comprehension passage (a shopkeeper moving online) ×5 — main idea, two
  stated-detail items, a cause item, and one inference, with the passage
  repeated in each stem per house style.

## How every key was verified

Every Quant key was checked by a **second, independent route in code**
(`/tmp/author_net_business.py`, run against the shipped JSON; result:
**ALL CHECKS PASS**), not by re-reading the draft:

- **Exact rational recomputation** with `fractions.Fraction` for every
  numerical: 15% of 240 = 36; 500 − 20% = 400; 5/8 × 72,000 = 45,000;
  chained ratio 2/3 × 4/5 = 8/15; mean 84/4 = 21; SI = 10,000 × 0.08 × 2 =
  1,600; 45/60 = 75%; 30% of 200 = 60; fifth number = 5×20 − 84 = 16;
  probability 3/(3+5) = 3/8; work 6×10/10 = 6 days; partnership 3/5 × 5,000 =
  3,000; successive change 100 × 1.10 × 0.90 = 99 (1% lower); quarterly
  increase (60−40)/40 = 50%; sales total summed directly = 7,000.
- **Symbolic / algorithmic cross-checks**: median by sorting; mode by
  frequency count; quadratic roots checked by sum (5) and product (6) with
  larger root 3; (x+3)(x−2) expanded with SymPy — coefficient of x is 1;
  AP 15th term 5 + 14×4 = 61; f(3) = 2·9 − 9 = 9.
- **English** — keys rest on the cited grammar rule or passage evidence,
  quoted or paraphrased in each explanation (agreement with *the number/each*,
  past perfect for the earlier of two past events, gerund parallelism,
  dangling-modifier subject match, *between you and me*, comparative + *than*,
  first/third conditional forms, *Hardly had … when*; comprehension keys are
  the passage's own statements or its closing main-idea sentence).
- **Structure** — schema asserted exactly (`slug/title/intro/minutes/negative/
  questions`; per question `q/options/answer/topic/explain`); exactly 4
  distinct options per question; answer index in 0–3; section counts exact
  (25/25); no duplicated question text; file parses as JSON.
- **Answer-position balance** — A 13 · B 13 · C 12 · D 12.

## Drafting defects caught and fixed in my own draft — 2

1. **Short count.** The first full draft had 49 questions (24 English — the
   analogies/completion block was one item short of the 25/25 split). Fixed by
   adding one original agreement item (*Each of the company's branches has…*);
   final counts verified 25 Quant / 25 English.
2. **Duplicated question stem.** The generic stem "Choose the grammatically
   correct sentence:" appeared twice. The duplicate-text check flagged it;
   the second stem was reworded ("Which of the following sentences is
   grammatically correct?") so no question text repeats. (The repeated
   comprehension passage is deliberate house style — each of the 5 stems
   carries the full passage plus its own distinct question, matching the
   CSS/GRE banks.)

No wrong keys were found: all 25 Quant keys matched their independent
recomputation on the verification pass, and no explanation references an
option letter, so the position-balancing swaps could not stale an explanation.

## Proposed catalogue metadata

- Exam category: `net` (existing) — NET (NUST Entry Test).
- Bank: slug `net-business-mock`, title "NET Business Studies & Social
  Sciences Mock Test (NUST pattern)", 50 Q, 45 minutes, negative 0.
- `build.py` was **not** edited and nothing was committed, per brief; the
  parent build step should register the bank in the catalogue the same way
  `net-engineering-mock` is registered.
