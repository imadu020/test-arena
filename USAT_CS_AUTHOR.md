# USAT-CS Author Notes — usat-cs-mock.json

**Bank:** `assets/data/usat-cs-mock.json` — "USAT Mock Test — Computer Science (USAT-CS)", 50 questions, 65 minutes, no negative marking. Not committed; build.py untouched.

## Blueprint (source)

HEC official Content Weightages for USAT (verified in `RESEARCH_WORLDWIDE2.md` §1.2, from https://www.hec.gov.pk/english/services/students/etc/PublishingImages/Content%20Weightages%20for%20%28USAT%29.pdf):

- Real USAT-CS Part I (75 MCQs / 100 min): Verbal 20 (Analogy 5, Synonym/Antonym 4, Sentence Completion 6, Comprehension 5), Quantitative 25, Subject 30 = Physics 8 / Computer Science 14 / Mathematics 8.
- This 50 Q bank scales Part I proportionally: **Verbal 13** (Analogy 3, Syn/Ant 3, Sentence Completion 4, Comprehension 3 on one original passage), **Quantitative 17**, **Subject 20 = Physics 5, Computer Science 9, Mathematics 6**.
- Intro carries the house honesty wording (mirrors usat-engineering-mock.json): Part I only; Part II is two written essays worth 25 of 100 marks and cannot be auto-marked — stated in the intro.

## CS subject coverage (HSSC level, textbook facts only)

Number systems (binary 13 → 1101; hex A = 10), logic gates (AND truth condition, with OR/XOR as named distractors), C fundamentals (3 code-output items), databases intro (row = record), data basics (bit = smallest unit), networking basics (HTTP). No ambiguous or version-dependent facts used.

## Self-checks performed

- **Code dry-runs, machine-verified:** all three C snippets were compiled and run with gcc; actual outputs are `8`, `10`, `Odd` — exactly the keyed answers.
- **Numericals recomputed by hand:** 25% of 640 = 160; ratio share 900 × 3/5 = 540; sum from average 14 × 5 = 70; 315 ÷ 5 = 63; ¾ × 96 = 72; discount 2,500 × 0.9 = 2,250; a²−b² = 25−4 = 21 (also (a−b)(a+b) = 3×7); f(3) = 10; 5x−9=16 → x=5; 2(3)+y=11 → y=5; circle area (22/7)×49 = 154; √(36+64) = 10; range 21−3 = 18; worker-days 60 ÷ 10 = 6; 45×11 = 495; series ×3 → 243; v = 0+2×6 = 12; W = 10×3 = 30; log₂32 = 5; d/dx 5x² = 10x; a₁₀ = 2+9×3 = 29; 5! = 120; A∩B = {4, 8}.
- **Key balance:** positions 0/1/2/3 = 13/13/12/12 (max 26%, under the 35% cap).
- **Structure validation:** JSON parses; exactly 50 questions; every item has 4 unique options, an in-range 0-based answer, a topic and an explanation; topic counts match the blueprint above.
- **Originality:** all questions written fresh for this bank; verbal passage is original. Distractors are built from named common errors (e.g. circumference vs area, A's share vs B's share, union vs intersection), noted in explanations where useful.
