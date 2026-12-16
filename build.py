#!/usr/bin/env python3
"""Test Arena — every type of test, every level, with mock sessions.
Static build, fleet pattern. Colour #DC143C (hard crimson). Launched 7 December 2026.
Worldwide expansion 8 December 2026: country hubs (Pakistan / United States),
HEC USAT + HAT, NUST NET, FAST-NUCES and the digital SAT join the arena.
Mock questions are ORIGINAL to Test Arena, written against the published
syllabi and past-paper patterns of the conducting bodies (PPSC / PMDC / BISE /
HEC-ETC / NUST / FAST-NUCES / College Board); pattern facts are stated as
published by the testing bodies and dated on each page. Every bank carries an
honest kind label: Practice Bank (original, to the official blueprint) or
Past-Paper Pattern (original, modelled on the body's official free sample
paper + past-paper patterns, credited on the exam page). Nothing here is an
official paper unless a page explicitly says the body publishes it free and
links it — Test Arena never reproduces official papers."""
import json, os, re, datetime
import html as _html

BASE = "https://test-arena-1nz.pages.dev"
ROOT = os.path.dirname(os.path.abspath(__file__))
CHECKED = "11 December 2026"
DISCLAIMER = ("Test Arena is a free practice site. Its mock tests are original practice material written "
              "against published syllabi and exam patterns — they are not official papers, and taking a mock "
              "here does not register you for any real test. Always confirm dates, fees and rules on the "
              "official site of the testing body before you apply.")

NAV = [("Mock tests", "/#mocks"), ("Test types", "/#categories"), ("By country", "/#countries"),
       ("My Progress", "/progress/"),
       ("Exam-day plan", "/plan/"),
       ("PPSC mock", "/mock/ppsc-general-knowledge/"),
       ("MDCAT mock", "/mock/mdcat-biology/"), ("Downloads", "/downloads/"),
       ("Past papers", "/past-papers/"), ("About", "/about/")]


def head(title, desc, path, ld_extra="", noindex=False):
    if len(desc) > 160:  # search snippets truncate ~160; trim at a word boundary
        desc = desc[:157].rsplit(" ", 1)[0].rstrip(",;:") + "…"
    url = BASE + path
    ld = ('{"@context":"https://schema.org","@type":"WebSite","name":"Test Arena","url":"' + BASE + '/"}')
    robots = '<meta name="robots" content="noindex, follow">' if noindex else ''
    canon = '' if noindex else f'<link rel="canonical" href="{url}">'
    # GA property is created in the launch chain; the gtag block is added then (fleet pattern).
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>document.documentElement.classList.add('js')</script>
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}{canon}
<meta name="google-site-verification" content="4cG-Xgdo_r61ClE7yeh8MrbAPYSqcxFUXi9z2Y-alfo">
<meta name="msvalidate.01" content="1E87C6B7FD19545AFC1FB12AB9DDC39A">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Test Arena">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/assets/og.png">
<meta property="og:image:alt" content="Test Arena — free timed mock tests with explanations and weak-topic reports">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{BASE}/assets/og.png">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/img/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/img/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/assets/img/favicon-16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/assets/img/apple-touch-icon.png">
<meta name="theme-color" content="#DC143C">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Noto+Nastaliq+Urdu:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css">
<script type="application/ld+json">{ld}</script>
{ld_extra}
</head>
<body>
<header class="site-head">
  <div class="head-in">
    <a class="brand" href="/"><img class="logo-mark" src="/assets/img/logo.svg" alt="" width="38" height="38">Test<span>Arena</span></a>
    <nav>{''.join(f'<a href="{h}">{t}</a>' for t, h in NAV)}</nav>
  </div>
</header>
<main>
<div class="ad-slot leader-slot" data-slot="page-top"></div>
"""


SISTERS = [
    ("ScholarPath", "S", "#1B7A43", "https://web.scholarpath.workers.dev", "Scholarships for Pakistani students — the next step after your test"),
    ("Typing Test Hub", "T", "#00A9CE", "https://typingtesthub.pages.dev", "Typing speed tests — many job tests include a typing stage"),
    ("Playpocket", "P", "#FF1744", "https://playpocket.pages.dev", "200 free browser games for your study breaks"),
]


def sisters():
    cards = "".join(
        f'<a class="sister-card" style="--sc:{c}" href="{u}">'
        f'<span class="sister-mark">{m}</span><span class="sister-body"><strong>{n}</strong>'
        f'<span>{d}</span></span><span class="sister-go">Open →</span></a>'
        for n, m, c, u, d in SISTERS)
    return f"""<section class="sisters">
  <h2>Related sites</h2>
  <div class="sister-grid">{cards}</div>
</section>
"""


# ------------------------------------------------------------ fleet directory
# "All our websites" — the complete live fleet (FLEET_DIRECTORY_SPEC, 5 Dec 2026).
# Test Arena is excluded from its own directory, like every sibling site.
DIRECTORY = [('Study & Scholarships',
  [('ScholarPath', 'https://web.scholarpath.workers.dev', 'Scholarships for Pakistani students'),
   ('Scholarship Deadline Wire',
    'https://scholarship-deadline-wire.pages.dev',
    'Verified scholarship deadlines, dated'),
   ('Meritwala', 'https://meritwala.pages.dev', 'MDCAT merit calculator'),
   ('GradeHisab', 'https://gradehisab.pages.dev', 'GPA & CGPA calculator'),
   ('Typing Test Hub', 'https://typingtesthub.pages.dev', 'Typing speed test & courses'),
   ('CodeMint', 'https://codemint-lab.pages.dev/?ref=testarena-footer', 'Learn coding free — run Python, JS, HTML & SQL in your browser'),
   ('FundsProof', 'https://fundsproof.pages.dev', 'Proof-of-funds calculator for visas')]),
 ('Travel & Visas',
  [('ETA Atlas', 'https://eta-atlas.pages.dev', 'ETA, ESTA & ETIAS checker'),
   ('Arrival Atlas', 'https://arrival-atlas.pages.dev', 'Digital arrival forms guide'),
   ('Travel Rules Wire', 'https://travel-rules-wire.pages.dev', 'Travel rules, dated changes'),
   ('Descent Atlas', 'https://citizenship-atlas.pages.dev', 'Citizenship by descent checker'),
   ('Work-Abroad Finder', 'https://work-abroad-finder.pages.dev', 'Work abroad by passport & age'),
   ('UAE Fines Hub', 'https://uae-fines-hub.pages.dev', 'UAE fines & overstay costs'),
   ('Gulf Settlement Wire',
    'https://gulf-settlement-wire.pages.dev',
    'Gulf gratuity & settlement rights'),
   ('PaperChain', 'https://paperchain.pages.dev', 'Apostille & attestation chain builder'),
   ('CanIPackIt', 'https://canipackit.pages.dev', 'Food & customs packing checker'),
   ('Family Rights Atlas',
    'https://family-rights-atlas.pages.dev',
    'Spouse & dependant rights abroad')]),
 ('Creator Tools',
  [('CreatorFlow', 'https://creatorsflow-ai.pages.dev', 'Free tools for YouTubers'),
   ('SubtitleFlow', 'https://subtitleflow-ai.pages.dev', 'Subtitle tools & converters'),
   ('Creator Money Wire', 'https://creator-money-wire.pages.dev', 'YouTube pay & policy news'),
   ('YT Earnings', 'https://yt-earnings.pages.dev', 'YouTube money calculator'),
   ('PriceMyDeal', 'https://pricemydeal.pages.dev', 'Brand-deal price calculator'),
   ('CutMint', 'https://cutmint.pages.dev', 'Auto video editor in your browser'),
   ('SoundMint', 'https://soundmint-b7t.pages.dev', 'Beat maker & voice studio'),
   ('ToonMint', 'https://toonmint.pages.dev', 'Cartoon & animation maker'),
   ('PhotoMint', 'https://photomint.pages.dev', 'Photo editor & ID photos'),
   ('GuestMint', 'https://guestmint.pages.dev', 'Record podcast guests remotely'),
   ('ClipMint', 'https://clipmint-580.pages.dev', 'Shorts clipping & captions service')]),
 ('Money & Pakistan Tools',
  [('PakCalc', 'https://pakcalc.pages.dev', 'Pakistan income tax calculator'),
   ('BijliHisab', 'https://bijlihisab.pages.dev', 'Electricity bill calculator'),
   ('PhoneHisab', 'https://phonehisab.pages.dev', 'Mobile PTA tax calculator')]),
 ('Everyday Tools',
  [('Data File Workbench', 'https://datafileworkbench.pages.dev', 'Convert & clean data files'),
   ('PDF Tools Hub', 'https://pdftoolshub.pages.dev', 'PDF tools in your browser'),
   ('Image Tools Hub', 'https://imagetoolshub-38j.pages.dev', 'Image tools in your browser'),
   ('Text Tools Hub', 'https://texttoolshub.pages.dev', 'Word counter & text tools'),
   ('DraftMint', 'https://draftmint.pages.dev', 'Writing tools & word finder'),
   ('Datemint', 'https://datemint.pages.dev', 'Age & date calculators'),
   ('Qraftly', 'https://qraftly.pages.dev', 'QR code maker'),
   ('PehchanPhoto', 'https://pehchanphoto.pages.dev', 'ID photo maker')]),
 ('Fun & Entertainment',
  [('Playpocket', 'https://playpocket.pages.dev', '200 free browser games'),
   ('Dreamland', 'https://dreamlandhd.pages.dev', 'Free legal movies & anime'),
   ('Dreamland Audio', 'https://dreamland-audio.pages.dev', 'Free audiobooks read aloud'),
   ('AniMint', 'https://animint.pages.dev', 'Anime charts, seasons & manga'),
   ('Anime Watch-Order Wire',
    'https://anime-watch-order-wire.pages.dev',
    'Anime watch orders & filler skips'),
   ('Whirlpop', 'https://whirlpop.pages.dev', 'Spin wheel & name picker'),
   ('PartyMint', 'https://partymint.pages.dev', 'Multiplayer party games on phones')]),
 ('Hub', [('WebMint', 'https://webmintpk.pages.dev', 'All our sites in one hub')])]


def directory():
    def esc(s):
        return s.replace("&", "&amp;")
    groups = ""
    for gname, entries in DIRECTORY:
        links = "".join(
            f'<li><a href="{u}"><strong>{esc(n)}</strong> — {esc(l)}</a></li>'
            for n, u, l in entries)
        groups += f'<div class="fleet-group"><h3>{esc(gname)}</h3><ul>{links}</ul></div>'
    return ('<section class="fleet-dir" id="all-our-websites">\n'
            '  <h2>All our websites</h2>\n'
            '  <p class="small">Every free tool and guide in the WebMint fleet — one family, no sign-ups.</p>\n'
            f'  <div class="fleet-grid">{groups}</div>\n'
            '</section>\n')


def foot():
    # Smartlink (Adsterra website 6268031, placement 32774400): the labelled
    # "Sponsored" footer link (fleet pattern — see assets/js/ads.js config).
    return f"""<div class="ad-slot" data-slot="page-bottom"></div>
</main>
{sisters()}
<footer class="site-foot">
  <div class="site-foot-in">
  <p><strong>Test Arena</strong> — every type of test, every level, practised under a real clock. Facts checked {CHECKED}.</p>
  <p class="foot-note">{DISCLAIMER}</p>
  <p class="small"><a href="/about/">About</a> · <a href="/downloads/">Downloads</a> · <a href="/past-papers/">Past papers</a> · <a href="/privacy/">Privacy</a> · <a href="/#all-our-websites">All our websites</a> · <a href="https://araplhn.org/4/8589030b5087f9c7161e938c5d2bf663" target="_blank" rel="sponsored noopener">Sponsored</a></p>
  </div>
</footer>
<script src="/assets/js/ads.js?v=2" defer></script>
<script>(function(){{var els=document.querySelectorAll(".reveal");if(!("IntersectionObserver" in window)){{els.forEach(function(el){{el.classList.add("in");}});return;}}if(!els.length)return;var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add("in");io.unobserve(e.target);}}}});}},{{threshold:.1}});els.forEach(function(el){{io.observe(el);}});}})();</script>
</body>
</html>
"""


def crumbs_for(path, title):
    """Full trail: Home → Country → Exam → Type → page (only levels that exist)."""
    label = title.split(" — ")[0].split(" | ")[0]
    parts = [p for p in path.split("/") if p]
    home = ("Test Arena", "/")
    if not parts:
        return []
    def country_crumb(cat):
        cname = cat.get("country", "Pakistan")
        for co in COUNTRIES:
            if co["name"] == cname:
                return (cname, "/" + co["slug"] + "/")
        return None
    if parts[0] == "mock" and len(parts) == 2 and parts[1] in MOCK_BY_SLUG:
        m = MOCK_BY_SLUG[parts[1]]
        cat = CAT_BY_SLUG[m["cat"]]
        trail = [home]
        cc = country_crumb(cat)
        if cc: trail.append(cc)
        trail.append((cat["name"], "/" + cat["slug"] + "/"))
        if parts[1] in TYPE_BY_MOCK:
            t = TYPE_BY_MOCK[parts[1]]
            trail.append((t["name"], "/" + cat["slug"] + "/" + t["slug"] + "/"))
        trail.append((m["name"], None))
        return trail
    if len(parts) == 2 and parts[0] in CAT_BY_SLUG:
        cat = CAT_BY_SLUG[parts[0]]
        for t in cat.get("types", []):
            if t["slug"] == parts[1]:
                trail = [home]
                cc = country_crumb(cat)
                if cc: trail.append(cc)
                trail.append((cat["name"], "/" + cat["slug"] + "/"))
                trail.append((t["name"], None))
                return trail
    if len(parts) == 1 and parts[0] in CAT_BY_SLUG:
        cat = CAT_BY_SLUG[parts[0]]
        trail = [home]
        cc = country_crumb(cat)
        if cc: trail.append(cc)
        trail.append((cat["name"], None))
        return trail
    if len(parts) == 1:
        for co in COUNTRIES:
            if co["slug"] == parts[0]:
                return [home, (co["name"], None)]
    return [home, (label, None)]


def breadcrumb_ld(title, path):
    trail = crumbs_for(path, title)
    if not trail:
        return ""
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": name,
                 **({"item": BASE + href} if href else {})}
                for i, (name, href) in enumerate(trail)]}
    return '<script type="application/ld+json">' + json.dumps(data) + '</script>'


def breadcrumb_html(path, title):
    trail = crumbs_for(path, title)
    if not trail:
        return ""
    bits = []
    for name, href in trail:
        if href:
            bits.append(f'<a href="{href}">{name}</a>')
        else:
            bits.append(f'<span aria-current="page">{name}</span>')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + '<span class="sep">›</span>'.join(bits) + '</nav>'


def page(title, desc, path, body, ld_extra=""):
    if path != "/":
        ld_extra = ld_extra + breadcrumb_ld(title, path)
        body = breadcrumb_html(path, title) + body
    return head(title, desc, path, ld_extra) + body + (directory() if path == "/" else "") + foot()


# ------------------------------------------------------------ mock tests
MOCKS = [
    {"slug": "ppsc-general-knowledge", "name": "PPSC General Knowledge Mock",
     "cat": "ppsc", "catname": "PPSC",
     "blurb": "50 MCQs in the one-paper spread — Pakistan Affairs, Everyday Science, English, maths, computer, Islamiat, Urdu — with the real 0.25 negative marking switched on.",
     "meta": "50 questions · 45 minutes · −0.25 per wrong answer"},
    {"slug": "mdcat-biology", "name": "MDCAT Biology Mock",
     "cat": "mdcat", "catname": "MDCAT",
     "blurb": "50 MCQs across all PMDC biology units, from biological molecules to genetics — no negative marking, exactly like the real MDCAT.",
     "meta": "50 questions · 60 minutes · no negative marking"},
    {"slug": "mdcat-chemistry", "name": "MDCAT Chemistry Mock",
     "cat": "mdcat", "catname": "MDCAT",
     "blurb": "50 MCQs across the PMDC chemistry units — stoichiometry, atomic structure, bonding, equilibrium, electrochemistry and organic chemistry — no negative marking, exactly like the real MDCAT.",
     "meta": "50 questions · 50 minutes · no negative marking"},
    {"slug": "matric-maths", "name": "Matric Mathematics Mock (Class 10)",
     "cat": "matric", "catname": "Matric",
     "blurb": "50 objective MCQs on the Class 10 BISE syllabus — quadratics, variations, sets, statistics, circles and trigonometry — with full working for every answer.",
     "meta": "50 questions · 40 minutes · no negative marking"},
    {"slug": "ecat-mathematics", "name": "ECAT Mathematics Mock",
     "cat": "ecat", "catname": "ECAT",
     "blurb": "50 FSc-level mathematics MCQs — algebra, trigonometry, calculus, geometry, matrices and probability — with ECAT's current marking: +4 per correct answer and no deduction for a wrong one.",
     "meta": "50 questions · 50 minutes · no negative marking"},
    {"slug": "inter-physics", "name": "Inter Physics Mock (Class 12)",
     "cat": "inter", "catname": "Inter",
     "blurb": "50 objective MCQs on the Class 12 FSc physics syllabus — electrostatics, current, magnetism, induction, electronics, modern and nuclear physics — with an explanation for every answer.",
     "meta": "50 questions · 45 minutes · no negative marking"},
    {"slug": "css-english", "name": "CSS English Mock (Precis & Composition)",
     "cat": "css-pms", "catname": "CSS & PMS",
     "blurb": "50 MCQs on the objective heart of the CSS English paper — vocabulary, grammar correction, prepositions, idioms, analogies and two reading passages — every answer explained by its rule.",
     "meta": "50 questions · 45 minutes · no negative marking"},
    {"slug": "fpsc-general-knowledge", "name": "FPSC General Knowledge Mock",
     "cat": "fpsc", "catname": "FPSC",
     "blurb": "50 MCQs in the FPSC screening spread — English, Pakistan Affairs, world GK, Everyday Science, maths, computer and Islamiat — with an explanation for every answer.",
     "meta": "50 questions · 45 minutes · no negative marking"},
    {"slug": "nts-gat-general", "name": "NTS GAT General Mock",
     "cat": "nts", "catname": "NTS",
     "blurb": "50 MCQs across the GAT's three sections — verbal, quantitative and analytical reasoning, including full arrangement puzzles — with the reasoning shown for every answer.",
     "meta": "50 questions · 45 minutes · no negative marking"},
    {"slug": "army-initial-test", "name": "Armed Forces Initial Test Mock",
     "cat": "armed-forces", "catname": "Armed Forces",
     "blurb": "50 speed questions in the initial test's three blocks — verbal intelligence, non-verbal intelligence and academics — at the tight 35-minute pace the selection centres demand.",
     "meta": "50 questions · 35 minutes · no negative marking"},
    {"slug": "usat-engineering-mock", "name": "USAT Mock Test — Pre-Engineering (USAT-E)",
     "cat": "usat", "catname": "USAT",
     "blurb": "50 original MCQs scaled from USAT Part I — 13 verbal, 17 quantitative, 20 HSSC subject questions (Physics, Chemistry, Mathematics) — with full working for every answer. Part I only: the real test's essay part cannot be auto-marked.",
     "meta": "50 questions · 65 minutes · no negative marking"},
    {"slug": "usat-past-paper-pattern", "name": "USAT Past-Paper Pattern Set (USAT-E)", "kind": "Past-Paper Pattern",
     "cat": "usat", "catname": "USAT",
     "blurb": "30 fresh MCQs in the style and mix of ETC's free official USAT-E sample paper — verbal, quantitative and the three engineering subjects — every question original and explained.",
     "meta": "30 questions · 40 minutes · no negative marking"},
    {"slug": "hat-i-mock", "name": "HAT Mock Test — HAT-I (Engineering & IT)",
     "cat": "hat", "catname": "HAT",
     "blurb": "50 original MCQs at HAT-I's official 30/30/40 weights — verbal, analytical and a heavier quantitative section for engineering, IT, maths, statistics and physics graduates, at the real test's pace.",
     "meta": "50 questions · 60 minutes · no negative marking"},
    {"slug": "hat-past-paper-pattern", "name": "HAT Past-Paper Pattern Set (Official Sample Style)", "kind": "Past-Paper Pattern",
     "cat": "hat", "catname": "HAT",
     "blurb": "30 original MCQs in the flat 10/10/10 mix of ETC's free official HAT sample papers — the fastest way to learn the question style before a full mock.",
     "meta": "30 questions · 36 minutes · no negative marking"},
    {"slug": "net-engineering-mock", "name": "NET Engineering & Computing Mock Test (NUST pattern)",
     "cat": "net", "catname": "NET (NUST)",
     "blurb": "A 50-question practice bank in the exact NET-Engineering section weights — the same paper NUST uses for Engineering and BS Computer Science admissions.",
     "meta": "50 questions · 45 minutes · no negative marking"},
    {"slug": "net-past-paper-pattern", "name": "NET Past-Paper Pattern Set (NUST)", "kind": "Past-Paper Pattern",
     "cat": "net", "catname": "NET (NUST)",
     "blurb": "A 30-question set weighted to the topics past NET papers emphasise — heavy algebra, trig and calculus, mechanics and electricity — all questions original (NUST publishes no past papers).",
     "meta": "30 questions · 27 minutes · no negative marking",
     "note": "NUST publishes no past papers. This original set follows the real NET's section weights and the style of NUST's free official CBNET demo (credited on the NET page) — it is not an official or leaked paper."},
    {"slug": "fast-nuces-mock", "name": "FAST-NUCES Admission Test Mock (Computing)",
     "cat": "fast", "catname": "FAST-NUCES",
     "blurb": "50 original MCQs in FAST-NUCES' official weight pattern for Computing programmes — half the paper is FSc advanced mathematics, with basic maths, analytical IQ and English, and no calculators, just like the real test.",
     "meta": "50 questions · 50 minutes · no negative marking in this mock (the real FAST test deducts — amount unpublished)"},
    {"slug": "fast-past-paper-pattern", "name": "FAST-NUCES Past-Paper Pattern Set (Computing)", "kind": "Past-Paper Pattern",
     "cat": "fast", "catname": "FAST-NUCES",
     "blurb": "30 original MCQs modelled on the style of past FAST-NUCES papers — calculus and algebra dominate, in the official 50/20/20/10 section weights. FAST never publishes its papers, so this is an honest reconstruction of the pattern, not a leaked paper.",
     "meta": "30 questions · 30 minutes · no negative marking in this mock (the real FAST test deducts — amount unpublished)",
     "note": "FAST-NUCES publishes no sample paper and no past papers. This set is an original reconstruction of the reported past-paper pattern in FAST's official section weights — not an official or leaked paper."},
    {"slug": "sat-reading-writing", "name": "SAT Reading & Writing Mock (Digital SAT Pattern)",
     "cat": "sat", "catname": "SAT",
     "blurb": "A full-length, original Reading and Writing section built on the College Board blueprint — 54 discrete questions across all four domains, from words in context and cross-text connections to punctuation, transitions, and rhetorical synthesis from notes. Every answer is explained with the rule or the textual evidence that decides it.",
     "meta": "54 questions · 64 minutes · no negative marking"},
    {"slug": "sat-math", "name": "SAT Math Mock (Digital SAT Pattern)",
     "cat": "sat", "catname": "SAT",
     "blurb": "A full-length, original 44-question SAT Math practice set built on the College Board digital SAT blueprint — Algebra, Advanced Math, Problem-Solving & Data Analysis, and Geometry & Trigonometry — at real-test timing. The real test is module-adaptive and includes type-the-answer questions; this mock is multiple choice throughout and cannot produce an official 200–800 score.",
     "meta": "44 questions · 70 minutes · calculator allowed · no negative marking"},
    {"slug": "usat-medical-mock", "name": "USAT Mock Test — Pre-Medical (USAT-M)",
     "cat": "usat", "catname": "USAT",
     "blurb": "50 original MCQs scaled from USAT Part I for pre-medical students — 13 verbal, 17 quantitative, and a 20-question subject block weighted like the real paper (Biology 8 · Chemistry 6 · Physics 6). Part I only: the real test's essay part cannot be auto-marked.",
     "meta": "50 questions · 65 minutes · no negative marking"},
    {"slug": "usat-medical-pattern", "name": "USAT Past-Paper Pattern Set (USAT-M)", "kind": "Past-Paper Pattern",
     "cat": "usat", "catname": "USAT",
     "blurb": "30 fresh MCQs in the style and mix of ETC's free official USAT-M sample paper — verbal, quantitative and the pre-medical subjects — every question original and explained.",
     "meta": "30 questions · 40 minutes · no negative marking"},
    {"slug": "usat-cs-mock", "name": "USAT Mock Test — Computer Science (USAT-CS)",
     "cat": "usat", "catname": "USAT",
     "blurb": "50 original MCQs scaled from USAT Part I for computer-science students — 13 verbal, 17 quantitative, and a 20-question subject block where Computer Science carries the largest share (9), with Physics and Mathematics — the code questions were compiled and run to check them. Part I only, like every honest USAT mock.",
     "meta": "50 questions · 65 minutes · no negative marking"},
    {"slug": "hat-ii-mock", "name": "HAT-II Mock Test (Management & Business)",
     "cat": "hat", "catname": "HAT",
     "blurb": "50 original MCQs at HAT-II's official 30/40/30 weights — analytical reasoning is the biggest section for management and business graduates — at the real test's pace, every answer explained.",
     "meta": "50 questions · 60 minutes · no negative marking"},
    {"slug": "net-business-mock", "name": "NET Business & Social Sciences Mock (NUST)",
     "cat": "net", "catname": "NET (NUST)",
     "blurb": "50 original MCQs in the NET Business paper's exact split — 25 quantitative mathematics, 25 English — for BBA, social sciences, LLB and humanities applicants to NUST.",
     "meta": "50 questions · 45 minutes · no negative marking"},
    {"slug": "net-applied-mock", "name": "NET Applied Sciences Mock Test (NUST pattern)",
     "cat": "net", "catname": "NET (NUST)",
     "blurb": "50 original MCQs in the NET Applied Sciences weights — Biology 25, Chemistry 15, English 10 — for pre-medical students applying to NUST's biotechnology, environmental, food and agriculture programmes.",
     "meta": "50 questions · 45 minutes · no negative marking"},
    {"slug": "gre-quant", "name": "GRE Quantitative Reasoning Practice (GRE Pattern)",
     "cat": "gre", "catname": "GRE",
     "blurb": "30 original GRE-pattern questions in the two formats a single-answer engine can mark honestly — Quantitative Comparison and Select-One multiple choice, including data-interpretation sets. The real GRE also uses numeric-entry and select-all-that-apply questions, which this set does not fake; it reports a raw score, never an invented 130–170 scaled score.",
     "meta": "30 questions · 52 minutes · on-screen calculator allowed in the real test · no negative marking"},
    {"slug": "gre-verbal", "name": "GRE Verbal Reasoning Practice (GRE Pattern)",
     "cat": "gre", "catname": "GRE",
     "blurb": "30 original GRE-pattern questions — reading comprehension passages (including a paired-passage argument question) and single-blank text completions, all in the single-answer formats. Sentence Equivalence and multi-blank items need two answers and are honestly excluded, not faked; the set reports a raw score only.",
     "meta": "30 questions · 46 minutes · no negative marking"},
    {"slug": "jee-main-mock", "name": "JEE Main Practice Test (Paper 1 Pattern — MCQ Portion)",
     "cat": "jee-main", "catname": "JEE Main",
     "blurb": "60 original MCQs — Physics 20, Chemistry 20, Mathematics 20 — the complete MCQ sections of JEE Main Paper 1, with the real +4/−1 marking ratio. The real paper adds 15 numerical-value questions (5 per subject) that a multiple-choice engine cannot reproduce; this set says so instead of faking them, and every answer carries a full solution.",
     "meta": "60 questions · 72 minutes · −0.25 per wrong answer (the +4/−1 ratio)"},
    {"slug": "act-english", "name": "ACT English Practice Set (Enhanced ACT Pattern)",
     "cat": "act", "catname": "ACT",
     "blurb": "40 original ACT English questions across five passages — Conventions of Standard English, Production of Writing, Knowledge of Language in ACT's reporting proportions — at the real section's 42-seconds-per-question pace. A scaled practice set of the 50-question section; it reports a raw score, never an invented 1–36.",
     "meta": "40 questions · 28 minutes · no negative marking"},
    {"slug": "act-math", "name": "ACT Math Practice Set (Enhanced ACT Pattern)",
     "cat": "act", "catname": "ACT",
     "blurb": "40 original ACT Math questions in the Enhanced format — four options each, calculator allowed — across Number & Quantity, Algebra, Functions, Geometry, Statistics & Probability and Integrating Essential Skills, with Preparing for Higher Math at the official 80%. Scaled from the 45-question section at real pace.",
     "meta": "40 questions · 44 minutes · calculator allowed · no negative marking"},
    {"slug": "act-reading", "name": "ACT Reading Practice Set (Enhanced ACT Pattern)",
     "cat": "act", "catname": "ACT",
     "blurb": "35 original ACT Reading questions over four passages — literary narrative, social science, humanities, natural science — in ACT's reporting mix (Key Ideas & Details heaviest), every answer traceable to a line of its passage. Scaled from the 36-question section at real pace.",
     "meta": "35 questions · 39 minutes · no negative marking"},
    {"slug": "act-science", "name": "ACT Science Practice Set (Enhanced ACT Pattern)",
     "cat": "act", "catname": "ACT",
     "blurb": "35 original ACT Science questions — data representation, research summaries and conflicting viewpoints, all data printed inside the questions — in ACT's reporting mix. Science is optional in the Enhanced ACT and outside the Composite; this set trains it for the colleges and STEM scores that ask for it.",
     "meta": "35 questions · 35 minutes · no negative marking"},
    {"slug": "neet-mock", "name": "NEET-UG Practice Mock Test",
     "cat": "neet", "catname": "NEET-UG",
     "blurb": "60 original MCQs in NEET-UG's exact proportions — Biology 30 (Botany + Zoology), Physics 15, Chemistry 15 — with the real +4/−1 marking ratio. A scaled practice sitting of the 180-question paper; NTA publishes answer keys, not past papers, so every question here is original.",
     "meta": "60 questions · 60 minutes · −0.25 per wrong answer (the +4/−1 ratio)"},
    {"slug": "ucat-verbal-reasoning", "name": "UCAT Verbal Reasoning Mock",
     "cat": "ucat", "catname": "UCAT",
     "blurb": "44 questions on 11 original passages at the real subtest's full length and pace — True / False / Can't Tell and inference items, every one decidable from its passage alone, with the deciding detail named in every explanation.",
     "meta": "44 questions · 22 minutes · no negative marking"},
    {"slug": "ucat-decision-making", "name": "UCAT Decision Making Mock",
     "cat": "ucat", "catname": "UCAT",
     "blurb": "30 single-answer questions — logical puzzles, syllogism conclusions, probability, Venn logic, arguments and assumptions — at the real subtest's pace. The drag-and-drop types an MCQ engine cannot mark honestly are excluded, and the set says so.",
     "meta": "30 questions · 32 minutes · no negative marking"},
    {"slug": "ucat-quantitative-reasoning", "name": "UCAT Quantitative Reasoning Mock",
     "cat": "ucat", "catname": "UCAT",
     "blurb": "36 questions across 9 original data sets at the real subtest's full length — percentages, ratios, rates, averages, currency, tax, measures and probability — with the on-screen calculator the real test allows, and full arithmetic in every explanation.",
     "meta": "36 questions · 26 minutes · no negative marking"},
    {"slug": "ucat-situational-judgement", "name": "UCAT Situational Judgement Mock",
     "cat": "ucat", "catname": "UCAT",
     "blurb": "40 original scenarios from medical school and junior-doctor life, judged on the real four-point appropriateness scale and keyed to GMC Good Medical Practice principles — patient safety, honesty, confidentiality, consent and knowing when to escalate.",
     "meta": "40 questions · 15 minutes · no negative marking"},
]


def mock_ld(m):
    data = {"@context": "https://schema.org", "@type": "Quiz",
            "name": m["name"], "url": BASE + "/mock/" + m["slug"] + "/",
            "about": m["catname"] + " test preparation",
            "educationalLevel": "Practice test",
            "isAccessibleForFree": True}
    return '<script type="application/ld+json">' + json.dumps(data) + '</script>'


def mock_kind(m):
    return m.get("kind", "Practice Bank")


def _samples_block(m):
    """First questions of the bank, server-rendered with answers marked —
    crawlers and no-JS visitors see real content, and a student can judge
    the mock's level before starting it."""
    bank = load_bank(m["slug"])
    items = []
    for i, q in enumerate(bank["questions"][:8]):
        opts = "".join(
            f'<li class="right">{_html.escape(o)} ✓ correct</li>' if oi == q["answer"]
            else f'<li>{_html.escape(o)}</li>'
            for oi, o in enumerate(q["options"]))
        items.append(
            f'<div class="sample-q"><p class="s-q">{i + 1}. {_html.escape(q["q"])}</p>'
            f'<ol type="A">{opts}</ol>'
            f'<p class="s-exp"><strong>Why:</strong> {_html.escape(q["explain"])}</p></div>')
    return ('<section class="samples"><h2>Sample questions from this mock (with answers)</h2>'
            + "".join(items) +
            '<p class="small">These are the first questions of the live mock above — '
            'the full set runs under the real clock with a topic-by-topic report at the end.</p></section>')


def mock_page(m):
    kind = mock_kind(m)
    bank = load_bank(m["slug"])
    n_q, n_min = len(bank["questions"]), bank["minutes"]
    if m.get("note"):
        note = m["note"]
    elif kind == "Past-Paper Pattern":
        note = ("This is an original practice set built to the pattern of the official sample paper "
                "and past-paper patterns published by the conducting body (credited on the exam page) — "
                "it is not itself an official paper.")
    else:
        note = ("Questions are original practice material written for Test Arena against the published "
                "syllabus — not copies of any official paper.")
    body = f"""
<section class="hero">
  <p class="kicker">{m['catname']} · {kind}</p>
  <h1>{m['name']}</h1>
  <p class="lede">{m['blurb']}</p>
</section>
<div class="mock-shell" id="mock-root" data-test="{m['slug']}">
  <p>Loading the test…</p>
  <noscript><p>This mock test needs JavaScript to run. The sample questions below are from this same mock, and the full pattern is on <a href="/{m['cat']}/">the {m['catname']} page</a>.</p></noscript>
</div>
<div class="note-box"><strong>Track it in <a href="/progress/">My Progress</a>.</strong> Every attempt on this device is saved in your own browser — your progress page shows attempts, best and latest scores, weak topics and your trend for every category. Free, no sign-up, saved on this device only.</div>
<section>
  <h2>How this mock works</h2>
  <div class="steps">
    <div class="step"><strong>1 · Real clock</strong>The timer runs exactly like exam pressure. When it ends, the paper submits itself.</div>
    <div class="step"><strong>2 · Auto-marked</strong>Your score appears the second you finish — no waiting, no answer-key PDF to download.</div>
    <div class="step"><strong>3 · Weak-topic report</strong>Results are broken down topic by topic, so you revise what is actually losing you marks.</div>
    <div class="step"><strong>4 · Every answer explained</strong>The review at the end explains each question — a wrong attempt still teaches the point.</div>
    <div class="step"><strong>5 · Practise by topic</strong>Untimed practice mode drills one topic at a time with instant feedback — the way to fix a weak topic the report names.</div>
    <div class="step"><strong>6 · Resume &amp; history</strong>Leave mid-test and resume on the same device; every attempt is kept in your own browser so you can watch the score climb.</div>
  </div>
  <p class="small">{note} Pattern facts: <a href="/{m['cat']}/">the {m['catname']} page</a> · <a href="/downloads/">Printable model papers (free PDF)</a> · <a href="/past-papers/">Past papers — the honest guide</a>.</p>
</section>
{_samples_block(m)}
<script src="/assets/js/engine.js" defer></script>"""
    _t = TYPE_BY_MOCK.get(m["slug"])
    if _t:
        body = body.replace('<p class="lede">' + m['blurb'] + '</p>',
            '<p class="lede">' + m['blurb'] + '</p>' + chr(10) + '  <p><a class="btn ghost" href="/'
            + m['cat'] + '/' + _t['slug'] + '/">← All ' + m['catname'] + ' types &amp; the full pattern</a></p>', 1)
    _mt = f"{m['name']} Online | Free Mock Test"
    if len(_mt) > 75:
        _mt = f"{m['name']} | Free Mock Test"
    return page(_mt,
                f"Free {m['name']} online — {n_q} questions in {n_min} minutes. Timed, auto-marked, "
                "every answer explained, with a weak-topic report. No sign-up.",
                "/mock/" + m["slug"] + "/", body, mock_ld(m))


# ------------------------------------------------------------ categories
# Pattern facts as published by the testing bodies (checked 7 Dec 2026).
CATEGORIES = [
    {"slug": "matric", "name": "Matric (Class 9–10)",
     "title": "Matric Test Prep — BISE Board Pattern, Subjects & Mocks",
     "desc": "Matric board exam preparation: how BISE papers are built (objective + subjective), the science-group subjects, and a free Class 10 mathematics mock test.",
     "lede": "Matric is where the test habit starts. Every BISE board paper is built the same way — a timed objective section first, then subjective questions — yet most students only ever practise from solved PDFs. Test Arena trains the objective half under a real clock.",
     "facts": [("Who conducts it", "Boards of Intermediate & Secondary Education (BISE) — nine boards in Punjab alone, plus boards in every other province"),
               ("Paper pattern", "Each paper splits into an objective section (MCQs, answered first, on a separate sheet) and a subjective section (short and long questions)"),
               ("Groups", "Science, Computer Science, Arts/Humanities and Commerce — the mock below covers the Science-group Class 10 mathematics syllabus"),
               ("Sessions", "Annual examinations with a supplementary session for students improving or clearing a supply")],
     "syllabus": ["Class 10 Mathematics: quadratic equations, theory of quadratic equations, variations, partial fractions, sets & functions, basic statistics, circle geometry, introduction to trigonometry",
                  "Science group also examines Physics, Chemistry, Biology/Computer Science, English, Urdu, Islamiat and Pakistan Studies at this level"],
     "mock": "matric-maths"},
    {"slug": "inter", "name": "Inter (Class 11–12)",
     "title": "Inter Test Prep — FSc, FA, ICS Patterns & What Comes Next",
     "desc": "Intermediate (FSc pre-medical, pre-engineering, ICS, FA) board pattern explained, and how Inter results feed MDCAT, ECAT and university entry tests.",
     "lede": "Inter is the bridge: your FSc marks decide your aggregate for MDCAT and ECAT, and your board paper pattern is the same objective-plus-subjective build as Matric. The Class 12 physics mock below is live today, alongside the entry-test mocks Inter students are heading for.",
     "facts": [("Who conducts it", "BISE boards, same as Matric"),
               ("Streams", "FSc (Pre-Medical), FSc (Pre-Engineering), ICS (Computer Science), ICom and FA (Humanities)"),
               ("Why it matters beyond the board", "FSc marks carry heavy weight in MDCAT and ECAT aggregates — the board exam and the entry test must be prepared together"),
               ("Paper pattern", "Objective section first, then subjective — identical structure to Matric papers")],
     "syllabus": ["FSc Pre-Medical: Biology, Chemistry, Physics — the same three sciences the MDCAT examines at greater depth",
                  "FSc Pre-Engineering & ICS: Mathematics/Computer Science, Physics, Chemistry — the ECAT base"],
     "mock": "inter-physics"},
    {"slug": "mdcat", "name": "MDCAT",
     "title": "MDCAT Mock Test Online — Pattern 2026, 180 MCQs, Free",
     "desc": "The MDCAT as PMDC's curriculum publishes it: 180 MCQs in 3 hours, no negative marking — Biology 81, Chemistry 45, Physics 36, English 9, Logical Reasoning 9 — plus free 50-question Biology and Chemistry mocks online.",
     "lede": "One national test decides medical and dental admissions across Pakistan. The pattern is fixed by the Pakistan Medical & Dental Council (PMDC) — the only honest way to prepare for it is timed practice on that exact pattern. The full breakdown — subject split, marking, passing marks — is on our <a href=\"/mdcat-paper-pattern/\">MDCAT paper pattern page</a>.",
     "facts": [("Conducted by", "Pakistan Medical & Dental Council (PMDC) — a single national paper"),
               ("Total MCQs", "180, in 3 hours (PMDC MDCAT Curriculum 2025, which PMDC confirms applies to MDCAT 2026)"),
               ("Subject weight", "Biology 81 · Chemistry 45 · Physics 36 · English 9 · Logical Reasoning 9"),
               ("Negative marking", "None — attempting every question costs nothing"),
               ("Passing marks", "55% for MBBS and 50% for BDS admissions, per the PMDC curriculum")],
     "syllabus": ["Biology (81 MCQs): biological molecules, cell structure, microbiology, enzymes, bioenergetics, human physiology (digestion, respiration, circulation, immunity, coordination, reproduction), genetics, evolution",
                  "Chemistry (45 MCQs): stoichiometry, atomic structure, chemical bonding, states of matter, thermochemistry, equilibrium, acids and bases, electrochemistry, kinetics, periodic trends, organic chemistry",
                  "Physics (36), English (9) and Logical Reasoning (9) units from the same PMDC syllabus — mocks for these subjects are in preparation"],
     "mocks": ["mdcat-biology", "mdcat-chemistry"],
     "downloads": ["mdcat-model-paper-biology", "mdcat-model-paper-chemistry", "study-plan-template"]},
    {"slug": "ecat", "name": "ECAT",
     "title": "ECAT Pattern 2026 — 100 MCQs, No Negative Marking",
     "desc": "The UET combined engineering entry test (ECAT): 100 MCQs, 400 marks, +4 for a correct answer and no deduction for a wrong one under UET's current rules, across Mathematics, Physics, Chemistry and English.",
     "lede": "ECAT is the gate to UET and Punjab's public engineering universities. Under UET's current rules (Fall 2026 announcement) a wrong answer costs nothing — there is no negative marking — so the winning strategy is the opposite of the old one: attempt every single question. The mathematics mock below runs on the same no-deduction rule.",
     "facts": [("Conducted by", "University of Engineering & Technology (UET) Lahore — the combined entry test for public-sector engineering institutions in Punjab"),
               ("Total MCQs", "100, carrying 400 marks"),
               ("Marking", "+4 for each correct answer, no deduction for a wrong answer — UET's current rules (Fall 2026) have NO negative marking; earlier cycles deducted −1, so check the current admission announcement before test day"),
               ("Subject weight", "Mathematics 30 · Physics 30 · Chemistry 30 · English 10"),
               ("Time", "100 minutes")],
     "syllabus": ["Mathematics, Physics and Chemistry from the FSc (Pre-Engineering) syllabus, plus English comprehension"],
     "mock": "ecat-mathematics"},
    {"slug": "university-entry-tests", "name": "University Entry Tests",
     "title": "University Entry Tests — NET, HAT, USAT Patterns",
     "desc": "How university admission tests work in Pakistan: NUST NET, HEC's HAT and USAT, and the own-tests of universities like GIKI, PIEAS and COMSATS — patterns compared.",
     "lede": "Beyond MDCAT and ECAT, every major university runs or accepts its own admission test. Patterns differ sharply — NUST's NET is a 200-MCQ marathon, HEC's tests serve whole groups of universities — so the first preparation step is knowing which pattern you are actually facing.",
     "facts": [("NUST NET", "200 MCQs in about 3 hours, drawn mainly from the FSc syllabus, held in multiple series each year"),
               ("HEC HAT", "Higher Education Aptitude Test, run by HEC's Education Testing Council for MS/MPhil and scholarship screening"),
               ("HEC USAT", "Undergraduate Studies Assessment Test — HEC's standardised admission test for undergraduate programmes"),
               ("Own tests", "Institutes such as GIKI, PIEAS and many private universities run their own papers; each publishes its own pattern — always confirm on the university's admission page")],
     "syllabus": ["English, quantitative/mathematics and analytical reasoning appear in almost every university test, on top of subject papers for science programmes"],
     "mock": None, "mocks": ["usat-engineering-mock", "hat-i-mock", "net-engineering-mock", "fast-nuces-mock"]},
    {"slug": "css-pms", "name": "CSS & PMS",
     "title": "CSS & PMS Pattern — 12 Papers, FPSC Rules, Provincial PMS",
     "desc": "Pakistan's civil service examinations: CSS by FPSC (12 papers, 1,200 marks, six compulsory + six optional) and PMS by the provincial commissions — pattern, eligibility and structure.",
     "lede": "CSS is the longest test in this arena: twelve papers over several days, then psychological assessment and an interview. PMS follows the same architecture at provincial level. There is no honest shortcut — but there is an honest map of the pattern, and the English (Precis & Composition) MCQ mock below trains the objective half of its most feared paper.",
     "facts": [("Conducted by", "CSS: Federal Public Service Commission (FPSC). PMS: provincial commissions (PPSC in Punjab, SPSC in Sindh, KPPSC, BPSC)"),
               ("Written papers", "12 papers × 100 marks = 1,200 — six compulsory (600) and six optional (600) chosen from FPSC's groups"),
               ("Compulsory papers", "English Essay, English (Precis & Composition), General Knowledge (three papers: Everyday Science, Current Affairs, Pakistan Affairs) and Islamic Studies / Comparative Religion"),
               ("Eligibility (CSS)", "Bachelor's degree at least, age 21–30 on the cut-off date (with the relaxations FPSC publishes for specified categories)"),
               ("After the written stage", "Medical, psychological assessment and viva voce (interview) of 300 marks")],
     "syllabus": ["Compulsory: Essay, Precis & Composition, Everyday Science, Current Affairs, Pakistan Affairs, Islamic Studies",
                  "Optional subjects are chosen from FPSC's published groups — one subject from most groups, within the 600-mark ceiling"],
     "mock": "css-english"},
    {"slug": "ppsc", "name": "PPSC",
     "title": "PPSC Test Pattern — One-Paper MCQs, 100 Qs, 90 Minutes",
     "desc": "How PPSC tests work: the one-paper MCQ format (100 questions, 90 minutes, 0.25 negative marking), the subject/GK split, and a free 50-question general knowledge mock in the real PPSC pattern.",
     "lede": "PPSC fills most Punjab government posts through one-paper MCQ tests. The format never changes — 100 questions, 90 minutes, a quarter-mark lost for every wrong answer — which makes it the most trainable test in Pakistan. The mock below is a 50-question timed paper in the real PPSC pattern, with the real −0.25 negative marking — half the length of the real paper, on the same rules.",
     "facts": [("Conducted by", "Punjab Public Service Commission"),
               ("One-paper pattern", "100 MCQs in 90 minutes, 100 marks"),
               ("Negative marking", "0.25 marks deducted for each wrong answer"),
               ("Typical split", "About 80% subject-related questions and 20% general knowledge (English, maths, Everyday Science, Pakistan studies, current affairs, computer, Urdu) for most posts — the advertisement for each post states its own syllabus")],
     "syllabus": ["General knowledge paper spread: Pakistan Affairs, current affairs, Everyday Science, English, basic mathematics, computer science, Islamiat and Urdu"],
     "mock": "ppsc-general-knowledge"},
    {"slug": "fpsc", "name": "FPSC",
     "title": "FPSC Tests — Screening MCQs, Descriptive Stage & CSS",
     "desc": "Federal Public Service Commission recruitment: MCQ screening tests of 100 questions for BS-16 and above posts, the descriptive second stage, and FPSC's role running CSS.",
     "lede": "FPSC is the federal twin of the provincial commissions — and the body that also runs CSS. For most advertised posts the first filter is a 100-question MCQ screening test; those who clear it face a descriptive written stage. The general knowledge screening mock below runs in that format.",
     "facts": [("Conducted by", "Federal Public Service Commission, for federal ministries and departments"),
               ("Screening stage", "MCQ test of 100 questions for most BS-16+ posts, built from the syllabus printed in the advertisement"),
               ("Second stage", "Descriptive written papers for shortlisted candidates, followed by interview"),
               ("Also runs", "The CSS examination (see the CSS & PMS page) and tests for posts such as FIA, Customs and other federal services as advertised")],
     "syllabus": ["Screening papers typically combine the post's subject with English, general knowledge, current affairs and basic mathematics/IT — the exact split is in each advertisement"],
     "mock": "fpsc-general-knowledge"},
    {"slug": "nts", "name": "NTS Tests (NAT & GAT)",
     "title": "NTS NAT & GAT Pattern — Test Types, Sections & Scores",
     "desc": "National Testing Service tests explained: NAT for undergraduate admissions (90 MCQs by category) and GAT General for MS/MPhil (100 MCQs) — sections, timing and validity.",
     "lede": "NTS is Pakistan's biggest private testing agency: universities use its NAT for admissions and its GAT for graduate programmes, and employers use NTS papers for recruitment screening. The two flagship tests have different jobs — do not prepare for one with the other's pattern.",
     "facts": [("NAT (National Aptitude Test)", "For admission to NTS-associated universities at undergraduate level; 90 MCQs in a category matched to your intermediate subject group"),
               ("GAT General", "For MS/MPhil admissions and HEC scholarships; 100 MCQs across verbal reasoning, quantitative reasoning and analytical reasoning"),
               ("Score validity", "NAT scores are typically valid for one year and GAT General scores for two years — confirm the current rule on the NTS site before relying on an old score"),
               ("Recruitment tests", "NTS also builds employer-specific papers; each job advertisement carries its own content weightage")],
     "syllabus": ["GAT General sections: verbal reasoning, quantitative reasoning, analytical reasoning",
                  "NAT categories follow your class-12 subject group (pre-medical, pre-engineering, computer science, commerce, arts)"],
     "mock": "nts-gat-general"},
    {"slug": "armed-forces", "name": "Armed Forces Initial Tests",
     "title": "Armed Forces Initial Tests — Intelligence + Academic Pattern",
     "desc": "How Pakistan's armed forces initial tests work: verbal and non-verbal intelligence tests plus academic papers at selection centres, then medical, interview and ISSB for commissioned courses.",
     "lede": "Every commissioned route — PMA Long Course, PAF GDP, PN Cadet — starts with the same filter: a computer-based initial test of intelligence and academics at a selection centre. It is a speed test above all: the intelligence sections reward fast pattern-spotting, which is exactly what the timed mock below trains.",
     "facts": [("Stages", "Online registration → initial test at an Army/Pak Navy/PAF selection centre → initial medical → interview → ISSB (for commissioned courses) → final medical and merit list"),
               ("Initial test content", "Verbal intelligence, non-verbal intelligence (shapes and patterns) and an academic section from Matric/Inter English, mathematics, physics and general knowledge"),
               ("Registration", "Army: joinpakarmy.gov.pk · Navy: joinpaknavy.gov.pk · PAF: joinpaf.gov.pk — courses are announced in cycles each year"),
               ("Format", "Computer-based at the selection centre; intelligence sections are tightly timed per question")],
     "syllabus": ["Verbal intelligence: series, analogies, odd-one-out, coding",
                  "Non-verbal intelligence: figure patterns, rotations, embedded shapes",
                  "Academics: Matric/Inter level English, maths, physics and Pakistan/general knowledge"],
     "mock": "army-initial-test"},
    {"slug": "bank-jobs", "name": "Bank Jobs Tests",
     "title": "Bank Job Tests in Pakistan — SBP, NBP & IBP Test Pattern",
     "desc": "How bank recruitment tests work in Pakistan: written tests run by IBP and testing agencies for SBP, NBP and commercial banks — English, quantitative, GK and IQ sections.",
     "lede": "State Bank, National Bank and the commercial banks all screen with a written test before any interview. The tests are built from a stable recipe — English, quantitative ability, general knowledge and IQ — usually administered by the Institute of Bankers Pakistan (IBP) or a testing agency named in the advertisement. Bank-test mocks are in preparation.",
     "facts": [("Who tests", "The Institute of Bankers Pakistan (IBP) runs testing for many banking recruitments; some banks name NTS or another agency in the advertisement"),
               ("Flagship scheme", "SBP's officer schemes (such as SBOTS) recruit fresh graduates through a competitive written test and interview"),
               ("Typical sections", "English comprehension and vocabulary, quantitative/mathematics, general knowledge & current affairs, and IQ/analytical reasoning"),
               ("Eligibility", "Usually a bachelor's or master's degree with a minimum division/percentage stated in the advertisement")],
     "syllabus": ["English: comprehension, synonyms/antonyms, sentence correction",
                  "Quantitative: percentages, ratios, averages, basic algebra, data interpretation",
                  "General knowledge with a banking/current-affairs tilt, plus IQ patterns"],
     "mock": None},
    {"slug": "teaching-tests", "name": "Teaching Tests (Educators)",
     "title": "Teaching & Educator Tests — Subject + Pedagogy Pattern",
     "desc": "Educator and teacher recruitment tests in Pakistan: subject knowledge plus pedagogy and general sections, run by provincial departments through NTS and other testing bodies.",
     "lede": "When provinces hire teachers in bulk — educators, ESTs, SSTs — a screening test does the first sorting. The recipe is stable: deep subject questions at the level you will teach, a pedagogy block, and a general block. Teaching-test mocks are in preparation; the pattern map below is the starting point.",
     "facts": [("Who tests", "Provincial education departments, usually through a testing agency named in the advertisement (NTS has run many educator recruitments; Sindh has used IBA Sukkur testing)"),
               ("Typical split", "The largest share is your teaching subject at the prescribed level, followed by pedagogy (teaching methods, classroom management, assessment) and a general block (English, GK, maths/IQ)"),
               ("Posts", "Elementary, secondary and subject-specialist teacher posts, each with its own qualification requirement stated in the advertisement")],
     "syllabus": ["Subject content at the level of the post applied for",
                  "Pedagogy: lesson planning, learning theories, classroom assessment",
                  "General: English, Pakistan studies, basic mathematics and IQ"],
     "mock": None},
    {"slug": "usat", "name": "USAT",
     "title": "USAT Pattern & Syllabus — HEC Test, MCQs + Essays, Free Mock",
     "desc": "HEC's Undergraduate Studies Admission Test (USAT), run by the Education Testing Council: 100 marks — 75 MCQs in Part I plus two written essays in Part II — across six categories, with a 50/100 qualifying score, plus free USAT-E mocks.",
     "lede": "USAT is HEC's standardised admission test for undergraduate programmes, run by the Education Testing Council (ETC) for students with 12 years of education — and it is also the test HEC undergraduate scholarship applicants must qualify in at 50 out of 100. Unusually, it is not all multiple choice: Part II is two written essays worth a quarter of the marks, so our mocks train Part I honestly and say so.",
     "facts": [("Conducted by", "Education Testing Council (ETC), Higher Education Commission (HEC), Pakistan — registration at etc.hec.gov.pk"),
               ("Who it is for", "Students with 12 years of education (HSSC or equivalent) seeking undergraduate admission, and applicants for HEC undergraduate scholarships"),
               ("Total marks", "100 — Part I: 75 MCQs (75 marks); Part II: two written essays (25 marks)"),
               ("Pattern", "Part I (100 minutes): Verbal Reasoning 20 · Quantitative Reasoning 25 · Subject 30 by category. Part II (40 minutes): one argument-based essay (15 marks, 1 of 3 topics) and one narrative-based essay (10 marks, 1 of 3), in English or Urdu"),
               ("Categories (6)", "USAT-E Pre-Engineering (Physics 10 · Chemistry 10 · Mathematics 10) · USAT-M Pre-Medical (Physics 8 · Chemistry 8 · Biology 14) · USAT-CS Computer Science (Physics 8 · Computer Science 14 · Mathematics 8) · USAT-A Arts & Humanities (Islamiat/Ethics 10 · Pakistan Studies 10 · General Knowledge 10) · USAT-GS General Science (Mathematics 10 · Statistics 10 · Economics 10) · USAT-COM Commerce (Accounting 10 · Commerce 10 · Economics 10)"),
               ("Qualifying marks", "50 out of 100 (published on HEC scholarship pages; qualifying does not itself guarantee admission — universities apply their own merit criteria)"),
               ("Negative marking", "HEC publishes no negative-marking rule for USAT; our mocks apply none"),
               ("Official sample papers", "ETC publishes one free sample paper per category at hec.gov.pk (Services → ETC → HAT Sample Papers) — a shortened style sample (23 MCQs + the two essay prompts + key), not a full paper. HEC/ETC publishes no past-paper archive; our pattern set is original questions in the sample's style, not recalled questions")],
     "syllabus": ["Verbal Reasoning: analogy, synonym/antonym, sentence completion, reading comprehension",
                  "Quantitative Reasoning: arithmetic, algebra & functions, geometry, equations, statistics, scenario-based / mental mathematics",
                  "Subject MCQs at intermediate (HSSC) level for the candidate's category — USAT-E: Physics, Chemistry, Mathematics",
                  "Part II essays (written, not MCQ): one argument-based and one narrative-based essay, in English or Urdu"],
     "mocks": ["usat-engineering-mock", "usat-past-paper-pattern", "usat-medical-mock", "usat-medical-pattern", "usat-cs-mock"],
     "downloads": ["usat-model-paper-e", "usat-model-paper-m", "usat-model-paper-cs", "study-plan-template"],
     "official": [("ETC sample papers — one free official sample per USAT category (HEC)",
                   "https://www.hec.gov.pk/english/services/students/etc/Pages/HAT-Sample-Papers.aspx",
                   "HEC's own page listing the official sample paper for every USAT and HAT category — shortened style samples (23 MCQs + essay prompts + key), not full papers."),
                  ("Official USAT-E sample paper (PDF, HEC)",
                   "https://www.hec.gov.pk/english/services/students/etc/Documents/SAMPLE%20PAPER-USAT-PRE-ENGINEERING.pdf",
                   "ETC's free Pre-Engineering sample, on HEC's site — the style model for our USAT-E pattern set."),
                  ("Official USAT-M sample paper (PDF, HEC)",
                   "https://www.hec.gov.pk/english/services/students/etc/Documents/SAMPLE%20PAPER-USAT-PRE-MEDICAL.pdf",
                   "ETC's free Pre-Medical sample, on HEC's site."),
                  ("Official USAT-A sample paper (PDF, HEC)",
                   "https://www.hec.gov.pk/english/services/students/etc/Documents/SAMPLE%20PAPER-USAT-ARTS%20%26%20HUMANITIES.pdf",
                   "ETC's free Arts & Humanities sample, on HEC's site."),
                  ("USAT content weightages (PDF, HEC)",
                   "https://www.hec.gov.pk/english/services/students/etc/PublishingImages/Content%20Weightages%20for%20%28USAT%29.pdf",
                   "The official document behind every number on this page — the six categories and their exact section splits."),
                  ("ETC registration portal",
                   "https://etc.hec.gov.pk",
                   "Where USAT registration, the test calendar and your 1Bill fee invoice actually live — the fee is set per sitting there; HEC publishes no standing fee, so we print none.")],
     "roadmap": [("Diagnose on your category", "Sit the mock for YOUR category first — the subject block is a third of Part I and differs completely between categories. Your topic report names the weak block."),
                 ("Win the common core", "Verbal (20) + Quantitative (25) are 45 of the 75 MCQ marks in every category. Drill analogy, sentence completion and scenario-based maths daily — they are the most trainable marks on the paper."),
                 ("Drill your subject block", "30 MCQs at HSSC level in your stream's subjects. Revise from your intermediate textbooks chapter by chapter, then re-sit the mock until the subject topics stop appearing in your weak list."),
                 ("Write the essays — 25 marks", "Part II cannot be auto-marked, so no mock here trains it. Practise one argument essay and one narrative essay a week using the prompts in ETC's official samples, in English or Urdu, inside 40 minutes."),
                 ("Final week", "One full timed Part I sitting every other day, essays on the off days, and the official sample paper read once more the night before.")],
     "types": [
        {"slug": "e", "name": "USAT-E — Pre-Engineering",
         "desc": "For HSSC Pre-Engineering students: Physics, Chemistry and Mathematics share the 30-question subject block equally.",
         "lede": "USAT-E is the engineering stream of HEC's admission test. Its subject block splits evenly — Physics 10, Chemistry 10, Mathematics 10 — on top of the verbal and quantitative core every USAT candidate sits.",
         "pattern": "Part I (75 MCQs, 100 min): Verbal 20 · Quantitative 25 · Physics 10 · Chemistry 10 · Mathematics 10 — plus Part II written essays (25 marks)",
         "mocks": ["usat-engineering-mock", "usat-past-paper-pattern"],
         "downloads": ["usat-model-paper-e", "study-plan-template"],
         "official": [("Official USAT-E sample paper (PDF, HEC)",
                       "https://www.hec.gov.pk/english/services/students/etc/Documents/SAMPLE%20PAPER-USAT-PRE-ENGINEERING.pdf",
                       "ETC's free Pre-Engineering sample — 23 MCQs in the real style, the two essay prompts, and the answer key.")]},
        {"slug": "m", "name": "USAT-M — Pre-Medical",
         "desc": "For HSSC Pre-Medical students: Biology carries 14 of the 30 subject questions — nearly half the block.",
         "lede": "USAT-M is the medical stream. Biology is weighted almost double the other subjects (14 of 30), so a pre-medical student's revision should be biology-first — the mock below is built in exactly those proportions.",
         "pattern": "Part I (75 MCQs, 100 min): Verbal 20 · Quantitative 25 · Physics 8 · Chemistry 8 · Biology 14 — plus Part II written essays (25 marks)",
         "mocks": ["usat-medical-mock", "usat-medical-pattern"],
         "downloads": ["usat-model-paper-m", "study-plan-template"],
         "official": [("Official USAT-M sample paper (PDF, HEC)",
                       "https://www.hec.gov.pk/english/services/students/etc/Documents/SAMPLE%20PAPER-USAT-PRE-MEDICAL.pdf",
                       "ETC's free Pre-Medical sample — 23 MCQs in the real style, the two essay prompts, and the answer key.")]},
        {"slug": "cs", "name": "USAT-CS — Computer Science",
         "desc": "For HSSC Computer Science students: Computer Science itself carries 14 of the 30 subject questions.",
         "lede": "USAT-CS serves ICS students. Computer Science is the heavyweight subject (14 of 30) with Physics and Mathematics at 8 each — and its questions include real code-tracing, which is why every code item in our mock was compiled and run before it shipped.",
         "pattern": "Part I (75 MCQs, 100 min): Verbal 20 · Quantitative 25 · Physics 8 · Computer Science 14 · Mathematics 8 — plus Part II written essays (25 marks)",
         "mocks": ["usat-cs-mock"],
         "downloads": ["usat-model-paper-cs", "study-plan-template"]},
        {"slug": "a", "name": "USAT-A — Arts & Humanities",
         "desc": "For HSSC Arts & Humanities students: Islamiat/Ethics, Pakistan Studies and General Knowledge, 10 each.",
         "lede": "USAT-A is the humanities stream — note the official code is USAT-A (there is no 'USAT-AH'). Its subject block is Islamiat/Ethics, Pakistan Studies and General Knowledge in equal thirds. A timed mock for this category is in preparation; the official sample and the preparation material below are live now.",
         "pattern": "Part I (75 MCQs, 100 min): Verbal 20 · Quantitative 25 · Islamiat/Ethics 10 · Pakistan Studies 10 · General Knowledge 10 — plus Part II written essays (25 marks)",
         "mocks": [],
         "downloads": ["study-plan-template"],
         "official": [("Official USAT-A sample paper (PDF, HEC)",
                       "https://www.hec.gov.pk/english/services/students/etc/Documents/SAMPLE%20PAPER-USAT-ARTS%20%26%20HUMANITIES.pdf",
                       "ETC's free Arts & Humanities sample — 23 MCQs in the real style, the two essay prompts, and the answer key.")],
         "note": "<strong>Honest state:</strong> the USAT-A mock is being written and independently key-checked. Until it ships, prepare with ETC's official sample above and the common-core sets on the USAT hub — Verbal and Quantitative are identical across all six categories."},
        {"slug": "gs", "name": "USAT-GS — General Science",
         "desc": "For HSSC General Science students: Mathematics, Statistics and Economics, 10 questions each.",
         "lede": "USAT-GS serves the General Science group — the only USAT category whose subject block is entirely numerical: Mathematics, Statistics and Economics in equal thirds. Its mock is in preparation; the official sample route and study material below are live now.",
         "pattern": "Part I (75 MCQs, 100 min): Verbal 20 · Quantitative 25 · Mathematics 10 · Statistics 10 · Economics 10 — plus Part II written essays (25 marks)",
         "mocks": [],
         "downloads": ["study-plan-template"],
         "official": [("ETC sample papers page (HEC)",
                       "https://www.hec.gov.pk/english/services/students/etc/Pages/HAT-Sample-Papers.aspx",
                       "HEC's page lists the official USAT-GS sample paper alongside the other five categories.")],
         "note": "<strong>Honest state:</strong> the USAT-GS mock is in preparation. The quantitative core (45 of 75 marks) is shared with every category — the USAT-E and USAT-M mocks on the hub train exactly that core today."},
        {"slug": "com", "name": "USAT-COM — Commerce",
         "desc": "For HSSC Commerce students: Accounting, Commerce and Economics, 10 questions each.",
         "lede": "USAT-COM is the commerce stream — Accounting, Commerce and Economics share the subject block equally. Its mock is in preparation; the official sample route and study material below are live now.",
         "pattern": "Part I (75 MCQs, 100 min): Verbal 20 · Quantitative 25 · Accounting 10 · Commerce 10 · Economics 10 — plus Part II written essays (25 marks)",
         "mocks": [],
         "downloads": ["study-plan-template"],
         "official": [("ETC sample papers page (HEC)",
                       "https://www.hec.gov.pk/english/services/students/etc/Pages/HAT-Sample-Papers.aspx",
                       "HEC's page lists the official USAT-COM sample paper alongside the other five categories.")],
         "note": "<strong>Honest state:</strong> the USAT-COM mock is in preparation. The verbal + quantitative core (45 of 75 marks) is identical across categories — train it today with the live USAT mocks on the hub."}]},
    {"slug": "hat", "name": "HAT",
     "title": "HAT Pattern — HEC Aptitude Test, 100 MCQs & Free Mock",
     "desc": "HEC's Higher Education Aptitude Test (HAT) by ETC: 100 MCQs in 120 minutes for MS/MPhil/PhD admission and HEC scholarships — all five category weights, qualifying 50/100, validity 2 years, plus a free HAT-I mock and sample-style practice.",
     "lede": "HAT is the gate HEC puts in front of graduate study: MS/MPhil and PhD admissions and HEC's own postgraduate scholarships all screen through it. One paper, 100 MCQs, three reasoning sections — but the section weights change with your field, so the first preparation step is knowing your category's split. The HAT-I mock below (Engineering & IT) runs at that category's real 30/30/40 weights.",
     "facts": [("Conducted by", "Education Testing Council (ETC), Higher Education Commission (HEC), Pakistan"),
               ("Who it is for", "Graduates with 16 years of education seeking MS/MPhil/PhD admission and HEC postgraduate scholarships"),
               ("Pattern", "100 MCQs · 100 marks · 120 minutes — all multiple choice, in three sections: English / Verbal Reasoning, Analytical Reasoning, Quantitative Reasoning"),
               ("Category weights (Verbal / Analytical / Quantitative)", "HAT-I Engineering & IT 30/30/40 · HAT-II Management Sciences 30/40/30 · HAT-III Arts & Social Sciences 40/35/25 · HAT-IV Agriculture, Biological & Medical Sciences 40/30/30 · HAT-General 40/30/30"),
               ("Qualifying marks", "50 out of 100"),
               ("Validity", "2 years"),
               ("Negative marking", "HEC publishes no deduction rule for HAT; our mocks apply none and say so"),
               ("Official sample papers", "ETC publishes free official HAT sample papers at hec.gov.pk (Services → ETC → HAT Sample Papers) — a flat 10/10/10 style sampler that does not follow category weights. Our pattern set mirrors that sample's style; every question is original"),
               ("Announced change", "HEC has announced that from Fall 2027, MS/MPhil admission will use HAT-General and PhD admission a new HAAT-Subject test. Current sittings still use the five-category HAT above")],
     "syllabus": ["English / Verbal Reasoning: vocabulary, grammar, sentence completion, reading comprehension",
                  "Analytical Reasoning: logic sets and arrangement puzzles, assumptions, conclusions, cause and effect",
                  "Quantitative Reasoning: arithmetic, algebra, percentages, ratios, data interpretation, basic statistics and probability"],
     "mocks": ["hat-i-mock", "hat-past-paper-pattern", "hat-ii-mock"],
     "downloads": ["hat-model-paper-ii", "study-plan-template"],
     "official": [("ETC sample papers — the official HAT samples (HEC)",
                   "https://www.hec.gov.pk/english/services/students/etc/Pages/HAT-Sample-Papers.aspx",
                   "HEC's own page listing the free HAT sample papers (MS/MPhil fields + Overseas Scholarship) — flat 10/10/10 style samplers that do not follow category weights."),
                  ("Official HAT General sample paper (PDF, HEC)",
                   "https://www.hec.gov.pk/english/services/students/etc/Documents/SAMPLE%20PAPER-HAT-GENERAL%20(MS).pdf",
                   "ETC's free general HAT sample, on HEC's site — the style model for our pattern set."),
                  ("Official HAT Engineering sample paper (PDF, HEC)",
                   "https://www.hec.gov.pk/english/services/students/etc/Documents/SAMPLE%20PAPER-HAT-ENGINEERING-%28MS%29.pdf",
                   "ETC's free engineering HAT sample, on HEC's site."),
                  ("HAT content weightages (PDF, HEC)",
                   "https://www.hec.gov.pk/english/services/students/etc/Documents/Approved%20Content%20Weightages%20for%20HEC%20HAT%20Regular%20Streams..pdf",
                   "The official document behind the category weights on this page — who sits which category, and each section's exact share."),
                  ("ETC registration portal",
                   "https://etc.hec.gov.pk",
                   "HAT registration and the current sitting's fee live here — the fee is set per sitting on the portal, so we print no standing figure.")],
     "roadmap": [("Find your category first", "Your degree field fixes your category and its weights — HAT-II candidates face 40% analytical reasoning, HAT-III candidates 40% verbal. Preparing at the wrong weights is the most common HAT mistake."),
                 ("Diagnose at your weights", "Sit the mock for your category (or the pattern set for the style) and read the topic report: HAT is three skills, and the report shows which one is leaking marks."),
                 ("Train analytical like a sport", "Logic sets, seating arrangements, assumptions and conclusions improve fastest with daily timed practice — 20 minutes a day beats a weekend binge."),
                 ("Build verbal range", "HAT verbal rewards vocabulary depth and precise reading. Learn words in sentences, and practise comprehension under a clock, not above one."),
                 ("Full sittings at the real pace", "100 questions in 120 minutes is 72 seconds each. Two full timed sittings a week in the final month, reviewed question by question.")],
     "types": [
        {"slug": "i", "name": "HAT-I — Engineering & Technology",
         "desc": "For Engineering & Technology, Computer Science, Mathematics, Statistics and Physics graduates — quantitative reasoning carries 40%.",
         "lede": "HAT-I is the quantitative-heavy category: 40 of its 100 questions are quantitative reasoning, the largest single-section weight in the HAT family. The mock below runs at exactly those weights.",
         "pattern": "100 MCQs · 120 minutes — Verbal 30 · Analytical 30 · Quantitative 40",
         "mocks": ["hat-i-mock", "hat-past-paper-pattern"],
         "downloads": ["study-plan-template"],
         "official": [("Official HAT Engineering sample paper (PDF, HEC)",
                       "https://www.hec.gov.pk/english/services/students/etc/Documents/SAMPLE%20PAPER-HAT-ENGINEERING-%28MS%29.pdf",
                       "ETC's free engineering-field HAT sample — a 10/10/10 style sampler (the real HAT-I weights are 30/30/40).")]},
        {"slug": "ii", "name": "HAT-II — Management Sciences & Business Education",
         "desc": "For Management Sciences and Business Education graduates — analytical reasoning carries 40%, the heaviest reasoning load of any category.",
         "lede": "HAT-II flips the HAT-I emphasis: analytical reasoning is the 40% section. Logic sets and arrangement puzzles decide this category, and the mock below is weighted to prove it.",
         "pattern": "100 MCQs · 120 minutes — Verbal 30 · Analytical 40 · Quantitative 30",
         "mocks": ["hat-ii-mock"],
         "downloads": ["hat-model-paper-ii", "study-plan-template"]},
        {"slug": "iii", "name": "HAT-III — Arts, Humanities & Social Sciences",
         "desc": "For Arts & Humanities, Social Sciences, Psychology and Law graduates — verbal reasoning carries 40%, quantitative drops to 25%.",
         "lede": "HAT-III is the verbal-heavy category: 40% English/verbal and the lightest quantitative section (25%) in the family. Its mock is in preparation; the pattern, official samples and roadmap here are live now.",
         "pattern": "100 MCQs · 120 minutes — Verbal 40 · Analytical 35 · Quantitative 25",
         "mocks": [],
         "downloads": ["study-plan-template"],
         "note": "<strong>Honest state:</strong> the HAT-III mock is in preparation. Verbal and analytical technique transfers across categories — the HAT-I and HAT-II mocks on the hub train the same three skills at neighbouring weights today."},
        {"slug": "iv", "name": "HAT-IV — Agriculture, Biological & Medical Sciences",
         "desc": "For Agriculture & Veterinary, Biological & Medical and Physical Sciences graduates — a balanced 40/30/30 paper led by verbal.",
         "lede": "HAT-IV serves the agriculture, veterinary, biological, medical and physical-science fields at 40/30/30. Its mock is in preparation; everything else on this page is live.",
         "pattern": "100 MCQs · 120 minutes — Verbal 40 · Analytical 30 · Quantitative 30",
         "mocks": [],
         "downloads": ["study-plan-template"],
         "note": "<strong>Honest state:</strong> the HAT-IV mock is in preparation. The three skills are the same as every HAT category — train them today with the live HAT mocks on the hub."},
        {"slug": "general", "name": "HAT-General — Religious Studies",
         "desc": "For Religious Studies graduates — and, from Fall 2027, the announced route for all MS/MPhil admissions.",
         "lede": "HAT-General is the Religious Studies category at 40/30/30 — and the category HEC has announced will serve all MS/MPhil admissions from Fall 2027, which makes its pattern worth knowing beyond its own field. Its mock is in preparation.",
         "pattern": "100 MCQs · 120 minutes — Verbal 40 · Analytical 30 · Quantitative 30",
         "mocks": [],
         "downloads": ["study-plan-template"],
         "official": [("Official HAT General sample paper (PDF, HEC)",
                       "https://www.hec.gov.pk/english/services/students/etc/Documents/SAMPLE%20PAPER-HAT-GENERAL%20(MS).pdf",
                       "ETC's free general sample — a 10/10/10 style sampler (the real category weights are 40/30/30).")],
         "note": "<strong>Honest state:</strong> the HAT-General mock is in preparation. The official sample above shows the question style; our hub mocks train the same skills at the same 40/30/30 weights (HAT-IV) today."}]},
    {"slug": "net", "name": "NET (NUST Entry Test)",
     "title": "NET Pattern — NUST Entry Test, 200 MCQs & Free Mocks",
     "desc": "The NUST Entry Test (NET-Engineering): 200 MCQs in 180 minutes — Mathematics 50%, Physics 30%, English 20%, no negative marking — the same paper for Engineering and BS Computer Science, plus free pattern-true mocks.",
     "lede": "NET is NUST's own admission test, held in four series a year, and your best score counts. One paper serves every Engineering programme AND Computing — there is no separate computer-science paper — and its weights are lopsided: half the paper is mathematics. The mocks below are built in exactly those weights, at practice length.",
     "facts": [("Conducted by", "National University of Sciences & Technology (NUST), Islamabad — conducted by NUST itself"),
               ("Who it is for", "Applicants to NUST undergraduate programmes. The NET-Engineering paper serves all Engineering & Technology and Computing & IT admissions, including BS Computer Science, BS Software Engineering, BS AI and BS Data Science"),
               ("Paper pattern", "200 MCQs · 200 marks · 180 minutes. NET-Engineering weights: Mathematics 50% (100 questions) · Physics 30% (60) · English 20% (40). Syllabus = SSC + HSSC (Matric/FSc) textbooks; English follows the SAT pattern"),
               ("Negative marking", "None — confirmed in NUST's official undergraduate brochure and FAQ"),
               ("Merit formula", "NET 75% + HSSC 15% + SSC 10%; your best score across attempts counts"),
               ("Sessions", "Four series per admission cycle (Series-1 to Series-4); one attempt per discipline per series, repeat attempts allowed. Computer-based (CBNET) at Islamabad & Quetta; paper-based (PBNET) at Karachi & Gilgit"),
               ("Five separate papers", "NET is not one paper: NUST runs five — Engineering, Applied Sciences, Business Studies & Social Sciences, Architecture, and Natural Sciences — each with its own section weights (see the type pages below). You sit the one paper matching your background and programme"),
               ("Official sample", "NUST's free official CBNET demo (ugadmissions.nust.edu.pk/demo) shows the interface and question style — it is a demo, not a full paper. NUST publishes no past papers")],
     "syllabus": ["Mathematics (FSc): algebra, functions, trigonometry, calculus (limits, derivatives, integrals), matrices, vectors, conic sections, sequences & series",
                  "Physics (FSc): mechanics, waves & oscillations, electricity & magnetism, thermodynamics, modern physics",
                  "English (SAT pattern): vocabulary in context, sentence correction, reading comprehension"],
     "mocks": ["net-engineering-mock", "net-past-paper-pattern", "net-applied-mock", "net-business-mock"],
     "downloads": ["net-model-paper", "net-model-paper-applied", "net-model-paper-business", "formula-sheet-net-fast", "study-plan-template"],
     "official": [("NET subjects & weightings — NUST's official page",
                   "https://nust.edu.pk/admissions/undergraduates/subjects-included-in-net-with-weightings/",
                   "The page behind every weight on this hub: the five NET papers, who sits each, and each section's share."),
                  ("Official CBNET demo — NUST",
                   "https://ugadmissions.nust.edu.pk/demo/index.htm",
                   "NUST's free interface demo — the real test's look and question style. NUST publishes no past papers and no other preparation material.")],
     "roadmap": [("Maths is half the battle (Engineering & Natural Sciences)", "On the Engineering paper, mathematics alone is 100 of 200 marks. FSc maths — algebra, trigonometry, calculus — deserves half your study time, not a third."),
                 ("Use the series system", "NET runs four series a year and your BEST score counts. Sit an early series as a full-dress rehearsal, then target the later series with your weak topics fixed."),
                 ("English follows the SAT pattern", "NUST states NET English follows the SAT pattern — vocabulary in context and sentence correction. Our SAT Reading & Writing mock is legitimate extra training for it."),
                 ("Attempt everything", "There is no negative marking. A blank answer is a guaranteed zero; an educated guess is not. Budget your last five minutes to filling every bubble."),
                 ("Rehearse on the official demo", "Run NUST's free CBNET demo once so the interface is familiar before your computer-based sitting.")],
     "types": [
        {"slug": "engineering", "name": "NET-Engineering",
         "desc": "The flagship paper — for every Engineering programme AND Computing (BS CS, SE, AI, DS). Mathematics 50%, Physics 30%, English 20%.",
         "lede": "One paper serves all NUST Engineering programmes and all Computing programmes — there is no separate computer-science paper. Half of it is mathematics, and it is the NET most candidates sit.",
         "pattern": "200 MCQs · 180 minutes — Mathematics 100 (50%) · Physics 60 (30%) · English 40 (20%) · no negative marking",
         "mocks": ["net-engineering-mock", "net-past-paper-pattern"],
         "downloads": ["net-model-paper", "formula-sheet-net-fast", "study-plan-template"]},
        {"slug": "applied-sciences", "name": "NET-Applied Sciences",
         "desc": "For pre-medical students heading to BS Biotechnology, Environmental Science, Agriculture, Food Science, Bioinformatics, Chemistry and Physics. Biology 50%.",
         "lede": "NET-Applied Sciences is the pre-medical route into NUST's science programmes. Biology is half the paper; chemistry and English split the rest. (The paper's official name is Applied Sciences — 'Applied Biosciences' is a programme name, not the test.)",
         "pattern": "200 MCQs · 180 minutes — Biology 100 (50%) · Chemistry 60 (30%) · English 40 (20%) · no negative marking",
         "mocks": ["net-applied-mock"],
         "downloads": ["net-model-paper-applied", "study-plan-template"]},
        {"slug": "business", "name": "NET-Business Studies & Social Sciences",
         "desc": "Open to HSSC students of any combination — for BBA, Public Administration, Mass Communication, Economics, Psychology, Accounting & Finance, LLB and more. Half maths, half English.",
         "lede": "The Business Studies & Social Sciences paper is the most open NET: any HSSC combination qualifies, and the paper is just two sections — quantitative mathematics and English, 100 questions each.",
         "pattern": "200 MCQs · 180 minutes — Quantitative Mathematics 100 (50%) · English 100 (50%) · no negative marking",
         "mocks": ["net-business-mock"],
         "downloads": ["net-model-paper-business", "study-plan-template"]},
        {"slug": "architecture", "name": "NET-Architecture",
         "desc": "For B Architecture and B Industrial Design applicants with HSSC Mathematics and Physics — half the paper is Design Aptitude.",
         "lede": "NET-Architecture is half design aptitude — drawing, visualisation and design judgement — which a multiple-choice engine cannot honestly reproduce. We publish the pattern and the route to NUST's official design-aptitude guidance rather than a fake mock.",
         "pattern": "200 MCQs · 180 minutes — Design Aptitude 100 (50%) · Mathematics 60 (30%) · English 40 (20%) · no negative marking",
         "mocks": [],
         "downloads": ["formula-sheet-net-fast", "study-plan-template"],
         "official": [("NET subjects & weightings — NUST's official page",
                       "https://nust.edu.pk/admissions/undergraduates/subjects-included-in-net-with-weightings/",
                       "NUST links the official Design Aptitude guidelines (via its School of Art, Design & Architecture) from this page — follow them there; we do not reproduce them.")],
         "note": "<strong>Honest state:</strong> no NET-Architecture mock — the paper's biggest section is a drawing/design assessment that an MCQ engine would only fake. The Mathematics and English thirds can be trained with the NET-Engineering mock on the hub."},
        {"slug": "natural-sciences", "name": "NET-Natural Sciences",
         "desc": "For BS Mathematics, Physics and Chemistry applicants whose HSSC background is outside the standard streams. Half mathematics, half English.",
         "lede": "NET-Natural Sciences exists for a narrow group: candidates for BS Mathematics, Physics or Chemistry whose intermediate background is not one of NUST's standard streams. Its paper is mathematics and English in equal halves.",
         "pattern": "200 MCQs · 180 minutes — Mathematics 100 (50%) · English 100 (50%) · no negative marking",
         "mocks": [],
         "downloads": ["formula-sheet-net-fast", "study-plan-template"],
         "note": "<strong>Honest state:</strong> the Natural Sciences mock is in preparation. Its two sections mirror the Business paper's — train quantitative mathematics and English with the NET Business mock on the hub today."}]},
    {"slug": "fast", "name": "FAST-NUCES Admission Test",
     "title": "FAST-NUCES Test Pattern — 70% Maths, Sections & Free Mocks",
     "desc": "The FAST-NUCES (National University of Computer and Emerging Sciences) admission test for Computing: Advanced Mathematics 50%, Basic Mathematics 20%, Analytical Skills & IQ 20%, English 10% — plus free original mocks in the official weights.",
     "lede": "FAST-NUCES built its name on computing, and its admission test is a mathematics test in disguise: 70% of the Computing paper is maths, there is no physics or chemistry section, and calculators are banned — speed with a pen is the skill being measured. The mocks below follow the official section weights exactly.",
     "facts": [("Conducted by", "National University of Computer and Emerging Sciences (FAST-NUCES / FAST-NU), Pakistan"),
               ("Who it is for", "Applicants to FAST-NUCES undergraduate programmes. The banks here serve Computing: BS Computer Science, BS Software Engineering, BS Artificial Intelligence, BS Data Science, BS Cyber Security (the same official weight pattern also serves FAST Engineering)"),
               ("Official pattern (weights)", "Advanced Mathematics 50% · Basic Mathematics 20% · Analytical Skills & IQ 20% · English 10% — 70% mathematics, no Physics/Chemistry section. Business programmes (BBA etc.) use a different split with an essay component"),
               ("Negative marking", "Yes — the real test deducts marks for wrong answers, but FAST does not publish the amount. Our mocks therefore do not deduct, and say so: treat a mock score as an upper bound"),
               ("Calculators", "Not allowed in the real test"),
               ("Total questions & duration", "Not published by FAST. Prep sites commonly report about 120 MCQs in about 120 minutes — reported, not official"),
               ("Official sample paper", "None published by FAST, and FAST publishes no past papers. Our pattern set is an original reconstruction of the reported past-paper pattern in the official weights — not a leaked paper")],
     "syllabus": ["Advanced Mathematics (FSc): functions, limits, derivatives, integrals, matrices & determinants, trigonometry, conic sections, complex numbers",
                  "Basic Mathematics (Matric): percentages, ratios, averages, basic algebra, geometry",
                  "Analytical Skills & IQ: number/letter series, logical reasoning, ordering and seating puzzles",
                  "English: vocabulary, grammar correction, sentence completion"],
     "mocks": ["fast-nuces-mock", "fast-past-paper-pattern"]},
    {"slug": "sat", "name": "SAT (Digital)",
     "country": "United States",
     "title": "Digital SAT Pattern — Sections, Timing, Scoring & Free Mocks",
     "desc": "The digital SAT on the College Board blueprint: Reading & Writing (54 questions, 64 minutes) and Math (44 questions, 70 minutes), scored 400–1600, no negative marking — plus free full-length original section mocks and the official free practice sources.",
     "lede": "The SAT is the world's most-taken university admission test, run by the College Board and sat by students everywhere for US admissions. Since 2023 it is fully digital and adaptive: each section has two modules, and the second module's difficulty depends on how you did in the first. Both sections are here at full official length — with one honesty note: a static mock cannot adapt or produce the official 200–800 section scores, and ours says so rather than inventing a conversion.",
     "facts": [("Conducted by", "College Board (United States) — taken worldwide for admission to US universities and many others"),
               ("Format", "Digital and multistage-adaptive: two sections, each in two separately timed modules, with a 10-minute break between sections. Total 98 administered questions (90 scored + 8 unscored pretest), 134 minutes"),
               ("Reading & Writing", "54 questions · 64 minutes (2 modules × 27 questions / 32 minutes). One discrete question per short passage (25–150 words). Domains: Craft and Structure ≈28% · Information and Ideas ≈26% · Standard English Conventions ≈26% · Expression of Ideas ≈20%"),
               ("Math", "44 questions · 70 minutes (2 modules × 22 questions / 35 minutes). Domains: Algebra ≈35% · Advanced Math ≈35% · Problem-Solving & Data Analysis ≈15% · Geometry & Trigonometry ≈15%. About a quarter of real Math questions are student-produced responses (type the answer); the rest are multiple choice"),
               ("Calculator", "Allowed on all Math questions — a built-in Desmos calculator in the testing app, or your own approved handheld. A formula reference sheet is on screen throughout Math"),
               ("Scoring", "Each section 200–800; total 400–1600, from College Board's adaptive equating. No negative marking — a wrong answer scores the same as a blank, so answer everything"),
               ("Our mocks, honestly", "Full-length static sections on the official blueprint. The real test adapts Module 2 to your Module 1 performance; this set mixes difficulties throughout, is multiple choice everywhere, and reports a raw score — which cannot be converted to the official scaled score"),
               ("Official free practice (the real thing)", "College Board's Bluebook app carries free full-length adaptive practice tests; its official Student Question Bank holds thousands of real questions; Khan Academy hosts the official SAT preparation course. All free — start there for official material, and use Test Arena for explained, topic-reported practice"),
               ("Trademark", "SAT is a trademark of the College Board, which does not endorse Test Arena. Every question here is original to Test Arena — College Board does not license its questions for reproduction")],
     "syllabus": ["Reading & Writing: words in context, text structure & purpose, cross-text connections, central ideas & details, command of evidence (textual and quantitative), inferences, punctuation & grammar conventions, transitions, rhetorical synthesis from notes",
                  "Math: linear equations, inequalities & systems; equivalent expressions, quadratics & polynomials, exponents & radicals; ratios, rates, percent, data analysis & probability; geometry, trigonometry and circle equations"],
     "mocks": ["sat-reading-writing", "sat-math"],
     "downloads": ["sat-model-paper-rw", "sat-model-paper-math", "formula-sheet-sat-act", "study-plan-template"],
     "official": [("Official SAT practice — College Board",
                   "https://satsuite.collegeboard.org/practice",
                   "The College Board's own practice page: the Bluebook app's free full-length adaptive practice tests and the official Student Question Bank. For official material, start here — we link rather than re-host, per the College Board's terms.")],
     "roadmap": [("Take an official baseline", "Sit one free full-length practice test in the College Board's Bluebook app first — it is the only practice that adapts and scores like the real test. Note your two section scores."),
                 ("Drill by domain here", "Use our full-length section mocks for explained practice: every wrong answer names its domain (Craft and Structure, Algebra, …), so your revision list writes itself."),
                 ("Learn the module game", "The real test's Module 2 difficulty depends on Module 1. Accuracy early beats speed early — never rush the first module to save time for the second."),
                 ("Maths: Desmos is a tool, not a crutch", "The built-in calculator solves many algebra items faster by graph than by hand. Practise deciding, per question, which route is quicker."),
                 ("Final fortnight", "Alternate full official sittings (Bluebook) with targeted domain drills here; taper the day before — the SAT rewards a rested brain.")],
     "types": [
        {"slug": "reading-writing", "name": "SAT Reading & Writing",
         "desc": "54 questions in 64 minutes across four domains — one short passage per question, two adaptive modules.",
         "lede": "The Reading & Writing section tests four domains — Craft and Structure, Information and Ideas, Standard English Conventions, Expression of Ideas — one discrete question per short passage. Our mock is the full 54 questions at real timing.",
         "pattern": "54 questions · 64 minutes (2 modules × 27 questions / 32 minutes) · scored 200–800 · no negative marking",
         "mocks": ["sat-reading-writing"],
         "downloads": ["sat-model-paper-rw", "study-plan-template"]},
        {"slug": "math", "name": "SAT Math",
         "desc": "44 questions in 70 minutes — Algebra and Advanced Math dominate; calculator allowed throughout.",
         "lede": "SAT Math is two-thirds algebra: Algebra and Advanced Math are about 35% each, with Problem-Solving & Data Analysis and Geometry & Trigonometry making up the rest. About a quarter of real questions are type-the-answer; our mock is multiple choice throughout and says so.",
         "pattern": "44 questions · 70 minutes (2 modules × 22 / 35 minutes) · calculator allowed · scored 200–800 · no negative marking",
         "mocks": ["sat-math"],
         "downloads": ["sat-model-paper-math", "formula-sheet-sat-act", "study-plan-template"]}]},
    {"slug": "act", "name": "ACT", "country": "United States",
     "title": "ACT Pattern — Sections, Composite Score & Free Practice",
     "desc": "The Enhanced ACT as ACT publishes it: English 50, Math 45, Reading 36 (Composite = their average, 1–36), optional Science excluded from the Composite — plus free original practice sets for all four sections and printable model papers.",
     "lede": "The ACT is America's other great admission test — and since September 2025 it is the Enhanced ACT: shorter, with Science made optional and removed from the Composite score. Most prep material online still describes the old test. This page states the current blueprint from ACT's own publications, and our practice sets follow it — four options per question (Math dropped its fifth), real per-question pacing, and an honest scaled length.",
     "facts": [("Conducted by", "ACT Education Corp. (United States) — act.org; taken at national test dates and, internationally, in computer-based windows"),
               ("Current form", "The Enhanced ACT — in force for all national tests since September 2025. Older guides describe a longer test with a compulsory Science section; that test no longer exists"),
               ("Core sections", "English 50 questions / 35 minutes · Math 45 / 50 · Reading 36 / 40 — the Composite (1–36) is the rounded average of these three sections only"),
               ("Science", "40 questions / 40 minutes — OPTIONAL in the Enhanced ACT and NOT counted in the Composite. It earns its own 1–36 score and feeds a separate STEM score with Math. Take it if your colleges ask for it or your STEM score matters"),
               ("Writing", "One optional essay, 40 minutes, scored 2–12 — an essay cannot be auto-marked, so Test Arena offers the pattern facts and ACT's free resources rather than a fake writing mock"),
               ("Format", "Four answer choices on every question (Math dropped from five to four), linear — not adaptive — on paper or computer. ACT does not deduct for wrong answers: never leave a blank"),
               ("Fees (as published by ACT)", "Core test US$70; adding Science +US$5; adding Writing +US$25. Fee waivers exist for eligible US students. Confirm the current schedule on act.org when you register — fees change"),
               ("Our sets, honestly", "Scaled practice sets — English 40, Math 40, Reading 35, Science 35 — at the real test's per-question pace, with ACT's reporting-category mixes. A static set reports a raw score; converting it to the official 1–36 scale needs ACT's own equating, so we never print an invented scale score")],
     "syllabus": ["English: Production of Writing, Knowledge of Language, Conventions of Standard English — five short passages, usage/mechanics and rhetorical skills",
                  "Math: Number & Quantity, Algebra, Functions, Geometry, Statistics & Probability, plus Integrating Essential Skills (about 80% 'Preparing for Higher Math') — calculator allowed",
                  "Reading: four passages (literary narrative, social science, humanities, natural science) — Key Ideas & Details, Craft & Structure, Integration of Knowledge & Ideas",
                  "Science: data representation, research summaries, conflicting viewpoints — Interpretation of Data, Scientific Investigation, Evaluation of Models"],
     "mocks": ["act-english", "act-math", "act-reading", "act-science"],
     "downloads": ["act-model-paper-english", "act-model-paper-math", "act-model-paper-reading", "act-model-paper-science", "formula-sheet-sat-act", "study-plan-template"],
     "official": [("Free ACT Test Prep — ACT's official page",
                   "https://www.act.org/content/act/en/products-and-services/the-act/test-preparation/free-act-test-prep.html",
                   "Four free official full-length practice tests (interactive and as printable booklets with scoring keys), section practice and the 'Preparing for the ACT Test' booklet. ACT's terms prohibit re-hosting its material — so we link here instead of copying files.")],
     "roadmap": [("Baseline with the real thing", "Sit one of ACT's four free official practice tests first (linked above) — it is full-length and scored on the real 1–36 scale. That score is your map."),
                 ("Decide on Science early", "Science is optional and outside the Composite. Check whether your target colleges want it (or a STEM score) before spending a third of your prep time on it."),
                 ("Drill sections at real pace", "English runs at 42 seconds per question — the fastest section in US admissions. Our sets run at the real per-question pace so the clock in your head is calibrated, not surprised."),
                 ("Math: know your formulas cold", "Unlike the SAT, the ACT provides no formula sheet. The downloadable SAT & ACT facts sheet lists what to memorise."),
                 ("Final fortnight", "Alternate full official sittings with targeted section drills here; practise bubbling/answering at section pace, and rehearse the decision to skip-and-return inside a section.")],
     "types": [
        {"slug": "english", "name": "ACT English",
         "desc": "50 questions in 35 minutes across five passages — usage, punctuation, and rhetorical skill at 42 seconds a question.",
         "lede": "ACT English is the fastest section in American admissions testing: 50 questions, 35 minutes, five passages. It tests Conventions of Standard English, Production of Writing and Knowledge of Language — and it rewards concise, correct choices over elaborate ones.",
         "pattern": "50 questions · 35 minutes · counts toward the Composite (1–36)",
         "mocks": ["act-english"],
         "downloads": ["act-model-paper-english", "study-plan-template"]},
        {"slug": "math", "name": "ACT Math",
         "desc": "45 questions in 50 minutes, four options each, calculator allowed — and no formula sheet provided.",
         "lede": "Enhanced ACT Math is 45 four-option questions in 50 minutes, spanning Number & Quantity through Statistics & Probability. The ACT gives you a calculator and no formulas — what you memorise is part of the test.",
         "pattern": "45 questions · 50 minutes · 4 options per question · counts toward the Composite (1–36)",
         "mocks": ["act-math"],
         "downloads": ["act-model-paper-math", "formula-sheet-sat-act", "study-plan-template"]},
        {"slug": "reading", "name": "ACT Reading",
         "desc": "36 questions in 40 minutes over four passages — literary narrative, social science, humanities, natural science.",
         "lede": "ACT Reading is four passages and 36 questions in 40 minutes — under 9 minutes a passage, questions included. It is a locating-and-inferring sprint: Key Ideas & Details carry the most weight, and every answer must be traceable to a line.",
         "pattern": "36 questions · 40 minutes · 4 passages · counts toward the Composite (1–36)",
         "mocks": ["act-reading"],
         "downloads": ["act-model-paper-reading", "study-plan-template"]},
        {"slug": "science", "name": "ACT Science",
         "desc": "40 questions in 40 minutes — optional in the Enhanced ACT, excluded from the Composite, feeding the STEM score.",
         "lede": "ACT Science tests data literacy, not memorised science: read the table, graph or experiment and answer from what is printed. In the Enhanced ACT it is optional and outside the Composite — sit it when your colleges or your STEM score call for it.",
         "pattern": "40 questions · 40 minutes · OPTIONAL · own 1–36 score + STEM score with Math · not in the Composite",
         "mocks": ["act-science"],
         "downloads": ["act-model-paper-science", "study-plan-template"]}]},
    {"slug": "jee-main", "name": "JEE Main", "country": "India",
     "title": "JEE Main Pattern — 75 Questions, 300 Marks, +4/−1, Free Mock",
     "desc": "India's JEE Main Paper 1 (B.E./B.Tech) as NTA publishes it: 75 questions (60 MCQ + 15 numerical), 300 marks, 3 hours, +4/−1 — plus a free 60-question mock of the full MCQ portion with complete solutions.",
     "lede": "JEE Main is India's gateway to the NITs, IIITs and CFTIs — and the first screen for JEE Advanced and the IITs. NTA runs it twice a year, and the paper is unforgiving: 75 questions in 180 minutes with a mark lost for every wrong answer. Our mock covers the complete MCQ portion (60 of 75 questions) with the real marking; the 15 numerical-value questions need typed answers, so we name that limit instead of faking them.",
     "facts": [("Conducted by", "National Testing Agency (NTA), India — official site jeemain.nta.nic.in"),
               ("Who it is for", "Class 12 students (or recent pass-outs — no age limit) with Physics and Mathematics compulsory, seeking B.E./B.Tech admission"),
               ("Paper 1 pattern", "75 questions · 300 marks · 180 minutes, computer-based. Per subject (Physics, Chemistry, Mathematics): 20 MCQs + 5 numerical-value questions — all compulsory"),
               ("Marking", "+4 for a correct answer, −1 for a wrong answer (the MCQ scheme is not in dispute; our mock applies the same +4/−1 ratio)"),
               ("Sessions", "Two per year — Session 1 in January, Session 2 in April; the better score counts for ranking"),
               ("Our mock, honestly", "The full MCQ portion: 60 questions (20 per subject) with complete worked solutions, at a brisk training pace. The numerical-value section is excluded and labelled — a multiple-choice engine cannot reproduce typed answers"),
               ("Official papers", "NTA publishes final answer keys and recent-session material on the JEE Main site — linked below. Older 'past paper' PDFs on coaching sites are not NTA publications; we never present them as official")],
     "syllabus": ["Physics: mechanics, thermodynamics, optics, electricity & magnetism, modern physics — Class 11–12 NCERT-based syllabus",
                  "Chemistry: physical (mole concept, thermodynamics, electrochemistry, kinetics), organic (GOC, hydrocarbons, named reactions), inorganic (periodic table, coordination compounds, qualitative analysis)",
                  "Mathematics: calculus (limits, integrals, differential equations), algebra (complex numbers, matrices, probability), coordinate geometry, vectors & 3D, trigonometry"],
     "mocks": ["jee-main-mock"],
     "downloads": ["jee-model-paper", "study-plan-template"],
     "official": [("JEE Main — official NTA site",
                   "https://jeemain.nta.nic.in",
                   "Registration, the Information Bulletin, final answer keys and NTA's own downloads — the only official source for JEE Main papers and keys."),
                  ("National Testing Agency",
                   "https://nta.ac.in",
                   "NTA's main site, whose Download section carries question papers and notices across its exams.")],
     "roadmap": [("Master the NCERT base first", "JEE Main is built on the Class 11–12 NCERT syllabus — chemistry especially rewards line-by-line NCERT reading. No shortcut around it exists."),
                 ("Train the MCQ portion under the clock", "Our 60-question mock runs the complete MCQ sections at the real +4/−1 marking. Review every solution — in JEE, the method is the mark."),
                 ("Respect the −1", "With 300 marks and negative marking, blind guessing is a losing strategy over 75 questions. Learn the elimination discipline: two options removed turns a guess positive."),
                 ("Add numerical practice separately", "The 15 numerical-value questions cannot be practised in an MCQ engine — drill them from your textbook problem sets, and use NTA's official material linked above."),
                 ("Use both sessions", "January is your diagnostic, April your peak. Most rank improvements happen between the two sessions — plan revision backwards from both dates.")],
     "types": [
        {"slug": "physics", "name": "JEE Main Physics",
         "desc": "20 MCQs + 5 numerical questions: mechanics, electricity, optics, thermodynamics and modern physics.",
         "lede": "Physics is a third of Paper 1 — 20 MCQs plus 5 numerical-value questions, drawn from the Class 11–12 syllabus with mechanics and electrodynamics carrying the most weight historically. The mock below contains the paper's full physics MCQ section inside the complete 60-question MCQ sitting.",
         "pattern": "25 questions (20 MCQ + 5 numerical) · 100 marks · +4 / −1",
         "mocks": ["jee-main-mock"],
         "downloads": ["jee-model-paper", "study-plan-template"]},
        {"slug": "chemistry", "name": "JEE Main Chemistry",
         "desc": "20 MCQs + 5 numerical questions across physical, organic and inorganic chemistry — the most NCERT-faithful section.",
         "lede": "Chemistry rewards NCERT precision more than any other JEE section — inorganic and organic questions often track textbook lines closely. The mock below carries the full chemistry MCQ section inside the complete MCQ sitting.",
         "pattern": "25 questions (20 MCQ + 5 numerical) · 100 marks · +4 / −1",
         "mocks": ["jee-main-mock"],
         "downloads": ["jee-model-paper", "study-plan-template"]},
        {"slug": "mathematics", "name": "JEE Main Mathematics",
         "desc": "20 MCQs + 5 numerical questions: calculus and algebra dominate, with coordinate geometry, vectors and probability.",
         "lede": "Mathematics is where JEE Main time goes to die — long calculus and algebra items at 2.4 minutes each on average. Speed with accuracy is the whole skill; the mock below trains it inside the full MCQ sitting.",
         "pattern": "25 questions (20 MCQ + 5 numerical) · 100 marks · +4 / −1",
         "mocks": ["jee-main-mock"],
         "downloads": ["jee-model-paper", "study-plan-template"]}]},
    {"slug": "neet", "name": "NEET-UG", "country": "India",
     "title": "NEET-UG Pattern — 180 Questions, 720 Marks & Free Mock",
     "desc": "India's NEET-UG as NTA publishes it: 180 compulsory MCQs (Physics 45, Chemistry 45, Biology 90), 720 marks, 3 hours, +4/−1, pen-and-paper — plus a free scaled mock in the exact proportions, and the honest truth about 'past papers'.",
     "lede": "NEET-UG is the single entrance test for MBBS, BDS and AYUSH undergraduate admissions across India — one pen-and-paper sitting, 180 questions, and biology worth half the marks. One honesty note matters here: NTA publishes answer keys, not past question papers — the 'NEET past paper PDFs' sold and shared elsewhere are reconstructions, not NTA releases. Every question in our mock is original, in the exact NEET proportions.",
     "facts": [("Conducted by", "National Testing Agency (NTA), India — official site neet.nta.nic.in"),
               ("Who it is for", "Students who are 17 or older by 31 December of the exam year, with Physics, Chemistry, Biology/Biotechnology and English in Class 12 — no upper age limit"),
               ("Pattern", "180 MCQs, all compulsory · 720 marks · 180 minutes · pen-and-paper (OMR), single day, single shift, in 13 languages"),
               ("Subject split", "Physics 45 · Chemistry 45 · Biology (Botany + Zoology) 90 — biology alone is half the paper"),
               ("Marking", "+4 for a correct answer, −1 for a wrong answer, 0 unattempted"),
               ("Past papers — the honest position", "NTA officially publishes provisional and final ANSWER KEYS and candidates' own response sheets — not full past question papers (the NEET 2020 booklets are the known exception). Third-party 'past papers' are scans and reconstructions; we link NTA's keys and never label a reconstruction official"),
               ("Our mock, honestly", "60 original questions in the exact proportions (Biology 30 · Physics 15 · Chemistry 15) at the real +4/−1 ratio — a scaled training sitting of the 180-question paper")],
     "syllabus": ["Biology (half the paper): cell biology, genetics, human physiology, plant physiology, ecology, biotechnology — NCERT Class 11–12 line by line",
                  "Physics: mechanics, thermodynamics, optics, electrodynamics, modern physics",
                  "Chemistry: physical, organic and inorganic — NCERT-based"],
     "mocks": ["neet-mock"],
     "downloads": ["neet-model-paper", "study-plan-template"],
     "official": [("NEET-UG — official NTA site",
                   "https://neet.nta.nic.in",
                   "The Information Bulletin, notices and the official answer keys — the only official NEET material. If a site offers you an 'official NEET past paper PDF', it is not from NTA.")],
     "roadmap": [("Biology is half the paper — study like it", "90 of 180 questions are biology, and most are NCERT-direct. Read NCERT biology until the lines are familiar, then drill — our mock's topic report shows which units leak marks."),
                 ("Physics and chemistry: concepts, then volume", "45 questions each reward NCERT concepts plus practised numericals. Daily mixed sets beat weekend marathons at this scale."),
                 ("Practise the OMR discipline", "NEET is pen-and-paper: bubbling 180 answers cleanly inside 3 hours is a physical skill. Print our model paper and bubble it by hand at least twice before the real day."),
                 ("Respect the −1, attempt smart", "A wrong answer costs 1 of the 4 a right one earns. Eliminate to two options and the guess turns favourable; guess blind only when the clock forces it."),
                 ("One sitting, once a year", "NEET runs once a year — there is no second session to peak at. Build to a single peak: full-length practice weekly from three months out.")],
     "types": [
        {"slug": "biology", "name": "NEET Biology (Botany & Zoology)",
         "desc": "90 of the 180 questions — half the entire paper. NCERT biology, unit by unit.",
         "lede": "Biology decides NEET ranks: 90 questions, 360 marks, drawn overwhelmingly from NCERT Class 11–12. The mock below carries a 30-question biology block in exact proportion inside the scaled sitting.",
         "pattern": "90 questions (Botany + Zoology) · 360 marks · +4 / −1",
         "mocks": ["neet-mock"],
         "downloads": ["neet-model-paper", "study-plan-template"]},
        {"slug": "physics", "name": "NEET Physics",
         "desc": "45 questions — mechanics, thermodynamics, optics, electrodynamics and modern physics at Class 11–12 level.",
         "lede": "NEET physics is concept-and-formula work at speed — 45 questions that punish shaky mechanics. The mock below carries 15 physics questions in exact proportion inside the scaled sitting.",
         "pattern": "45 questions · 180 marks · +4 / −1",
         "mocks": ["neet-mock"],
         "downloads": ["neet-model-paper", "study-plan-template"]},
        {"slug": "chemistry", "name": "NEET Chemistry",
         "desc": "45 questions across physical, organic and inorganic chemistry — NCERT-based throughout.",
         "lede": "NEET chemistry splits across physical (numericals), organic (mechanisms and named reactions) and inorganic (NCERT facts). The mock below carries 15 chemistry questions in exact proportion inside the scaled sitting.",
         "pattern": "45 questions · 180 marks · +4 / −1",
         "mocks": ["neet-mock"],
         "downloads": ["neet-model-paper", "study-plan-template"]}]},
    {"slug": "gre", "name": "GRE General Test", "country": "Worldwide",
     "title": "GRE Pattern — Verbal & Quant Sections, Scoring, Free Practice",
     "desc": "The GRE General Test as ETS publishes it: 1 hour 58 minutes, Verbal 27 questions, Quantitative 27 questions, one Analytical Writing task, section-level adaptive — plus free original practice in the formats an MCQ engine can mark honestly.",
     "lede": "The GRE General Test is the world's graduate-school admission test, taken year-round in almost every country for MS, PhD, MBA and even law admissions. Since 2023 it is under two hours — and it is section-level adaptive, so your first section in each measure sets the difficulty of your second. Our practice sets cover the question formats a single-answer engine can mark truthfully, and say plainly which formats they leave out.",
     "facts": [("Conducted by", "ETS (United States) — taken worldwide at test centres and at home, year-round"),
               ("Who it is for", "Prospective graduate, business and law school applicants — ETS requires only valid ID; there is no degree prerequisite to sit the test"),
               ("Total time", "About 1 hour 58 minutes across 5 sections — Analytical Writing first, then Verbal and Quantitative in either order"),
               ("Verbal Reasoning", "2 sections · 27 questions · 41 minutes — scored 130–170"),
               ("Quantitative Reasoning", "2 sections · 27 questions · 47 minutes — scored 130–170. An on-screen calculator is provided"),
               ("Analytical Writing", "One 'Analyze an Issue' essay · 30 minutes — scored 0–6. An essay cannot be auto-marked, so Test Arena offers guidance and ETS's official topic pool (linked below), not a fake writing mock"),
               ("Adaptivity", "Section-level adaptive: the second Verbal/Quant section's difficulty depends on your first-section performance — a static practice set cannot reproduce this, and ours does not claim to"),
               ("Formats we cannot fake", "Numeric Entry (typed answers), Select One or More (multi-select), Select-in-Passage and two-answer Sentence Equivalence need answer types this engine does not have. Our sets use only Quantitative Comparison, Select-One and single-blank Text Completion — and report a raw score, never an invented 130–170")],
     "syllabus": ["Quantitative: arithmetic, algebra, geometry, data analysis (ETS's four content areas) — maths at roughly secondary-school level, tested for reasoning rather than advanced technique",
                  "Verbal: reading comprehension (including paired-passage argument questions), text completion, sentence equivalence (two-answer — guidance only here)",
                  "Analytical Writing: one Issue task from ETS's published pool — analyse a claim and its assumptions in 30 minutes"],
     "mocks": ["gre-quant", "gre-verbal"],
     "downloads": ["gre-model-paper-quant", "gre-model-paper-verbal", "study-plan-template"],
     "official": [("GRE test structure — ETS",
                   "https://www.ets.org/gre/test-takers/general-test/prepare/test-structure.html",
                   "ETS's own structure page — sections, timing, adaptivity — and the route to the two free POWERPREP practice tests. ETS prohibits reproducing its material, so we link, never copy."),
                  ("ETS — GRE home",
                   "https://www.ets.org/gre",
                   "Registration, fees for your country, the free Math Review and sample-question PDFs, and the full published pool of Analytical Writing Issue topics.")],
     "roadmap": [("Diagnose both measures", "Sit the Quantitative and Verbal practice sets and read the topic reports — GRE preparation splits cleanly into the measure that is costing you more."),
                 ("Quant: rebuild the school maths", "GRE quant is secondary-school maths at reasoning speed. Work ETS's free Math Review (linked above) topic by topic, then drill Quantitative Comparison — its four fixed options reward technique, not calculation."),
                 ("Verbal: words in context", "Learn vocabulary inside sentences, and practise reading dense passages against a clock. Text completion is a logic puzzle wearing a vocabulary costume."),
                 ("Write the Issue essay weekly", "One 30-minute essay a week from ETS's published topic pool — the pool is finite and public, so no topic on test day should feel new."),
                 ("Book a real POWERPREP run", "ETS's two free POWERPREP tests are the only practice that is section-adaptive and scored. Save one for your final fortnight as the dress rehearsal.")],
     "types": [
        {"slug": "quantitative", "name": "GRE Quantitative Reasoning",
         "desc": "27 questions across two adaptive sections — arithmetic, algebra, geometry, data analysis. Scored 130–170.",
         "lede": "GRE Quantitative Reasoning tests secondary-school mathematics as reasoning: Quantitative Comparison items ask which quantity is bigger, and data sets ask you to read before you compute. Our set covers the two single-answer formats in full.",
         "pattern": "2 sections · 27 questions · 47 minutes · on-screen calculator · scored 130–170",
         "mocks": ["gre-quant"],
         "downloads": ["gre-model-paper-quant", "study-plan-template"]},
        {"slug": "verbal", "name": "GRE Verbal Reasoning",
         "desc": "27 questions across two adaptive sections — reading comprehension and text completion carry this set; sentence equivalence needs two answers.",
         "lede": "GRE Verbal Reasoning is dense reading plus precise vocabulary. Our set covers reading comprehension (including a paired-passage argument item) and single-blank text completion — the formats with one defensible answer.",
         "pattern": "2 sections · 27 questions · 41 minutes · scored 130–170",
         "mocks": ["gre-verbal"],
         "downloads": ["gre-model-paper-verbal", "study-plan-template"]},
        {"slug": "analytical-writing", "name": "GRE Analytical Writing",
         "desc": "One 'Analyze an Issue' essay in 30 minutes, scored 0–6. Guidance and ETS's official topic pool — no fake auto-marked writing mock.",
         "lede": "Analytical Writing is a single 30-minute essay: take a position on an Issue prompt and reason it through. No engine can mark an essay honestly, so this page gives you the task's real rules and ETS's complete published topic pool instead of a pretend writing test.",
         "pattern": "1 Issue task · 30 minutes · scored 0–6 in half-point steps",
         "mocks": [],
         "downloads": ["study-plan-template"],
         "official": [("GRE test structure — ETS",
                       "https://www.ets.org/gre/test-takers/general-test/prepare/test-structure.html",
                       "ETS's structure page for Analytical Writing, with the route to the published Issue topic pool and the free POWERPREP tests.")],
         "note": "<strong>How to practise honestly:</strong> pick topics from ETS's published pool, write for exactly 30 minutes, then grade yourself against the task's demands — a clear position, developed reasoning, considered counterarguments. One essay a week beats ten the night before."}]},
    {"slug": "ucat", "name": "UCAT", "country": "United Kingdom",
     "title": "UCAT Pattern 2026 — Subtests, Scoring 900–2700 & Free Mocks",
     "desc": "The UCAT on the Consortium's published 2026 pattern: four subtests (Verbal Reasoning, Decision Making, Quantitative Reasoning, Situational Judgement), 300–900 scoring per cognitive subtest, Band 1–4 for SJT — plus free original mocks for every subtest.",
     "lede": "The UCAT is the admissions test most UK medical and dental schools use, and it is unlike any school exam: no syllabus, no science — four timed subtests of reasoning speed and professional judgement, taken on a computer at a Pearson VUE centre. In 2026 it was sat by 42,359 candidates in the UK and 17,341 in Australia and New Zealand. Every subtest has a full page and an original practice set here, with the honest limits of practice stated up front: scaled scores come from equating nobody outside the Consortium can reproduce, so our mocks report raw scores and weak topics instead of inventing a number out of 900.",
     "facts": [("Conducted by", "The UCAT Consortium (UK universities), delivered at Pearson VUE test centres; a sister consortium runs the same test for Australia and New Zealand"),
               ("Format (2026)", "Four subtests, 184 questions, 111 minutes at standard timing. Abstract Reasoning was removed from the test in 2025"),
               ("Verbal Reasoning", "44 questions · 22 minutes — True / False / Can't Tell and inference items on written passages"),
               ("Decision Making", "35 questions · 37 minutes — logical puzzles, syllogisms, interpreting information, probability and Venn logic, evaluating arguments and recognising assumptions; several types are drag-and-drop on screen"),
               ("Quantitative Reasoning", "36 questions · 26 minutes — problem solving from data sets, with an on-screen calculator"),
               ("Situational Judgement", "69 questions · 26 minutes — rating responses to clinical and teamwork scenarios for appropriateness"),
               ("Scoring", "Verbal Reasoning, Decision Making and Quantitative Reasoning each score 300–900 (total 900–2700; the 2026 mean total was 1918). Situational Judgement is reported as Band 1 (best) to Band 4. No negative marking anywhere"),
               ("Fees (2026)", "£70 for tests taken in the UK, £115 outside the UK, per ucat.ac.uk — confirm the current fee when you book; bursaries cover the UK fee for eligible candidates"),
               ("Our mocks, honestly", "Verbal Reasoning and Quantitative Reasoning are full length. Decision Making runs 30 questions and excludes the drag-and-drop types a multiple-choice engine cannot mark honestly. Situational Judgement runs 40 scenarios marked as a raw score — the real Band and its partial credit cannot be reproduced. Every question is original, and every key was blind-verified before this page listed the sets"),
               ("Official free practice (the real thing)", "The UCAT Consortium publishes free official practice tests and question banks on ucat.ac.uk — the only material in the real interface. Start there for official practice; use Test Arena for explained, topic-reported drilling"),
               ("Trademark", "UCAT® is a registered trademark of the UCAT Consortium. Test Arena is not affiliated with or endorsed by the Consortium; every question here is original practice material")],
     "syllabus": ["Verbal Reasoning: deciding truth strictly from a passage, inference, comprehension under time pressure",
                  "Decision Making: deductive logic, syllogisms, probability, set logic, strength of arguments, hidden assumptions",
                  "Quantitative Reasoning: percentages, ratios, rates, averages, currency, tax, measures — computed quickly and accurately",
                  "Situational Judgement: the professional behaviours in the GMC's Good Medical Practice — safety, honesty, confidentiality, consent, escalation, teamwork"],
     "mocks": ["ucat-verbal-reasoning", "ucat-decision-making", "ucat-quantitative-reasoning", "ucat-situational-judgement"],
     "downloads": ["ucat-model-paper-vr", "ucat-model-paper-dm", "ucat-model-paper-qr", "ucat-model-paper-sjt"],
     "official": [("Official UCAT practice tests & question banks — UCAT Consortium",
                   "https://www.ucat.ac.uk/practice-tests/",
                   "The Consortium's own free practice hub: full practice tests in the real interface and official question banks per subtest. For official material, start here — we link rather than re-host.")],
     "roadmap": [("Start with the official interface", "Sit one free official practice test on ucat.ac.uk first so the real screens, flagging and on-screen calculator hold no surprises on test day."),
                 ("Drill subtests separately here", "Each subtest fails differently: Verbal Reasoning is a reading-speed problem, Quantitative Reasoning an arithmetic-fluency problem, Decision Making a logic-hygiene problem, Situational Judgement a principles problem. Our sets name your weak topics per subtest so revision is targeted."),
                 ("Train the clock, not just the content", "UCAT pace is roughly 30 seconds per Verbal Reasoning question and 43 per Quantitative Reasoning question. If a question is not yielding, flag it and move — there is no negative marking, so never leave a blank."),
                 ("Learn the SJT principles, not scripts", "Situational Judgement keys follow Good Medical Practice: safety first, honesty always, escalate beyond your competence, protect confidentiality. Judge every scenario by the principle, never by what feels polite."),
                 ("Final fortnight", "Alternate full official sittings with single-subtest drills on your weakest subtest; book nothing new in the last two days — consolidate and sleep.")],
     "types": [
        {"slug": "verbal-reasoning", "name": "UCAT Verbal Reasoning",
         "desc": "44 questions in 22 minutes — True / False / Can't Tell and inference on 11 passages.",
         "lede": "Verbal Reasoning gives you 11 passages and about 30 seconds per question. The discipline is strict: a statement is True only if the passage says so or it follows directly, False only if the passage contradicts it — everything else is Can't Tell, and guessing from outside knowledge is exactly how marks are lost.",
         "pattern": "44 questions · 22 minutes · scored 300–900 in the real test · no negative marking",
         "mocks": ["ucat-verbal-reasoning"],
         "downloads": ["ucat-model-paper-vr"]},
        {"slug": "decision-making", "name": "UCAT Decision Making",
         "desc": "35 questions in 37 minutes in the real test — logic, probability, arguments and assumptions. Our set: 30 single-answer questions, drag-and-drop types honestly excluded.",
         "lede": "Decision Making tests whether conclusions actually follow: syllogisms, logical puzzles, probability, Venn logic, the strength of arguments and the assumptions hiding inside them. Several real question types are drag-and-drop, which a multiple-choice engine cannot mark honestly — our 30-question set covers every single-answer type at the real pace and excludes the rest openly.",
         "pattern": "Real subtest: 35 questions · 37 minutes · scored 300–900 · no negative marking. This set: 30 questions · 32 minutes (same pace), single-answer types only",
         "mocks": ["ucat-decision-making"],
         "downloads": ["ucat-model-paper-dm"]},
        {"slug": "quantitative-reasoning", "name": "UCAT Quantitative Reasoning",
         "desc": "36 questions in 26 minutes — data sets, percentages, ratios, rates and measures, with an on-screen calculator.",
         "lede": "Quantitative Reasoning is school-level mathematics at professional speed: nine data sets, four questions each, about 43 seconds a question. The maths is never the hard part — choosing the one-step route, estimating before calculating, and not drowning in the table is. Our mock carries the on-screen calculator the real test allows.",
         "pattern": "36 questions · 26 minutes · on-screen calculator · scored 300–900 in the real test · no negative marking",
         "mocks": ["ucat-quantitative-reasoning"],
         "downloads": ["ucat-model-paper-qr"]},
        {"slug": "situational-judgement", "name": "UCAT Situational Judgement",
         "desc": "Rating responses to clinical scenarios on the four-point appropriateness scale. Real subtest: 69 questions, Band 1–4. Our set: 40 scenarios, raw score.",
         "lede": "Situational Judgement asks what a good future doctor does: faced with an error, a confidentiality clash, an impaired colleague or a consent problem, rate the response from Very appropriate to Very inappropriate. The keys follow the GMC's Good Medical Practice. The real subtest reports a Band with partial credit; our 40 scenarios mark the panel-correct answer and explain the deciding principle every time.",
         "pattern": "Real subtest: 69 questions · 26 minutes · Band 1–4. This set: 40 questions · 15 minutes, single best rating per scenario",
         "mocks": ["ucat-situational-judgement"],
         "downloads": ["ucat-model-paper-sjt"]}]},
]


# ------------------------------------------------------------ downloads
# Test Arena's OWN downloadable material (generated by tools/make_pdfs.py
# from our banks, or authored sheets). Official papers are NEVER hosted —
# they are linked on the body's own site (see each category's "official"
# list), per the bodies' terms and the §9 honesty ruling in
# RESEARCH_WORLDWIDE2.md.
DOWNLOADS = {
    "sat-model-paper-math": {"file": "sat-model-paper-math.pdf", "title": "SAT Math — Model Paper", "kind": "Model paper", "pages": 13,
        "blurb": "All 44 questions of the SAT Math mock in print form — sit it on paper, then check the answer key and explanations at the end."},
    "sat-model-paper-rw": {"file": "sat-model-paper-rw.pdf", "title": "SAT Reading & Writing — Model Paper", "kind": "Model paper", "pages": 26,
        "blurb": "All 54 questions of the SAT Reading & Writing mock in print form, with the answer key and explanations at the end."},
    "net-model-paper": {"file": "net-model-paper.pdf", "title": "NET Engineering — Model Paper", "kind": "Model paper", "pages": 14,
        "blurb": "The 50-question NET Engineering & Computing mock in print form, in NUST's section weights, with key and explanations."},
    "usat-model-paper-e": {"file": "usat-model-paper-e.pdf", "title": "USAT-E — Model Paper (Part I)", "kind": "Model paper", "pages": 14,
        "blurb": "The 50-question USAT-E mock in print form — Part I only, like the online mock; the real test's Part II is two written essays."},
    "usat-model-paper-m": {"file": "usat-medical-mock-model-paper.pdf", "title": "USAT-M — Model Paper (Part I)", "kind": "Model paper", "pages": 14,
        "blurb": "The 50-question USAT-M mock in print form — verbal, quantitative and the Biology-heavy subject block, with key and explanations."},
    "usat-model-paper-cs": {"file": "usat-cs-mock-model-paper.pdf", "title": "USAT-CS — Model Paper (Part I)", "kind": "Model paper", "pages": 14,
        "blurb": "The 50-question USAT-CS mock in print form — Computer Science carries 14 of the 30 subject questions, as in the real paper."},
    "hat-model-paper-ii": {"file": "hat-ii-mock-model-paper.pdf", "title": "HAT-II — Model Paper", "kind": "Model paper", "pages": 16,
        "blurb": "The 50-question HAT-II mock in print form, at the category's real 30/40/30 weights — analytical reasoning is the biggest section."},
    "net-model-paper-business": {"file": "net-business-mock-model-paper.pdf", "title": "NET Business & Social Sciences — Model Paper", "kind": "Model paper", "pages": 15,
        "blurb": "The 50-question NET Business mock in print form — half quantitative mathematics, half English, exactly the real paper's split."},
    "net-model-paper-applied": {"file": "net-applied-mock-model-paper.pdf", "title": "NET Applied Sciences — Model Paper", "kind": "Model paper", "pages": 14,
        "blurb": "The 50-question NET Applied Sciences mock in print form — Biology 50%, Chemistry 30%, English 20%, with key and explanations."},
    "act-model-paper-english": {"file": "act-english-model-paper.pdf", "title": "ACT English — Model Paper", "kind": "Model paper", "pages": 17,
        "blurb": "Our ACT English practice set in print form, with the answer key and explanations at the end."},
    "act-model-paper-math": {"file": "act-math-model-paper.pdf", "title": "ACT Math — Model Paper", "kind": "Model paper", "pages": 13,
        "blurb": "Our ACT Math practice set in print form, with the answer key and worked explanations at the end."},
    "act-model-paper-reading": {"file": "act-reading-model-paper.pdf", "title": "ACT Reading — Model Paper", "kind": "Model paper", "pages": 34,
        "blurb": "Our ACT Reading practice set in print form — four passage types, with the answer key and explanations at the end."},
    "act-model-paper-science": {"file": "act-science-model-paper.pdf", "title": "ACT Science — Model Paper", "kind": "Model paper", "pages": 28,
        "blurb": "Our ACT Science practice set in print form — data representation, research summaries and conflicting viewpoints, with key and explanations."},
    "ucat-model-paper-vr": {"file": "ucat-verbal-reasoning-model-paper.pdf", "title": "UCAT Verbal Reasoning — Model Paper", "kind": "Model paper", "pages": 29,
        "blurb": "All 44 questions of the UCAT Verbal Reasoning mock in print form — 11 passages with their questions, answer key and explanations at the end."},
    "ucat-model-paper-dm": {"file": "ucat-decision-making-model-paper.pdf", "title": "UCAT Decision Making — Model Paper", "kind": "Model paper", "pages": 12,
        "blurb": "All 30 questions of the UCAT Decision Making mock in print form, with the full worked reasoning for every answer at the end."},
    "ucat-model-paper-qr": {"file": "ucat-quantitative-reasoning-model-paper.pdf", "title": "UCAT Quantitative Reasoning — Model Paper", "kind": "Model paper", "pages": 13,
        "blurb": "All 36 questions of the UCAT Quantitative Reasoning mock in print form — 9 data sets with key and full arithmetic at the end."},
    "ucat-model-paper-sjt": {"file": "ucat-situational-judgement-model-paper.pdf", "title": "UCAT Situational Judgement — Model Paper", "kind": "Model paper", "pages": 15,
        "blurb": "All 40 scenarios of the UCAT Situational Judgement mock in print form, with the deciding principle explained for every answer."},
    "gre-model-paper-quant": {"file": "gre-quant-model-paper.pdf", "title": "GRE Quantitative — Model Paper", "kind": "Model paper", "pages": 11,
        "blurb": "Our GRE Quantitative Reasoning set in print form — Quantitative Comparison and Select-One questions, with key and explanations."},
    "gre-model-paper-verbal": {"file": "gre-verbal-model-paper.pdf", "title": "GRE Verbal — Model Paper", "kind": "Model paper", "pages": 15,
        "blurb": "Our GRE Verbal Reasoning set in print form — reading comprehension and single-blank text completion, with key and explanations."},
    "jee-model-paper": {"file": "jee-main-mock-model-paper.pdf", "title": "JEE Main — Model Paper (MCQ sections)", "kind": "Model paper", "pages": 19,
        "blurb": "The 60 MCQ-section questions of our JEE Main mock in print form — Physics, Chemistry, Mathematics — with key and full solutions."},
    "neet-model-paper": {"file": "neet-mock-model-paper.pdf", "title": "NEET-UG — Model Paper", "kind": "Model paper", "pages": 19,
        "blurb": "Our 60-question NEET-UG practice set in print form — Biology half the paper, as in the real test — with key and explanations."},
    "mdcat-model-paper-biology": {"file": "mdcat-biology-model-paper.pdf", "title": "MDCAT Biology — Model Paper", "kind": "Model paper", "pages": 14,
        "blurb": "All 50 questions of the MDCAT Biology mock in print form — sit it on paper, then check the answer key and explanations at the end."},
    "mdcat-model-paper-chemistry": {"file": "mdcat-chemistry-model-paper.pdf", "title": "MDCAT Chemistry — Model Paper", "kind": "Model paper", "pages": 14,
        "blurb": "All 50 questions of the MDCAT Chemistry mock in print form, with the answer key and explanations at the end."},
    "formula-sheet-net-fast": {"file": "formula-sheet-net-fast.pdf", "title": "NET & FAST — Formula Sheet", "kind": "Formula sheet", "pages": 4,
        "blurb": "The formulas the NET and FAST papers actually use — algebra, trigonometry, calculus, mechanics, electricity — on four printable pages."},
    "formula-sheet-sat-act": {"file": "formula-sheet-sat-act.pdf", "title": "SAT & ACT — Formula & Facts Sheet", "kind": "Formula sheet", "pages": 2,
        "blurb": "Geometry, trigonometry and algebra facts for SAT and ACT maths — including the formulas the ACT expects you to know from memory."},
    "study-plan-template": {"file": "study-plan-template.pdf", "title": "12-Week Study Plan Template", "kind": "Study plan", "pages": 3,
        "blurb": "A printable 12-week planner: diagnose with a mock, fix weak topics, re-test weekly — the loop every Test Arena roadmap follows."},
}


def _dl_card(key):
    d = DOWNLOADS[key]
    meta = d["kind"] + (f' · {d["pages"]} pages' if d.get("pages") else "") + " · PDF · free"
    return (f'<div class="dl-item"><span class="dl-kind">{d["kind"]}</span>'
            f'<span class="dl-title">{d["title"]}</span><span class="dl-ex">{d["blurb"]}</span>'
            f'<span class="dl-meta">{meta}</span>'
            f'<a class="dl-btn" href="/downloads/{d["file"]}" download data-dl>Download PDF</a></div>')


def _downloads_block(dl_keys, official, heading="Downloads &amp; study material"):
    parts = [f"<h2>{heading}</h2>"]
    if dl_keys:
        parts.append('<div class="dl-list">' + "".join(_dl_card(k) for k in dl_keys) + "</div>")
        parts.append("<p class=\"small\">Every PDF above is Test Arena's own material, generated from our question banks and labelled as ours on every page — never an official paper. Downloads start immediately; nothing is gated or delayed.</p>")
    if official:
        items = "".join(
            f'<li><a href="{u}" target="_blank" rel="noopener">{label}</a><span class="ext-note">{note}</span></li>'
            for label, u, note in official)
        parts.append("<h3>Official material — on the conducting body's own site</h3>"
                     f'<ul class="ext-list">{items}</ul>')
        parts.append("<p class=\"small\">Official papers belong to the bodies that publish them, and their terms do not allow re-hosting — so we link to the body's own page instead of copying their files.</p>")
    return "".join(parts)


MOCK_BY_SLUG = {m["slug"]: m for m in MOCKS}
CAT_BY_SLUG = {c["slug"]: c for c in CATEGORIES}
TYPE_BY_MOCK = {}
for _c in CATEGORIES:
    for _t in _c.get("types", []):
        for _s in _t.get("mocks", []):
            TYPE_BY_MOCK[_s] = _t


def load_bank(slug):
    with open(os.path.join(ROOT, "assets", "data", slug + ".json"), encoding="utf-8") as f:
        return json.load(f)


def mock_country(m):
    c = CAT_BY_SLUG.get(m["cat"], {})
    return c.get("country", "Pakistan")


def bank_qcount(slug):
    with open(os.path.join(ROOT, "assets", "data", slug + ".json"), encoding="utf-8") as f:
        return len(json.load(f)["questions"])


TOTAL_QUESTIONS = sum(bank_qcount(m["slug"]) for m in MOCKS)


def _mock_card(m):
    _search = (m["name"] + " " + m["catname"] + " " + m["blurb"]).lower().replace('"', "")
    return (f'<a class="card" href="/mock/{m["slug"]}/" data-country="{mock_country(m)}" data-search="{_search}">'
            f'<span class="badge">{mock_kind(m)}</span>'
            f'<span class="card-title">{m["name"]}</span><span class="card-ex">{m["blurb"]}</span>'
            f'<span class="card-go">{m["meta"]} — start →</span></a>')


# Cross-exam families a student realistically sits together — used for the
# "Related exam families" block and related-pages picks (data-driven, not
# dictionary order).
CLUSTERS = {
    "ecat": ["net", "fast", "usat"],
    "net": ["ecat", "fast", "usat"],
    "fast": ["net", "ecat", "usat"],
    "usat": ["hat", "net", "ecat"],
    "hat": ["usat", "nts", "gre"],
    "ppsc": ["fpsc", "css-pms", "nts"],
    "fpsc": ["ppsc", "css-pms", "bank-jobs"],
    "css-pms": ["ppsc", "fpsc"],
    "bank-jobs": ["fpsc", "teaching-tests", "ppsc"],
    "teaching-tests": ["bank-jobs", "ppsc", "nts"],
    "nts": ["hat", "ppsc", "teaching-tests"],
    "mdcat": ["neet", "usat"],
    "neet": ["mdcat", "jee-main"],
    "jee-main": ["neet"],
    "sat": ["act"],
    "act": ["sat"],
    "gre": ["hat", "sat"],
    "ucat": ["sat", "gre", "act"],
    "armed-forces": ["ppsc", "nts"],
}


CATEGORY_FAQS = {
    "ucat": [
        ("What is the UCAT pattern for 2026?",
         "Four subtests, 184 questions, 111 minutes at standard timing: Verbal Reasoning (44 questions, 22 minutes), Decision Making (35 questions, 37 minutes), Quantitative Reasoning (36 questions, 26 minutes) and Situational Judgement (69 questions, 26 minutes). Abstract Reasoning was removed from the test in 2025. There is no negative marking."),
        ("How is the UCAT scored?",
         "Verbal Reasoning, Decision Making and Quantitative Reasoning each score 300–900, for a total of 900–2700; Situational Judgement is reported separately as Band 1 (best) to Band 4. The official mean total in 2026 was 1918."),
        ("Why do Test Arena's UCAT mocks show a raw score, not a 300–900 score?",
         "Official scaled scores come from equating across each year's cohort, and the conversion is not published — so any practice score out of 900 would be invented. Our mocks report your raw score and weak topics instead, and say so on the page."),
        ("Are all four subtests here at full length?",
         "Verbal Reasoning (44) and Quantitative Reasoning (36) are full length. Decision Making runs 30 of the real 35 questions and excludes the drag-and-drop types a multiple-choice engine cannot mark honestly — disclosed on the page. Situational Judgement runs 40 scenarios selected from a verified 46-item pool; the real subtest's Band and partial credit cannot be reproduced, so it is marked as a raw score."),
    ],
    "mdcat": [
        ("What is the MDCAT pattern for 2026?",
         "PMDC's MDCAT Curriculum 2025 — which PMDC confirms applies to MDCAT 2026 — sets 180 MCQs in 3 hours: Biology 81, Chemistry 45, Physics 36, English 9 and Logical Reasoning 9. There is no negative marking."),
        ("What are the MDCAT passing marks?",
         "55% for MBBS admissions and 50% for BDS admissions, per the PMDC curriculum."),
        ("Does the MDCAT have negative marking?",
         "No. A wrong answer scores zero and a blank answer scores zero, so attempting every question costs nothing."),
        ("What does the free MDCAT mock on Test Arena cover?",
         "The two largest sections: Biology (81 of the 180 questions) and Chemistry (45), each as a 50-question timed set with an explanation for every answer, plus printable model papers. Physics, English and Logical Reasoning mocks are in preparation and are never listed until they run."),
    ],
    "ecat": [
        ("Does ECAT have negative marking?",
         "Not under UET's current rules. The Fall 2026 announcement gives +4 for a correct answer and no deduction for a wrong one. Earlier cycles deducted −1 per wrong answer, so always confirm the current cycle's announcement on UET's site before test day."),
        ("What is the ECAT pattern?",
         "100 MCQs carrying 400 marks in 100 minutes: Mathematics 30, Physics 30, Chemistry 30 and English 10, drawn from the FSc (Pre-Engineering) syllabus."),
        ("Who conducts ECAT?",
         "The University of Engineering & Technology (UET) Lahore — it is the combined entry test for public-sector engineering institutions in Punjab."),
        ("What does the free ECAT mock cover?",
         "Mathematics — 50 FSc-level questions in 50 minutes, marked with ECAT's current rule (+1 per correct answer here, no deduction), with an explanation for every answer."),
    ],
    "net": [
        ("What is the NET pattern?",
         "The NUST Entry Test (NET-Engineering) is 200 MCQs in 180 minutes: Mathematics 50% (100 questions), Physics 30% (60) and English 20% (40), from the SSC + HSSC textbooks. There is no negative marking."),
        ("How often is NET held?",
         "NUST runs NET in multiple series each year, so a weak sitting can be improved in a later series — confirm the current series calendar on NUST's admissions page."),
        ("What do the free NET mocks cover?",
         "Full-pattern timed sets for the engineering, medical, business and applied streams, plus a past-paper-pattern set modelled on NUST's published sample material — every question original and explained."),
    ],
    "usat": [
        ("What is the USAT pattern?",
         "HEC's Undergraduate Studies Assessment Test has two parts: Part I is 75 MCQs (verbal, quantitative and your stream's subject questions) and Part II is two essays. Streams include USAT-E (Pre-Engineering), USAT-M (Pre-Medical), USAT-CS, USAT-C (Commerce) and USAT-A (Arts)."),
        ("Why does the free USAT mock cover Part I only?",
         "Essays cannot be auto-marked honestly, so the mock runs the full 75-question Part I pattern scaled into timed sets and says so on the page — the essay part is guided, not faked."),
        ("Who runs USAT?",
         "The Education Testing Council (ETC) of the Higher Education Commission (HEC), Pakistan."),
    ],
    "hat": [
        ("What is the HAT pattern?",
         "HEC's Higher Education Aptitude Test is 100 MCQs in discipline categories (HAT-I Engineering & IT, HAT-II Management & Business, HAT-III Arts, Humanities & Social Sciences, HAT-IV Islamic Studies & Religious Studies), mixing verbal, analytical and quantitative reasoning at category-specific weights — HAT-I runs 30/30/40."),
        ("What is HAT used for?",
         "MS/MPhil admissions and HEC scholarship screening at universities that accept HAT scores."),
        ("What do the free HAT mocks cover?",
         "A full HAT-I timed set at the official 30/30/40 weights and a past-paper-pattern set modelled on ETC's official free sample — every question original and explained."),
    ],
    "ppsc": [
        ("What is the PPSC one-paper pattern?",
         "100 MCQs in 90 minutes for 100 marks, with 0.25 marks deducted for each wrong answer. For most posts roughly 80% of the paper is the post's subject and 20% is general knowledge — each advertisement states its own syllabus."),
        ("Does PPSC have negative marking?",
         "Yes — 0.25 marks per wrong answer on one-paper MCQ tests. Blank answers score zero, so a pure guess is only worth it when you can rule out at least one option."),
        ("What does the free PPSC mock cover?",
         "A 50-question general-knowledge paper in the real one-paper spread, with the real −0.25 negative marking switched on, a timer, and an explanation for every answer."),
    ],
    "css-pms": [
        ("How many papers are in CSS?",
         "Twelve written papers of 100 marks each — 1,200 marks in total: six compulsory and six optional chosen from FPSC's groups — followed by medical, psychological assessment and a 300-mark interview for those who qualify."),
        ("Who is eligible for CSS?",
         "A bachelor's degree at least, aged 21–30 on the cut-off date, with the relaxations FPSC publishes for specified categories."),
        ("What does the free CSS mock cover?",
         "The objective heart of the English (Precis & Composition) paper — vocabulary, grammar, prepositions, idioms, analogies and reading passages — 50 MCQs, every answer explained by its rule. The essay and descriptive papers cannot be auto-marked and are guided, not faked."),
    ],
    "sat": [
        ("What is the digital SAT pattern?",
         "Two sections: Reading & Writing (54 questions, 64 minutes) and Math (44 questions, 70 minutes), each scored 200–800 for a 400–1600 total. The real test is module-adaptive; a calculator is allowed throughout Math."),
        ("Why does Test Arena show a raw score, not a 200–800 score?",
         "Official section scores come from the real test's adaptive equating, so a static set's raw score cannot honestly be converted. The mocks here run both sections at full official length and report your raw score and weak topics instead — no invented scaled score."),
        ("Are the SAT mocks full length?",
         "Yes — Reading & Writing at 54 questions in 64 minutes and Math at 44 questions in 70 minutes, on the College Board blueprint, with an on-screen calculator in the Math mock."),
    ],
}


def category_page(c):
    facts = [("Country", c.get("country", "Pakistan"))] + list(c["facts"])
    rows = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in facts)
    syl = "".join(f"<li>{s}</li>" for s in c["syllabus"])
    mock_slugs = c.get("mocks") or ([c["mock"]] if c.get("mock") else [])
    if mock_slugs:
        cards = "".join(_mock_card(MOCK_BY_SLUG[s]) for s in mock_slugs)
        mock_block = f"""<h2>The free practice sets</h2>
<div class="cards">{cards}</div>
<p class="small">Scale note: each set above is a practice paper built to the pattern set out above. Where a set is shorter than the real exam, it follows the same sections and marking in a shorter sitting — the numbers in the pattern table describe the real test. Every set is labelled honestly: <strong>Practice Bank</strong> (original questions to the official blueprint) or <strong>Past-Paper Pattern</strong> (original questions modelled on the body's official free sample paper and past-paper patterns).</p>"""
    else:
        _cc = CAT_BY_SLUG.get((CLUSTERS.get(c["slug"]) or [None])[0]) if CLUSTERS.get(c["slug"]) else None
        _near = [s for s in (c.get("country", "Pakistan") and [m["slug"] for m in MOCKS if mock_country(m) == c.get("country", "Pakistan")][:4])]
        live = " · ".join(f'<a href="/mock/{MOCK_BY_SLUG[s]["slug"]}/">{MOCK_BY_SLUG[s]["name"]}</a>' for s in _near)
        mock_block = f"""<h2>Mock tests for this category</h2>
<div class="note-box"><strong>In preparation.</strong> Timed mocks for {c['name']} are being built and checked. We only list a mock when it actually runs — no fake tests. Closest live sets: {live} — or <a href="/#mocks">browse every live mock</a>.</div>"""
    types_block = ""
    if c.get("types"):
        tcards = "".join(
            f'<a class="card" href="/{c["slug"]}/{t["slug"]}/">'
            + ('<span class="badge">Mocks live</span>' if t.get("mocks") else '<span class="badge soon">Guide &amp; materials</span>')
            + f'<span class="card-title">{t["name"]}</span><span class="card-ex">{t["desc"]}</span>'
            f'<span class="card-go">Mocks, papers &amp; materials →</span></a>' for t in c["types"])
        types_block = f"""<h2>The types of {c['name']} — pick yours</h2>
<div class="cards">{tcards}</div>
<p class="small">Each type has its own page: its pattern, its mocks, its model papers and its study material — nothing mixed together.</p>"""
    dl_block = ""
    if c.get("downloads") or c.get("official"):
        dl_block = _downloads_block(c.get("downloads") or [], c.get("official") or [])
    roadmap_block = ""
    if c.get("roadmap"):
        steps = "".join(f'<div class="step"><strong>{i + 1} · {h}</strong>{b}</div>'
                        for i, (h, b) in enumerate(c["roadmap"]))
        roadmap_block = f'<h2>Preparation roadmap</h2><div class="steps">{steps}</div>'
    faq_block, faq_ld = "", ""
    _faq = c.get("faq") or CATEGORY_FAQS.get(c["slug"])
    if _faq:
        faq_block = "<h2>Common questions</h2>" + "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in _faq)
        faq_ld = ('<script type="application/ld+json">' + json.dumps({
            "@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in _faq]}) + '</script>')
    cluster_block = ""
    if CLUSTERS.get(c["slug"]):
        links = "".join(f'<a href="/{s}/">{CAT_BY_SLUG[s]["name"]}</a>' for s in CLUSTERS[c["slug"]] if s in CAT_BY_SLUG)
        cluster_block = f'<h2>Related exam families</h2><div class="cluster-row">{links}</div>'
    _items = [{"@type": "ListItem", "position": i + 1, "name": MOCK_BY_SLUG[s]["name"],
               "url": BASE + "/mock/" + s + "/"} for i, s in enumerate(mock_slugs)]
    _items += [{"@type": "ListItem", "position": len(_items) + i + 1, "name": t["name"],
                "url": BASE + "/" + c["slug"] + "/" + t["slug"] + "/"} for i, t in enumerate(c.get("types", []))]
    list_ld = ""
    if _items:
        list_ld = ('<script type="application/ld+json">' + json.dumps({
            "@context": "https://schema.org", "@type": "ItemList",
            "name": c["name"] + " — practice sets and types", "itemListElement": _items}) + '</script>')
    body = f"""
<section class="hero">
  <p class="kicker">Test type</p>
  <h1>{c['name']}: <span>pattern, syllabus &amp; mocks</span></h1>
  <p class="lede">{c['lede']}</p>
</section>
<section>
  <h2>The pattern, as published</h2>
  <div class="table-scroll"><table class="data">{rows}</table></div>
  <p class="small">Pattern facts checked {CHECKED} against the testing body's published material. Confirm dates, fees and any change on the official site before applying.</p>
  <h2>What the test covers</h2>
  <ul class="notes">{syl}</ul>
  {types_block}
  {mock_block}
  <p class="small">Prefer paper? Every printable model paper, formula sheet and study plan is collected on the <a href="/downloads/">free downloads page</a>. Looking for official past papers? Read <a href="/past-papers/">where they really live — and what we publish instead</a>.</p>
  {dl_block}
  {roadmap_block}
  {faq_block}
  {cluster_block}
  {'<p><a href="/mdcat-paper-pattern/">MDCAT paper pattern — 180 MCQs, subject split, passing marks</a> · <a href="/how-to-prepare-for-mdcat/">How to prepare for MDCAT with timed mocks — the routine</a></p>' if c['slug'] == 'mdcat' else ''}
</section>"""
    return page(c["title"] + " | Test Arena", c["desc"], "/" + c["slug"] + "/", body, faq_ld + list_ld)


def type_page(c, t):
    rows = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in
                   [("Exam", c["name"]), ("Country", c.get("country", "Pakistan")),
                    ("This type", t["name"]), ("Pattern", t["pattern"])] + list(c["facts"][:1]))
    mock_slugs = t.get("mocks") or []
    if mock_slugs:
        cards = "".join(_mock_card(MOCK_BY_SLUG[s]) for s in mock_slugs)
        mock_block = f"""<h2>Free practice sets for this type</h2>
<div class="cards">{cards}</div>"""
    else:
        _sib = [s for _t2 in c.get("types", []) if _t2["slug"] != t["slug"] for s in _t2.get("mocks", [])]
        _sib += [s for s in (c.get("mocks") or ([c["mock"]] if c.get("mock") else [])) if s not in _sib]
        _sib_cards = "".join(_mock_card(MOCK_BY_SLUG[s]) for s in _sib[:3])
        mock_block = f"""<h2>Mock tests for this type</h2>
<div class="note-box"><strong>In preparation.</strong> A timed mock for {t['name']} is being written and independently checked — we only list a mock when it actually runs. The pattern, official samples and study material on this page are live today.</div>
<h2>Live now in {c['name']} — start with these</h2>
<div class="cards">{_sib_cards}</div>"""
    note_block = f'<div class="note-box">{t["note"]}</div>' if t.get("note") else ""
    dl_block = ""
    if t.get("downloads") or t.get("official"):
        dl_block = _downloads_block(t.get("downloads") or [], t.get("official") or [])
    roadmap_block = ""
    if c.get("roadmap"):
        _first = (f'Sit the mock for your type first: <a href="/mock/{mock_slugs[0]}/">{MOCK_BY_SLUG[mock_slugs[0]]["name"]}</a> — '
                  'timed, auto-marked, with a weak-topic report.' if mock_slugs else
                  'Start from the pattern table above and the official sample material below — '
                  'this type\'s own mock is in preparation, and the exam hub lists the live sets closest to it.')
        steps = "".join(f'<div class="step"><strong>{i + 1} · {h}</strong>{b}</div>'
                        for i, (h, b) in enumerate([("Your first step", _first)] + list(c["roadmap"])[1:]))
        roadmap_block = f'<h2>Preparation roadmap</h2><div class="steps">{steps}</div>'
    body = f"""
<section class="hero">
  <p class="kicker">{c['name']} · Type</p>
  <h1>{t['name']}: <span>pattern, mocks &amp; material</span></h1>
  <p class="lede">{t['lede']}</p>
  <p><a class="btn ghost" href="/{c['slug']}/">← All {c['name']} types &amp; the full pattern</a></p>
</section>
<section>
  <h2>The pattern for this type</h2>
  <div class="table-scroll"><table class="data">{rows}</table></div>
  <p class="small">Pattern facts checked {CHECKED} against the testing body's published material. Confirm dates, fees and any change on the official site before applying.</p>
  {note_block}
  {mock_block}
  {dl_block}
  {roadmap_block}
</section>"""
    _tt = (f"{t['name']} — Free Mock Test | Test Arena" if mock_slugs
           else f"{t['name']} — Pattern & Syllabus | Test Arena")
    if len(_tt) > 75:
        _tt = f"{t['name']} | Test Arena"
    return page(_tt,
                t["desc"] + " Free timed mocks, printable model papers and study material — Test Arena.",
                "/" + c["slug"] + "/" + t["slug"] + "/", body)


# ------------------------------------------------------------ countries
# Country → Exam → sets. Pakistan is the deepest catalogue; the United States
# hub opens with the digital SAT. Every exam page states its conducting body
# and official pattern, checked and dated.
COUNTRIES = [
    {"slug": "pakistan", "name": "Pakistan",
     "title": "Pakistan Test Prep — PPSC, MDCAT, NET, USAT, HAT, CSS",
     "desc": "Every major test in Pakistan with its official pattern and free timed mocks: PPSC, FPSC, MDCAT, ECAT, CSS, NTS, NET (NUST), USAT, HAT (HEC), FAST-NUCES, armed forces, Matric and Inter.",
     "lede": "Pakistan is Test Arena's home ground and its deepest catalogue: commission tests, medical and engineering entry tests, university admission tests and board patterns — each with the conducting body's real pattern stated up front, then timed mocks and practice sets built to that pattern.",
     "blurb": "Commission, entry, university and board tests — PPSC, MDCAT, NET, USAT, HAT, FAST, CSS and more, each on its real pattern."},
    {"slug": "usa", "name": "United States",
     "title": "US Test Prep — Digital SAT & ACT Mocks, Official Patterns",
     "desc": "United States test preparation: the digital SAT at full section length on the College Board blueprint, and the ACT in all four sections on ACT's published blueprint — timed, auto-marked, explained, with model papers to download. Free, no sign-up.",
     "lede": "America's two great admission tests live here. The digital SAT is here at full official length — Reading & Writing (54 questions, 64 minutes) and Math (44 questions, 70 minutes) on the College Board blueprint. The ACT joins it with practice sets for all four sections — English, Math, Reading and the now-optional Science — on ACT's Enhanced blueprint, each with a printable model paper. Official free practice from both bodies is credited and linked on the exam pages; our questions are original throughout.",
     "blurb": "The digital SAT at full section length, plus the ACT in all four sections — mocks and printable model papers, free."},
    {"slug": "india", "name": "India",
     "title": "India Test Prep — JEE Main & NEET-UG Mocks & Model Papers",
     "desc": "India's two giant NTA entrance tests with their official patterns stated and dated: JEE Main Paper 1 (75 questions, 300 marks) and NEET-UG (180 questions, 720 marks) — free original mocks in the exact proportions, printable model papers, and the honest position on official past papers.",
     "lede": "India runs the largest entrance tests on earth, both through the National Testing Agency. JEE Main opens the NITs, IIITs and the road to the IITs; NEET-UG is the single gate to medical admissions. Both pages state NTA's published pattern, carry original mocks in the exact proportions with the real +4/−1 marking, and tell the truth about past papers: NTA publishes answer keys, and for NEET that is all it publishes — anything else labelled 'official' is not.",
     "blurb": "JEE Main and NEET-UG on NTA's real patterns — original mocks, model papers, and honest past-paper guidance."},
    {"slug": "uk", "name": "United Kingdom",
     "title": "UK Test Prep — UCAT for Medicine & Dentistry Admissions",
     "desc": "United Kingdom test preparation built around the UCAT: all four subtests on the UCAT Consortium's published 2026 pattern — Verbal Reasoning, Decision Making, Quantitative Reasoning and Situational Judgement — free original mocks, timed and explained.",
     "lede": "One test gates most UK medical and dental school admissions: the UCAT, sat by over 42,000 candidates in the UK in 2026. It tests no science at all — it tests how fast and how soundly you reason: reading under pressure, decisions from incomplete information, mental arithmetic against the clock, and professional judgement in clinical situations. All four subtests live here on the Consortium's real pattern, with the honest limits of practice stated on the page.",
     "blurb": "The UCAT in all four subtests — verbal, decision making, quantitative and situational judgement — on the real 2026 pattern."},
    {"slug": "worldwide", "name": "Worldwide",
     "title": "Worldwide Tests — GRE Practice for Graduate Admissions",
     "desc": "Tests taken across borders, starting with the GRE General Test: ETS's pattern stated in full, free original Quantitative and Verbal practice in the honestly-markable formats, and guidance for the essay measure.",
     "lede": "Some tests belong to no single country. The GRE General Test is sat in almost every country on earth for graduate admissions — so it lives here, organised by measure rather than by border: Quantitative, Verbal, and Analytical Writing, each with its own page, pattern and material.",
     "blurb": "Cross-border tests, organised by the test itself — the GRE General Test, measure by measure."},
]


def country_page(co):
    cats = [c for c in CATEGORIES if c.get("country", "Pakistan") == co["name"]]
    mocks = [m for m in MOCKS if mock_country(m) == co["name"]]
    cat_cards = "".join(
        f'<a class="card" href="/{c["slug"]}/">'
        + (f'<span class="badge">Sets live</span>' if (c.get("mocks") or c.get("mock")) else '<span class="badge soon">Mocks in preparation</span>')
        + f'<span class="card-title">{c["name"]}</span><span class="card-ex">{c["desc"]}</span>'
        f'<span class="card-go">Pattern &amp; syllabus →</span></a>' for c in cats)
    mock_cards = "".join(_mock_card(m) for m in mocks)
    nq = sum(bank_qcount(m["slug"]) for m in mocks)
    body = f"""
<section class="hero">
  <p class="kicker">Country · {co['name']}</p>
  <h1>{co['name']}: <span>tests, patterns &amp; mocks</span></h1>
  <p class="lede">{co['lede']}</p>
  <div class="proof-row">
    <div class="proof-stat"><span class="num">{len(cats)}</span><span class="lbl">exam types mapped</span></div>
    <div class="proof-stat"><span class="num">{len(mocks)}</span><span class="lbl">live practice sets</span></div>
    <div class="proof-stat"><span class="num">{nq}</span><span class="lbl">questions, every one explained</span></div>
  </div>
</section>
<section>
  <h2>Exams in {co['name']}</h2>
  <div class="cards">{cat_cards}</div>
  <h2>Live practice sets</h2>
  <div class="cards">{mock_cards}</div>
  <p class="small">Pattern facts checked {CHECKED} against each conducting body's published material. Confirm dates, fees and any change on the official site before applying.</p>
</section>"""
    _items = [{"@type": "ListItem", "position": i + 1, "name": c["name"],
               "url": BASE + "/" + c["slug"] + "/"} for i, c in enumerate(cats)]
    _items += [{"@type": "ListItem", "position": len(_items) + i + 1, "name": m["name"],
                "url": BASE + "/mock/" + m["slug"] + "/"} for i, m in enumerate(mocks)]
    list_ld = ('<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "ItemList",
        "name": co["name"] + " — exams and practice sets", "itemListElement": _items}) + '</script>')
    return page(co["title"] + " | Test Arena", co["desc"], "/" + co["slug"] + "/", body, list_ld)


FAQ = [
    ("Are the mock tests really free?",
     "Yes. Every mock on Test Arena runs free in your browser — no account, no sign-up, no payment. The site is supported by ads."),
    ("Do the mocks follow the real test patterns?",
     "The rules do: the PPSC mock applies the real one-paper 0.25 negative marking, and the MDCAT mock has no negative marking, like the real MDCAT. Each category page states the official pattern it is built against, with the date it was checked."),
    ("Where do the questions come from?",
     "They are written for Test Arena against the published syllabi and the style of past papers (2019–2026 patterns). They are original practice questions — not copies of official papers — and every one carries an explanation so you learn the point either way."),
    ("Which mock tests are live right now?",
     f"{len(MOCKS)} sets: " + "; ".join(m["name"] for m in MOCKS) +
     f" — {TOTAL_QUESTIONS} questions in total, every one explained. Every other category page says honestly that its mocks are in preparation; we never list a test that does not run."),
    ("Does Test Arena store my answers or results?",
     "Only on your own device. The test runs entirely in your browser; your attempt history and any unfinished test are kept in your browser's local storage so you can resume and compare scores — nothing is uploaded anywhere."),
    ("Can a mock test register me for the real exam?",
     "No. Test Arena is practice only. Registration for every real test happens on the testing body's own site — each category page names the body that conducts the test."),
]

FAQ_LD = ('<script type="application/ld+json">' + json.dumps({
    "@context": "https://schema.org", "@type": "FAQPage",
    "mainEntity": [{"@type": "Question", "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}) + '</script>')

PAGES = {}

_mock_cards = "".join(_mock_card(m) for m in MOCKS)

# Homepage mocks: grouped by country under sub-headings, filterable by the
# find-a-test bar (search text + country select, plain inline script).
_grouped_mocks = ""
for _co in COUNTRIES:
    _gm = [m for m in MOCKS if mock_country(m) == _co["name"]]
    if _gm:
        _grouped_mocks += (f'<h3 class="mock-group" data-group="{_co["name"]}">{_co["name"]}</h3>'
                           + "".join(_mock_card(m) for m in _gm))
_FIND_COUNTRIES = "".join(f'<option value="{_co["name"]}">{_co["name"]}</option>' for _co in COUNTRIES)
_MINI_LO = min(len(load_bank(m["slug"])["questions"]) for m in MOCKS)
_MINI_HI = max(len(load_bank(m["slug"])["questions"]) for m in MOCKS)

_country_cards = "".join(
    f'<a class="card" href="/{co["slug"]}/"><span class="badge">Country</span>'
    f'<span class="card-title">{co["name"]}</span><span class="card-ex">{co["blurb"]}</span>'
    f'<span class="card-go">Exams &amp; mocks →</span></a>' for co in COUNTRIES)

_cat_cards = "".join(
    f'<a class="card" href="/{c["slug"]}/">'
    + (f'<span class="badge">Mock live</span>' if (c.get("mocks") or c.get("mock")) else '<span class="badge soon">Mocks in preparation</span>')
    + f'<span class="card-title">{c["name"]}</span><span class="card-ex">{c["desc"]}</span>'
    f'<span class="card-go">Pattern &amp; syllabus →</span></a>' for c in CATEGORIES)

_faq_html = "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in FAQ)

# Hero mini-test: 3 REAL questions drawn from the live banks (first question
# of each), embedded as data for assets/js/mini.js — a genuinely playable
# sample, honestly labelled, not a static panel.
_MINI_SRC = [("ppsc-general-knowledge", 0), ("matric-maths", 0), ("mdcat-biology", 0)]
_mini_samples = []
for _slug, _ix in _MINI_SRC:
    with open(os.path.join(ROOT, "assets", "data", _slug + ".json"), encoding="utf-8") as _f:
        _bank = json.load(_f)
    _q = _bank["questions"][_ix]
    _mini_samples.append({"q": _q["q"], "options": _q["options"], "answer": _q["answer"],
                          "topic": _q["topic"], "explain": _q["explain"],
                          "mock": MOCK_BY_SLUG[_slug]["name"], "href": "/mock/" + _slug + "/"})
_MINI_JSON = json.dumps(_mini_samples)

PAGES["index.html"] = page(
    "Free Mock Tests Online — Timed Practice Tests for Every Exam | Test Arena",
    "Free mock tests online with a real timer, instant marking, an explanation for every answer and a weak-topic report: PPSC, MDCAT, ECAT, CSS, SAT, ACT, GRE, JEE, NEET and more. No sign-up.",
    "/", f"""
<section class="hero hero-home">
  <p class="eyebrow">Free mock tests · Timed · Auto-marked</p>
  <h1>Every test, every level, in one <span>arena.</span></h1>
  <p class="lede">Timed mock tests that mark themselves the second you finish, explain every answer, and show you exactly which topics are costing you marks — from PPSC and MDCAT in Pakistan to the SAT and ACT, India's JEE Main and NEET-UG, and the GRE sat around the world — every exam organised by country, then by exam, then by type, with model papers and study material to download.</p>
  <p><a class="btn" href="#mocks">Start a free mock test</a> <a class="btn ghost" href="/progress/">My Progress</a></p>
  <div class="proof-row">
    <div class="proof-stat"><span class="num">{len(MOCKS)}</span><span class="lbl">live practice sets</span></div>
    <div class="proof-stat"><span class="num">{TOTAL_QUESTIONS}</span><span class="lbl">questions, every one explained</span></div>
    <div class="proof-stat"><span class="num">{len(CATEGORIES)}</span><span class="lbl">exams mapped, by country</span></div>
  </div>
  <div class="hero-panel mini-test" id="mini-test">
    <div class="hp-top"><span class="hp-timer">Sample mini-test · untimed</span><span class="hp-count" id="mini-count">Question 1 of 3</span><span class="hp-topic" id="mini-topic"></span></div>
    <div class="hp-bar"><i id="mini-bar"></i></div>
    <p class="hp-q" id="mini-q">Loading the sample questions…</p>
    <div class="hp-options" id="mini-options"></div>
    <div class="mini-feedback" id="mini-feedback" aria-live="polite"></div>
    <div class="mini-actions" id="mini-actions"></div>
    <p class="hp-note">A taste of the real thing: these are 3 real questions from our live mocks, with the same instant feedback. The full mocks run {_MINI_LO}–{_MINI_HI} questions against a real clock, each at its own exam's pace. <span class="mini-src" id="mini-src"></span></p>
  </div>
  <script>window.TA_MINI = {_MINI_JSON};</script>
  <script src="/assets/js/mini.js" defer></script>
</section>
<section class="band band-first reveal">
  <p class="eyebrow">01 · Progress</p>
  <h2>See whether you are actually improving</h2>
  <p>Pakistan's test sites hand you PDFs and wish you luck. Test Arena puts you under the real clock instead — and every mock you finish on this device is remembered by your browser, so <a href="/progress/"><strong>My Progress</strong></a> can show you, category by category: how many attempts you have made, your best and latest scores, the topics still costing you marks, and whether your scores are trending up. Free, no sign-up — and honest about its limit: the history is saved on this device only, so it lives and clears with this browser.</p>
  <p><a class="btn ghost" href="/progress/">Open My Progress →</a></p>
</section>
<section id="countries" class="band reveal">
  <p class="eyebrow">02 · By country</p>
  <h2>Start from your country</h2>
  <p>Every exam lives under its country: who conducts it, who it is for, and the official pattern — then the practice sets built to that pattern.</p>
  <div class="cards">{_country_cards}</div>
</section>
<section id="mocks" class="band band-tint band-full reveal">
  <p class="eyebrow">03 · Mock tests</p>
  <h2>Find your test</h2>
  <div class="find-bar">
    <input type="search" id="ta-find" placeholder="Search a test — try MDCAT, SAT, PPSC…" aria-label="Search mock tests">
    <select id="ta-country" aria-label="Filter by country"><option value="">All countries</option>{_FIND_COUNTRIES}</select>
    <span class="find-count" id="ta-find-count" aria-live="polite"></span>
  </div>
  <div class="cards" id="ta-mock-grid">{_grouped_mocks}</div>
  <p class="small" id="ta-find-none" hidden>No live mock matches that search yet — try the exam's short name (MDCAT, ECAT, NET, SAT), or browse <a href="#categories">every exam type</a>.</p>
  <p class="small">Every mock is a complete, working test — timer, auto-marking, topic-by-topic report. If a test is listed here, it runs.</p>
  <script>(function(){{var q=document.getElementById("ta-find"),sel=document.getElementById("ta-country"),grid=document.getElementById("ta-mock-grid"),cnt=document.getElementById("ta-find-count"),none=document.getElementById("ta-find-none");if(!q||!grid)return;var cards=[].slice.call(grid.querySelectorAll(".card"));var groups=[].slice.call(grid.querySelectorAll(".mock-group"));function run(){{var t=q.value.trim().toLowerCase(),c=sel.value,shown=0;cards.forEach(function(card){{var ok=(!t||card.getAttribute("data-search").indexOf(t)>=0)&&(!c||card.getAttribute("data-country")===c);card.style.display=ok?"":"none";if(ok)shown++;}});groups.forEach(function(g){{var any=cards.some(function(card){{return card.getAttribute("data-country")===g.getAttribute("data-group")&&card.style.display!=="none";}});g.style.display=any?"":"none";}});cnt.textContent=shown+" of "+cards.length+" live mocks";none.hidden=shown>0;}}q.addEventListener("input",run);sel.addEventListener("change",run);run();}})();</script>
</section>
<section class="band reveal">
  <p class="eyebrow">04 · Why mocks</p>
  <h2>Why a mock beats a PDF</h2>
  <div class="steps">
    <div class="step"><strong>The clock is the test</strong>Most students fail on time, not knowledge. Mocks train the pace the real paper demands.</div>
    <div class="step"><strong>Marked in one second</strong>No answer key, no manual checking. Your score and topic report appear instantly.</div>
    <div class="step"><strong>Weak topics, named</strong>Results split by topic, weakest first — so the next study hour goes where the marks are.</div>
    <div class="step"><strong>Explanations, not just keys</strong>Every question explains itself, so even a wrong attempt leaves you knowing the point.</div>
  </div>
</section>
<section class="band reveal">
  <p class="eyebrow">Downloads &amp; past papers</p>
  <h2>Prefer paper? Take the arena with you</h2>
  <p>Every mock family also exists in print: printable model papers with answer keys and explanations, formula sheets and a 12-week study-plan template — all free PDFs, no sign-up, on the <a href="/downloads/"><strong>downloads page</strong></a>. And if you came looking for official past papers, our <a href="/past-papers/"><strong>honest past-papers guide</strong></a> shows where each conducting body publishes its own material — we link to the source instead of copying it.</p>
  <p><a class="btn ghost" href="/downloads/">Free model papers (PDF) →</a> <a class="btn ghost" href="/past-papers/">Past-papers guide →</a></p>
</section>
<section id="categories" class="band band-tint band-full reveal">
  <p class="eyebrow">05 · Test types</p>
  <h2>Every type of test</h2>
  <div class="cards">{_cat_cards}</div>
</section>
<section class="band reveal">
  <p class="eyebrow">06 · Honest answers</p>
  <h2>Questions, answered honestly</h2>
  {_faq_html}
</section>
<section class="band reveal">
  <p class="eyebrow">Preparing for MDCAT?</p>
  <h2>The 180-MCQ pattern, plus a routine that targets weak topics</h2>
  <p>Subject split, marking and passing marks on the <a href="/mdcat-paper-pattern/">MDCAT paper pattern page</a>, then the <a href="/how-to-prepare-for-mdcat/">timed-mock preparation routine</a> — free, no sign-up.</p>
</section>
<section class="band band-full closing reveal">
  <p class="eyebrow">Start now</p>
  <h2>Every test, every level, in one arena.</h2>
  <p>Pick a mock, sit it under the real clock, and leave knowing exactly which topics to revise next.</p>
  <p><a class="btn" href="#mocks">Start a free mock test</a></p>
  <p class="fine">Free in your browser, no sign-up. The mocks are original practice material written against published syllabi — not official papers, and a mock here never registers you for a real test.</p>
</section>""", FAQ_LD)

for _m in MOCKS:
    PAGES[f"mock/{_m['slug']}/index.html"] = mock_page(_m)

for _c in CATEGORIES:
    PAGES[f"{_c['slug']}/index.html"] = category_page(_c)
    for _t in _c.get("types", []):
        PAGES[f"{_c['slug']}/{_t['slug']}/index.html"] = type_page(_c, _t)

for _co in COUNTRIES:
    PAGES[f"{_co['slug']}/index.html"] = country_page(_co)

_progress_cats = json.dumps([{"slug": m["slug"], "name": m["name"], "cat": m["cat"], "catname": m["catname"]}
                             for m in MOCKS])

# Bookmarks section for /progress/: the page does NOT load engine.js, so
# this page-local script reads the "ta-bookmarks" store directly
# ({ "<bank-slug>": [authoredQuestionIndex, ...] }) and fetches each bank's
# JSON for the question text. (Plain string — interpolated into the
# progress f-string below so its JS braces survive.)
_BOOKMARKS_HTML = """
<section>
  <h2>Bookmarked questions</h2>
  <p class="small">Questions you saved with the ☆ button during a mock or practice session, kept in this browser only.</p>
  <div id="ta-bookmarks-root"><p class="small">Loading your bookmarks…</p></div>
</section>
<script>
(function () {
  var root = document.getElementById("ta-bookmarks-root");
  if (!root) return;
  var names = {};
  (window.TA_PROGRESS_CATS || []).forEach(function (m) { names[m.slug] = m.name; });
  var map = {};
  try { map = JSON.parse(localStorage.getItem("ta-bookmarks") || "{}"); } catch (e) { map = {}; }
  if (!map || typeof map !== "object" || Array.isArray(map)) map = {};
  var slugs = Object.keys(map).filter(function (s) { return Array.isArray(map[s]) && map[s].length; });
  root.innerHTML = "";
  if (!slugs.length) {
    var empty = document.createElement("div");
    empty.className = "note-box";
    empty.textContent = "No bookmarks yet — tap ☆ on any question to save it here.";
    root.appendChild(empty);
    return;
  }
  slugs.forEach(function (slug) {
    var box = document.createElement("div");
    box.className = "practice-box bookmarks-box";
    var h = document.createElement("h3");
    h.textContent = names[slug] || slug;
    box.appendChild(h);
    var list = document.createElement("div");
    list.className = "ta-bookmarks-list";
    box.appendChild(list);
    root.appendChild(box);
    fetch("/assets/data/" + slug + ".json").then(function (r) {
      if (!r.ok) throw new Error("bank missing");
      return r.json();
    }).then(function (bank) {
      map[slug].forEach(function (ix) {
        var q = bank.questions[ix];
        if (!q) return;
        var a = document.createElement("a");
        a.className = "bookmark-item";
        a.href = "/mock/" + slug + "/";
        a.textContent = (ix + 1) + ". " + q.q;
        list.appendChild(a);
      });
    }).catch(function () {
      map[slug].forEach(function (ix) {
        var d = document.createElement("div");
        d.className = "bookmark-item";
        d.textContent = "Question " + (ix + 1) + " — open the mock to view it";
        list.appendChild(d);
      });
    });
  });
})();
</script>
"""


# ---- Downloads hub + Past-papers guide (11 Dec 2026 SEO/query pass) ----
# Both pages are generated from the same DOWNLOADS / CATEGORIES data the exam
# pages use, so counts and links can never drift from what actually exists.
_dl_models = [k for k, d in DOWNLOADS.items() if d["kind"] == "Model paper"]
_dl_sheets = [k for k, d in DOWNLOADS.items() if d["kind"] != "Model paper"]
_dl_items = [{"@type": "ListItem", "position": i + 1, "name": DOWNLOADS[k]["title"],
              "url": BASE + "/downloads/" + DOWNLOADS[k]["file"]}
             for i, k in enumerate(_dl_models + _dl_sheets)]
_dl_ld = ('<script type="application/ld+json">' + json.dumps({
    "@context": "https://schema.org", "@type": "ItemList",
    "name": "Test Arena free model papers and study material (PDF)",
    "itemListElement": _dl_items}) + '</script>')
PAGES["downloads/index.html"] = page(
    "Free Model Papers PDF Download — Mock Tests in Print | Test Arena",
    f"Download {len(DOWNLOADS)} free PDFs: printable model papers for MDCAT, SAT, ACT, UCAT, NET, USAT, GRE, JEE and NEET mocks, formula sheets and a study-plan template. Original material, answer keys included, no sign-up.",
    "/downloads/", f"""
<section class="hero">
  <p class="kicker">Downloads · Free PDF · No sign-up</p>
  <h1>Model papers &amp; study material, <span>free to download</span></h1>
  <p class="lede">Every PDF here is Test Arena's own material, generated from the same question banks as the online mocks and labelled as ours on every page — never an official paper. Sit a model paper on paper under exam timing, then check the answer key and explanations at the end; or take the online mock and get marked in one second. Downloads start immediately — nothing is gated, delayed or emailed.</p>
  <div class="proof-row">
    <div class="proof-stat"><span class="num">{len(DOWNLOADS)}</span><span class="lbl">free PDFs</span></div>
    <div class="proof-stat"><span class="num">{len(_dl_models)}</span><span class="lbl">printable model papers</span></div>
    <div class="proof-stat"><span class="num">{sum(d.get("pages", 0) for d in DOWNLOADS.values())}</span><span class="lbl">pages, keys included</span></div>
  </div>
</section>
<section>
  <h2>Model papers — the mocks, in print</h2>
  <p>Each model paper carries the full question set of its online mock, in bank order, with the answer key and an explanation for every question on separate pages at the end. The online version adds the timer, auto-marking and weak-topic report: <a href="/#mocks">browse every live mock</a>.</p>
  <div class="dl-list">{''.join(_dl_card(k) for k in _dl_models)}</div>
  <h2>Formula sheets &amp; study plans</h2>
  <div class="dl-list">{''.join(_dl_card(k) for k in _dl_sheets)}</div>
  <h2>Looking for official past papers instead?</h2>
  <p>Official papers belong to the bodies that publish them, and most bodies' terms do not allow re-hosting — so we never copy them. Our <a href="/past-papers/">past-papers guide</a> shows, exam by exam, where the official material really lives and which of our pattern sets and model papers to sit meanwhile.</p>
</section>""", _dl_ld)

_pp_rows = ""
for _c in CATEGORIES:
    _slugs = _c.get("mocks") or ([_c["mock"]] if _c.get("mock") else [])
    _official = list(_c.get("official") or [])
    for _t in _c.get("types", []):
        _official += list(_t.get("official") or [])
    _seen, _off = set(), []
    for _label, _u, _note in _official:
        if _u not in _seen:
            _seen.add(_u); _off.append((_label, _u))
    _sets = " · ".join(
        f'<a href="/mock/{_s}/">{MOCK_BY_SLUG[_s]["name"]}</a>'
        + (" (past-paper pattern)" if mock_kind(MOCK_BY_SLUG[_s]) == "Past-Paper Pattern" else "")
        for _s in _slugs) or "Mocks in preparation"
    _off_html = " · ".join(f'<a href="{_u}" target="_blank" rel="noopener">{_label}</a>' for _label, _u in _off[:3]) or "See the exam page"
    _pp_rows += (f'<tr><th><a href="/{_c["slug"]}/">{_c["name"]}</a></th>'
                 f'<td>{_sets}</td><td>{_off_html}</td></tr>')
_pp_faq = [
    ("Does Test Arena host official past papers?",
     "No. Official papers belong to the conducting bodies, and their terms generally do not allow re-hosting. Where a body publishes official samples or past material free, we link to the body's own page from the exam page instead of copying the file."),
    ("What is a Past-Paper Pattern set?",
     "Original questions written by Test Arena in the style, mix and difficulty of the body's official free sample paper and past-paper patterns — credited on the exam page, never recalled or copied questions. Practice Bank sets are original questions written to the official blueprint."),
    ("How should I use past papers and mocks together?",
     "Use official material to learn exactly how the body asks questions, then use timed mocks and printable model papers to train pace and find weak topics. A past paper read with its key teaches content; a mock sat against the clock teaches exam performance."),
]
_pp_ld = ('<script type="application/ld+json">' + json.dumps({
    "@context": "https://schema.org", "@type": "FAQPage",
    "mainEntity": [{"@type": "Question", "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in _pp_faq]}) + '</script>')
PAGES["past-papers/index.html"] = page(
    "Past Papers — Where Official Papers Live, Honestly | Test Arena",
    "Looking for MDCAT, ECAT, PPSC, SAT or UCAT past papers? Where each conducting body publishes its official material, what Test Arena publishes instead (pattern sets and model papers), and how to use both. No copied papers, ever.",
    "/past-papers/", f"""
<section class="hero">
  <p class="kicker">Past papers · The honest guide</p>
  <h1>Past papers: <span>where they really live</span></h1>
  <p class="lede">Almost every student searches for past papers first — and almost every site that promises them is either copying a conducting body's files or selling recalled questions of unknown accuracy. Test Arena does neither. Official papers belong to the bodies that publish them; where a body publishes samples or past material free, we link to the body's own page. What we publish instead is built to be sat, not just read: timed mocks, past-paper-pattern sets modelled on the official samples, and printable model papers with keys and explanations.</p>
</section>
<section>
  <h2>Exam by exam: our sets and the official source</h2>
  <div class="table-scroll"><table class="data"><tr><th>Exam</th><th>Free practice sets here</th><th>Official material (body's own site)</th></tr>{_pp_rows}</table></div>
  <p class="small">Pattern facts and official links checked {CHECKED}. Bodies move pages and change rules between cycles — always confirm on the official site before you apply or sit a test.</p>
  <h2>How to use past papers properly</h2>
  <div class="steps">
    <div class="step"><strong>1 · Read the official pattern first</strong>Every exam page here states the conducting body's published pattern — questions, timing, marking — so a past paper never surprises you.</div>
    <div class="step"><strong>2 · Sit, don't skim</strong>A past paper or model paper only trains you under a clock. Print one from <a href="/downloads/">downloads</a> or take the online mock with its real timer.</div>
    <div class="step"><strong>3 · Mark by topic</strong>The score matters less than the split: our mocks report weak topics first, so the next study hour goes where the marks are.</div>
    <div class="step"><strong>4 · Re-sit after fixing</strong>Revise the weak topics, then sit a fresh set. Improvement you can measure in <a href="/progress/">My Progress</a> beats a folder of solved PDFs.</div>
  </div>
  <h2>Common questions</h2>
  {''.join(f"<h3>{q}</h3><p>{a}</p>" for q, a in _pp_faq)}
</section>""", _pp_ld)


# ---- MDCAT paper pattern (13 Dec 2026 slot: strongest mined question, dedicated page) ----
_mp_faq = [
    ("What is the MDCAT paper pattern?",
     "180 multiple-choice questions in 3 hours, paper-based, in English: Biology 81, Chemistry 45, Physics 36, English 9 and Logical Reasoning 9. Each correct answer earns 1 mark (180 marks total) and there is no negative marking. This is the pattern in PMDC's MDCAT Curriculum 2025, which PMDC confirmed applies to MDCAT 2026."),
    ("Is there negative marking in MDCAT?",
     "No. A wrong answer and a blank answer both score zero, so attempt every question — a guess can only gain marks, never lose them."),
    ("What are the MDCAT passing marks?",
     "55% for MBBS admission (99 of 180) and 50% for BDS admission (90 of 180), per the PMDC curriculum. Passing is only the floor — admission merit is competitive and counts your FSc marks too."),
    ("Are calculators allowed in MDCAT?",
     "No. Calculators and smart watches are prohibited in the examination centre, so practise Physics and Chemistry calculations by hand, at one minute per question."),
    ("Where can I take a free MDCAT mock test online with no sign-up?",
     "Here: Test Arena's MDCAT Biology mock (50 questions, 60 minutes) and MDCAT Chemistry mock (50 questions, 50 minutes) are free, timed, auto-marked with explanations, and need no account. They are subject sittings scaled from the real paper, stated honestly — not a full 180-question paper."),
]
_mp_ld = ('<script type="application/ld+json">' + json.dumps({
    "@context": "https://schema.org", "@type": "FAQPage",
    "mainEntity": [{"@type": "Question", "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in _mp_faq]}) + '</script>')
PAGES["mdcat-paper-pattern/index.html"] = page(
    "MDCAT Paper Pattern 2026 — 180 MCQs, No Negative Marking",
    "The MDCAT paper pattern as PMDC publishes it: 180 MCQs in 3 hours, Biology 81, Chemistry 45, Physics 36, English 9, Logical Reasoning 9, no negative marking, passing marks 99/180 MBBS and 90/180 BDS. Free mocks linked.",
    "/mdcat-paper-pattern/", f"""
<section class="hero">
  <p class="kicker">MDCAT · Paper pattern · Checked {CHECKED}</p>
  <h1>MDCAT paper pattern: <span>180 MCQs, 3 hours, no negative marking</span></h1>
  <p class="lede">Every MDCAT candidate in Pakistan sits the same national pattern, fixed by the Pakistan Medical &amp; Dental Council (PMDC). Below is that pattern exactly as PMDC publishes it — subject split, marking, passing marks — and how our free mocks scale from it, stated honestly.</p>
  <div class="proof-row">
    <div class="proof-stat"><span class="num">180</span><span class="lbl">MCQs · 180 marks</span></div>
    <div class="proof-stat"><span class="num">3 hrs</span><span class="lbl">1 minute per question</span></div>
    <div class="proof-stat"><span class="num">0</span><span class="lbl">negative marking</span></div>
  </div>
  <p class="small">✓ Free · ✓ No sign-up · ✓ Runs on your device — nothing uploaded · ✓ No watermark</p>
</section>
<section>
  <h2>Answer in 10 seconds</h2>
  <h3>What is the MDCAT paper pattern?</h3>
  <p>180 MCQs in 3 hours, paper-based: <strong>Biology 81 · Chemistry 45 · Physics 36 · English 9 · Logical Reasoning 9</strong>. One mark per correct answer.</p>
  <h3>Is there negative marking in MDCAT?</h3>
  <p><strong>No.</strong> Wrong and blank both score zero — never leave a circle empty.</p>
  <h3>What are the passing marks?</h3>
  <p><strong>99 of 180 (55%) for MBBS, 90 of 180 (50%) for BDS</strong> — the floor, not the merit cut-off.</p>
  <div lang="ur" dir="rtl">
    <h3>اردو میں خلاصہ</h3>
    <p>ایم ڈی کیٹ میں کل 180 سوالات ہوتے ہیں اور وقت 3 گھنٹے ہے: حیاتیات 81، کیمسٹری 45، فزکس 36، انگریزی 9 اور منطقی استدلال 9۔ منفی مارکنگ نہیں ہے، اس لیے ہر سوال ضرور حل کریں۔ ایم بی بی ایس کے لیے کم از کم 99 اور بی ڈی ایس کے لیے 90 نمبر درکار ہیں۔</p>
  </div>
  <h2>Subject-wise split</h2>
  <div class="table-scroll"><table class="data">
    <tr><th>Subject</th><th>MCQs</th><th>Share of paper</th><th>Free practice here</th></tr>
    <tr><td>Biology</td><td>81</td><td>45%</td><td><a href="/mock/mdcat-biology/">MDCAT Biology mock — 50 Qs, 60 min</a></td></tr>
    <tr><td>Chemistry</td><td>45</td><td>25%</td><td><a href="/mock/mdcat-chemistry/">MDCAT Chemistry mock — 50 Qs, 50 min</a></td></tr>
    <tr><td>Physics</td><td>36</td><td>20%</td><td>Mock in preparation — see <a href="/mdcat/">MDCAT hub</a></td></tr>
    <tr><td>English</td><td>9</td><td>5%</td><td>Mock in preparation</td></tr>
    <tr><td>Logical Reasoning</td><td>9</td><td>5%</td><td>Mock in preparation</td></tr>
    <tr><th>Total</th><th>180</th><th>100%</th><th>180 marks · 3 hours</th></tr>
  </table></div>
  <p class="small">Source: PMDC MDCAT Curriculum 2025, which PMDC confirmed applies to MDCAT 2026; checked {CHECKED}. PMDC also sets the difficulty mix at 15% easy, 70% moderate, 15% difficult. If a later PMDC notice changes any figure, that notice overrules this page — always confirm on PMDC's own site.</p>
  <h2>Marking, passing and test-day rules</h2>
  <ul class="notes">
    <li><strong>Marking:</strong> +1 per correct answer; wrong or blank = 0. No negative marking, so attempt all 180.</li>
    <li><strong>Passing:</strong> 55% (99/180) for MBBS, 50% (90/180) for BDS. Merit then combines MDCAT with your FSc marks — passing alone does not win a seat.</li>
    <li><strong>Format:</strong> paper-based, in English, answers marked on an answer sheet. Fill every bubble properly; an improperly filled bubble counts as incorrect.</li>
    <li><strong>Not allowed:</strong> calculators and smart watches in the centre — train hand calculation at one minute per question.</li>
    <li><strong>Pace:</strong> 180 questions in 180 minutes is exactly one minute each, including bubbling. Biology is 45% of the paper, so it deserves the largest share of your revision — and your mock time.</li>
  </ul>
  <h2>Real exam vs our mocks — honestly</h2>
  <p>We make this site, so here is the limit plainly: Test Arena does not yet offer a full 180-question, 3-hour MDCAT paper. What runs free today, with no sign-up, is the <a href="/mock/mdcat-biology/">Biology mock</a> (50 questions, 60 minutes) and the <a href="/mock/mdcat-chemistry/">Chemistry mock</a> (50 questions, 50 minutes) — original questions to the PMDC blueprint, timed, auto-marked, every answer explained, with the same no-negative-marking rule as the real test. Sit them back to back for a 100-question, 110-minute sitting, track weak topics in <a href="/progress/">My Progress</a>, and follow the <a href="/how-to-prepare-for-mdcat/">timed-mock preparation routine</a>. Printable model papers are in <a href="/downloads/">downloads</a>.</p>
  <p><button type="button" onclick="window.print()">Print / save this pattern sheet</button></p>
  <h2>Common questions</h2>
  {''.join(f"<h3>{q}</h3><p>{a}</p>" for q, a in _mp_faq)}
  <p class="small">Related: <a href="/mdcat/">MDCAT hub</a> · <a href="/how-to-prepare-for-mdcat/">How to prepare for MDCAT</a> · <a href="/ecat/">ECAT pattern</a> · <a href="/past-papers/">Past papers, honestly</a></p>
</section>""", _mp_ld)

PAGES["progress/index.html"] = page(
    "My Progress — Scores, Weak Topics & Trend | Test Arena",
    "Your Test Arena progress on this device: attempts, best and latest scores, weak topics and trend for every category — built from your own saved mock attempts. Free, no sign-up.",
    "/progress/", f"""
<section class="hero">
  <p class="kicker">My Progress · Saved on this device only</p>
  <h1>See your scores climb, <span>category by category</span></h1>
  <p class="lede">This page is built entirely from the mock attempts saved in this browser: how many you have taken, your best and latest score in each category, the weak topics still costing you marks, and whether you are improving. Free, no sign-up — nothing is uploaded, so the honest limit is that this history lives on this device only.</p>
</section>
<div id="progress-root">
  <p>Loading your progress…</p>
</div>
<script>window.TA_PROGRESS_CATS = {_progress_cats};</script>
<script src="/assets/js/progress.js" defer></script>
{_BOOKMARKS_HTML}
<section>
  <h2>Turn the scores into a plan</h2>
  <p>Your weak topics are only useful if they land on a calendar. The <a href="/plan/"><strong>exam-day plan</strong></a> spreads your category's full syllabus week by week up to your exam date — with your weakest topics scheduled first and repeated — and every saved attempt above has its own printable report.</p>
  <p><a class="btn ghost" href="/plan/">Make an exam-day plan →</a></p>
</section>""")

# ---- Exam-day plan: syllabus topics come from the banks themselves ----
import collections as _collections
_plan_data = []
for _m in MOCKS:
    with open(os.path.join(ROOT, "assets", "data", _m["slug"] + ".json"), encoding="utf-8") as _f:
        _bank = json.load(_f)
    _cnt, _order = _collections.Counter(), []
    for _q in _bank["questions"]:
        if _q["topic"] not in _cnt:
            _order.append(_q["topic"])
        _cnt[_q["topic"]] += 1
    _plan_data.append({"slug": _m["slug"], "name": _m["name"], "cat": _m["cat"],
                       "catname": _m["catname"],
                       "topics": [{"topic": _t, "count": _cnt[_t]} for _t in _order]})

PAGES["plan/index.html"] = page(
    "Exam-Day Plan — A Week-by-Week Topic Plan to Your Exam Date | Test Arena",
    "Pick a category and your exam date: Test Arena builds a week-by-week plan from the full syllabus topics in its question banks, with your weakest topics first when you have saved attempts. Free, printable, no sign-up.",
    "/plan/", f"""
<section class="hero">
  <p class="kicker">Exam-day plan · From the syllabus + your past scores</p>
  <h1>Your week-by-week plan <span>to exam day</span></h1>
  <p class="lede">Choose a category and the date of your real exam. The plan spreads that category's full syllabus — the topic list of its question bank — across the weeks you have left. If you have finished a mock in that category on this device, the topics you scored under 60% on are scheduled earliest and repeated once more. Plain rules, based on your past scores — and printable, so it can live on your wall.</p>
</section>
<div id="plan-root">
  <p>Loading the planner…</p>
</div>
<script>window.TA_PLAN_DATA = {json.dumps(_plan_data)};</script>
<script src="/assets/js/plan.js" defer></script>""")

# ---- Printable result report (per stored attempt; noindex, kept out of the sitemap) ----
PAGES["report/index.html"] = head(
    "Result Report — Your Stored Attempt, Printable | Test Arena",
    "A clean printable report of one of your stored Test Arena attempts: score, date and the per-topic breakdown, weakest first.",
    "/report/", breadcrumb_ld("Result Report", "/report/"), noindex=True) + f"""
<section class="hero">
  <p class="kicker">Result report · Saved on this device only</p>
  <h1>Your result <span>report</span></h1>
</section>
<div id="report-root">
  <p>Loading your report…</p>
</div>
<script>window.TA_PROGRESS_CATS = {_progress_cats};</script>
<script src="/assets/js/report.js" defer></script>""" + foot()

PAGES["about/index.html"] = page(
    "About Test Arena — Why We Build Working Mocks, Not PDFs",
    "Test Arena is a free practice site for Pakistan's tests and the world's big admission tests: timed, auto-marked mock tests with original questions and explanations, built against published syllabi and official blueprints.",
    "/about/", f"""
<section class="hero"><p class="kicker">About</p><h1>About <span>Test Arena</span></h1></section>
<section>
<p>Test Arena exists because of a gap anyone who has prepared for a big test knows well: the internet is full of past-paper PDFs and dead answer keys, and almost empty of tests you can actually <em>sit</em> — against a clock, with marking and feedback at the end. Incumbents publish files. We build the exam hall. The arena started with Pakistan's tests and now covers the SAT and ACT (United States), JEE Main and NEET-UG (India) and the GRE (worldwide); every exam is organised by country, then by exam, then by type — hub, types, mocks, model papers and material, never one jumbled list — with its conducting body's pattern stated and dated.</p>
<h2>How we work</h2>
<ul class="notes">
<li><strong>Original questions.</strong> Every question is written for Test Arena against the published syllabus of the test it prepares you for, modelled on past-paper patterns (2019–2026). We never copy an official paper and sell it back to you as a "mock".</li>
<li><strong>Real rules.</strong> Where the real test deducts marks (PPSC's 0.25), the mock deducts. Where it doesn't (MDCAT), the mock doesn't. The timer is the real discipline in both.</li>
<li><strong>Honest states.</strong> A category page lists a mock only when the mock runs. Everything else is labelled "in preparation" — no fake tests, no padded counts.</li>
<li><strong>Pattern facts, dated.</strong> Patterns and syllabi are stated as the testing bodies publish them and dated on each page ({CHECKED}).</li>
</ul>
<h2>What Test Arena is not</h2>
<p>{DISCLAIMER}</p>
</section>""")

PAGES["privacy/index.html"] = page(
    "Privacy — Test Arena",
    "Mock tests run entirely in your browser. No account, no uploaded answers — we neither need nor want them.",
    "/privacy/", """
<section class="hero"><p class="kicker">Privacy</p><h1>Privacy</h1></section>
<section>
<p>Every mock test on Test Arena runs entirely in your browser: your answers never leave your device. Your attempt history, your best scores and any unfinished test you may resume are stored only in your own browser's local storage, on your device — they are never sent to us. There is no account to create and we do not ask for names, phone numbers or any personal details. We do not collect, sell or share personal information. This site shows ads served by Adsterra; ad partners may use cookies to show and measure ads.</p>
</section>""")

PAGES["404.html"] = head("Page not found — Test Arena", "That page is not here.", "/404.html", noindex=True) + """
<section class="hero"><p class="kicker">Not found</p><h1>404 — <span>wrong arena</span></h1>
<p class="lede">That page does not exist. The mock tests do:</p>
<p><a class="btn" href="/#mocks">Open the mock tests</a></p></section>""" + foot()


def _relocate_ads(html):
    """Ads placement 16 Dec 2026: leader below hero / mid-page, Native near
    tool/result, 300 at page end; never stacked. Mirrors the live HTML."""
    def take(t, name):
        m = re.search(r'<div class="ad-slot[^"]*" data-slot="%s"></div>\n?' % name, t)
        return (t[:m.start()] + t[m.end():], m.group(0).strip()) if m else (t, None)
    def hero_close(t):
        m = re.search(r'<section class="hero[^"]*"[^>]*>', t)
        if not m: return None
        c = t.find("</section>", m.end())
        return c + len("</section>") if c >= 0 else None
    def before_h2_near(t, elem, frac):
        slots = [m.start() for m in re.finditer(r'data-slot=', t)]
        cands = [m.start() for m in re.finditer(r'<h2[^>]*>', t)
                 if all(abs(m.start() - x) > 1500 for x in slots)]
        if not cands: return t
        pos = min(cands, key=lambda s: abs(s - len(t) * frac))
        return t[:pos] + elem + "\n" + t[pos:]
        html, leader = take(html, "page-top")
    if leader:
        hc = hero_close(html)
        if hc and not re.search(r'data-slot=', html[hc:hc+700]):
            html = html[:hc] + "\n" + leader + "\n" + html[hc:]
        native = '<div class="ad-slot" data-slot="in-content"></div>'
        html = before_h2_near(html, native, 0.62)
        pos = [(m.group(1), m.start()) for m in re.finditer(r'data-slot="([^"]+)"', html)]
        if any(y - x < 800 for (a, x), (b, y) in zip(pos, pos[1:])):
            html, _ = take(html, "in-content")
    return html


def build():
    _titles = {}
    for _rel, _h in PAGES.items():
        _m = re.search(r"<title>(.*?)</title>", _h)
        _titles[_rel] = _m.group(1) if _m else _rel
    def _rel_of(path):
        return path.strip("/") + "/index.html" if path.strip("/") else "index.html"
    def _related(rel):
        parts = [p for p in rel.replace("index.html", "").split("/") if p]
        picks = []
        def add(path):
            r = _rel_of(path)
            if r in PAGES and r != rel and r not in picks:
                picks.append(r)
        if len(parts) == 2 and parts[0] == "mock" and parts[1] in MOCK_BY_SLUG:
            m = MOCK_BY_SLUG[parts[1]]; cat = CAT_BY_SLUG[m["cat"]]
            t = TYPE_BY_MOCK.get(parts[1])
            if t: add("/" + cat["slug"] + "/" + t["slug"] + "/")
            add("/" + cat["slug"] + "/")
            for s in (cat.get("mocks") or ([cat["mock"]] if cat.get("mock") else [])):
                if s != parts[1]: add("/mock/" + s + "/")
            for co in COUNTRIES:
                if co["name"] == cat.get("country", "Pakistan"): add("/" + co["slug"] + "/")
            add("/progress/"); add("/downloads/"); add("/past-papers/")
        elif len(parts) == 2 and parts[0] in CAT_BY_SLUG:
            cat = CAT_BY_SLUG[parts[0]]
            add("/" + cat["slug"] + "/")
            for t2 in cat.get("types", []):
                if t2["slug"] != parts[1]: add("/" + cat["slug"] + "/" + t2["slug"] + "/")
            for s in (TYPE_BY_MOCK and [k for k, v in TYPE_BY_MOCK.items() if v["slug"] == parts[1]]) or []:
                add("/mock/" + s + "/")
            for s in CLUSTERS.get(cat["slug"], []): add("/" + s + "/")
        elif len(parts) == 1 and parts[0] in CAT_BY_SLUG:
            cat = CAT_BY_SLUG[parts[0]]
            for t2 in cat.get("types", [])[:2]: add("/" + cat["slug"] + "/" + t2["slug"] + "/")
            for s in (cat.get("mocks") or ([cat["mock"]] if cat.get("mock") else []))[:2]: add("/mock/" + s + "/")
            for s in CLUSTERS.get(cat["slug"], [])[:1]: add("/" + s + "/")
            for co in COUNTRIES:
                if co["name"] == cat.get("country", "Pakistan"): add("/" + co["slug"] + "/")
        elif len(parts) == 1 and any(co["slug"] == parts[0] for co in COUNTRIES):
            co = [c for c in COUNTRIES if c["slug"] == parts[0]][0]
            for c in CATEGORIES:
                if c.get("country", "Pakistan") == co["name"]: add("/" + c["slug"] + "/")
        else:
            for p in ["/downloads/", "/past-papers/", "/pakistan/", "/usa/", "/india/", "/worldwide/", "/progress/"]:
                add(p)
        return picks[:5]
    for rel, html in PAGES.items():
        if rel not in ("index.html", "404.html"):
            _picks = _related(rel)
            _links = "".join(
                f'<li><a href="/{_pp.replace("index.html", "")}">{_titles[_pp].split(" — ")[0].split(" | ")[0]}</a></li>'
                for _pp in _picks)
            _block = f'<section><h2>Related pages</h2><ul class="notes">{_links}</ul></section>\n'
            html = html.replace('<div class="ad-slot" data-slot="page-bottom"></div>',
                                _block + '<div class="ad-slot" data-slot="page-bottom"></div>', 1)
        path = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        html = _relocate_ads(html)
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
    urls = [BASE + ("/" if rel == "index.html" else "/" + rel.replace("index.html", "")) for rel in PAGES if rel not in ("404.html", "report/index.html")]
    urls.append(BASE + "/how-to-prepare-for-mdcat/")  # standalone page, kept in sitemap across rebuilds
    _today = datetime.date.today().isoformat()
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sm += [f"<url><loc>{u}</loc><lastmod>{_today}</lastmod></url>" for u in sorted(urls)]
    _long = [(r, len(t)) for r, t in _titles.items() if len(t) > 75]
    if _long:
        print("WARNING titles >75 chars:", len(_long), "longest:", max(_long, key=lambda x: x[1]))
    sm.append("</urlset>")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(sm) + "\n")
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    print(f"Test Arena built: {len(PAGES)} pages (incl. 404)")


if __name__ == "__main__":
    build()
