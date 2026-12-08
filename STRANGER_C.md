# Test Arena — Phase 1 Deep Review, Workstream C
## Full Inventory + Stranger Walk of Every Distinct Page Type (PC + Mobile)

- **Site:** `~/workspace/test-arena` — live https://test-arena-1nz.pages.dev (suffixed URL is the real one)
- **Method:** Repo source (`build.py`, built HTML, `assets/js/engine.js`, `progress.js`, `plan.js`, `report.js`, `assets/css/style.css`, `assets/data/*.json` counted programmatically) cross-checked against live page-text fetches of `/`, `/mock/ppsc-general-knowledge/`, `/bank-jobs/` (8 Dec 2026). No live browser was driven; mobile judgements are from the CSS/markup and its responsive rules, as instructed.
- **Date of review:** 8 December 2026
- **Scope note:** This file does **not** edit any site file. Question *correctness* is another workstream; here counts/structure were verified, not answer-key truth.

---

## 1. VERIFIED INVENTORY

### 1.1 Sitemap — 26 URLs, all present on disk, no orphans in the sitemap

`sitemap.xml` lists exactly **26 URLs**, and every one maps to a built page in the repo:

| Group | URLs |
|---|---|
| Home | `/` (1) |
| Categories | `/ppsc/ /fpsc/ /mdcat/ /ecat/ /css-pms/ /nts/ /armed-forces/ /bank-jobs/ /teaching-tests/ /matric/ /inter/ /university-entry-tests/` (12) |
| Mocks | `/mock/<slug>/` × 9 (see §1.2) |
| Utility | `/progress/ /plan/ /about/ /privacy/` (4) |
| **Total in sitemap** | **26** |

Deliberately **not** in the sitemap (both correct):
- `/report/` — built with `noindex, follow`, no canonical; it renders one stored attempt from `?m=<slug>&i=<index>` and is meaningless to index.
- `404.html` — `noindex`, standalone.

**Dead internal links: none found.** All 33 distinct internal `href` targets extracted from every built HTML file resolve to a file/asset on disk. External fleet-directory links (homepage “All our websites”, ~46 sister/fleet links) were not live-checked in this workstream.

### 1.2 The 9 mocks — counts counted from the JSON, not copied from copy

Every bank in `assets/data/` is a dict `{slug, title, minutes, negative, intro, [intro_ur], questions[]}`. **Every mock has exactly 50 questions, 4 options each, a valid `answer` index (0 bad indices in 450), and an `explain` on 50/50 questions.** Total = **450 questions**, matching the homepage/FAQ claim exactly.

| # | Mock (slug) | Questions (actual) | Time (JSON) | Negative (JSON) | Topics in bank | Copy in `build.py` MOCKS meta — matches JSON? |
|---|---|---|---|---|---|---|
| 1 | `ppsc-general-knowledge` | **50** | 45 min | **0.25** | 8 — Pakistan Affairs 10, Everyday Science 8, World GK 8, English 6, Basic Maths 5, Computer 5, Islamiat 5, Urdu 3 | ✅ “50 · 45 min · −0.25” |
| 2 | `mdcat-biology` | **50** | 60 min | 0 | 13 — 3–4 per PMDC biology unit | ✅ “50 · 60 min · no negative” |
| 3 | `matric-maths` | **50** | 40 min | 0 | 8 — Quadratics 8, Sets & Functions 7, others 5–6 | ✅ “50 · 40 min · no negative” |
| 4 | `ecat-mathematics` | **50** | 50 min | **0.25** | 8 — Algebra 8, Trig/Calculus/Geometry 7, others 5–6 | ✅ “50 · 50 min · −0.25 (the +4/−1 ratio)” — ratio only, see §1.4 |
| 5 | `inter-physics` | **50** | 45 min | 0 | 8 — 5–7 per topic | ✅ |
| 6 | `css-english` | **50** | 45 min | 0 | 8 — Grammar & Correction 9 is largest; includes Reading Comprehension 7 | ✅ |
| 7 | `fpsc-general-knowledge` | **50** | 45 min | 0 | 8 — Pakistan Affairs 8, others 4–7 | ✅ |
| 8 | `nts-gat-general` | **50** | 45 min | 0 | **3 only** — Verbal 18, Quantitative 17, Analytical 15 | ✅ |
| 9 | `army-initial-test` | **50** | 35 min | 0 | 5 — Verbal Intelligence 16, Non-Verbal 12, Academic English 7, Maths 7, Physics & GK 8 | ✅ “50 · 35 min · no negative” |

**Marking scheme as actually configured (`engine.js: grade()`):** +1 per correct, −`negative` per wrong (only PPSC and ECAT), 0 per skipped. Score is rounded to 2 dp. `maxScore = questions.length` = **50 for every mock** — including ECAT (see §1.4). `pct` on the results screen is **% correct** (`correct/total`), *not* `score/maxScore` — the two diverge on negative-marking mocks.

**Engine features verified present in code:** timed test with auto-submit at 0, question shuffle (opt-in checkbox), per-topic untimed practice, adaptive weak-topic re-test (topics <60% aggregated over saved full-mock attempts), attempt history (last 20 per mock in `localStorage ta-hist-<slug>`, last 5 shown), resume (`ta-prog-<slug>`), keyboard answering (1–4 / A–D, arrow keys), English/Urdu UI toggle, deep links `#practice=<topic>` and `#adaptive` (used by `/progress/`).

### 1.3 The 12 categories — 9 with a mock, 3 honestly without

| Category | Mock? | How the absence/presence is presented |
|---|---|---|
| Matric, Inter, MDCAT, ECAT, CSS & PMS, PPSC, FPSC, NTS, Armed Forces | ✅ 1 each (mapping in `build.py` `CATEGORIES[].mock`) | Card with “Live mock” badge + “Start the mock →” |
| **University Entry Tests** | ❌ `mock: None` | Homepage card badge **“Mocks in preparation”**; category page has a note-box: *“In preparation. Timed mocks for University Entry Tests are being built and checked. We only list a mock when it actually runs — no fake tests.”* followed by links to the 9 live mocks |
| **Bank Jobs** | ❌ `mock: None` | Same honest pattern; lede ends “Bank-test mocks are in preparation.” |
| **Teaching Tests** | ❌ `mock: None` | Same honest pattern; lede ends “Teaching-test mocks are in preparation…” |

**Verdict: no fake playable links anywhere.** The 3 mock-less categories never present a Start button for a test that does not exist. This is the site’s strongest honesty property and it is consistent across homepage cards, category pages, FAQ and About (“Honest states”).

`/progress/` and `/plan/` only know the **9 mock categories** (`TA_PROGRESS_CATS` / `TA_PLAN_DATA` are generated from `MOCKS`), so Bank/Teaching/University never appear there — correct, since there is nothing to track, but a stranger who read the Bank Jobs page first gets no signpost onward except the live-mock links in the note-box.

### 1.4 Claims that the data does NOT fully back (copy vs. reality)

1. **PPSC “full-length” — OVERCLAIM (highest-severity copy issue).** Homepage category card + `/ppsc/` meta description call the mock *“a free **full-length** general knowledge mock”*, and the PPSC lede says *“The mock below runs on exactly those rules”* after stating the real format is **100 questions / 90 minutes**. The actual mock is **50 questions / 45 minutes** — exactly half-length (proportionally timed, same 0.25 negative). Half-length is a legitimate design, but “full-length” and “exactly those rules” are not true as written.
2. **ECAT score scale — ratio true, scale not stated on the test screen.** Real ECAT: 100 Q, +4/−1, **400 marks**. The mock: 50 Q scored **+1/−0.25, out of 50**. The *ratio* claim (“+4/−1 ratio”, “same +4/−1 ratio… carries over exactly” on `/ecat/`) is arithmetically fair, but a finisher sees `X / 50`, never a 400-scale equivalent, and nothing on the intro/results screen explains the rescaling. A stranger can reasonably believe ECAT is marked out of 50.
3. **MDCAT mock covers Biology only — disclosed on the category page, easy to miss on the mock page.** Category copy is honest (“plus a free 50-question biology mock” vs. the real 200-Q / 5-subject paper). The mock itself is titled “MDCAT Biology Mock”, but a stranger arriving from Google directly on `/mock/mdcat-biology/` sees no statement that Chemistry/Physics/English/Logic have **no** mocks — the intro only describes biology.
4. **Urdu toggle implies Urdu questions — it does not deliver them (see §2.8).** No bank contains Urdu question/option/explanation fields at all (verified: question keys are only `q, options, answer, topic, explain` in all 9 banks). `intro_ur` exists in only **6/9** banks (missing: `ppsc-general-knowledge`, `mdcat-biology`, `matric-maths`).
5. **Homepage hero panel is a static replica, labelled as real.** It says *“shown in the real test screen”* — the markup is hand-built `.hp-*` spans, not the engine, and its palette shows only 1–10 + “… 50”. It is honestly captioned with a link to start the real mock, and the question is a real PPSC Q1 — but the options are non-interactive `<span>`s that look tappable (see §2.1).
6. **Everything else checked out:** “9 live mocks / 450 questions / 12 categories” ✅; “every one explained” ✅ (450/450); practice/adaptive/history/resume claims ✅ in code (with the resume caveats in §2.9); “no sign-up, device-only storage” ✅ (localStorage only, stated on Privacy, Progress, mock pages); pattern facts on category pages are dated “checked 7 December 2026” ✅.

### 1.5 Other pages

| Page | State |
|---|---|
| `/progress/` | JS dashboard over `ta-hist-*`; summary, per-category cards (attempts, best, latest, trend, weak topics), spaced review queue (2/5/10-day rule), adaptive re-test links, per-attempt printable-report links (newest 3 per mock). Honest empty state. |
| `/plan/` | Category `<select>` (the 9 mocks only) + date input (defaults to +28 days); builds week-by-week topic plan from the bank’s real topic list; weak topics (<60%) first + repeated if history exists; print button. Past-date and missing-date errors handled in plain language. |
| `/report/` | `noindex`; renders one stored attempt (`?m=&i=`), score/date/mode/topic table weakest-first; honest “not saved on this device” state with a path back to `/progress/`. No per-question detail — score + topics only. |
| `/about/` | Short, clear: original questions, real rules, honest states, dated pattern facts, plus the full disclaimer. |
| `/privacy/` | One paragraph. Accurate for the engine (browser-only, localStorage, no account) and discloses Adsterra cookies. Does not name localStorage keys or how to clear the history — a stranger who wants their attempts deleted is not told how. |
| `404.html` | Friendly (“wrong arena”), one clear CTA back to `/#mocks`, full nav/footer. No search, but none is needed at this site size. |

---

## 2. STRANGER WALK — EVERY DISTINCT PAGE TYPE

Judged as a first-time visitor with no prior knowledge. “Can the stranger complete the core job unaided?” is answered per page.

### 2.1 Homepage (`/`) — ✅ picks a test easily; one fake-interactive trap

- **PC:** Deep-crimson hero, one primary CTA (“Start a free mock test” → `#mocks`), proof row (9 / 450 / 12 — all verified true), then 9 mock cards each with name, blurb and `meta — start →`. Picking a test is unambiguous. Category cards below are clearly badged “Mock live” vs “Mocks in preparation”.
- **Confusion 1 — the hero panel looks playable but isn’t.** Timer pill “44:12”, options A–D with B pre-selected, palette 1–10: all static spans. A stranger’s first instinct is to tap option B/the palette; nothing happens and there is no “this is a preview” affordance on the panel itself — the explanation is a small note *under* it. Mitigated, not eliminated, by that note + “Start this mock →”.
- **Confusion 2 — length.** Homepage → fleet directory (“All our websites”, ~46 external links) + sisters + FAQ make the page very long; the mocks section is section 02, so the primary CTA’s anchor jump is doing real work. Fine on PC; on mobile it is a long scroll if the anchor is missed.
- **Mobile:** Cards collapse to one column (`minmax(280px,1fr)`); hero panel margin overlap is handled at ≤640px (−64px, band padding compensated). Header becomes one horizontally-scrollable nav row (see §3).

### 2.2 Category page (e.g. `/ppsc/`, `/mdcat/`, `/bank-jobs/`) — ✅ understood; one overclaim

- Structure is identical for all 12: hero/lede → “The pattern, as published” facts table → “What the test covers” → mock block. A stranger learns what the real exam is before being sold the mock — genuinely helpful, and the “checked 7 December 2026 / confirm on the official site” line is present.
- With-mock categories: single card, “Live mock” badge, “Start the mock →” — no dead end.
- Without-mock categories: the “In preparation” note-box + live-mock links (verified live on `/bank-jobs/`) — honest, and the stranger still leaves with a playable test. **Not a dead end.**
- Confusion: the PPSC “full-length / exactly those rules” wording (§1.4.1) is on this page type. Also, category facts tables present the *real* exam’s numbers (e.g. MDCAT 200 Q, ECAT 400 marks) directly above a 50-Q mock card whose own numbers are only in the card blurb — a skimming stranger can conflate the two sets of numbers on every category page, not just PPSC/ECAT.

### 2.3 Mock intro page (`/mock/<slug>/`) — ✅ starts a test; ⚠️ two competing doors

- Before JS loads the shell shows only “Loading the test…” — with JS disabled or a failed JSON fetch the stranger gets (JS off) a permanently empty shell with no `<noscript>` fallback, or (fetch fail) one plain sentence: *“This mock test could not be loaded. Check your connection and refresh the page.”* Acceptable, but there is no retry button.
- Loaded intro is strong: plain-language intro paragraph, four meta pills (**N questions · minutes · negative-marking statement · “Instant results + topic report”**), timer note that explicitly says *you can move back and forth, unanswered = zero, time-end auto-submits, leave and resume*, keyboard tip, shuffle checkbox, big **Start** button.
- **Two (sometimes three) competing doors on one screen:** Start (timed) + Practice box (topic `<select>` + Start practice) + — for returning users — Resume button and an Adaptive re-test box + history table. A true first-timer sees only Start + Practice, which is manageable; the practice box sits directly under Start with equal visual weight, so a stranger who wants “the test” can plausibly start untimed practice believing it is the mock. The labels do distinguish them (“Practise one topic (untimed)”), but nothing says “start here first”.
- Resume button only appears if the saved attempt has **≥1 answered question** (`prog.answers.some(a => a !== null)`) — see §2.9.
- Below the shell: “Track it in My Progress” note + a 6-step “How this mock works” that accurately describes the engine. Good.

### 2.4 Test-taking screen (engine `renderQuiz()`) — ✅ core job completable unaided; ❌ no flag/bookmark; ⚠️ timer not sticky

The stranger **can**: read the timer + “Question X of 50 · N answered” + progress bar + topic chip, tap an option (it highlights and auto-saves), move with Previous/Next or the 50-button palette (filled = answered, outlined = current), jump to any question, and finish via “Finish & see results” — with a native `confirm()` if questions remain unanswered. On timeout the test auto-submits. This is a complete, understandable loop.

Frictions, in the order a stranger meets them:

1. **❌ No flag / bookmark / mark-for-review — the feature does not exist.** Searched `engine.js`, `build.py`, CSS and all built HTML: no flag, bookmark or mark-for-review control, state, or palette state of any kind. The palette has exactly three states: answered (filled), current (outline), untouched. A stranger following the standard exam strategy “skip the hard one, come back to it” cannot distinguish *deliberately parked* questions from *never seen* ones — both are just unfilled numbers. This is the single biggest functional gap against the owner’s reference model, which has bookmarks.
2. **Timer is not sticky/fixed.** `.quiz-top` is a normal in-flow flex row inside `.mock-shell`; only the *site header* is `position:sticky`. On a long question (CSS reading passages, NTS analytical arrangements, any question whose options wrap to several lines — worst on mobile) the timer scrolls off-screen. There is no mini-timer, no time warning except the pill turning red at ≤60 s (`.timer.low`), and no 5-minute warning.
3. **No way to un-answer.** Clicking another option changes the answer, but there is no “clear answer” — once touched, a question is permanently “attempted”, which matters on the two negative-marking mocks where a stranger may want to revert to blank-after-thinking. Not explained anywhere.
4. **Finish is always visible next to Next** — good for confidence, but on mobile the three nav buttons wrap (`flex:1 1 40%` at ≤640px) so “Finish & see results” can sit on its own row; the destructive-feeling action is one mis-tap from Next, guarded only by the unanswered-questions confirm (if everything is answered, **one tap submits with no confirmation at all**).
5. **Palette precedes comprehension:** 50 numbered squares with no legend. “Filled = answered” is conventional and the homepage panel models it, but on the test screen itself nothing labels the palette (“Tap a number to jump” / legend) — a first-timer discovers it by tapping.
6. **Answering re-renders the whole quiz** (`renderQuiz()` on every option click) — scroll position is the browser’s to keep; on a long question a tap can visibly jump the page. No focus management after re-render (keyboard/screen-reader users lose place; the newly rendered options are new DOM nodes).
7. Keyboard support (1–4/A–D/arrows) is a genuine plus and is advertised on the intro — but not hinted on the test screen itself.

### 2.5 Practice mode (`renderPractice()`) — ✅ understandable; ⚠️ one-way street

- Pick topic → question → tap an option → options lock, correct answer turns green, a wrong pick turns red, explanation appears immediately, “Next question →” appears. A stranger understands this instantly; the summary at the end (“You answered C of T … correctly. The explanations above are the revision…”) plus “Practise another topic” / full-mock buttons close the loop.
- **No back button, no palette, no revisit:** practice is strictly linear. Once you advance you cannot re-read a previous question’s explanation except by restarting the topic. The summary’s claim “re-read the ones you missed” (in the adaptive summary text) is therefore only partly true — you can only re-read them by re-doing the set.
- **No persistence:** refresh/accidental navigation mid-practice loses everything silently (no `ta-prog` equivalent for practice, no warning). Progress within a topic is not shown as a bar — only “Practice · <topic> · question A of B” text.
- Quitting is possible (“Back to the test start” ghost button under every practice question) but it discards the set without confirmation.

### 2.6 Results screen (`renderResults()`) — ✅ understood unaided; ⚠️ two numbers can confuse

- Big score `X / 50`, sub-line “C correct · W wrong · S skipped · P% correct”, topic table weakest-first with Correct / Score % / Verdict (“Weak — revise this” / “Solid”), a weak-topic note naming exactly where to revise, “Take this mock again”, an adaptive re-test button when weak topics exist, a printable-report link, history table, then the full review. A stranger can understand their result unaided — this is the site’s best screen.
- **Confusion — score vs. %:** on PPSC/ECAT, `score` is after negative deduction (e.g. 18.75) while `P%` is % *correct* (e.g. 50%). “18.75 / 50 · … · 50% correct” reads as contradictory until the stranger works out that one is marks and the other is accuracy. Nothing labels them differently (“Marks” vs “Accuracy”).
- **No language toggle on results/review** — `renderResults()` does not include `langToggle()`. A user who switched to Urdu for the test cannot switch back here (and vice versa) without returning to the intro.
- No share/save-result action other than the printable report link; no “what to do next” link to `/plan/` from results (the plan is promoted on `/progress/` and mock intro pages, not at the moment of diagnosis).

### 2.7 Review screen (same page, below results) — ✅ clear

- Every question listed in order, green/red left border, ✓ Correct / ✗ Wrong / ✗ Skipped tag, the right answer (and “you picked X” when wrong), and the explanation box. Fully understandable unaided.
- Frictions: it is **50 items long with no filter** (“show only my mistakes” does not exist) and no jump back to the top/score; a stranger hunting their 12 wrong answers scrolls the whole page. Review items are not anchored to palette numbers. In RTL/Urdu mode the accent border correctly flips side (Pass-2 CSS), but the questions/explanations themselves remain English (see §2.8).

### 2.8 Urdu toggle — ⚠️ interface-only, partial, and easy to over-trust

- The toggle (`اردو میں دیکھیں` / “English”) lives **only inside the mock shell** (intro, quiz, practice) — not in the site header, not on category/home/progress/plan/report pages, and not on the results screen (§2.6). It sets `dir=rtl` + `lang` on `#mock-root` only; the rest of the page stays English LTR.
- What translates: all engine chrome (buttons, meta pills, timer note, results labels, verdicts, history headings) — the `STR.ur` table is complete for engine strings.
- What does **not** translate: **every question, every option, every explanation, and every topic name in all 9 banks** (no Urdu fields exist in the data). A stranger who taps the Urdu button reasonably expecting an Urdu paper gets Urdu buttons around an entirely English paper.
- Intro paragraph: `intro_ur` present for 6/9 mocks; for **PPSC, MDCAT and Matric** the intro silently falls back to English while the surrounding UI is Urdu — a visibly mixed-language screen with no note.
- Credit where due: the RTL CSS is careful (Nastaliq fallback, 1.95 line-height for Urdu UI text, timer forced LTR, table alignment and review-border flip). The mechanics are good; the *content* behind the toggle is what’s missing.

### 2.9 Refresh / leave mid-test — as designed (verified in code)

- **Timed test:** progress is saved to `localStorage ta-prog-<slug>` = `{answers, current, leftSec, order}` (so shuffle order survives). Saves happen (a) immediately on every answer click / keyboard answer, and (b) every **5 seconds** on the timer tick.
- Consequences a stranger will actually experience:
  1. **Refresh does NOT auto-resume.** You land back on the intro and must notice and press “Resume your unfinished attempt”. Nothing on the intro says “you were on question N with MM:SS left” — the button is unexplained.
  2. **If you answered nothing, there is no resume at all** — the resume button is suppressed when all saved answers are `null`. A stranger who started, read for 3 minutes, and refreshed loses the attempt silently and cannot tell whether that is a bug.
  3. **Up to ~5 seconds can be lost/rewound:** `current` position changes (Prev/Next/palette taps) do **not** trigger a save — they are only captured at the next 5-second tick or next answer. A refresh can therefore restore you up to 5 s *earlier* in time (timer gains up to ~5 s) and on a previous question.
  4. **No `beforeunload` warning anywhere** — closing the tab, tapping a nav link (the sticky header with 8 links is present *during* the test), or following the “My Progress” note link mid-test all leave silently. The save makes this recoverable, but the stranger is never told leaving is safe *before* they do it accidentally; the intro’s timer note is the only mention.
  5. **Practice mode has no save at all** — refresh = total loss, no resume, no warning (§2.5).
  6. Timer keeps honest time only while the tab lives: `setInterval` throttling in a background tab can drift `leftSec` (it decrements per tick rather than diffing against a wall-clock deadline), so a long-backgrounded test can over-run its limit. Minor for 35–60 min mocks, but it is the design.
- On finish, `ta-prog-<slug>` is removed and the attempt is written to history — clean.

### 2.10 `/progress/` — ✅ honest and understandable; ⚠️ cold-start is a wall of “not started”

- Empty state is exemplary: “No attempts yet” + what the page will show + one CTA. Returning users get a summary line, review queue (“Due for review today: N topics”, each with a “Practise this topic” deep link), adaptive re-test box, and 9 category cards with attempts/best/latest/trend/weak topics + printable-report links for the newest 3 attempts per mock.
- Frictions: (a) the review-queue *rule* (2/5/10 days) is explained only in the empty state — a user with due items sees dates but not why; (b) trend needs ≥2 full mocks and says so, good; (c) everything silently vanishes if the browser clears site data — disclosed in the lede (“lives and clears with this browser”) but there is no export/backup; (d) the page is English-only (no Urdu toggle).

### 2.11 `/plan/` — ✅ works; ⚠️ the form does not say what a “category” is

- Stranger flow: pick a category from a `<select>` whose options are *mock names* (“PPSC General Knowledge Mock (PPSC)”), pick a date (pre-filled +28 days), press “Build my plan” → week boxes with real syllabus topics, weakest-first if history exists, print button. Errors (past date / no date) are plain-language note-boxes.
- Frictions: no plan appears until the button is pressed (no example/preview plan for a cold stranger); a 1-week-to-exam plan crams all topics + weak repeats into a single week with no warning that the load is unrealistic; weeks with zero topics say “Full mock week” — good touch. English-only.

### 2.12 `/report/` — ✅ does its one job; ⚠️ undiscoverable except via links

- Only reachable from a results screen or a `/progress/` attempt line. Direct visit / wrong device / cleared storage → honest explanation + “Open My Progress” button. Print CSS correctly hides header/footer/ads/sisters. It shows score + topic table only — a stranger expecting “my answers, printable” gets no per-question content and no note that the full review lives back on the mock page.

### 2.13 About / Privacy / 404 — ✅ no confusion

- About explains the model in one screen. Privacy is accurate but minimal (no “how to delete my saved attempts” instruction — answer would be: clear site data). 404 has one clear recovery CTA. All three keep the full 8-item nav, which is heavy for utility pages but harmless.

---

## 3. MOBILE ASSESSMENT (from CSS/markup)

**Layout system:** breakpoints at **760px** and **640px**; `overflow-x: clip` on `html`/`body`; sticky header compacts to brand + one horizontally scrollable nav row at ≤760px (`flex-wrap: nowrap; overflow-x: auto`, scrollbar hidden, `scroll-padding-top` raised to 118px).

| Check | Verdict |
|---|---|
| Answer options | ✅ **Full-width comfortable rows.** `.options` is a 1-column grid; `.opt` is `width:100%`, flex row, 12–14px padding, 2px border — real tap height ≈ 52px+ for one-line options, more when wrapped. This is the best mobile surface on the site. |
| Timer visibility | ❌ **Not always visible.** In-flow only (see §2.4.2); on a phone, a long question + 4 wrapped options + nav + palette is multiple viewports — the timer is off-screen for most of the answering time. Timer pill itself is legible (1.25rem, min-width 100px at ≤640px) and turns red ≤60 s. |
| Touch targets ≥44px | ⚠️ **Mixed.** Options ✅; `.btn` (13px vertical padding) ✅ ≈46px; **palette buttons 34×34px ❌** (50 of them, the primary navigation on mobile); site-nav links ≈32–35px tall ❌; language toggle ≈36px ❌; homepage hero-panel palette spans 34×34 (non-interactive, so cosmetic only). |
| Horizontal-scroll risks | ⚠️ **Tables.** `table.data` (category facts) and `table.topics` (results/history/report) have **no scroll wrapper and no `overflow-x:auto`** — at ≤640px the CSS only shrinks font (0.86rem) and padding. A 4-column topics table with long names (“Electromagnetic Induction & AC”, verdict “Weak — revise this”) at 360px is tight and, because `overflow-x: clip` masks overflow, the failure mode is *clipped* content rather than a scrollable table. The facts table (2 columns, long first-column labels) is safer. Fleet-directory and card grids use `minmax(230–280px,1fr)` and collapse safely. The 50-button palette wraps (`flex-wrap`) — no overflow, but it is ~5 rows tall on mobile. |
| Quiz nav on mobile | ⚠️ At ≤640px `.quiz-nav .btn{flex:1 1 40%}` — Previous/Next share a row, Finish wraps full-width below. Usable, but Finish’s separation is accidental-looking, and the palette sits *below* the nav, so jumping questions requires scrolling past the buttons on every question. |
| Header during a test | ⚠️ The sticky header (brand + scrollable 8-link nav, ~118px of scroll-padding) stays on screen during the test and every link is a silent exit from the attempt (recoverable via resume, §2.9, but never warned). |
| Ads on mobile | ✅ Leader slot is `display:none` at ≤760px; in-shell there are no ad slots inside `.mock-shell`, so the test itself is ad-free on mobile. |
| Urdu on mobile | ✅ RTL rules hold at small widths; Nastaliq line-height bump (1.95) prevents clipping in pills/labels. |
| Reduced motion | ✅ `prefers-reduced-motion` disables transitions/hover transforms. |

---

## 4. RANKED FRICTION / CONFUSION LIST

Ranked by (stranger impact × how many users hit it). P1 = fix before any growth push.

| Rank | Severity | Friction | Where |
|---|---|---|---|
| 1 | **P1 — missing feature** | **No flag/bookmark/mark-for-review at all.** No control, no state, no palette distinction between “parked” and “unseen”. Breaks the standard skip-and-return exam strategy and the owner’s reference model. | Test screen, palette |
| 2 | **P1 — comprehension** | **Timer not sticky.** Scrolls away on long questions, worst on mobile; no secondary time display; only warning is red at ≤60 s. The site’s core promise is “under a real clock” — the clock is frequently invisible. | Test screen (PC + mobile) |
| 3 | **P1 — copy truth** | **PPSC “full-length” / “exactly those rules”** for a 50-Q/45-min mock of a 100-Q/90-min exam; category pages generally place real-exam numbers directly above differently-sized mocks, inviting conflation (ECAT 400 marks vs. scored /50). | `/ppsc/`, homepage card, `/ecat/` |
| 4 | **P2 — expectation** | **Urdu toggle translates only the chrome.** Questions/options/explanations/topic names are English in 9/9 banks; intro is English anyway in 3/9 (PPSC, MDCAT, Matric). The button promises more than the data holds. | All mock pages |
| 5 | **P2 — data loss (silent)** | **Refresh/leave behaviour is conditional and unexplained:** no auto-resume (must spot the Resume button), no resume if 0 answers given, position/time can rewind up to ~5 s, no `beforeunload` warning, header links exit silently, **practice mode saves nothing at all**. | Test + practice screens |
| 6 | **P2 — mobile targets** | **Palette buttons 34×34px** (and nav links ~32px, lang toggle ~36px) are below the 44px comfort line — and the palette is a primary control used up to 50 times per test. | Test screen, header |
| 7 | **P2 — mobile layout** | **Result/facts tables can clip at 360px:** no scroll wrapper; `overflow-x: clip` hides the overflow instead of making it reachable. Long topic names + verdict column are the stress case. | Results, `/report/`, category pages |
| 8 | **P3 — comprehension** | **Results show two different “scores” unlabelled:** marks after negative deduction (`18.75/50`) beside % *correct* (`50%`). Reads as a contradiction on PPSC/ECAT. | Results screen |
| 9 | **P3 — navigation** | **No answer-clearing.** Once answered, always attempted — costly on negative-marking mocks, never explained. | Test screen |
| 10 | **P3 — first impression** | **Homepage hero panel looks tappable but is static**; explanation sits below it in small text. | Homepage |
| 11 | **P3 — review UX** | **Review is 50 items, unfilterable** (no “mistakes only”), no anchors; practice is linear with no revisit, despite summary copy telling users to “re-read the ones you missed”. | Review, practice |
| 12 | **P3 — dead-air states** | Mock shell with JS off = permanent “Loading the test…”; fetch failure = one sentence, no retry button; `/plan/` shows nothing until the button is pressed (no example plan). | Mock pages, `/plan/` |
| 13 | **P4 — polish** | No language toggle on results/review, `/progress/`, `/plan/`, `/report/` (Urdu users drop back to English at the moment of results); results screen has no link onward to `/plan/`; Privacy never says how to delete saved attempts; answering re-renders the whole quiz (scroll/focus jump on long questions). | Engine + utility pages |

### What is genuinely good (keep, do not regress)

- Inventory honesty: 9 mocks / 450 questions / 12 categories are all *exactly* true; the 3 mock-less categories say “in preparation” everywhere with no fake links; zero dead internal links.
- The core loop (pick → start → answer → navigate → submit → understand) is completable unaided on PC, and the results + review screens are the clearest in the fleet pattern.
- Resume exists and preserves shuffle order; history, weak-topic reports, adaptive re-test, spaced review queue and printable reports all run on the visitor’s own saved data, exactly as the copy describes.
- Mobile answer rows, ad-free test shell, hidden mobile leader slot, and reduced-motion support are all done properly.

---

## 5. DIRECT ANSWERS TO THE BRIEF’S QUESTIONS

- **Verified inventory:** 26 sitemap URLs (1 home + 12 categories + 9 mocks + progress/plan/about/privacy); `/report/` and `404.html` exist outside the sitemap by design. 9 mocks × 50 questions = 450, all counted from JSON; times 35–60 min and negative marking (PPSC 0.25, ECAT 0.25, all others 0) match the copy’s meta lines. Full table in §1.2.
- **Bookmark/flagging:** **ABSENT.** No flag, bookmark or mark-for-review exists in the engine, CSS, or any built page. Palette states are only answered / current / untouched.
- **Refresh mid-test, as designed:** saved to `localStorage` on every answer and every 5 s; refresh returns to the intro with a Resume button **only if ≥1 question was answered**; resume restores answers, question order, position and remaining time as of the last save (position/time can be up to ~5 s stale); no auto-resume, no leave-warning; practice mode is not saved at all.
- **Mobile risks:** timer not visible while answering (not sticky); 34×34px palette buttons and other sub-44px targets; 4-column tables with no scroll wrapper that can clip at 360px under `overflow-x: clip`; palette + nav stacking makes question-jumping a scroll on every question; sticky 8-link header remains a silent exit during tests. Answer options themselves are exemplary full-width rows.
- **Copy vs. data mismatches:** PPSC “full-length” (50 vs. 100 Q) is the one outright overclaim; ECAT’s /50 scoring vs. the real 400-mark scale is under-explained; the Urdu toggle’s implied Urdu content does not exist in the data; MDCAT’s biology-only scope is disclosed on the category page but not on the mock page itself. Everything else claimed (counts, explanations, honesty states, device-only storage) verified true.
