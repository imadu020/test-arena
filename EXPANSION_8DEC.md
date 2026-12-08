# Test Arena — Worldwide Expansion, 8 Dec 2026

Owner order (Imad, 8 Dec 2026 ~21:22 PKT): add ALL tests — named USAT, SAT, HAT, NET, FAST — with country categories, worldwide, past papers + practice, "each and everything to get ready for the test". Built on the masterpiece commit 5790c07; the existing 9 banks and all their features are unchanged in behaviour (engine e2e re-run green, below).

## Architecture: Country → Exam → Sets

- New country hubs: `/pakistan/` (16 exam types, 17 live sets, 770 questions) and `/usa/` (1 exam, 2 sets, 98 questions), linked from a new homepage "By country" section and the nav.
- Homepage proof stats are now computed at build time from the bank data (19 live sets · 868 questions · 17 exams mapped) — they cannot drift from the truth again.
- Every set carries an honest kind label everywhere it appears (cards, mock-page kicker, exam pages): **Practice Bank** (original questions to the official blueprint) or **Past-Paper Pattern** (original questions modelled on the body's official free sample paper / reported past-paper pattern, credited on the exam page). Nothing is labelled "Official Sample" or "official past paper", because nothing here is one — where a body publishes official free practice, the exam page credits and points to it instead of reproducing it.

## New exams — official patterns and their sources

Pattern research files: RESEARCH_USAT_HAT.md, RESEARCH_NET_FAST.md, RESEARCH_SAT_GLOBAL.md (official sources only: HEC/ETC, NUST, FAST-NUCES, College Board).

### Pakistan

| Exam | Body | Official pattern (verified) | Sets shipped |
|---|---|---|---|
| USAT | HEC Education Testing Council | 100 marks/140 min: Part I 75 MCQs (Verbal 20 · Quantitative 25 · Subject 30 by category) + Part II two written essays (25 marks). Six categories. Qualifying 50/100. No negative-marking rule published by HEC | USAT-E Practice Bank (50 Q) + Past-Paper Pattern (30 Q), Part I only — essays cannot be auto-marked, disclosed on the page, the mock card and the bank intro |
| HAT | HEC Education Testing Council | 100 MCQs/100 marks/120 min, all MCQ. Five categories, Verbal/Analytical/Quantitative weights: HAT-I 30/30/40 · HAT-II 30/40/30 · HAT-III 40/35/25 · HAT-IV 40/30/30 · HAT-General 40/30/30. Qualifying 50/100, validity 2 years. No deduction rule published | HAT-I Practice Bank (50 Q at 30/30/40) + Past-Paper Pattern (30 Q in the official sample's flat 10/10/10 style) |
| NET | NUST | 200 MCQs/200 marks/180 min; NET-Engineering (for ALL Engineering AND Computing incl. BS CS): Mathematics 50% · Physics 30% · English 20%. NO negative marking (brochure + FAQ). Merit NET 75% + HSSC 15% + SSC 10%, best score counts, 4 series/year | Practice Bank (50 Q) + Past-Paper Pattern (30 Q) in the exact weights |
| FAST-NUCES | FAST-NUCES (NU) | Computing weights: Advanced Mathematics 50% · Basic Mathematics 20% · Analytical Skills & IQ 20% · English 10% (70% maths, no Physics/Chemistry). Calculators banned. Real test deducts for wrong answers but FAST does NOT publish the amount; total questions/duration not officially published | Practice Bank (50 Q) + Past-Paper Pattern (30 Q), both running with NO deduction and an explicit disclosure (mock meta line, bank intro, exam page) that the real test deducts an unpublished amount — scores here are an upper bound |

The existing `university-entry-tests` category page now links the four new flagship mocks instead of describing these exams as mock-less.

### United States / worldwide

| Exam | Body | Official pattern (verified) | Sets shipped |
|---|---|---|---|
| Digital SAT | College Board | RW: 2 modules × 27 Q / 32 min = 54 Q, 64 min; Math: 2 × 22 Q / 35 min = 44 Q, 70 min. 98 administered (90 scored + 8 pretest), 134 min + break. Section scores 200–800 (total 400–1600) via module-adaptive equating. No negative marking. Calculator on all Math (built-in Desmos or approved handheld); formula sheet provided. Math ≈25% student-produced response | SAT Reading & Writing (54 Q, 64 min) + SAT Math (44 Q, 70 min) — full official section lengths. Disclosed on page + intros: static non-adaptive format, all-MCQ (no SPR), raw score cannot convert to the 200–800 scale |

## Past-paper sourcing — per exam, honestly

- **HEC (USAT + HAT):** ETC publishes free official sample papers (one per category) at hec.gov.pk → Services → ETC → HAT Sample Papers. USAT samples = shortened style samplers (23 MCQs + essay prompts + key); HAT samples = 30 MCQs in a flat 10/10/10 split. Our Past-Paper Pattern sets are ORIGINAL questions modelled on those samples' style/mix; the samples are credited on both exam pages with the route to them. HEC publishes no past-paper archive; nothing recalled or scraped was used.
- **NUST (NET):** NUST publishes no past papers. Its free official CBNET demo (ugadmissions.nust.edu.pk/demo) shows interface + question style; credited on the NET page. The pattern set follows the official section weights + the demo's style, with an on-page note saying exactly that.
- **FAST-NUCES:** publishes no sample paper and no past papers. The pattern set is labelled an original reconstruction of the reported past-paper pattern in the official weights — on the card, the mock page and the exam page.
- **College Board (SAT):** terms are explicitly restrictive (no reproduction licence for prep/commercial use) — so ALL SAT questions are original-authored to the published blueprint, and the SAT page credits + points to the real official free practice (Bluebook full-length tests, Student Question Bank, Khan Academy official prep). Trademark non-endorsement line carried on the page.

## Key verification — depth rule, per bank

Method: each bank was authored with worked explanations, then re-solved BLIND by an independent verifier (keys/explanations stripped; numericals recomputed in Python/sympy with option substitution; logic sets brute-forced over all permutations; verbal items argued hostile-reading style). A bank shipped only at 100%.

| Bank | Qs | Authoring defects caught & fixed | Blind verification |
|---|---|---|---|
| usat-engineering-mock | 50 | 3 (answer-position skew; fake element-symbol distractors; duplicated analogy relation) | **50/50 keys**; 2 explanation-text errors found by the verifier and fixed at integration (false integral parenthetical; "Group 8" → Group 18 noble gases) |
| usat-past-paper-pattern | 30 | (shared pass above) | **30/30** |
| hat-i-mock | 50 | 6 across both HAT banks (ambiguous floor puzzle + stall puzzle — clues added until brute force gave exactly 1 solution; two-defensible-answer item rewritten; cross-bank duplicate stem; key imbalance; arguable distractor) | **50/50** — all 6 logic sets brute-forced to exactly 1 solution |
| hat-past-paper-pattern | 30 | (shared pass above) | **30/30** |
| net-engineering-mock | 50 | 2 (answer-position skew — 25 keyed swaps; triplicated stem reworded) | **50/50** — 55 numericals recomputed, substitution-confirmed |
| net-past-paper-pattern | 30 | (shared pass above) | **30/30** |
| fast-nuces-mock | 50 | 3 (ambiguous seating puzzle — clue added, brute force 120→1; false distractor-origin claim in an explanation; harness artefact, keys correct) | **50/50** |
| fast-past-paper-pattern | 30 | (shared pass above) | **30/30** — ranking puzzle's counter-intuitive key independently confirmed |
| sat-reading-writing | 54 | 9 item defects in the author's hostile self-review (two second-defensible-key items redesigned; partial-support distractor; one-sided quotation item; two sub-floor stimuli; key skew) | **54/54** — hostile strongest-wrong-option argument on every item; quantitative-evidence items recomputed. (The verifier's one editorial note — a claimed Q13 stem typo — was checked character-by-character at integration: the bank already reads "advocated"; no change needed or made.) |
| sat-math | 44 | 3 (key-position rebalance; intercept-swap planning slip caught pre-write; verification-script float artefact, key correct) | **44/44** — sympy + exact-fraction independent solve, option substitution |
| **Total** | **418** | **28 drafting defects fixed before ship** | **418/418 keys verified (100%)** |

Full per-question tables: VERIFY_usat.md, VERIFY_hat.md, VERIFY_net.md, VERIFY_fast.md, VERIFY_sat-rw.md, VERIFY_sat-math.md. Authoring records: USAT_AUTHOR.md, HAT_AUTHOR.md, NET_AUTHOR.md, FAST_AUTHOR.md, SAT_RW_AUTHOR.md, SAT_MATH_AUTHOR.md.

## Six axes on the new surfaces

1. **Interface:** new surfaces reuse the masterpiece shell and motion system unchanged (single easing family; reveals on marketing bands only; nothing moves inside a test). Country hubs use the same hero + proof-row + card language; exam pages use the same pattern-table layout.
2. **Animation:** unchanged system; no new motion introduced inside any test flow.
3. **Working (probe evidence):** existing engine e2e re-run: **96/96 ALL PASS** (one test literal updated — the progress dashboard's "of N categories" denominator is data-driven and grew 9 → 14 exam categories; behaviour unchanged). New suite `tests/ownresult-new-banks.mjs`: **160/160 PASS** — every new bank driven through the real UI in all-correct / all-wrong / half-skipped patterns: displayed scores equal independently computed expectations, per-topic tables audited row-by-row, and the full review (418 items across patterns) shows the option actually clicked, the true key and the bank's explanation for every item. Timers verified at each bank's true minutes (27–70).
4. **Mobile (release-blocking):** new pages are generated by the same shell as the masterpiece pass — sticky timer bar (`.quiz-top`, offset matched to the mobile header), 44×44px palette buttons, 44px flag/bookmark/clear/filter controls, full-width answer rows (~52px), tables in scroll wrappers at ≤640px. The one new element, the 9th nav item ("By country"), lands in the ≤760px single-row horizontally scrolling nav (overflow-x:auto, nowrap) — it extends the scroll row, it cannot overflow the page. SAT RW passages render with the existing `.q-text{white-space:pre-line}`. Verification method is the same as the masterpiece pass (exact CSS/markup arithmetic + jsdom functional probes; this VM has no headless layout engine, so a rendered-device pass remains the one owner-browser-owed check — stated honestly, as before). Every new mock is completable end-to-end on a phone-sized viewport in the jsdom drives above.
5. **SEO:** sitemap grew **26 → 43 URLs** (10 mock pages + 5 exam pages + 2 country hubs), all generated; scripted re-verification on built output: all titles unique, all meta descriptions unique, canonical + og:url on every indexable page point at https://test-arena-1nz.pages.dev, every JSON-LD block parses, **zero dead internal links** across all pages, robots.txt unchanged and correct. Exam-page titles/descriptions target how students actually search ("NET Pattern — NUST Entry Test, 200 MCQs…", "SAT Pattern & Syllabus — Digital SAT…"). Quiz JSON-LD is emitted for every new mock by the existing generator.
6. **Ads:** untouched by design — ADS_CONFIG still holds only the settled slots (leader pre-content, bottom post-content) with CLS reserves, still EMPTY of invoke keys (the standing console-sitting item; no keys invented). No slot exists inside any test shell — verified in generated markup: ad slots appear only in the page head/foot template, never in `.mock-shell`.

## Ranked backlog — exams not yet built (evidence in RESEARCH_SAT_GLOBAL.md)

1. **ACT (US) — STRONG FIT, next.** Enhanced ACT blueprint (English 50 Q/35 min, Math 45/50, Reading 36/40, Science 40/40 optional), linear not adaptive, 1–36 scoring, 4 free official full-length practice tests to model patterns on. Would open a second US exam under the existing /usa/ hub.
2. **GRE General (global) — PARTIAL FIT.** ETS blueprint: Verbal 27 Q and Quant 27 Q in two section-adaptive modules each (~1h58 total with the essay). MCQ core fits, but the real test includes multi-select, numeric-entry and select-in-passage formats plus a scored essay — needs an engine extension for honest coverage; 2 free POWERPREP tests exist as pattern sources.
3. **USAT remaining categories (PK) — buildable now.** USAT-M (Pre-Medical) is the highest-demand sibling; USAT-CS next. Same Part-I-only honesty applies. HAT-II..IV/General weight variants likewise reuse the HAT engine entries.
4. **IELTS Academic — POOR FIT for this engine (scoped only, if ever).** Listening is audio, Writing is two essays, Speaking is a live interview; only part of Reading/Listening is MCQ-shaped. A truthful IELTS product needs audio + writing assessment — a different programme, not a bank drop-in.
5. **GCSE — DEFERRED.** Not one test: 50+ subject qualifications across four boards (AQA, Pearson Edexcel, OCR, WJEC Eduqas), tiered, mostly written papers. Would need a per-subject/per-board programme of its own.
6. **Also logged from the masterpiece review backlog (unchanged):** full-length 100-question replica papers for the big Pakistan exams (PPSC 100 Q, NET 200 Q) remain the largest depth gap; pace analytics; per-question Urdu.

## Standing notes

- Test Arena's Adsterra invoke keys and the remaining console chain (GSC/Bing/GA4) still require the owner's signed-in Chrome sitting — unchanged by this build; placements are ready.
- Pattern facts on all new pages are dated "checked 8 December 2026" and every exam page tells students to confirm dates/fees on the official site.
