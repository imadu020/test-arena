# Test Arena

Free timed mock tests for Pakistan's exams — every type of test, every level.
Static site (fleet pattern): `build.py` generates all pages, `sitemap.xml` and `robots.txt`.

- **Colour:** hard crimson `#DC143C` on a pure white canvas.
- **Live mocks (v1):** PPSC General Knowledge (50 Qs, −0.25 negative), MDCAT Biology (50 Qs),
  Matric Class 10 Mathematics (50 Qs). Banks are original questions in `assets/data/*.json`.
- **Engine:** `assets/js/engine.js` — timer, auto-marking, per-topic results, weak-topic report,
  full explained review. Pure `grade()` core is exported for tests.
- **Verify:** `node tests/engine-e2e.mjs` (jsdom harness; answers a full 50-question PPSC mock
  through the real UI and asserts the marked score 18.75/50, topic table, weak topics, review).
- **Rebuild:** `python3 build.py` after editing pages/banks.

## Launch chain still owed (owner's signed-in Chrome / consoles)
1. Create GitHub repo `imadu020/test-arena` and push this repo.
2. Cloudflare Pages project `test-arena` (production branch = repo default, framework None,
   build command empty, output `/`) → live at https://test-arena.pages.dev.
3. IndexNow ping with key file `2c55cf942349a5b3995d774d22936326.txt` (key is in the repo root).
4. GSC property + sitemap submission (verification meta already in every page head).
5. Bing Webmaster add/verify + sitemap (msvalidate meta already in place).
6. GA4 property creation → add the gtag block to `build.py` `head()` (marked in code).
7. Adsterra registration (adult OFF; Native + 300×250 + 728×90 + Smartlink, NO popunder/social bar)
   → paste invoke keys into `assets/js/ads.js` ADS_CONFIG + the labelled footer Smartlink in `build.py`.
8. WebMint hub card + fleet directory entries on sibling sites.
