# Test Arena — Enhancement Pass (Queue 70) — 9 December 2026

Owner's order (9 Dec, ~20:45 PKT): SubtitleFlow / CreatorFlow / Data File Workbench
set the quality bar — make Test Arena better still: more features, easier to use,
and excellent SEO / keywords / Google ranking. This record covers the deep review
(Phase 1), the six-axis build (Phase 2) and the SEO programme (Phase 3).

Site: https://test-arena-1nz.pages.dev · Repo state before this pass: `bea3ed7`
(33 banks / 1,478 questions / 96 pages).

**Ads note (standing):** Test Arena is NOT among the 46 websites registered in the
owner's Adsterra account (confirmed by the full account harvest, 9 Dec). Its ad
slots therefore stay exactly as they are — empty, keyless, self-removing. No keys
were invented. Registration joins the owner's signed-in Chrome batch.

---

## Phase 1 — Deep review (four independent workstreams)

### A. UX / stranger walk (PC + mobile)
Verdict: the core job works unaided — a first-time student can pick a mock, sit it
under the clock and understand the result. Findings: **P0 = 1, P1 = 9, P2 = 11.**

- **P0 — the quiz destroyed keyboard/screen-reader context on every interaction.**
  `renderQuiz()` rebuilt the shell via `innerHTML=""` after every answer, flag and
  navigation click; the focused control was deleted each time, options had no
  radio semantics, and there was no live announcer.
- P1 highlights: homepage was a flat ungrouped wall of 33 mock cards with **no
  search/filter anywhere on the site** and countries routed *below* the mocks;
  "Related pages" was fake (next 5 pages in dictionary order — SAT Math
  "recommended" USAT/HAT mocks); no visible breadcrumbs and breadcrumb schema
  skipped Country → Exam → Type; mock pages never linked to their own type page;
  in-preparation type pages contradicted themselves ("Sit the mock for YOUR
  category first" on pages with no mock) and linked to no live sibling mocks;
  the hero mini-test note claimed "The full mocks are 50 questions" (only 9/33
  are; range 30–60); the Urdu toggle's promise was broken at scale (only 6/33
  banks carry `intro_ur`, questions are never Urdu, toggle absent from results);
  `ads.js` removed unfilled slots after 4.5 s — a guaranteed layout shift on
  every page; mock intros stacked up to five equal-weight doors; `/plan/`
  listed 33 look-alike mocks and personalised from only the selected mock.
- P2 highlights: native `confirm()` finish with no jump-to-unanswered; practice
  mode one-way (no Back); `/report/` had no per-question review because history
  never stored the student's picks; bank-fetch failure was a dead end with no
  retry and no `<noscript>`; reveal-on-scroll content stayed invisible without
  IntersectionObserver.

### B. Own-result / data integrity (independent auditor)
**P0 = none, P1 = none.** All five shipped suites green at the old commit
(engine-e2e 96/96; own-result probe 9/9 mocks; new-banks 160/160; wave-2
224/224; structure 3,276/0). Independent counts reconciled exactly: 33 banks,
1,478 questions, 20 PDFs, 94 sitemap URLs. Scoring arithmetic proven in source
and in 4 independent end-to-end UI runs (PPSC mixed 7.5/50; JEE alternating
22.5/60; FAST all-wrong 0/50 with no false deduction; SAT R&W all-correct raw
54/54 with no fake scaled score). **Blind key sample: 66/66 (2 per bank × 33).**
Six P2 nits: the "50 questions" homepage sentence; 3 cross-bank identical
questions (consistent keys); GRE-Verbal Q23 had two defensible weakeners;
negative totals shown without a floor note; six terse one-line explanations;
the two own-result suites share port 8143 (run sequentially — done in this pass).

### C. SEO / keywords / competitors
Technical health ~7.5/10: canonicals 10/10, zero duplicate titles/descriptions,
one H1 per page, zero orphans (2,354 internal links), sitemap exact, IndexNow
key present. Weak layers: meta descriptions ran 165–286 chars; most titles
>60 chars; FAQPage schema on the homepage only; no ItemList on hubs; no visible
breadcrumbs; sitemap had no `<lastmod>`; one shared OG image; intent skew
("free" ×42, "mock test" ×34, "past paper" ×0, "syllabus" ×4).
**Biggest ranking handicap: mock pages exposed ZERO questions to crawlers** —
banks are JS-loaded JSON, so a mock page's static HTML was ~420 words of
instructions, while every ranking competitor shows sample questions with answers
in HTML. Most winnable family: HAT/USAT. No rank promises made anywhere.

### D. New-exam feasibility — UCAT (UK) vs TestAS (Germany)
**Verdict: BUILD UCAT now; DEFER TestAS.**
UCAT 2026 (ucat.ac.uk): 4 subtests, 184 questions, 111 minutes — Verbal
Reasoning 44/22 min, Decision Making 35/37, Quantitative Reasoning 36/26
(each scored 300–900, total 900–2700), Situational Judgement 69/26 (Band 1–4);
no negative marking; Abstract Reasoning was removed in 2025. 42,359 UK +
17,341 ANZ sittings in 2026; official mean total 1918. TestAS deferred: its
digital Core Test (Figure Sequences / Mathematical Equations / Latin Squares)
cannot be represented honestly in a single-answer text-MCQ engine (0/3 subtests
fit), its fee is unverifiable across sources (€100/€150/€160–170 conflict), and
its audience is 1–2 orders of magnitude smaller. Revisit if the engine gains
image/numeric-entry support or fleet traffic shows German demand.

## P0 fact corrections (verified against official sources this pass)

1. **ECAT — the site was WRONG.** UET's official ECAT pages and Fall 2026
   announcement: 100 MCQs, 100 minutes, +4 per correct answer, **NO negative
   marking** (2025 deducted −1; 2026 does not). The site claimed +4/−1 in the
   ECAT hub title/description/lede/facts, the mock card blurb, the bank JSON
   (`negative: 0.25`, intro + Urdu intro) and the engine's scale note. All
   corrected to the current rule; strategy copy flipped to "attempt
   everything". Historical records (REVIEW_8DEC.md etc.) are unchanged — they
   were true of the old rule.
2. **MDCAT — the site was WRONG.** PMDC's final MDCAT Curriculum 2025
   (26 May 2025), confirmed by PMDC as applying to MDCAT 2026: **180 MCQs,
   3 hours — Biology 81 · Chemistry 45 · Physics 36 · English 9 · Logical
   Reasoning 9 — no negative marking, pass 55% MBBS / 50% BDS.** The site
   stated the superseded 200 MCQ / 3h30 / 68-54-54-18-6 pattern in the hub
   and the Biology bank's intro. All corrected.

## Phase 2 — Six-axis build (what changed)

- **Interface / ease:** homepage rebuilt as hero → progress band → **countries**
  → **find-your-test** (live search box + country filter over country-grouped
  mock cards, with a no-match help note) → why-mocks → exam types → FAQ →
  closing. Visible breadcrumbs on every page (Home → Country → Exam → Type →
  mock). Mock pages link back to their own type page. In-preparation type
  pages now show their exam's live sibling mocks and a type-aware roadmap
  first step. Bank/Teaching "in preparation" blocks name only the closest
  live sets instead of all 33.
- **Working (engine):** the P0 accessibility rebuild — options are a real
  `radiogroup` with `aria-checked`, a visually-hidden `aria-live` announcer
  speaks every question change, focus is restored to the equivalent control
  after every re-render, and the results heading takes focus on finish. The
  language toggle now works on the results screen. **Pre-submit check screen**
  replaces the native `confirm()`: it lists every unanswered and flagged
  question as a jump-to chip while the timer keeps running. **On-screen
  calculator** on the banks whose real exam allows one (SAT Math, ACT Math,
  GRE Quant — `calculator: true` in their JSON). Practice mode gained a Back
  button. Bank-load failure offers a retry. The engine now **saves the
  student's own picks** with each finished mock, so `/report/` renders a full
  per-question review (your answer beside the right one, with explanations).
  `/plan/` groups its picker by exam, aggregates weak topics across **all**
  mocks in the category, remembers the exam date per category on-device, and
  shows a days-to-go countdown. Intro doors are hierarchised (Resume is the
  primary door when an attempt exists; Start steps back). The Urdu toggle now
  carries an honesty note where a bank has no Urdu intro: questions are in
  English; the toggle changes instructions and buttons only.
- **Mobile:** the finder, breadcrumbs, sample-question blocks and calculator
  are all fluid-width with ≥44 px targets; grouped mock headings replace one
  33-card scroll wall.
- **Animation:** reveal-on-scroll now falls back to fully visible when
  IntersectionObserver is unavailable (content can never be stranded
  invisible).
- **Ads:** slots unchanged and keyless (site unregistered — see header note);
  the one fix is behavioural: unfilled slots now collapse **immediately** at
  script run instead of after 4.5 s, removing the guaranteed CLS the audit
  flagged. No keys invented, no format changes.
- **Data fixes from the audit:** GRE-Verbal Q23's second defensible weakener
  replaced with a neutral statement (key unchanged); the false "50 questions"
  hero sentence replaced with the computed real range (30–60).

## Phase 3 — SEO / keywords / ranking programme

- **Sample questions in static HTML (the big one):** every mock page now
  server-renders its bank's first 8 questions with options, the correct
  option marked, and the explanation — real content for crawlers and for
  students judging a mock before starting. Plus a `<noscript>` route to the
  pattern page.
- **Titles/meta discipline:** homepage retitled to the primary intent
  ("Free Mock Tests Online — Timed Practice Tests for Every Exam"); mock
  title formula shortened; type-page formula made honest (mocks-live vs
  pattern-only); the longest stored titles rewritten (SAT, USAT, HAT, GRE,
  NEET, JEE, NET, FAST, ACT, PPSC, country hubs); `head()` auto-trims meta
  descriptions to ≤160 chars at a word boundary and the build prints a
  warning for any title >75 chars (zero remain). `og:image:alt` and an
  explicit `twitter:image` added.
- **Schema:** full BreadcrumbList matching the visible trail; ItemList on
  every exam hub and country page; visible FAQ sections with FAQPage schema
  on the 8 highest-demand hubs (MDCAT, ECAT, NET, USAT, HAT, PPSC, CSS, SAT)
  written from verified facts only; Quiz schema unchanged on all mocks.
- **Internal linking:** "Related pages" rebuilt from real relations (same
  hub/type/siblings/country) plus cross-exam cluster blocks — engineering
  (ECAT/NET/FAST/USAT), one-paper & commissions (PPSC/FPSC/CSS/banks/
  teaching), graduate (HAT/NTS/GRE), medical (MDCAT/NEET/USAT), US (SAT/ACT).
- **Sitemap:** `<lastmod>` (build date) on every URL; IndexNow resubmission
  for all changed URLs at ship time.
- **Keyword map (per family, demand observed from live SERPs — no volumes
  invented):** primary pattern per exam is "<exam> mock test free" +
  "<exam> practice questions" + pattern/syllabus intent, carried in titles,
  H1s, hub FAQs and the sample-question blocks.
- **Measurement (honest framing):** GSC baseline at ship; per-fix cohorts
  reviewed at +14/+28 days against an untouched control cohort; a 12-query
  watchlist (mdcat mock test, ecat mock test, ppsc one paper mock, usat mock
  test, hat mock test, net mock test, css english mock, sat math practice,
  ucat practice questions, free mock tests online, neet mock test, jee main
  mock test); 60-day kill/keep judgement for any new page family. No ranking
  positions are promised — only the inputs are controlled.

## UCAT build (new exam family)

Built per the Phase 1-D verdict: a new **United Kingdom** country hub and a
**UCAT** exam hub with four subtest type pages and four original banks —
**150 new questions, 37 banks / 1,628 questions / 106 pages** in total.

| Bank | Size | Blind verification (independent agent, key-stripped copy) |
|---|---|---|
| Verbal Reasoning | 44 Q · 22 min (full length) | **44/44 agreement, 0 hard key errors.** One systemic flag — inference key positions biased (index 1 = 17/22) — fixed before shipping by re-shuffling inference options to a balanced 6/6/5/5 key distribution; no key text changed |
| Decision Making | 30 Q · 32 min (real pace; drag-and-drop types excluded and disclosed) | **30/30 agreement, 0 hard key errors.** One ship-blocking ambiguity found and fixed: Q8 carried a second necessarily-true option ("Some feathers belong to birds") — replaced with "All feathers belong to birds", explanation rewritten; key positions rebalanced {8,16,3,3} → {8,8,7,7} |
| Quantitative Reasoning | 36 Q · 26 min (full length, calculator on) | **36/36 agreement, 0 hard errors, 0 ambiguous** — shipped as authored |
| Situational Judgement | 40 Q · 15 min (selected) | 46-item pool blind-judged: **41/46 agreement, 0 hard key errors** (all 5 disagreements single-step calibration calls). Final 40 = the verifier's recommended keep list; 6 calibration/design drops (pool items 2, 3, 6, 11, 27, 43). Kept key distribution 12/9/8/11 across the four-point scale |

Honesty rules held throughout: raw scores only (the 300–900 conversion is
unpublished equating — never estimated); SJT Band 1–4 and partial credit are
stated as not reproducible and the set is marked raw; DM's excluded
drag-and-drop types are disclosed on the hub, the type page and in the bank
intro; official practice is **linked** to ucat.ac.uk, never reproduced;
UCAT® trademark + non-affiliation line on the hub. Four authored model-paper
PDFs generated from the banks (VR 29 pp, DM 12 pp, QR 13 pp, SJT 15 pp) —
24 PDFs on site in total. Records: `UCAT_AUTHOR.md`, `VERIFY_ucat-*.md`.
A dedicated own-result suite (`tests/ownresult-ucat.mjs`) drives all four
banks through the real UI in all-correct / all-wrong / half-skipped patterns.

**TestAS (Germany): NOT built** — deferred per Phase 1-D (0/3 digital Core
subtests representable in a text-MCQ engine; fee unverifiable; audience 1–2
orders smaller). Revisit triggers recorded there.

## Recorded deferrals (next content wave, in priority order)

1. **CSS MPT** hub + mock — the dominant CSS search intent (200-MCQ screening
   test) is entirely unserved today; competitors own that SERP.
2. **MDCAT Chemistry + Physics mocks** — closes the MDCAT depth gap against
   purpose-built competitors; Biology alone is live.
3. **NAT set** (NTS) — a weak-SERP open goal.
4. **TestAS** — deferred per Phase 1-D (engine limits + unverifiable fee +
   small audience); revisit triggers recorded there.
5. Per-family OG images; a `/dates/` page collecting per-hub exam-date
   blocks; "redo only what I got wrong" one-tap set from the results screen
   (the engine's practice-set builder already accepts index lists; picks are
   now saved, so this is a small follow-up).

## Tests

All suites run sequentially against the final build (the own-result suites
share port 8143 by design — audit P2-6 — so they are never run in parallel):

- `tests/engine-e2e.mjs` — **ALL CHECKS PASSED** (incl. new assertions for the
  pre-submit check screen and the corrected ECAT rule: 20 right / 30 wrong now
  scores exactly 20/50 with no deduction).
- `tests/ownresult-b-probe.mjs` — **9/9 mocks ALL PASS** (mixed / all-correct /
  all-wrong / half-skipped / retake / refresh-resume / timer-expiry matrix,
  review truth 50/50 per mock, history cross-checked vs /progress/ and
  /report/ — the report now includes the per-question review from saved picks).
- `tests/ownresult-new-banks.mjs` — **160/160**.
- `tests/ownresult-wave2.mjs` — **224/224**.
- `tests/ownresult-ucat.mjs` — **64/64** (new suite for the UCAT banks).
- `tests/structure-new.mjs` — **3,959 passed / 0 failed** (architecture,
  sitemap membership, every internal href, downloads both directions —
  24 PDFs linked ↔ on disk — unique titles).

Test-harness adaptations in this pass (assertions unchanged in strength):
the three own-result suites and engine-e2e now finish through the pre-submit
check screen where they previously relied on the stubbed native `confirm()`;
ECAT expectations updated to UET's current no-negative-marking rule; the
progress-dashboard category count updated 18 → 19 for the new UCAT category;
the UCAT suite's all-wrong pattern uses each question's real option count
(VR has 3-option TFCT items).

End-to-end mocks taken by the coordinator in this pass: the full engine-e2e
PPSC run (25 right / 25 wrong = 18.75/50 under −0.25) and ECAT run through
the real UI; the independent auditor's 4 end-to-end mocks and 66/66 blind
key sample (Phase 1-B); the UCAT suite's 4 banks × 3 patterns with full
review-truth audits; plus blind verification of all 150 new UCAT questions
(VR 44/44, DM 30/30, QR 36/36, SJT pool 41/46 with 0 hard errors — details
in the UCAT section above).
