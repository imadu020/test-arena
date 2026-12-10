# Adsterra wiring — 10 Dec 2026

Adsterra website **6268031** (test-arena-1nz.pages.dev, Approved). Keys wired
into `assets/js/ads.js` `ADS_CONFIG` (full keys in
`~/workspace/adsterra-inventory/ADSTERRA_KEYS_9DEC.md`, site 48):

- `page-top` → Banner 728×90, placement 32774470, bauval.org
- `page-bottom` → Banner 300×250, placement 32774435, bauval.org
- `page-bottom` → Native Banner, placement 32774363, bauval.org
- Smartlink, placement 32774400 → `ADS_CONFIG.smartlink` +
  labelled footer "Sponsored" link (build.py `foot()`)

NO Popunder, NO Social Bar (fleet rule). Site rebuilt with `python3 build.py`;
the only page change is the footer Sponsored link (plus the build's sitemap
lastmod date stamp).

Tests: engine-e2e ALL PASSED · ownresult probes ALL PASS · new-banks 160/160 ·
UCAT 64/64 · wave2 224/224 · structure-new 3959/3959.
