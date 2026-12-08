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
import json, os, re

BASE = "https://test-arena-1nz.pages.dev"
ROOT = os.path.dirname(os.path.abspath(__file__))
CHECKED = "8 December 2026"
DISCLAIMER = ("Test Arena is a free practice site. Its mock tests are original practice material written "
              "against published syllabi and exam patterns — they are not official papers, and taking a mock "
              "here does not register you for any real test. Always confirm dates, fees and rules on the "
              "official site of the testing body before you apply.")

NAV = [("Mock tests", "/#mocks"), ("Test types", "/#categories"), ("By country", "/#countries"),
       ("My Progress", "/progress/"),
       ("Exam-day plan", "/plan/"),
       ("PPSC mock", "/mock/ppsc-general-knowledge/"),
       ("MDCAT mock", "/mock/mdcat-biology/"), ("Matric mock", "/mock/matric-maths/"), ("About", "/about/")]


def head(title, desc, path, ld_extra="", noindex=False):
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
<meta name="twitter:card" content="summary_large_image">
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
    # Smartlink: when this site's Adsterra Smartlink key exists, add the labelled
    # "Sponsored" footer link here (fleet pattern — see assets/js/ads.js config).
    return f"""<div class="ad-slot" data-slot="page-bottom"></div>
</main>
{sisters()}
<footer class="site-foot">
  <div class="site-foot-in">
  <p><strong>Test Arena</strong> — every type of test, every level, practised under a real clock. Facts checked {CHECKED}.</p>
  <p class="foot-note">{DISCLAIMER}</p>
  <p class="small"><a href="/about/">About</a> · <a href="/privacy/">Privacy</a> · <a href="/#all-our-websites">All our websites</a></p>
  </div>
</footer>
<script src="/assets/js/ads.js" defer></script>
<script>(function(){{if(!("IntersectionObserver" in window))return;var els=document.querySelectorAll(".reveal");if(!els.length)return;var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add("in");io.unobserve(e.target);}}}});}},{{threshold:.1}});els.forEach(function(el){{io.observe(el);}});}})();</script>
</body>
</html>
"""


def breadcrumb_ld(title, path):
    label = title.split(" — ")[0].split(" | ")[0]
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Test Arena", "item": BASE + "/"},
                {"@type": "ListItem", "position": 2, "name": label, "item": BASE + path}]}
    return '<script type="application/ld+json">' + json.dumps(data) + '</script>'


def page(title, desc, path, body, ld_extra=""):
    if path != "/":
        ld_extra = ld_extra + breadcrumb_ld(title, path)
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
    {"slug": "matric-maths", "name": "Matric Mathematics Mock (Class 10)",
     "cat": "matric", "catname": "Matric",
     "blurb": "50 objective MCQs on the Class 10 BISE syllabus — quadratics, variations, sets, statistics, circles and trigonometry — with full working for every answer.",
     "meta": "50 questions · 40 minutes · no negative marking"},
    {"slug": "ecat-mathematics", "name": "ECAT Mathematics Mock",
     "cat": "ecat", "catname": "ECAT",
     "blurb": "50 FSc-level mathematics MCQs — algebra, trigonometry, calculus, geometry, matrices and probability — with the ECAT's +4/−1 marking ratio switched on.",
     "meta": "50 questions · 50 minutes · −0.25 per wrong answer (the +4/−1 ratio)"},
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


def mock_page(m):
    kind = mock_kind(m)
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
  <p class="small">{note} Pattern facts: <a href="/{m['cat']}/">the {m['catname']} page</a>.</p>
</section>
<script src="/assets/js/engine.js" defer></script>"""
    return page(f"{m['name']} — Free Timed Mock Test | Test Arena",
                f"Take the free {m['name']} online: {m['meta']}. Timed, auto-marked, with a per-topic weak-area report and an explanation for every answer.",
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
     "title": "MDCAT Pattern & Syllabus — 200 MCQs, PMDC Rules, Free Biology Mock",
     "desc": "The MDCAT as PMDC publishes it: 200 MCQs, 3.5 hours, no negative marking, subject weights (Biology 68, Chemistry 54, Physics 54, English 18, Logic 6) — plus a free 50-question biology mock.",
     "lede": "One national test decides medical and dental admissions across Pakistan. The pattern is fixed by the Pakistan Medical & Dental Council (PMDC) — the only honest way to prepare for it is timed practice on that exact pattern.",
     "facts": [("Conducted by", "Pakistan Medical & Dental Council (PMDC) — a single national paper"),
               ("Total MCQs", "200, in 3 hours 30 minutes"),
               ("Subject weight", "Biology 68 · Chemistry 54 · Physics 54 · English 18 · Logical Reasoning 6"),
               ("Negative marking", "None — attempting every question costs nothing"),
               ("Passing marks", "Set by PMDC for each admission cycle — most recently 55% for MBBS and 50% for BDS admissions")],
     "syllabus": ["Biology: biological molecules, cell structure, microbiology, enzymes, bioenergetics, human physiology (digestion, respiration, circulation, immunity, coordination, reproduction), genetics, evolution",
                  "Plus Chemistry, Physics, English and Logical Reasoning units from the same PMDC syllabus"],
     "mock": "mdcat-biology"},
    {"slug": "ecat", "name": "ECAT",
     "title": "ECAT Pattern — UET Entry Test, 100 MCQs, +4/−1 Marking",
     "desc": "The UET combined engineering entry test (ECAT): 100 MCQs, 400 marks, +4 for a correct answer and −1 for a wrong one, across Mathematics, Physics, Chemistry and English.",
     "lede": "ECAT is the gate to UET and Punjab's public engineering universities — and the only major entry test here with punishing negative marking. Blank answers are a strategy in ECAT; guessing is a cost. The mathematics mock below runs on the same +4/−1 ratio, so the strategy lesson carries over exactly.",
     "facts": [("Conducted by", "University of Engineering & Technology (UET) Lahore — the combined entry test for public-sector engineering institutions in Punjab"),
               ("Total MCQs", "100, carrying 400 marks"),
               ("Marking", "+4 for each correct answer, −1 for each wrong answer — negative marking applies"),
               ("Subject weight", "Mathematics 30 · Physics 30 · Chemistry 30 · English 10"),
               ("Time", "100 minutes")],
     "syllabus": ["Mathematics, Physics and Chemistry from the FSc (Pre-Engineering) syllabus, plus English comprehension"],
     "mock": "ecat-mathematics"},
    {"slug": "university-entry-tests", "name": "University Entry Tests",
     "title": "University Entry Tests in Pakistan — NET, HAT, USAT & University Tests",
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
     "title": "PPSC Test Pattern — One-Paper MCQ Tests, 100 Questions, 90 Minutes",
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
     "title": "Army, Navy & PAF Initial Tests — Intelligence + Academic Pattern",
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
     "title": "USAT Pattern & Syllabus — HEC Undergraduate Studies Admission Test, 75 MCQs + Essays",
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
     "mocks": ["usat-engineering-mock", "usat-past-paper-pattern"]},
    {"slug": "hat", "name": "HAT",
     "title": "HAT Pattern & Syllabus — HEC Higher Education Aptitude Test, 100 MCQs",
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
     "mocks": ["hat-i-mock", "hat-past-paper-pattern"]},
    {"slug": "net", "name": "NET (NUST Entry Test)",
     "title": "NET Pattern — NUST Entry Test, 200 MCQs, Section Weights & Free Mocks",
     "desc": "The NUST Entry Test (NET-Engineering): 200 MCQs in 180 minutes — Mathematics 50%, Physics 30%, English 20%, no negative marking — the same paper for Engineering and BS Computer Science, plus free pattern-true mocks.",
     "lede": "NET is NUST's own admission test, held in four series a year, and your best score counts. One paper serves every Engineering programme AND Computing — there is no separate computer-science paper — and its weights are lopsided: half the paper is mathematics. The mocks below are built in exactly those weights, at practice length.",
     "facts": [("Conducted by", "National University of Sciences & Technology (NUST), Islamabad — conducted by NUST itself"),
               ("Who it is for", "Applicants to NUST undergraduate programmes. The NET-Engineering paper serves all Engineering & Technology and Computing & IT admissions, including BS Computer Science, BS Software Engineering, BS AI and BS Data Science"),
               ("Paper pattern", "200 MCQs · 200 marks · 180 minutes. NET-Engineering weights: Mathematics 50% (100 questions) · Physics 30% (60) · English 20% (40). Syllabus = SSC + HSSC (Matric/FSc) textbooks; English follows the SAT pattern"),
               ("Negative marking", "None — confirmed in NUST's official undergraduate brochure and FAQ"),
               ("Merit formula", "NET 75% + HSSC 15% + SSC 10%; your best score across attempts counts"),
               ("Sessions", "Four series per admission cycle (Series-1 to Series-4); one attempt per discipline per series, repeat attempts allowed. Computer-based (CBNET) at Islamabad & Quetta; paper-based (PBNET) at Karachi & Gilgit"),
               ("Official sample", "NUST's free official CBNET demo (ugadmissions.nust.edu.pk/demo) shows the interface and question style — it is a demo, not a full paper. NUST publishes no past papers")],
     "syllabus": ["Mathematics (FSc): algebra, functions, trigonometry, calculus (limits, derivatives, integrals), matrices, vectors, conic sections, sequences & series",
                  "Physics (FSc): mechanics, waves & oscillations, electricity & magnetism, thermodynamics, modern physics",
                  "English (SAT pattern): vocabulary in context, sentence correction, reading comprehension"],
     "mocks": ["net-engineering-mock", "net-past-paper-pattern"]},
    {"slug": "fast", "name": "FAST-NUCES Admission Test",
     "title": "FAST-NUCES Admission Test Pattern — 70% Mathematics, Sections & Free Mocks",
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
     "title": "SAT Pattern & Syllabus — Digital SAT Sections, Timing, Scoring & Free Full-Length Mocks",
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
     "mocks": ["sat-reading-writing", "sat-math"]},
]


MOCK_BY_SLUG = {m["slug"]: m for m in MOCKS}
CAT_BY_SLUG = {c["slug"]: c for c in CATEGORIES}


def mock_country(m):
    c = CAT_BY_SLUG.get(m["cat"], {})
    return c.get("country", "Pakistan")


def bank_qcount(slug):
    with open(os.path.join(ROOT, "assets", "data", slug + ".json"), encoding="utf-8") as f:
        return len(json.load(f)["questions"])


TOTAL_QUESTIONS = sum(bank_qcount(m["slug"]) for m in MOCKS)


def _mock_card(m):
    return (f'<a class="card" href="/mock/{m["slug"]}/"><span class="badge">{mock_kind(m)}</span>'
            f'<span class="card-title">{m["name"]}</span><span class="card-ex">{m["blurb"]}</span>'
            f'<span class="card-go">{m["meta"]} — start →</span></a>')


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
        live = " · ".join(f'<a href="/mock/{m["slug"]}/">{m["name"]}</a>' for m in MOCKS)
        mock_block = f"""<h2>Mock tests for this category</h2>
<div class="note-box"><strong>In preparation.</strong> Timed mocks for {c['name']} are being built and checked. We only list a mock when it actually runs — no fake tests. Live today: {live}.</div>"""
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
  {mock_block}
</section>"""
    return page(c["title"] + " | Test Arena", c["desc"], "/" + c["slug"] + "/", body)


# ------------------------------------------------------------ countries
# Country → Exam → sets. Pakistan is the deepest catalogue; the United States
# hub opens with the digital SAT. Every exam page states its conducting body
# and official pattern, checked and dated.
COUNTRIES = [
    {"slug": "pakistan", "name": "Pakistan",
     "title": "Pakistan Test Prep — PPSC, MDCAT, NET, USAT, HAT, FAST, CSS & More",
     "desc": "Every major test in Pakistan with its official pattern and free timed mocks: PPSC, FPSC, MDCAT, ECAT, CSS, NTS, NET (NUST), USAT, HAT (HEC), FAST-NUCES, armed forces, Matric and Inter.",
     "lede": "Pakistan is Test Arena's home ground and its deepest catalogue: commission tests, medical and engineering entry tests, university admission tests and board patterns — each with the conducting body's real pattern stated up front, then timed mocks and practice sets built to that pattern.",
     "blurb": "Commission, entry, university and board tests — PPSC, MDCAT, NET, USAT, HAT, FAST, CSS and more, each on its real pattern."},
    {"slug": "usa", "name": "United States",
     "title": "US Test Prep — Digital SAT Mocks on the College Board Pattern",
     "desc": "United States test preparation starting with the digital SAT: full-length Reading & Writing and Math section mocks on the official College Board blueprint — timed, auto-marked, explained. Free, no sign-up.",
     "lede": "Test Arena's worldwide catalogue opens with the test the whole world sits: the digital SAT. Both sections are here at full official length — Reading & Writing (54 questions, 64 minutes) and Math (44 questions, 70 minutes) — built to the College Board's published blueprint, with the official free practice sources credited on the SAT page. More US tests (ACT next) are on the published roadmap, not silently promised.",
     "blurb": "The digital SAT at full section length on the College Board blueprint — Reading & Writing and Math mocks, free."},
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
    return page(co["title"] + " | Test Arena", co["desc"], "/" + co["slug"] + "/", body)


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
    "Test Arena — Free Mock Tests for Every Exam: Pakistan & Worldwide (SAT, PPSC, MDCAT, NET)",
    "Timed, auto-marked mock tests with explanations and weak-topic reports — Pakistan (PPSC, MDCAT, ECAT, CSS, FPSC, NTS, NET, USAT, HAT, FAST) and worldwide (digital SAT). Free, in your browser, no sign-up.",
    "/", f"""
<section class="hero hero-home">
  <p class="eyebrow">Free mock tests · Timed · Auto-marked</p>
  <h1>Every test, every level, in one <span>arena.</span></h1>
  <p class="lede">Timed mock tests that mark themselves the second you finish, explain every answer, and show you exactly which topics are costing you marks — from PPSC and MDCAT in Pakistan to the digital SAT sat around the world.</p>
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
    <p class="hp-note">A taste of the real thing: these are 3 real questions from our live mocks, with the same instant feedback. The full mocks are 50 questions against a real clock. <span class="mini-src" id="mini-src"></span></p>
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
<section id="mocks" class="band band-tint band-full reveal">
  <p class="eyebrow">02 · Mock tests</p>
  <h2>Live mock tests</h2>
  <div class="cards">{_mock_cards}</div>
  <p class="small">Every mock is a complete, working test — timer, auto-marking, topic-by-topic report. If a test is listed here, it runs.</p>
</section>
<section id="countries" class="band reveal">
  <p class="eyebrow">03 · By country</p>
  <h2>Start from your country</h2>
  <p>Every exam lives under its country: who conducts it, who it is for, and the official pattern — then the practice sets built to that pattern.</p>
  <div class="cards">{_country_cards}</div>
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

PAGES["progress/index.html"] = page(
    "My Progress — Your Mock Scores, Weak Topics & Trend by Category | Test Arena",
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
<p>Test Arena exists because of a gap anyone who has prepared for a big test knows well: the internet is full of past-paper PDFs and dead answer keys, and almost empty of tests you can actually <em>sit</em> — against a clock, with marking and feedback at the end. Incumbents publish files. We build the exam hall. The arena started with Pakistan's tests and now covers the digital SAT for students everywhere; every exam is organised by country, with its conducting body's pattern stated and dated.</p>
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


def build():
    _titles = {}
    for _rel, _h in PAGES.items():
        _m = re.search(r"<title>(.*?)</title>", _h)
        _titles[_rel] = _m.group(1) if _m else _rel
    _order = [_r for _r in PAGES if _r not in ("index.html", "404.html")]
    for rel, html in PAGES.items():
        if rel not in ("index.html", "404.html"):
            _idx = _order.index(rel)
            _picks = [_order[(_idx + _k) % len(_order)] for _k in range(1, len(_order))][:5]
            _links = "".join(
                f'<li><a href="/{_pp.replace("index.html", "")}">{_titles[_pp].split(" — ")[0].split(" | ")[0]}</a></li>'
                for _pp in _picks)
            _block = f'<section><h2>Related pages</h2><ul class="notes">{_links}</ul></section>\n'
            html = html.replace('<div class="ad-slot" data-slot="page-bottom"></div>',
                                _block + '<div class="ad-slot" data-slot="page-bottom"></div>', 1)
        path = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
    urls = [BASE + ("/" if rel == "index.html" else "/" + rel.replace("index.html", "")) for rel in PAGES if rel not in ("404.html", "report/index.html")]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sm += [f"<url><loc>{u}</loc></url>" for u in sorted(urls)]
    sm.append("</urlset>")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(sm) + "\n")
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    print(f"Test Arena built: {len(PAGES)} pages (incl. 404)")


if __name__ == "__main__":
    build()
