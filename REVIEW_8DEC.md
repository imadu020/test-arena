# Test Arena — Deep Review, 8 Dec 2026

Phase 1 of the masterpiece programme (owner standard: deep review → own-result test → competitor comparison → six-axis build). Evidence files: KEYFIX_A1.md, KEYFIX_A2.md, KEYFIX_A3.md, OWNRESULT_B.md, STRANGER_C.md, COMPETITORS_D.md.

## Verified inventory (counted from data, not copy)

- 26 sitemap URLs, zero dead internal links; 9 mocks × exactly 50 questions = **450 questions**, 4 options each, explanation on 450/450, 0 invalid answer indices.
- Marking as configured: +1 per correct, max 50 per mock; negative marking only on PPSC GK (−0.25) and ECAT Maths (−0.25 against +1 — the real +4/−1 at the same ratio, disclosed in the ECAT intro). No floor at zero, and none promised.
- Times: 35–60 minutes per mock. Features live: per-topic untimed practice with instant feedback, resume of interrupted attempts, question shuffle, keyboard answering, EN/UR interface toggle, /progress/ dashboard, adaptive weak-topic re-test, spaced review queue, /plan/ exam-day plan generator, printable /report/.
- 3 categories (University Entry Tests, Bank Jobs, Teaching Tests) honestly badged "Mocks in preparation" — no fake playable links anywhere.

## Answer-key verification — 450/450 questions, 100% coverage

Every question in every bank was independently solved/verified (numericals computed in Python/SymPy; analytical sets brute-forced over all permutations; uncertain GK verified by web search).

| Bank | Checked | Wrong keys | Bad questions | Explanation errors | Defect rate |
|---|---|---|---|---|---|
| PPSC GK | 50/50 | 1 | 0 | 0 | 2% |
| FPSC GK | 50/50 | 0 | 1 | 0 | 2% |
| CSS English | 50/50 | 0 | 1 | 0 | 2% |
| MDCAT Biology | 50/50 | 0 | 1 | 2 | 6% |
| Inter Physics | 50/50 | 0 | 0 | 2 | 4% |
| Matric Maths | 50/50 | 0 | 1 | 0 | 2% |
| ECAT Maths | 50/50 | 0 | 0 | 0 | 0% |
| NTS GAT | 50/50 | 0 | 2 | (2 rewritten with repair) | 4% |
| Army Initial | 50/50 | 0 | 0 | 0 | 0% |
| **Total** | **450/450** | **1** | **6** | **4** | **12 defects / 450 = 2.7%** |

All 12 defects fixed at source in the bank JSONs (KEYFIX_A1/A2/A3 logs carry per-question evidence):
- The one wrong key: PPSC Q8 "longest international border" was keyed Afghanistan on an outdated textbook claim; authoritative figures (India 2,912 km vs Afghanistan 2,430 km; LoC-inclusive India ~3,323 km) make India correct under every current count. Key + explanation corrected.
- NTS Q44/Q45: the shared logic-set stem was under-constrained (brute force: two valid arrangements, keys each wrong in one). One clue added to the stem forces the unique arrangement; both keys now provably correct; explanations rewritten.
- Remaining defects were malformed options, two-correct-option stems, and explanation errors (CO₂ transport shares, Krebs cycle location, dielectric reasoning for an isolated capacitor, DNA/RNA pairing stem) — all repaired, counts and schema unchanged (50 per bank).

## Own-result test — exhaustive matrix, 0 failures

All 9 mocks × 4 patterns (all-correct / all-wrong / half-skipped / mixed 10✓-10✗-30 skip), driven through the real UI with expected scores computed independently from the bank data: **36/36 PASS**, including PPSC/ECAT all-wrong = −12.5 displayed honestly (no zero floor). Per-topic tables audited row-by-row on all 9 mixed runs — sums match totals, zero row mismatches. Review truth: **450/450 review items** show the option actually clicked, the true correct option, and the bank's explanation. Refresh mid-test ×9: resume offered with answers and timer intact (as the site claims). Timer expiry ×9: auto-submits and scores only answered questions. Retake ×9: clean reset, history holds all attempts with true scores. /progress/ and /report/ render stored scores verbatim (11/11 checks). Live engine.js verified byte-identical to the local build.

## Stranger walk — every distinct page type

A stranger CAN pick a test, start, answer, navigate, submit and understand the result unaided; results/review are the strongest screens. Ranked friction (full table in STRANGER_C.md):

1. **P1 — No flag/bookmark/mark-for-review anywhere.** Palette has 3 states only; "parked to revisit" is indistinguishable from "never seen". The owner's reference model and the CBT standard both have it.
2. **P1 — Timer is not sticky.** Only the site header sticks; the clock scrolls off on long questions, worst on mobile.
3. **P1 — PPSC "full-length" overclaim.** Homepage card + /ppsc/ say full-length / "exactly those rules" for a 100Q/90min exam; the mock is 50Q/45min. ECAT's 50-mark scaled ratio is fair but unexplained on the test/results screens; MDCAT Biology-only is disclosed on the category page but not the mock page.
4. **P2 — Urdu toggle translates only the chrome.** Questions/options/explanations are English in 9/9 banks; intro_ur missing in 3/9 banks (silent fallback); no toggle on results/review/progress/plan/report.
5. **P2 — Silent refresh/leave behaviour.** No beforeunload warning; zero-answer attempts vanish; practice mode saves nothing (refresh = total loss).
6. **P3 — Results show two unlabelled "scores"** (marks after deduction beside % correct); no way to clear an answer (costly under negative marking); review is 50 unfilterable items; homepage hero panel looks tappable but is static.

## Mobile findings (release-blocking inputs)

- Answer options are exemplary: full-width rows, ~52px+ tap height.
- **Palette buttons are 34×34px** (sub-44) and are used up to 50× per test; nav links ~32px, language toggle ~36px.
- `table.data`/`table.topics` have no scroll wrapper — can clip at 360px (long topic names + verdict column); overflow-x: clip masks it as cut content.
- Test shell itself is ad-free; leader ad correctly hidden ≤760px.

## Competitor comparison (full depth — COMPETITORS_D.md)

- **thevu.app correction:** it is a subscription semester-prep platform for Virtual University students (PKR 299/mo+; quizzes paywalled; registration required), NOT an exam-mock platform. Bookmarks / exam-identical mock screen / attempt history could NOT be evidenced on public pages; "timed mock exams" is roadmap language only. The owner's reference is therefore treated as an experience model, not a verified feature list.
- Testbook: full-length replicas + 5-state TCS palette + ranks, but ~99% of tests locked behind paywall. IndiaBIX: free + worked explanations + formula scaffolding, no exam screen, heavy ads. PakMcqs: answer-key lists, heavy ads, slow mobile. GoTest: explicitly NO negative marking anywhere. SmartPrep (strongest direct rival): free, daily challenge, but job-test banks look like a relabelled generic pool (~919 MCQs identically across PPSC/FPSC/SPSC/KPPSC).
- **Where Test Arena already wins:** truthful per-exam negative marking; the whole product free with no account; an explanation for every question; free adaptive re-test + spaced review (rivals charge); fully client-side privacy; a real test screen vs blog-with-questions incumbents.
- **Ranked gaps:** 1) no full-length replica paper (M) 2) bank depth 450 (L) 3) palette states + flag (S–M) 4) bookmarks deck (S) 5) pace analytics (M) 6) peer/merit context — static official merit bands only (S) 7) pre-topic teaching layer (M) 8) single-subject entry mocks (M) 9) daily-challenge/countdown hooks (S) 10) history export/import (S) 11) custom test builder (M) 12) per-question error-report channel (S) 13) shareable score card (S) 14) per-question Urdu (L) 15) difficulty tags (S).

## Phase 2 build list (from this review)

Engine: flag/mark-for-review with 5-state palette (answered / flagged / answered+flagged / current / unseen), bookmarks deck (save from test + review, listed on /progress/, feeds spaced review), clear-answer control, review filters (all / wrong / skipped / flagged), results labelling (marks vs % correct named), practice-mode progress save, beforeunload guard during an active attempt.
Pages/CSS: sticky timer bar in the test screen, palette buttons ≥44px, table scroll wrappers, honest copy fixes (PPSC "full-length" → truthful 50-question paper wording, ECAT scale note on mock + results, MDCAT Biology-only note on the mock page), hero with a live playable mini-test, one calm motion system (nothing distracting inside a timed test), SEO re-verified against the real suffixed URL, ads audited to pre-test/results positions only with CLS reserves.
Deferred honestly: full-length 100Q papers and bank expansion (L), pace analytics (M), mixed-subject MDCAT paper (M), per-question Urdu (L) — recorded as the ranked backlog, not faked.
