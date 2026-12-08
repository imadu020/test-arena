# Test Arena — Phase 1 Deep Review, Workstream B: Exhaustive Own-Result Matrix + Flow Probes

**Date:** 8 Dec 2026 · **Probe:** `tests/ownresult-b-probe.mjs` (jsdom harness, same pattern as
`tests/engine-e2e.mjs`; raw machine results in the probe run — TOTAL PROBLEMS: 0)
**Scope:** all 9 mocks × 4 answer patterns driven through the **real UI** (option clicks, palette
navigation, Finish button), plus review-truth audit, refresh/resume, timer-expiry, retake and
history (/progress/ + /report/) probes.
**Validity:** the live site was verified byte-identical to the local build before probing —
`assets/js/engine.js` and `assets/data/ecat-mathematics.json` fetched from
https://test-arena-1nz.pages.dev diff-clean against this repo, mock pages return 200. The local
harness therefore tested exactly what visitors get.

## Marking schemes, read from the bank data (not assumed)

The engine's `grade()` awards **+1 per correct answer**, deducts `bank.negative` per wrong answer,
skipped = 0, max score = 50 for every mock. Only two banks carry negative marking:

| Mock | Minutes | Negative | Scheme as stated on the site |
|---|---|---|---|
| PPSC GK (`ppsc-general-knowledge`) | 45 | 0.25 | +1 / −0.25, max 50 |
| FPSC GK (`fpsc-general-knowledge`) | 45 | 0 | +1 / 0, max 50 |
| MDCAT Biology (`mdcat-biology`) | 60 | 0 | +1 / 0, max 50 |
| ECAT Mathematics (`ecat-mathematics`) | 50 | 0.25 | +1 / −0.25, max 50 (see ECAT note below) |
| CSS English (`css-english`) | 45 | 0 | +1 / 0, max 50 |
| NTS GAT General (`nts-gat-general`) | 45 | 0 | +1 / 0, max 50 |
| Armed Forces Initial (`army-initial-test`) | 35 | 0 | +1 / 0, max 50 |
| Inter Physics (`inter-physics`) | 45 | 0 | +1 / 0, max 50 |
| Matric Maths (`matric-maths`) | 40 | 0 | +1 / 0, max 50 |

**ECAT note (checked, NOT a mismatch):** the real ECAT is +4/−1 (200-mark maths section), but the
mock's own intro states in plain words: *"The real ECAT marks +4 for a correct answer and −1 for a
wrong one; this mock applies exactly the same ratio (−0.25 against +1)"*. The site therefore
promises a scaled 50-mark scheme, and it delivers exactly that scheme (below). No visitor is told
to expect 200.

**Negative-score floor (checked):** there is **no floor at zero**, and the site's stated scheme
promises none — all-wrong on a negative-marking mock honestly displays **−12.5 / 50** (see matrix).

## Patterns used (identical for every mock)

- **ALL-CORRECT** — every question answered with the keyed-correct option.
- **ALL-WRONG** — every question answered with `(key+1) mod 4`, a definitely-wrong option.
- **HALF-SKIPPED** — first 25 answered correctly, last 25 never answered.
- **MIXED** — Q1–10 correct, Q11–20 wrong, Q21–50 skipped.

Expected scores were computed **independently in the probe** from the bank JSON (hand rule:
correct ×1 − wrong ×negative), never by calling the engine. The pure `grade()` core was also
cross-checked against the same independent expectations for all 4 patterns × 9 mocks: **36/36 match**,
including per-topic correct/attempted/total.

## Full matrix — expected vs displayed (all through the real UI)

### 1. PPSC GK — neg 0.25, 45 min
| Pattern | Expected | Displayed | Sub-line shown | Verdict |
|---|---|---|---|---|
| All-correct | 50 | 50 / 50 | 50 correct · 0 wrong · 0 skipped · 100% | PASS |
| All-wrong | −12.5 (50×−0.25, no floor) | −12.5 / 50 | 0 correct · 50 wrong · 0 skipped · 0% | PASS |
| Half-skipped | 25 | 25 / 50 | 25 correct · 0 wrong · 25 skipped · 50% | PASS |
| Mixed | 7.5 (10 − 10×0.25) | 7.5 / 50 | 10 correct · 10 wrong · 30 skipped · 20% | PASS |

### 2. FPSC GK — no negative, 45 min
| Pattern | Expected | Displayed | Verdict |
|---|---|---|---|
| All-correct | 50 | 50 / 50 | PASS |
| All-wrong | 0 | 0 / 50 | PASS |
| Half-skipped | 25 | 25 / 50 | PASS |
| Mixed | 10 | 10 / 50 | PASS |

### 3. MDCAT Biology — no negative, 60 min
| Pattern | Expected | Displayed | Verdict |
|---|---|---|---|
| All-correct | 50 | 50 / 50 | PASS |
| All-wrong | 0 | 0 / 50 | PASS |
| Half-skipped | 25 | 25 / 50 | PASS |
| Mixed | 10 | 10 / 50 | PASS |

### 4. ECAT Mathematics — neg 0.25, 50 min (scaled +4/−1 ratio, as the mock page itself states)
| Pattern | Expected | Displayed | Verdict |
|---|---|---|---|
| All-correct | 50 | 50 / 50 | PASS |
| All-wrong | −12.5 | −12.5 / 50 | PASS |
| Half-skipped | 25 | 25 / 50 | PASS |
| Mixed | 7.5 | 7.5 / 50 | PASS |

### 5. CSS English — no negative, 45 min
| Pattern | Expected | Displayed | Verdict |
|---|---|---|---|
| All-correct | 50 | 50 / 50 | PASS |
| All-wrong | 0 | 0 / 50 | PASS |
| Half-skipped | 25 | 25 / 50 | PASS |
| Mixed | 10 | 10 / 50 | PASS |

### 6. NTS GAT General — no negative, 45 min
| Pattern | Expected | Displayed | Verdict |
|---|---|---|---|
| All-correct | 50 | 50 / 50 | PASS |
| All-wrong | 0 | 0 / 50 | PASS |
| Half-skipped | 25 | 25 / 50 | PASS |
| Mixed | 10 | 10 / 50 | PASS |

### 7. Armed Forces Initial — no negative, 35 min
| Pattern | Expected | Displayed | Verdict |
|---|---|---|---|
| All-correct | 50 | 50 / 50 | PASS |
| All-wrong | 0 | 0 / 50 | PASS |
| Half-skipped | 25 | 25 / 50 | PASS |
| Mixed | 10 | 10 / 50 | PASS |

### 8. Inter Physics — no negative, 45 min
| Pattern | Expected | Displayed | Verdict |
|---|---|---|---|
| All-correct | 50 | 50 / 50 | PASS |
| All-wrong | 0 | 0 / 50 | PASS |
| Half-skipped | 25 | 25 / 50 | PASS |
| Mixed | 10 | 10 / 50 | PASS |

### 9. Matric Maths — no negative, 40 min
| Pattern | Expected | Displayed | Verdict |
|---|---|---|---|
| All-correct | 50 | 50 / 50 | PASS |
| All-wrong | 0 | 0 / 50 | PASS |
| Half-skipped | 25 | 25 / 50 | PASS |
| Mixed | 10 | 10 / 50 | PASS |

**Matrix total: 36/36 UI runs PASS** — displayed score hero and the correct/wrong/skipped
sub-line matched the independent expectation in every single run. Skipped questions counted as
neither right nor wrong everywhere (half-skipped = exactly 25 on all 9, including the two
negative-marking mocks — no deduction leaked onto skipped questions).

## Per-topic breakdown (MIXED pattern, audited row-by-row on all 9 mocks)

For every mock, every topic row on the results screen was compared against the pattern's
hand-computed per-topic counts: topic name, `correct / total`, and % (= correct/total). Row sums
equal the run totals (10 correct / 50 questions) on all 9. **PASS ×9, zero row mismatches.**
Worked examples (correct/attempted/total under the mixed pattern — first 10 questions correct,
next 10 wrong, rest untouched):

- **PPSC:** Pakistan Affairs 10/10/10 · Everyday Science 0/8/8 · World GK 0/2/8 · English 0/0/6 ·
  Basic Mathematics 0/0/5 · Computer 0/0/5 · Islamiat 0/0/5 · Urdu 0/0/3 — sums to 10 correct, 20 attempted, 50 total. ✔ matches displayed table.
- **ECAT:** Algebra & Functions 8/8/8 · Trigonometry 2/7/7 · Sequences & Series 0/5/5 ·
  Differentiation 0/0/7 · Integration 0/0/5 · Analytic Geometry 0/0/7 · Matrices & Vectors 0/0/5 ·
  Probability & Logarithms 0/0/6 — sums to 10 correct, 20 attempted, 50 total. ✔
- **NTS GAT:** Verbal Reasoning 10/18/18 · Quantitative Reasoning 0/2/17 · Analytical Reasoning
  0/0/15 — sums to 10 correct, 20 attempted, 50 total. ✔

## Review truth (step 5) — PASS, exhaustive, all 9 mocks

After the MIXED run on each mock, **all 50 review items** (450 items total) were audited against
the bank and the clicks actually made:
- question text and numbering identical to the bank;
- right/wrong card class matches whether the clicked option was the key;
- the line names the **true correct option** (letter + full text) on every item;
- on every wrong pick, the line names **the exact option the probe clicked** ("you picked X. …") —
  **zero review lies found** (no item showed a different answer than the one clicked);
- correct picks are tagged "✓ Correct" with no spurious "you picked"; skipped items are tagged
  "✗ Skipped" (they share the `.wrong` card class and a ✗ glyph with wrong answers, but the tag
  text itself is truthful);
- the explanation under every item is byte-identical to the bank's `explain` for that question.

## Refresh mid-test (step 6) — PASS, all 9 mocks, behaviour matches the site's claim

Probe: start a mock, answer Q1–7 with a known alternating correct/wrong pattern, then reload the
page (fresh page load carrying only the persisted localStorage, exactly what a real reload keeps).
Evidence per mock (identical shape ×9; PPSC values shown, others in the probe output):

- The attempt **is** preserved: `ta-prog-<slug>` holds the 7 answers, `current = 6`, and the saved
  `leftSec` (2700 s for PPSC = the full clock, because the probe answered inside the first second;
  the seeded-expiry probe below proves a partially-spent saved clock is honoured).
- The intro offers **"Resume your unfinished attempt"** — exactly what the README and the intro's
  own timer note promise ("Leave mid-way and this device will offer to resume where you stopped").
- After Resume: header reads **"Question 7 of 50 · 7 answered"**; the timer shows the saved
  `leftSec` value; revisiting Q1–7 shows **each question's selected option is exactly the option
  clicked before the reload** (all 7/7 on all 9 mocks); Q8 shows no selection.
- Minor observation (not a failure): resume is only *offered* when at least one answer exists
  (engine condition `answers.some(a => a !== null)`). A visitor who starts, answers nothing and
  leaves gets a clean start next time — nothing of theirs is lost, but the timer position is not
  resumed in that edge case.

## Timer expiry (step 7) — PASS, all 9 mocks

Probe: an interrupted attempt was seeded with 5 correct answers, 45 blank, and **2 seconds left**,
then resumed. On every mock the test **auto-submitted itself** when the clock ran out and scored
**only the answers given**: displayed **5 / 50**, sub-line "5 correct · 0 wrong · 45 skipped",
the saved in-progress state was cleared, and a history entry with score 5 was written. No answers
were invented, none of the 5 given answers were lost.

## Retake (step 8) — PASS, all 9 mocks

Runs 2–4 of every session were started via the results screen's "Take this mock again" → intro →
Start. Before answering, each retake was inspected: **no carried selection on Q1, "0 answered",
timer at the full duration** (45:00 / 60:00 / 50:00 / 35:00 / 40:00 as applicable), question 1 of
50. After the four runs, each mock's history held **all 4 attempts, newest first, with their true
scores** — e.g. PPSC `[25, −12.5, 50, 7.5]`, FPSC/MDCAT/CSS/NTS/Army/Inter/Matric
`[25, 0, 50, 10]`, ECAT `[25, −12.5, 50, 7.5]` — exactly the run order reversed, nothing missing,
nothing invented. The history block on the results screen and the saved `ta-hist-<slug>` entry
(score, max 50, mode "test") matched the displayed score after **every** run (36/36).

## History truth on /progress/ and /report/ (step 9) — PASS

The four real attempts per mock from this probe (36 attempts total) were loaded into the
/progress/ dashboard and the printable /report/:

- /progress/ summary: **"36 attempts across 9 of 9 categories"** ✔.
- Every category card: "Attempts: 4 (4 mock tests, 0 practice)", **"Best mock score: 50 / 50
  (100%)"**, **"Latest: 25 / 50 (50%) — mock test"** (the half-skipped run was the last one taken)
  ✔ ×9.
- /report/ rendered the stored score verbatim for the newest attempt (i=0 → 25 / 50) on all 9
  mocks, and for the oldest attempt (i=3 → mixed score: 7.5 / 50 on PPSC and ECAT) on the two
  negative-marking mocks ✔ ×11 checks.

## Findings summary

- **Release-blocking failures: NONE.**
- **Score mismatches (expected vs shown): NONE** — 36/36 UI patterns, 36/36 pure-`grade()`
  cross-checks, 450/450 review items, 9/9 refresh probes, 9/9 expiry probes, 9/9 retake chains,
  9/9 progress cards, 11/11 report renders.
- **Observations for Phase 2 awareness (not failures):**
  1. Negative totals are shown unfloored (−12.5 / 50) — consistent with the stated scheme, which
     promises no floor; the accompanying % is "% correct" (0% on all-wrong), not score/max.
  2. Resume is offered only once at least one question has been answered; a zero-answer
     interruption restarts cleanly instead of resuming the clock.
  3. ECAT's 50-mark scale is a disclosed ratio-equivalent of the real +4/−1 (stated in the mock's
     own intro) — the category page's "400 marks" describes the real exam, not this mock.

*No site files were edited. Probe script: `tests/ownresult-b-probe.mjs` (not committed).*
