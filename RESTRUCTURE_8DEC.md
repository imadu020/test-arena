# Test Arena — Worldwide Restructure + Materials Library (8 December 2026)

Owner's order (8 Dec ~22:35 PKT, after his verdict "test arena is now good"):
worldwide, not two countries; ONE hub per exam; inside it ALL its types; inside
each type not just mocks but past papers in PDF form and related downloadable
material. Studio standard — depth over speed.

## Architecture shipped

Country (discovery door) → Exam hub → Type pages. Nothing mixes exams in one
jumbled list. Every hub carries: verified pattern facts (cited, "checked
8 December 2026"), type cards, its mocks, a downloads section, official-material
links, and a preparation roadmap. Every type page carries: its own pattern, its
mocks (or an honest "in preparation" note), its model papers/material, official
links and the exam roadmap.

- Countries: Pakistan · United States · **India (new)** · **Worldwide (new, GRE)**
- Exam hubs: 20 (was 16) — new: **ACT, GRE, JEE Main, NEET-UG**
- Type pages: **33 new** — USAT 6 (E/M/CS/A/GS/COM) · HAT 5 (I/II/III/IV/General) ·
  NET 5 (Engineering/Applied Sciences/Business/Architecture/Natural Sciences) ·
  SAT 2 · ACT 4 · GRE 3 (incl. Analytical Writing, materials-only) ·
  JEE Main 3 (subjects) · NEET 3 (subjects)
- Pages built: 96 (was 52) · Sitemap: 94 URLs · Sets: **33** (was 19) ·
  Questions: **1,478** (was 868)

## Country/exam selection (research: RESEARCH_WORLDWIDE2.md, official sources only)

Picked by verified global demand + publicly verifiable official blueprints:
ACT + GRE (ranked backlog from wave 1), India (JEE Main + NEET-UG — the world's
largest entrance tests, NTA blueprints public). Corrections the research forced:
USAT has SIX categories incl. **USAT-A** (not "AH") and **USAT-COM**; NET runs
**five separate papers** (official name: Applied Sciences, not "Biosciences");
Enhanced ACT Science is **optional and excluded from the Composite**; NEET has
**no official past-paper PDFs** (answer keys only). Next wave ranked: UK UCAT #1,
Germany TestAS #2. Canada has no single national UG entrance test (no blueprint
to build to); Australia covered via UCAT ANZ later; Gulf blueprints not publicly
verifiable in English — deferred with reasons, not silently skipped.

## New banks — 14 sets, 610 questions, ALL blind-verified before ship

Independent verifiers solved every bank blind (keys stripped; numericals
recomputed in Python/SymPy; logic brute-forced; code items compiled and run):

| Bank | Q | Blind verdict |
|---|---|---|
| usat-medical-mock + usat-medical-pattern | 50+30 | 80/80 keys, 0 defects |
| usat-cs-mock | 50 | 50/50, 0 defects (C items compiled/run in both passes) |
| hat-ii-mock | 50 | 50/50, 0 defects |
| net-business-mock | 50 | 50/50 keys, 0 defects (1 production note removed from an explanation) |
| net-applied-mock | 50 | 50/50 keys; 2 distractor-uniqueness defects found & fixed (Q45, Q50 — keys unchanged) |
| act-english | 40 | 39/40 → Q38 relocation item rewritten (two defensible placements + false explanation; now only Sentence 1 is displaced, key "after Sentence 4") |
| act-math | 40 | 40/40, 0 defects (all recomputed) |
| act-reading | 35 | 35/35, 0 key defects (Q25 stem "final sentence"→"final paragraph" cosmetic fix) |
| act-science | 35 | 35/35 keys → Q5's mirrored second defensible option replaced (key unchanged); Q24 soft note stands (stem says "most likely"; key uniquely best) |
| gre-quant + gre-verbal | 30+30 | 60/60 keys, 0 defects (1 explanation wording fix) |
| jee-main-mock | 60 | 60/60, 0 defects (all numericals recomputed) |
| neet-mock | 60 | 60/60, 0 defects |

Records: RESEARCH_WORLDWIDE2.md, *_AUTHOR.md ×9, VERIFY_*.md ×9 in repo root.

## Downloads layer — 20 hosted PDFs, all ours; official PDFs link-only

§9 honesty ruling (RESEARCH_WORLDWIDE2.md): EVERY official PDF is **link-only**
— ACT's terms prohibit distribution without written permission; ETS prohibits
reproduction; HEC/NTA terms unverified → link-only by the in-doubt rule. Hosted
PDFs are exclusively Test Arena-authored material (branded, footer-labelled
"Test Arena model/study material — not an official paper").

- 17 model papers (one per practice bank incl. all 14 new banks) + NET & FAST
  formula sheet + SAT & ACT formula/facts sheet + 12-week study-plan template
  = **20 PDFs** in `downloads/` (MATERIALS.md).
- Scripted PDF verification, 17/17 model papers: opens cleanly (pdfinfo); bank
  Q1 text present; answer-key table complete (count == questions); first/middle/
  last key entries match the bank's keyed letter AND option text; honest label
  present.
- Official links on hubs/types credit the body and open on its own site: HEC
  sample papers (landing + verified direct PDFs for USAT-E/M/A, HAT General &
  Engineering, both weightage PDFs), ACT free-prep hub (4 official practice
  tests), ETS structure page + GRE home, NUST weightings page + CBNET demo,
  College Board practice page, NTA JEE/NEET sites, ETC portal.
- Download wiring = settled fleet pattern: genuine download first
  (`<a download data-dl>`); the Smartlink hook in assets/js/ads.js fires on
  `[data-dl]` exactly as on sibling sites and stays inert while the site's
  Adsterra keys are unpasted (console item — none invented). No download is
  blocked, delayed or faked.

## Tests

- tests/engine-e2e.mjs — **96/96 ALL PASSED** (1 expectation updated: seeded
  dashboard now spans 18 categories, was 14 — the count is computed live by
  progress.js; the test's hardcoded figure was stale, product behaviour true)
- tests/ownresult-new-banks.mjs (wave-1 banks) — **160/160**
- tests/ownresult-wave2.mjs (NEW — the 14 wave-2 banks through the real UI:
  all-correct / all-wrong / half-skipped, grade() cross-check, topic tables,
  full review truth) — **224/224**
- tests/structure-new.mjs (NEW — architecture presence, every internal link
  resolves, downloads integrity both directions, sitemap exactness, unique
  titles) — **3,276 passed, 0 failed**

## Honest deferrals

- Mocks in preparation (pages live with pattern + official samples + material,
  labelled honestly): USAT-A, USAT-GS, USAT-COM, HAT-III, HAT-IV, HAT-General,
  NET-Natural Sciences. NET-Architecture gets no MCQ mock by design — half its
  paper is a drawing/design assessment an MCQ engine would only fake.
- GRE formats the engine cannot mark honestly (Numeric Entry, Select One or
  More, Select-in-Passage, two-answer Sentence Equivalence, the AW essay) are
  excluded and labelled, not faked — an engine programme, as with JEE's 15
  numerical-value questions (also excluded + labelled).
- Full-length replica papers (USAT 75-MCQ Part I sittings, NET 200, NEET 180,
  JEE 75) remain the standing depth gap — sets are blueprint-true scaled
  sittings and say so.
- Fees/dates marked UNVERIFIED in research are not printed as fact: no USAT/HAT
  fee anywhere (portal-set per sitting); ACT/GRE/JEE/NEET/NET figures are
  printed only with "as published / confirm on the official site" framing.
- Next wave: UCAT (UK) first, then TestAS (Germany) — blueprints verified in
  RESEARCH_WORLDWIDE2.md §7.
