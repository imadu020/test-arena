# Test Arena

Live: https://test-arena-1nz.pages.dev — free timed mock tests, no sign-up.
Guides: [MDCAT paper pattern](https://test-arena-1nz.pages.dev/mdcat-paper-pattern/) · [How to prepare for MDCAT](https://test-arena-1nz.pages.dev/how-to-prepare-for-mdcat/) · [Past papers, honestly](https://test-arena-1nz.pages.dev/past-papers/)

Free timed mock tests for Pakistan's exams and the world's big admission tests — every
type of test, every level, organised Country → Exam → sets.
Static site (fleet pattern): `build.py` generates all pages, `sitemap.xml` and `robots.txt`.

- **Colour:** hard crimson `#DC143C` on a pure white canvas.
- **Live sets:** the original nine Pakistan banks (PPSC GK (−0.25),
  FPSC GK, MDCAT Biology, ECAT Mathematics (no negative marking — UET's Fall 2026 rules
  dropped the old +4/−1 deduction; corrected 9 Dec 2026), CSS English, NTS GAT
  General, Armed Forces Initial Test, Inter Class 12 Physics, Matric Class 10 Mathematics —
  50 Qs each) plus the 8 Dec 2026 worldwide expansion: HEC USAT-E and HAT-I (Practice Bank +
  Past-Paper Pattern set each), NUST NET-Engineering and FAST-NUCES Computing (Practice Bank +
  Past-Paper Pattern set each), and the digital SAT at full section length (Reading & Writing
  54 Qs, Math 44 Qs). Banks are original questions in `assets/data/*.json`, each with an
  original explanation and a topic tag; every bank is labelled Practice Bank or Past-Paper
  Pattern, and every new bank's keys were blind-verified 100% before shipping
  (see EXPANSION_8DEC.md and the VERIFY_*.md files).
- **Engine:** `assets/js/engine.js` — timer, auto-marking, per-topic results, weak-topic report,
  full explained review. Perfection pass (7 Dec 2026) added: per-topic untimed practice mode
  with instant feedback, results history + best score in the visitor's own browser, resume of
  an interrupted attempt, optional question shuffle, keyboard answering (1–4 / A–D / arrows),
  and an English/Urdu interface toggle (Urdu instructions in every bank as `intro_ur`).
  Pure `grade()` core is exported for tests.
- **Progress layer (7 Dec 2026):** `/progress/` — "My Progress" dashboard built from the engine's
  existing `ta-hist-<slug>` localStorage history (no new store; existing history untouched).
  Per category: attempts, best mock score, latest score, weak topics (aggregated from the
  per-topic results the engine now saves with each new attempt — older entries without topics
  are labelled honestly) and a trend (latest mock % vs previous). Linked from the nav, the
  homepage and every mock page; empty state says "Take a mock to see your progress here".
  Everything stays client-side, labelled "saved on this device only".
- **Verify:** `node tests/engine-e2e.mjs` (jsdom harness, 96 checks: full PPSC mock through the
  real UI asserting 18.75/50; ECAT mock asserting 12.5/50; practice mode with instant feedback;
  history persistence incl. saved per-topic results; resume of a seeded interrupted attempt;
  Urdu toggle; progress dashboard empty state + seeded-history state; flag/bookmark/palette
  suite) and `node tests/ownresult-new-banks.mjs` (160 checks: every expansion bank driven
  through the real UI in all-correct / all-wrong / half-skipped patterns with full review-truth
  and per-topic audits).
- **Enhancement pass (9 Dec 2026, REVIEW_ENHANCE_9DEC.md):** two official-pattern P0s
  corrected (MDCAT 200→180 MCQs per PMDC's current curriculum; ECAT negative marking
  removed per UET Fall 2026); accessibility rebuild of the quiz (radio semantics,
  aria-live announcer, focus restore, results focus); pre-submit check screen replacing
  the native confirm; on-screen calculator on the banks whose real exam allows one
  (SAT Math, ACT Math, GRE Quant); per-question review in /report/ from saved picks;
  /plan/ grouped by category with cross-mock weak topics, a saved exam date and a
  countdown; find-a-test filter + country-grouped mocks on the homepage; visible
  breadcrumbs + full BreadcrumbList, ItemList and hub FAQ schema; server-rendered
  sample questions on every mock page; sitemap lastmod; UCAT (UK) added as a new exam
  family — TestAS (Germany) deferred with reasons in the review record.
- **SEO/query pass (11 Dec 2026, SEO_11DEC.md):** MDCAT Chemistry mock added
  (50 Qs, blind-verified 50/50 — VERIFY_mdcat-chemistry.md; 38 sets / 1,678
  questions), /downloads/ hub (26 PDFs) and honest /past-papers/ guide built,
  two MDCAT model-paper PDFs generated, stale "200 MCQs" in the Biology bank
  intro corrected to PMDC's 180, query-led mock/hub titles, downloads +
  past-papers internal linking sitewide. Suites: structure 4,630/0, engine
  e2e all-pass, ownresult-11dec 48/48.
- **Rebuild:** `python3 build.py` after editing pages/banks.

## Launch chain still owed (owner's signed-in Chrome / consoles)
1. Create GitHub repo `imadu020/test-arena` and push this repo.
2. Cloudflare Pages project `test-arena` (production branch = repo default, framework None,
   build command empty, output `/`) → live at https://test-arena-1nz.pages.dev.
3. IndexNow ping with key file `2c55cf942349a5b3995d774d22936326.txt` (key is in the repo root).
4. GSC property + sitemap submission (verification meta already in every page head).
5. Bing Webmaster add/verify + sitemap (msvalidate meta already in place).
6. GA4 property creation → add the gtag block to `build.py` `head()` (marked in code).
7. Adsterra registration (adult OFF; Native + 300×250 + 728×90 + Smartlink, NO popunder/social bar)
   → paste invoke keys into `assets/js/ads.js` ADS_CONFIG + the labelled footer Smartlink in `build.py`.
8. WebMint hub card + fleet directory entries on sibling sites.
