# Test Arena — SEO / query programme pass, 11 Dec 2026

Live: https://test-arena-1nz.pages.dev · Repo: imadu020/test-arena (main)
Before: 106 pages (104 in sitemap), 37 sets, 1,628 questions, 24 PDFs.
After: 109 pages (107 in sitemap; 404 + noindex /report/ excluded), 38 sets,
1,678 questions, 26 PDFs. Owner verdict respected: raised, never regressed;
official rules untouched except one stale-fact fix (below).

## 1. Query research (evidence: live search results, 11 Dec 2026)

Queries run: "MDCAT mock test online free past papers Pakistan", "ECAT past
papers UET mock test online free", "free SAT practice test online digital SAT
mock", "UCAT practice test free mock questions UK", "PPSC past papers MCQs
online test preparation Pakistan", "NEET mock test free online practice
questions India", "NUST NET mock test online free past papers", "CSS MPT mock
test online FPSC practice MCQs", "GRE practice test free online quantitative
verbal mock".

What ranks, and the gap each exposes for us:

- **MDCAT** — edvo.io (20 full 180-Q mocks, 90 past papers, 12,226 chapter
  MCQs), eprepare.org (30-MCQ quick mock + full KMU/NUMS papers), mdcatify.com
  (180-Q daily mock). Pattern in every result: "180 questions, 3 hours, no
  negative marking" — confirms PMDC 180 as the current rule. Our gap: we held
  only Biology (50 Q). Chemistry (45/180, second-largest section) was missing.
  → Built MDCAT Chemistry mock + model papers for both subjects.
- **ECAT** — smartprep.pk / mashq.io / parhlai.com all lead with full-length
  100-MCQ papers and confirm "+4, no negative marking (UET 2026 rules)";
  quizwing still advertises the OLD +4/−1 rule (stale competitor — our page is
  the accurate one). Our gap: Mathematics only; Physics/Chemistry/English
  mocks still owed (deferred, see below).
- **SAT** — satsoloprep / satowl / tutoraura lead with "free full-length,
  adaptive Module 2, 98 questions, 2h14m, scored 400–1600". We run both
  sections at full length but non-adaptive with honest raw scores — the
  honesty position stands; no invented scaled score.
- **UCAT** — theukcatpeople (two free 184-Q mocks), lifescoretest (20-Q
  taster). Ours: four subtests, VR/QR full length, DM/SJT honestly scaled.
- **PPSC** — gk360.pk ranks with solved past papers by post/year. We host no
  official papers (terms) → the honest past-papers guide targets this intent
  without copying.
- **NEET** — edurev/vedantu full 180-Q mocks; tigertest 100-Q at real ratio.
  Ours: 60 Q at real 1:1:2 ratio, +4/−1.
- **NET** — acemax (200-Q booklet), megalecture subject sets. Ours: four
  stream sets + pattern set.
- **CSS MPT** — a whole query family we do not serve: 200 MCQs / 200 min /
  33% to qualify (English 50, General Ability 60, GK 50, Islamiat 20, Urdu
  20). mashq/smartprep/roshanimranlaw all rank. Deferred as a named build
  (needs a 50+ Q mixed bank incl. Urdu — not rushed in this pass).
- **GRE** — full-length adaptive mocks rank; ours: Quant + Verbal sets with
  honest format limits.

Cross-cutting intents competitors monetise that we lacked landing pages for:
"model paper PDF download" (our 24 PDFs were only linked from exam hubs —
no index page) and "past papers" (no page at all). Both built this pass.

## 2. On-page audit — findings and fixes

Audit of all 106 built pages before changes: every page already had unique
title, meta description ≤160, canonical (except intentional noindex /report/),
OG + Twitter cards, schema, one H1, viewport, no broken internal links, no
orphan PDFs, sitemap exact (104 = 105 index pages − noindex report). Mobile:
body 17px, inputs 1rem (≥16px, no iOS zoom), nav/palette targets ≥44px,
find-bar 48px. Speed: static, one CSS, deferred JS — unchanged.

Fixes shipped:
1. **P0 stale official fact**: MDCAT Biology bank intro still said "largest
   share of the 200 MCQs" — a leftover from before the 9 Dec PMDC correction.
   Now "180 MCQs (81 questions)". ECAT no-negative-marking verified intact in
   bank, hub, FAQ and intro. MDCAT Biology also gained its Urdu intro.
2. Query-led titles: mock titles gain "Online" where ≤75 chars
   ("MDCAT Chemistry Mock Online | Free Mock Test"); MDCAT hub retitled
   "MDCAT Mock Test Online — Pattern 2026, 180 MCQs, Free"; no-mock type
   pages gain "— Pattern & Syllabus" instead of a bare name.
3. Internal linking hub↔mock↔PDF: nav + footer gain Downloads and Past
   papers; every mock page links downloads + past-papers guide; every exam
   hub links both; homepage gains a Downloads/Past-papers band; related-pages
   picks include both new hubs.
4. Schema: ItemList on /downloads/, FAQPage on /past-papers/ (visible Q&A
   matches), breadcrumbs via the standard page() path.
5. Facts-checked date advanced to 11 December 2026 (MDCAT 180 and ECAT
   no-deduction re-confirmed against the live results above); sitemap lastmod
   regenerated to 2026-12-11 for all 107 URLs.

## 3. Built this pass

- **MDCAT Chemistry Mock** (/mock/mdcat-chemistry/): 50 original MCQs, 50
  minutes, no negative marking, 11 PMDC topic tags, Urdu intro, answer spread
  A13/B12/C13/D12. Blind-verified (VERIFY_mdcat-chemistry.md): questions
  re-solved from a key-stripped list, 50/50 agreement.
- **/downloads/** hub: all 26 PDFs grouped (23 model papers + 2 formula
  sheets + study plan), generated from the same DOWNLOADS data as exam pages
  so counts cannot drift; ItemList schema.
- **/past-papers/** guide: exam-by-exam table generated from CATEGORIES —
  our sets (pattern sets labelled) beside the conducting body's official
  material links; how-to-use steps; FAQ schema. Honest position throughout:
  we never host or copy official papers.
- **Two new PDFs**: mdcat-biology-model-paper.pdf and
  mdcat-chemistry-model-paper.pdf (14 pages each, keys + explanations),
  wired into the MDCAT hub and downloads hub.

## 4. Own-result verification

- `node tests/structure-new.mjs` — 4,630 passed, 0 failed (architecture,
  internal links, downloads both directions, unique titles, sitemap exact).
- `node tests/engine-e2e.mjs` — ALL CHECKS PASSED.
- `node tests/ownresult-11dec.mjs` (new) — 48/48: MDCAT Chemistry, MDCAT
  Biology and ECAT Mathematics driven through the real UI in all-correct /
  all-wrong / half-skipped patterns; timer, displayed score, per-topic table
  and full review truth audited against independently computed expectations.
- All 26 PDFs open (pdfinfo); every DOWNLOADS page-count claim matches the
  real PDF page count; new PDFs' text extracted and checked (title, honest
  label, 180-MCQ wording).

## 5. Deferred (named, not hidden)

- CSS MPT mock family (200/200/33% pattern; mixed bank incl. Urdu) — the
  biggest unserved Pakistan query family found.
- ECAT Physics + Chemistry + English mocks (full 100-Q coverage);
  MDCAT Physics/English/Logical Reasoning mocks.
- SAT adaptive Module 2 and any scaled-score claim — only if it can be done
  honestly; current raw-score position stands.
- GSC/Bing submission and GA remain owner-console items (launch chain in
  README); IndexNow pinged for the new/changed URLs after deploy.
