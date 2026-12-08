# Test Arena — Phase 1 Deep Review, Workstream D: Full-Depth Competitor Comparison

**Date:** 8 December 2026 (Asia/Karachi) · **Method:** Web research only — `browser_search` + `browser_open` on public pages. No sign-ups, no owner's browser, no accounts created. Nothing in this file was tested inside a logged-in account unless explicitly said so.
**Scope:** thevu.app (owner's named experience reference), Testbook, IndiaBIX, Pakistan-specific rivals (PakMcqs, GoTest, SmartPrep, MCQStop), and one global benchmark (ExamTopics, with the TCS iON / NTA CBT screen as the exam-screen standard it and Testbook both point to).
**Honesty rule used throughout:** A number printed on a competitor's own homepage is a *claim*, not a fact. Every such number is labelled **(claimed, unverified)** where it matters, and §7 collects everything that could not be verified at all. Do not quote competitor marketing numbers in Test Arena copy as if they were audited.

---

## 0. Test Arena baseline (verified from the live site + repo, 8 Dec 2026)

So the gaps below are measured against what Test Arena actually does today, not against its aspirations:

- **9 timed mocks × 50 Q = 450 questions, every one explained:** PPSC GK (−0.25), FPSC GK, MDCAT Biology (no negative), ECAT Maths (+4/−1 shown as −0.25 ratio), CSS English, NTS GAT General, Armed Forces Initial (35 min), Inter Physics Cl.12, Matric Maths Cl.10.
- **Exam screen (from `assets/js/engine.js`):** countdown timer with auto-submit, free forward/back navigation, click-to-jump **question palette — but only 2 visual states** (answered / current). No *not-visited*, *not-answered*, or *marked-for-review* states. No flag/bookmark inside a mock. No sections within a mock. Resume of an unfinished attempt from localStorage. Confirm-dialogue if unanswered questions remain at Finish.
- **Practice mode:** per-topic, untimed, instant feedback; adaptive re-test built from weak topics (<60%) of the attempt just marked; spaced review queue (per task brief).
- **Results:** instant score, per-topic table weakest-first, full question-by-question review with explanation, printable report, attempt history + progress dashboard — **all in localStorage, this device/browser only** (the site says so honestly on its homepage).
- **Other:** exam-day plan generator, English/Urdu toggle, no sign-up, no upload, all client-side. Ads-supported (declared in FAQ).
- **Pattern honesty:** each category page states the official pattern it is built against; mocks are *slices* of the real papers (e.g. MDCAT mock = 50 Biology Q only, vs the real 180–200 Q full paper; PPSC mock = 50 Q vs the real 100 Q / 90 min paper). This is disclosed, but it is still the single biggest fidelity gap — see Gap #1.

---

## 1. thevu.app — "The VU World / VU Infinity" (owner's experience reference)

**What it actually is — important correction to the mental model:** thevu.app is **not** a PPSC/MDCAT/CSS mock-test platform. It is a subscription study platform for **Virtual University of Pakistan semester students** (midterms/finals for VU degree courses). Its overlap with Test Arena is *organisational UX*, not exam content. Treating it as a content rival would be a category error; treating it as an **experience reference** is exactly right.

### Model, from its public pages (homepage, /about/, /pricing/, /service-policy/, /terms-and-conditions/ — all fetched 8 Dec 2026)

| Dimension | What public pages show |
|---|---|
| Organisation | **Per-course → per-lecture.** 350+ VU courses (claimed, unverified). Every course is decomposed lecture-by-lecture into: official handout, short notes, short practice questions, long practice questions, practice MCQs, interactive mind map. This is the "one course, every artefact in one place" structure the owner cited. |
| Question bank | 54,000+ practice MCQs (claimed, unverified — /about/ counter; homepage gives no auditable breakdown). MCQ practice is lecture-wise with automated checking ("Automated MCQ Check"). |
| Timed mock fidelity | **Weak / unverified as a live feature.** "Timed mock exams" appears only in the /about/ roadmap text (Phase 4: "Integrated visual mind maps, timed mock exams, and personalized grade analytics"). No public page describes an exam-identical screen, palette, negative marking, or a mock catalogue. There is no evidence on public pages of a PPSC-style or VU-LMS-style (VULMS exam software) replica screen. |
| Negative marking | Not mentioned anywhere on public pages. |
| Solutions / explanations | AI-generated/assisted by its own admission: Service Policy § says parts of "notes, quizzes, answers and explanations are created or assisted by AI and may occasionally contain mistakes" and "do not replace official VU handouts." Explanations are also a product feature of the AI Buddy (ChatGPT-4o, claimed) — step-by-step solver for handout questions. |
| Per-topic analytics | Dashboard + "GPA Progress Tracker" + study streak (12-day streak shown on homepage) + Phase-4 "personalized grade analytics." Depth (per-lecture accuracy? time-per-question?) is **not described publicly — unverified**. |
| Bookmarks / flagging | **Not found on any public page fetched.** No bookmark feature is advertised. (Bookmarks *are* advertised by KIPS Virtual and by PakMcqs.org — see §4 — which may be where the pattern is most visible in the Pakistan market.) Mark thevu.app bookmarks as **unverified / not evidenced**. |
| Attempt history | Implied by dashboard/tracker/streak, not described in detail publicly — **unverified in depth**. |
| Mobile experience | Web platform; no native app found in this research for thevu.app itself. (A separate, unrelated "VU EXAM PREPARATION" Play Store app claims 500–700 papers / 15–20k questions — different product, do not conflate.) |
| Sign-up / paywall | **Account required even for free tier** (Service Policy: "Free features are available immediately after you create an account and verify your email"). Pricing (fetched from /pricing/): Monthly PKR 299 one-time; 6 months PKR 499; 1 year PKR 899. Free tier = handouts, syllabus guides, study groups only. Quizzes are in the *paid* Monthly tier ("Interactive topic-wise quizzes"); unlimited AI + offline notes download require 6-month tier. Payment via Card / JazzCash / Easypaisa / bank — local payment rails are a real Pakistan-market strength. |
| Ads | None observed in fetched text; monetisation is subscription, not ads. |
| Other differentiators | 24/7 AI tutor tuned to VU handouts (Roman Urdu or English), mind maps ("review 45 lectures in 15 minutes"), Notion & Drive sync, student community / study groups / messaging, subjective (short/long) question checking — a category Test Arena does not touch at all. |
| Trust posture | Explicitly independent, "not affiliated with Virtual University"; AI-error disclaimer is unusually honest. |

**What to steal from thevu.app:** (1) the *per-course/per-lecture completeness* feeling — for Test Arena the analogue is per-exam → per-topic completeness (every topic of PPSC GK visibly present, none silently missing); (2) streak + dashboard as a daily-return habit loop; (3) local payment rails *if* Test Arena ever charges (it should not copy the paywall itself — see §6); (4) Roman-Urdu-friendly explanation tone.
**What NOT to copy:** account-gating the core practice, AI-generated explanations without a human-checked label, and subscription pressure on students who can least pay.

---

## 2. Testbook (testbook.com) — the scale benchmark

India's government-exam test-series machine. Fetched: homepage + test-series pages + third-party analyses (flagged as such below).

| Dimension | Finding |
|---|---|
| Question bank / catalogue | Homepage (fetched 8 Dec): test series for **670+ exams**; individual series are enormous — e.g. SSC CHSL series: 2,366 total tests / 26 free; RRB NTPC Graduate: 955 tests / 10 free; CTET: 1,429 tests / 10 free. Testbook Pass marketing claims **1,50,000+ mock tests, 30,000+ previous-year papers, 1,000+ exams (claimed, unverified)** — the same Pass copy is pasted into every test-series FAQ, including irrelevant ones, which itself signals marketing-by-template. |
| Free vs paid split | **Brutal freemium: roughly 1% free.** 10 free of 955; 26 free of 2,366; 10 free of 1,429. Third-party analysis (deepaksood619.github.io competitor teardown, unverified) describes: free tier = 1–2 mocks per exam + basic notes + PYQs; paid test series adds full mocks, analytics, solution videos, leaderboards, All-India Rank. A 2026-12-05 comparison (claveprep.com) notes Testbook free tests allow **one attempt per free test**, paid pass ≈ ₹799/yr (struck from ₹1,199, login-gated offers), non-refundable. Treat prices as indicative, not verified at checkout (no sign-up was performed, per instructions). |
| Timed mock fidelity | **The gold standard Test Arena should measure against.** Testbook's core pitch is an interface "designed to mimic the interface of the real exams" — i.e. the TCS iON CBT screen used by SSC/RRB/banking: section tabs on top, countdown top-right, **question palette with the full 5-state legend** (not visited / not answered / answered / marked for review / answered + marked for review), *Save & Next* vs *Mark for Review & Next* as distinct actions, *Clear Response*, question-paper view. The 5-state palette semantics are documented verbatim in exam instruction PDFs hosted on Testbook's own blog CDN (fetched). Sectional + chapter + full-length + previous-year + "Live Test" (same test, same window, for everyone) types. Auto-submit on timeout. |
| Negative marking | Yes — per-exam marking schemes are replicated in the mocks (standard for Indian CBT clones; per-series detail sits behind the test flow and was not entered). |
| Solutions / explanations | Detailed solutions after every test; video solutions for difficult questions (paid); "most saved questions" sets — i.e. crowd-bookmarking turned into content. |
| Per-topic analytics | Deepest in this study: **All-India Rank + percentile (peer comparison), sectional weakness identification, time-management analysis (time per section/question vs toppers), accuracy-vs-speed, progress over time, personalised recommendations** ("Personal recommendation based on strong and weak areas"). This analytics layer — not the questions — is what the paid tier actually sells (claveprep's conclusion, and it matches Testbook's own Pass copy: "In-depth Performance Analysis" is a headline Pass benefit). |
| Bookmarks / flagging | Mark-for-review inside tests (exam semantics) + saved-questions collections outside them ("40 Most Saved Qs" appears as a named test type in the SSC CHSL series). |
| Attempt history | Yes, account-based, cross-device, with re-attempts (paid: unlimited re-attempts claimed for Pass). |
| Mobile | Native app is the primary surface (Pass sold as "App & Website"); 8+ languages for mocks (English, Hindi + Bengali, Marathi, Telugu, Tamil, Gujarati, Kannada, Odia, Punjabi depending on series) — multilingual at a scale Test Arena's EN/UR toggle only hints at. |
| Sign-up / paywall | Account required to do anything meaningful; free tests are a demo funnel. SuperCoaching (live classes) is a separate, much more expensive layer (third-party teardown: bundles ₹6,999–29,999/yr, unverified). |
| Ads | No third-party ad clutter observed — monetisation is subscription + course upsell, which is *inside* the product instead (persistent Pass/SuperCoaching promotion on every page). |
| Scale claims | "9.3+ Crore registered students, 242+ Crore tests attempted" on homepage — **claimed, unverified**, and internally inconsistent with the "1.8+ Crore students" line lower on the same page. A warning about trusting any platform's counters, including potentially Test Arena's own one day. |

**Lesson for Test Arena:** Testbook proves candidates pay (or at least register) for three things in order: (1) an exam-identical screen, (2) rank/percentile against other humans, (3) time-and-topic analytics. Its questions are widely described even by sympathetic reviewers as "large bank, uneven quality." Fidelity + analytics beat raw bank size.

---

## 3. IndiaBIX (indiabix.com) — the free-practice benchmark

| Dimension | Finding |
|---|---|
| Question bank | "Thousands" of solved MCQs across Arithmetic Aptitude, Data Interpretation, Verbal Ability, Logical/Non-Verbal Reasoning, GK & Current Affairs, engineering (Mech/Civil/ECE/EEE/CSE/Chem), programming (C/C++/C#/Java), HR/technical interview Qs, placement papers, puzzles/Sudoku. No single auditable total is published — any total would be **unverified**. Breadth across *aptitude* (not named exams) is its moat. |
| Timed mock fidelity | **Low, deliberately.** Online Tests are generic timed sets (a commonly cited shape: 20 Q / 30 min), not replicas of any exam's paper, sections, or screen. No question palette, no mark-for-review, no exam UI clone. Reviewers are explicit: "No mock tests matched to specific exam patterns; not designed for one particular exam." |
| Negative marking | **None evidenced.** Practice and online tests do not apply per-exam negative marking. |
| Solutions / explanations | **Its historic strength:** every practice question carries a worked explanation (e.g. full cost-price/gain-% working), plus an *Overview / formulas / solved examples* layer before the questions in each topic, plus a **per-question discussion forum** where learners argue the answer. Formula-first → example → drill is a learning scaffold Test Arena does not have (Test Arena explains *after* answering; IndiaBIX also teaches *before*). |
| Per-topic analytics | Minimal. Score at end of an online test; no persistent per-topic weakness tracking, no trend, no recommendation engine evidenced. Third-party "performance analysis" claims about IndiaBIX are generic SEO copy — **unverified**. |
| Bookmarks / flagging | None evidenced. |
| Attempt history | None evidenced without registration; registration exists but is **not mandatory** — the defining IndiaBIX trait: open a topic, start answering in seconds. |
| Mobile | Website is dated and text-dense; Android app exists (Play listing, updated Nov 2023 in sources seen), **no iOS app found**. Experience is "works everywhere, beautiful nowhere." |
| Sign-up / paywall | **Fully free, no paywall.** |
| Ads | **Ad-supported and distracting** (consistent across independent reviews: "ad-supported, which can be distracting"). Ads are the price of the free model here. |
| Content freshness | "Much of the content looks unchanged for years" (top5india review); no visible per-topic update dates. Trust is carried by longevity and volume, not by freshness signals. |

**Lesson for Test Arena:** IndiaBIX is the proof that *explanation quality + zero friction* builds a decade of traffic without any exam fidelity at all — and also the proof of its ceiling: the moment a candidate asks "will this feel like my PPSC paper, with −0.25?", IndiaBIX has no answer and Test Arena does. IndiaBIX's pre-question formula/overview pages are the one feature worth copying outright (Gap #7).

---

## 4. Pakistan-specific rivals

### 4a. PakMcqs (pakmcqs.com) — the incumbent archive

| Dimension | Finding |
|---|---|
| Question bank | Self-described "Pakistan's largest MCQs website." 40+ categories (GK, Pak Studies, Islamiat, English, Maths, Computer, Everyday Science, Physics/Chemistry/Biology, Pedagogy + Management, Engineering, Medical, Law, etc.), plus user-submitted MCQs ("Submit MCQs of your recent test") — a crowd-sourced past-paper memory bank no curated site can match for *repeated-question* coverage. No auditable total published — **unverified**. A separate newer property, pakmcqs.org, publishes per-category counts (GK 2,500+, Pak Studies 1,800+, English 2,200+, Maths 2,000+ …) — also **claimed, unverified**, and it is a *different site* from pakmcqs.com; do not merge their numbers. |
| Timed mock fidelity | **Essentially none on the main site.** The core unit is the *readable MCQ list page*: question, options, correct answer revealed on the page (the app description says "quiz answers are given directly"). That is revision reading, not a test. No timer/palette/negative-marking system is evidenced on pakmcqs.com category pages. pakmcqs.org (the namesake) advertises "Mock Tests — full length tests," bookmarks, leaderboards, points — a gamified layer the .com original does not show. |
| Negative marking | None evidenced. |
| Solutions / explanations | Correct answer shown; **explanations are generally absent/thin** compared with IndiaBIX/Test Arena — the model is answer-key, not teaching. (Consistent with its positioning as a bank, and with competitor critiques; per-question depth varies and a full audit was not possible from public sampling.) |
| Per-topic analytics | None on .com. The companion Quiz app claims "check your progress after completion of any quiz" (Play listing) — depth unverified. |
| Bookmarks / flagging | Not on .com web as fetched; pakmcqs.org advertises Bookmarks + Leaderboard + PDF notes prominently. |
| Attempt history | App-level progress only (claimed); no web history evidenced. |
| Mobile | ~90% mobile traffic per HypeStat's Chrome-UX data for pakmcqs.com (third-party estimate, unverified), yet **mobile Core Web Vitals fail badly: LCP ≈ 7.9s** (HypeStat/CrUX, fetched 8 Dec). It wins *despite* its performance, on SEO age and breadth. |
| Sign-up / paywall | Free; no paywall. |
| Ads | **Heavy.** A direct competitor's comparison (mcqsbase.com — biased source, treat as a claim, not a measurement) rates PakMcqs "Heavy ads / busier, more distractions" vs its own ad-free pitch. Independently, the fetched category pages are classic ad-supported WordPress density. Directionally credible, **not independently measured in this study** (no browser session was run). |

**Lesson:** PakMcqs owns the *search long tail* ("[topic] mcqs" × thousands of pages) and the *repeated-from-past-papers* expectation. Test Arena cannot out-archive it and should not try; it must out-*test* it.

### 4b. GoTest (gotest.com.pk) — the breadth utility

| Dimension | Finding |
|---|---|
| Coverage | PPSC/FPSC/NTS/SPSC, CSS, Armed Forces (Army/Navy/PAF incl. verbal/non-verbal intelligence), MDCAT/ECAT/LAT/HAT, **plus classes 5–12 chapter-wise tests for Punjab boards, date sheets, roll-number slips, results, merit lists and job pages.** It is a student *utility portal* with tests inside, not a test product with utilities attached. "Thousands of MCQs from past papers of UHS, UET, NUST" (claimed, unverified). |
| Timed mock fidelity | **Low.** The standard GoTest test unit (stated on its own subject pages): **"Every test contains more than 20 questions. Each question has an equal 2 marks. No negative marking. Answer hints and answer-check options are available."** — i.e. a generic quiz template applied to every exam, explicitly *without* the negative marking that defines PPSC. A competitor teardown (highyield.pk, biased but specific) confirms: "no mention of a timed mock-exam mode" on the homepage; some subject pages do claim "timed quizzes," so timed behaviour is **inconsistent/unverified per test**. |
| Negative marking | **Explicitly none** — a fidelity failure for PPSC/FPSC one-paper prep, and the clearest single contrast with Test Arena. |
| Solutions | "Hints" and answer-check during the test; post-test review claimed. Depth/consistency of explanations is **not detailed on its own homepage (unverified)**. |
| Analytics / history / bookmarks | "Progress tracking to improve weak areas" is claimed on subject pages; no dashboard, history model, or bookmark system is described publicly — **unverified in depth**. |
| Mobile / sign-up / ads | Free, no paywall described, works on any device (claimed). Classic ad-supported portal layout (portal breadth + jobs/results traffic is the ad model). |

**Lesson:** GoTest's moat is *everything-around-the-test* (results, date sheets, slips, jobs). Candidates arrive for a result and stay for a quiz. Test Arena has the exam-day plan but none of the high-frequency utility hooks (Gap #9).

### 4c. SmartPrep (smartprep.pk) — the strongest direct rival found

This is the competitor Test Arena should benchmark sprint-by-sprint. Public homepage fetched in full, 8 Dec 2026.

| Dimension | Finding |
|---|---|
| Question bank | **3,853 practice tests · 115,726 MCQs · 385 subjects/categories (claimed, unverified)** — but the per-exam breakdown on its own homepage exposes the shape: MDCAT 750 tests / 13,964 MCQs; ECAT 386 / 12,000; NUMS 225 / 7,500; LAW-GAT 114 / 3,072 — versus **PPSC 38 tests / 919 MCQs, FPSC 38 / 918, SPSC 38 / 919, KPPSC 38 / 919** (the identical 918–919 counts across four different commissions strongly suggest a shared generic pool relabelled per commission — an inference from its own published numbers, labelled as such). Also GRE/GMAT/IELTS/SAT/UCAT/PTE/TOEFL/IMAT sections. **Depth is entry-test-deep and job-test-shallow — the mirror image of where PPSC/FPSC candidates are underserved.** |
| Timed mock fidelity | Full timed mocks, "real exam pattern, exact question ratio," auto-submit at zero. LAW-GAT page shows the official syllabus split as percentages (Constitution 10%, Civil 20%…). Whether the *screen* has a palette / mark-for-review is **not described — unverified**. |
| Negative marking | Not stated on the homepage — **unverified** (critical omission for a PPSC product if absent; do not assume). |
| Solutions | "Every answer explained" is the headline promise; review shows correct answer + explanation for every item. Where a test is an official sample paper (HEC HAT, BFAP USAT), it uses the real questions + published keys — a trust device Test Arena (all-original questions) cannot copy directly but can echo with pattern-source dating. |
| Analytics | "Your dashboard tells you what to revise next" + weak-topic tracking — **but only with a free account** (name/email/password). Scoring is server-side. |
| Bookmarks / history | History = account-saved results, revisit-able reviews. Bookmarks/flagging not advertised — **unverified/absent on public pages**. |
| Mobile | Fully responsive claim + **share score on WhatsApp** — a Pakistan-native virality loop Test Arena lacks. |
| Sign-up / paywall | **100% free, forever (claimed); no sign-up needed to practise** — account only gates persistence. This *matches* Test Arena's model and beats it on persistence (cross-device, server-saved). |
| Ads | None visible in fetched homepage text; monetisation unclear — **unverified**. |
| Retention hooks | **Daily Challenge** (10 Q, same set for everyone today, compare with friends), "1,194 tests taken this month" social proof (claimed, unverified), exam-dates page. |

### 4d. MCQStop (mcqstop.com) — the configurable-practice rival

Worth one paragraph: free, no sign-up, localStorage-based like Test Arena (resume after reload/disconnect, works offline once loaded, serves unseen questions first). Its differentiators: **candidate-configured tests** — choose exam → full paper or single subject → **5/10/20/30/40/50/60 questions → 1/2/3 minutes per question**; explanations only for wrong/skipped in review (weaker than Test Arena's explain-everything); subject breakdown at results; and a **downloadable certificate at ≥60% on 20+ Q** — a shareable artefact Test Arena's printable report only partly matches. Its bank is transparently small (per-subject counts published: GK 160, English 180, Biology 113…) — proof that publishing honest small numbers is survivable. Negative marking: **not mentioned — unverified/absent**.

*(Also noted, not deep-dived: paktestpreparation.com — 51 tests / 24,162 questions claimed, full-length shapes closer to real papers, e.g. MDCAT 180 Q/180 min, PPSC 96 Q/86 min; educativz.com and parcha.danixsoft.com — new-generation clean, ad-free-leaning, explanation-per-option sites with spaced review (1/3/7 days) and study planners. The Pakistan market is quietly upgrading from the PakMcqs template; Test Arena is part of that wave, not alone in it.)*

---

## 5. Global benchmark: ExamTopics (examtopics.com) + the TCS/NTA screen standard

**Why this benchmark:** ExamTopics is the world's default "free question bank + community" for IT certifications, and its model isolates the one learning feature none of the Pakistan rivals have.

| Dimension | Finding |
|---|---|
| Model | Community-driven bank organised **by vendor → by exam → by topic** (secondary comparison, dumpsgate.com 2026-11-27, reports ~93 providers / 1,000+ exams claimed; ExamTopics' own totals are **unverified** in this study — its site was not directly fetched because examtopics.com blocks simple fetching; all ExamTopics specifics here are from secondary sources and are labelled accordingly). |
| The differentiator | **A discussion thread under every question.** Candidates vote/debate the correct answer, link official documentation, and flag wrong keys. Explanations are *socially verified*, not just author-asserted. Multiple independent reviews describe this as the platform's defining feature. |
| Exam screen | Online practice/test-engine mode exists (secondary sources); fidelity varies by exam and was **not verified first-hand**. The *screen standard* candidates actually train for in South Asia is the TCS iON/NTA CBT interface (see Testbook, §2): 5-state palette, Save & Next vs Mark for Review & Next, Clear Response, section tabs, server clock. That — not any one website — is the bar for "exam-identical." Pakistan's own computer-based tests (e.g. forces initial tests at AS&RCs, HEC ETC screens) follow the same conventions: palette + flag + per-question navigation. |
| Monetisation | Free browsing of questions; Pro ≈ $199.99 / 3 months (secondary source, unverified at checkout). |
| Lesson | (1) Per-question discussion/voting is a quality-and-retention engine a static site can approximate cheaply (e.g. "report this question" + published corrections log) without a backend. (2) Organisation by exam → topic with visible completeness is the shared skeleton of ExamTopics, thevu.app, and Testbook — Test Arena already has it; its deficit is depth per cell, not structure. |

---

## 6. Feature × competitor matrix

Legend: ● strong/present · ◐ partial/claimed-but-shallow · ○ absent/not evidenced · ? unverified from public pages. TA = Test Arena.

| Feature | TA | thevu.app | Testbook | IndiaBIX | PakMcqs | GoTest | SmartPrep | ExamTopics |
|---|---|---|---|---|---|---|---|---|
| Question bank (claimed) | 450, auditable ✓ | 54k ? | 150k tests ? | thousands ? | uncounted ? | thousands ? | 115,726 ? | 1,000+ exams ? |
| Full-length replica of real paper (real Q count + time) | ○ (50-Q slices) | ○ | ● | ○ | ○ | ○ | ◐ (pattern/ratio claimed) | ◐ |
| Exam-identical screen (palette, sections) | ◐ palette, 2 states | ? | ● TCS-style | ○ | ○ | ○ | ? | ◐ |
| Mark for review / flag in test | ○ | ? | ● | ○ | ○ | ○ | ? | ○ |
| Negative marking per real exam | ● (−0.25, +4/−1) | ○ | ● | ○ | ○ | ○ (explicitly none) | ? | n/a |
| Auto-submit + resume unfinished | ● both | ? | ● / ◐ | ◐ / ○ | ○ | ○ | ● / ? | ? |
| Explanations for **every** question | ● | ◐ AI, error-disclaimed | ● (+ video, paid) | ● worked | ○ answer-key | ◐ hints | ● claimed | ◐ community |
| "Why other options are wrong" | ○ | ○ | ◐ | ○ | ○ | ○ | ○ | ◐ via discussion |
| Pre-topic teaching (formulas/notes/overview) | ○ | ● notes+mind maps | ◐ notes (paid) | ● | ○ | ○ | ◐ notes claimed | ○ |
| Per-topic analytics (weak topics named) | ● | ◐ GPA/progress | ● | ○ | ○ | ◐ claimed | ● (account) | ○ |
| Time-per-question / pace analytics | ○ | ? | ● | ○ | ○ | ○ | ? | ○ |
| Rank / percentile vs other candidates | ○ | ○ | ● AIR + percentile | ○ | ◐ (.org leaderboard) | ○ | ○ | ○ |
| Attempt history | ● device-only | ◐ account | ● account | ○ | ◐ app | ? | ● account | ◐ account |
| Bookmarks / saved questions (outside test) | ○ | ? | ● saved-Q sets | ○ | ◐ (.org) | ○ | ? | ◐ |
| Adaptive weak-topic re-test | ● | ◐ AI quizzes (paid) | ● recommendations | ○ | ○ | ○ | ◐ dashboard prompt | ○ |
| Spaced review of mistakes | ● | ◐ streak/revision | ◐ | ○ | ○ | ○ | ? | ○ |
| Past papers / repeated-Q coverage | ○ (original Qs only) | ◐ VU past-paper problem it solves | ● 30k PYQs claimed | ◐ placement papers | ● crowd memory bank | ◐ claimed | ◐ official samples | ● (its whole model) |
| Daily challenge / streak / habit hook | ◐ streak via review queue only | ● streak | ● live tests | ○ | ○ | ○ | ● daily challenge | ○ |
| Custom test builder (length/time/subject mix) | ○ | ○ | ◐ sectional/chapter | ◐ topic tests | ○ | ○ | ○ | ◐ topic mode |
| Mobile experience | ● responsive, client-side | ◐ web | ● native app | ◐ dated + Android app | ◐ CWV fail (LCP 7.9s) | ◐ portal | ● + WhatsApp share | ◐ web |
| Languages | EN/UR toggle | EN/Roman-UR AI | 8+ languages | EN | EN (some UR) | EN/UR mix | EN | EN |
| Sign-up required to practise | **No** | **Yes (email-verified)** | Yes (effectively) | No | No | No | No | No (browse) |
| Paywall on core practice | **None** | **Yes (quizzes paid)** | **Yes (~99% locked)** | None | None | None | None claimed | Partial (Pro) |
| Ads intrusiveness | Low (in-flow, declared) | None (subscription) | None 3rd-party; heavy self-upsell | High (reviews agree) | High (competitor claim + layout) | Moderate portal ads | None observed ? | ? |
| Works offline / no-upload privacy | ● fully client-side | ○ | ○ | ○ | ○ | ○ | ○ server-scored | ○ |

---

## 7. Ranked gap list for Test Arena

Ordered by impact on a Pakistani exam candidate (PPSC/FPSC job aspirants and MDCAT/ECAT aspirants weighted highest — they have a dated, high-stakes, negative-marking or merit-cutoff paper in front of them). Effort: **S** = days, static-site friendly · **M** = a focused build (new data model / engine work) · **L** = content-scale or backend-scale programme.

| # | Gap | Why it matters to this candidate | Evidence it matters | Effort |
|---|---|---|---|---|
| 1 | **No full-length replica paper.** Every mock is 50 Q; the real PPSC paper is 100 Q/90 min, MDCAT is 180–200 Q/3–3.5 h, GAT is 100 Q, ECAT is 100 Q. Stamina, late-paper accuracy collapse, and time allocation across a *full* paper are never trained. | This is the #1 promise of every serious rival ("180 MCQ full mock simulator" is MDCAT.online's headline; Testbook sells full-length + sectional as separate products). A candidate who has only ever sat 45-minute tests meets the real paper's second hour untrained. | **M** (engine already supports any length; needs 2–4× question volume per flagship exam — content is the cost, code is not) |
| 2 | **Question-bank depth: 450 total.** SmartPrep claims 13,964 MDCAT MCQs alone; STEP claims 30,000; even MCQStop publishes ~160/subject. With 50 Q per mock and no unseen-question rotation, a repeater exhausts Test Arena in a weekend and starts memorising positions, not learning topics. | Repeat attempts are the core usage loop of every rival; memorised banks silently inflate scores and destroy the progress dashboard's meaning. | **L** (ongoing content programme; mitigate early with shuffle + rotation — engine already shuffles) |
| 3 | **Palette has only 2 states; no Mark for Review / flag.** Real CBT screens (TCS/NTA pattern, forces/HEC computer tests) train a specific triage skill: answer / skip / flag-and-return. Test Arena's palette shows answered vs current only — not-visited and not-answered look identical, and there is no flag to build a second pass around. | Testbook's entire fidelity pitch; the 5-state legend is printed in every Indian CBT instruction sheet (fetched from Testbook's own CDN). Thevu-style attempt management also assumes flag-and-return. | **S–M** (engine change: add flagged[] + 4 palette states + filter; no backend) |
| 4 | **No bookmarks / saved-questions set outside the test.** Candidates cannot build a personal "revise these 30" deck from across mocks. | thevu.app-model expectation (per-course saved practice), Testbook "Most Saved Qs" as a product, PakMcqs.org bookmarks, KIPS bookmarks — the pattern is everywhere except Test Arena. Spaced queue covers *wrong* answers only; bookmarks cover *important* ones — different jobs. | **S** (localStorage set + a Saved view reusing practice engine) |
| 5 | **No pace analytics: time-per-question / time-per-topic.** Results show *what* was wrong, never *where the minutes went*. PPSC's 90 min/100 Q and the Armed Forces 35-min speed test are pace exams as much as knowledge exams. | Testbook explicitly sells time-management analysis; Thervu-class apps show accuracy *and pace* by subject. Test Arena already timestamps the attempt — the data is uncollected, not unavailable. | **M** (record per-question dwell in engine; render in results/report) |
| 6 | **No peer context: no rank, percentile, or even "typical score" band.** A 62% means nothing to a candidate until they know the merit reality (MDCAT cutoffs, PPSC interview shortlist ratios). | All-India Rank is Testbook Pass's first-listed benefit. Test Arena cannot do live ranks without a backend — but it *can* publish honest static context: official past merit thresholds / qualifying marks per exam on results and category pages. | **S** for static merit-context bands; **L** (and a privacy-model change) for real ranks — **not recommended** |
| 7 | **No pre-topic teaching layer.** No formula sheets, no one-page topic notes, no solved examples before practice. A weak-topic verdict currently points to *more questions on the topic you already failed*, with nothing to re-learn from. | IndiaBIX's overview→examples→drill scaffold; thevu.app's notes/mind-maps per lecture; Educativz's printable night-before sheets. This is the gap that turns "weak topic" from a label into a fix. | **M** (one tight notes page per major topic, written once; no engine work) |
| 8 | **Single-subject mocks for entry tests.** MDCAT mock = Biology only; ECAT mock = Maths only. The real skill is switching subjects under one clock with the official weightage (Bio 68 / Chem 54 / Phys 54 / Eng 18 / Logic 6). Mixed-paper mocks exist only for PPSC/FPSC. | SmartPrep and MCQStop both offer full mixed papers *and* single-subject papers; PakTestPreparation lists full MDCAT 180 Q. Subject-sliced mocks understate the real paper's switching cost. | **M** (depends on Gap #2 content for Chem/Physics/English banks) |
| 9 | **No high-frequency utility hooks around the test.** No exam-date countdown per exam on the mock page, no date-sheet/result/job context, no daily challenge. Return visits depend on the candidate's discipline alone. | GoTest's whole traffic model (results + slips + jobs); SmartPrep's Daily Challenge + exam-dates page; thevu.app's streak. Test Arena has the plan generator — it is one hook where rivals have four. | **S** (daily 10-Q challenge reusing existing banks + per-exam countdown from already-published pattern pages) |
| 10 | **History dies with the browser.** Device-only storage is a privacy win (see §8) but a real loss: phone change / browser clear = entire attempt history, review queue and progress gone, with no export. | Every account-based rival (Testbook, SmartPrep, thevu.app) persists server-side. Test Arena can close 80% of this without any backend: **export/import history as a file** (download JSON / restore), consistent with its no-upload promise. | **S** |
| 11 | **No custom test builder.** Candidates cannot set length, time-per-question, or a subject mix ("give me 30 mixed GK+English in 25 minutes"). | MCQStop's configurability is its headline feature; Testbook's chapter/sectional tests serve the same job. Adaptive re-test covers one preset case only. | **M** (engine generalisation; banks are already topic-tagged) |
| 12 | **No per-question doubt / error-report channel.** If a key is wrong, the candidate has nowhere to push — and Test Arena has no signal to fix it. Original-question sites live or die on key accuracy. | ExamTopics' discussion/vote model is the extreme version; a static approximation — "Report this question" (mailto/form) + a public corrections log — buys most of the trust at none of the backend cost. | **S** |
| 13 | **No shareable result artefact with virality shape.** Printable report exists (good for a file), but there is no score-card image / WhatsApp-ready share — the channel Pakistani study groups actually run on. | SmartPrep: "share your score with friends on WhatsApp" is an FAQ-level feature; MCQStop's certificate is the same instinct. | **S** |
| 14 | **Urdu is a UI toggle, not a bilingual question layer.** Questions/explanations are not offered in Urdu per-question; PPSC papers themselves include Urdu as a *subject* and many candidates think in Urdu/Roman Urdu while testing in English. | Testbook mocks run in 8+ languages with mid-test switching; Thervu-class apps switch language *on any question, mid-test, without losing place*; thevu.app's AI explains in Roman Urdu. Full translation is expensive — but even Urdu explanations for the PPSC/FPSC GK banks would differentiate. | **L** (translation programme; start with explanations, one bank) |
| 15 | **No difficulty gradation visible to the candidate.** No easy/medium/hard tags, no "this mock is harder than the real paper" calibration. Candidates cannot tell a bad day from a hard set. | KIPS categorises quiz questions easy/medium/hard as a marketed feature; MDCAT's official 15/70/15 difficulty split is public — Test Arena's pattern pages could state each mock's intended split. | **S** (tag + disclose; tagging 450 Q is a content pass, not a build) |

**Deliberately NOT on the gap list:** live classes, video lectures, AI tutor chat, community forums, native apps. Every rival that has them pays for them with paywalls, accounts, or ad density. They are scope, not gaps, for a free static site — adding them would break the advantages in §8.

---

## 8. Where Test Arena already wins — honestly

1. **Negative-marking truthfulness.** Test Arena applies the *real* scheme per exam (−0.25 PPSC, +4/−1 ECAT, none MDCAT) and says so on the card before you start. GoTest — a top Pakistan rival — explicitly runs **no negative marking on anything**, including PPSC prep. PakMcqs and IndiaBIX do not apply it either. For a PPSC candidate, practising without −0.25 trains a guessing habit that costs real marks. This is Test Arena's single sharpest competitive edge and it is currently buried in small print.
2. **Zero-friction, zero-paywall, zero-account — for the *whole* product.** thevu.app gates quizzes behind a paid plan and email-verified registration; Testbook locks ~99% of its tests; ExamTopics pushes Pro. Test Arena's entire catalogue, analytics, adaptive re-test, spaced review, plan generator and printable report are free with no sign-up. Among Pakistan rivals only SmartPrep/MCQStop match the free claim — and SmartPrep needs an account for the dashboard Test Arena gives away device-locally.
3. **Explanations for every question, not just wrong ones.** MCQStop explains only wrong/skipped items in review; PakMcqs is largely answer-key-only; GoTest leans on hints. Test Arena explains all 450, right or wrong — the IndiaBIX standard, met on a Pakistan syllabus.
4. **Adaptive weak-topic re-test + spaced review, free, today.** Testbook reserves recommendation analytics for paid; KIPS sells AI weak-area quizzes; SmartPrep's dashboard prompt needs an account. Test Arena's results screen turns weak topics into a one-tap re-test immediately, and its review queue resurfaces mistakes on a schedule. Most free rivals in this study have *neither*.
5. **Privacy architecture nobody else offers:** all client-side, no uploads, history on-device, and — unusually — the site *states the limitation honestly* ("history is saved on this device only"). In a market of account-harvesting funnels, "nothing is uploaded anywhere" is a feature, and the honesty about pattern dates and original (not leaked/past-paper) questions is a trust posture only the newest Pakistan rivals (SmartPrep, Educativz, Parcha) share. PakMcqs/GoTest-era sites do not talk this way.
6. **Pattern fidelity in the small print:** per-exam time limits that reflect the real pace (Armed Forces 35 min for 50 speed questions), category pages that state the official pattern and the date it was checked, and mocks that *never list a test that does not run* — while SmartPrep's own numbers suggest relabelled generic pools for the four provincial commissions, and Testbook's Pass copy is pasted boilerplate across unrelated exams.
7. **Performance/UX hygiene vs the incumbents:** a focused, palette-based test screen vs PakMcqs' ad-dense list pages that fail mobile Core Web Vitals (LCP ≈ 7.9s per CrUX via HypeStat) and IndiaBIX's dated, forum-era layout. Test Arena *looks and feels like a test*; most Pakistan incumbents look like a blog with questions in it.
8. **English/Urdu toggle at all.** PakMcqs, GoTest, IndiaBIX and SmartPrep present essentially English-first interfaces. Test Arena's toggle — however incomplete per Gap #14 — is already ahead of every Pakistan rival except thevu.app's Roman-Urdu AI explanations.

---

## 9. Claims that could NOT be verified (do not repeat as fact)

| Claim | Source | Status |
|---|---|---|
| thevu.app: 54,000+ MCQs; 350+ courses; 6,000+ (homepage ticker) / 2,400+ (search snippet) students enrolled — the two student counts contradict each other | thevu.app /about/ + search results | **Unverified, internally inconsistent** |
| thevu.app has bookmarks, an exam-identical timed mock screen, and detailed attempt history (the owner's reference description) | Owner brief vs public pages | **Not evidenced on any public page fetched.** Timed mocks appear only as roadmap (Phase 4) language. Bookmarks not mentioned. Dashboard depth not described. These may exist behind the login — this study did not sign up, per instructions. |
| thevu.app uses "ChatGPT-4o" as its AI Buddy | thevu.app homepage | **Unverified** (self-declared model name) |
| Testbook Pass: 1,50,000+ mock tests, 30,000+ PYQs, 1,000+ exams; 9.3 crore registered students; 242 crore tests attempted; "1.8+ crore students" (same page) | testbook.com homepage + series FAQs | **Unverified marketing; student counts internally inconsistent** |
| Testbook paid prices (Pass ≈ ₹799/yr; test series ₹499–2,999; bundles to ₹29,999) and 13–15% free→paid conversion | claveprep.com (2026-12-05) + deepaksood619.github.io teardown | **Unverified** — third-party, login-gated at source, not checked at checkout |
| Testbook free tests limited to one attempt each | claveprep.com | **Unverified** (plausible, single source) |
| SmartPrep: 3,853 tests / 115,726 MCQs / 385 subjects; "1,194 tests taken this month"; negative marking in its mocks; palette/flag in its test screen; ad-free operation | smartprep.pk homepage | **Counts unverified; negative marking, palette and ads not stated/observed — unverified.** (The PPSC≈FPSC≈SPSC≈KPPSC ≈919-MCQ similarity *is* from its own published breakdown.) |
| PakMcqs is "Pakistan's largest MCQs website"; any total bank size for pakmcqs.com | pakmcqs.com self-description | **Unverified** — no auditable total published |
| PakMcqs.org per-category counts (GK 2,500+, etc.), leaderboard/bookmark depth | pakmcqs.org homepage | **Unverified**; also a distinct site from pakmcqs.com |
| PakMcqs "heavy ads / pop-ups" severity | mcqsbase.com competitor comparison | **Biased source — directionally consistent with layout/CWV evidence, not measured** |
| GoTest: "thousands of MCQs from past papers of UHS, UET, NUST"; "Pakistan's #1 free online testing platform"; depth of its progress tracking and explanations | gotest.com.pk | **Unverified**; its "no timed mock mode" critique comes from a competitor (highyield.pk) and its own pages inconsistently claim timed quizzes — **timed behaviour unverified per test** |
| MCQStop bank totals per subject (GK 160, Biology 113…) | mcqstop.com | Self-published and internally consistent, but **not independently audited** |
| IndiaBIX total question count; any IndiaBIX "performance analysis" feature | Various SEO reviews | **Unverified** — IndiaBIX publishes no total; analytics claims trace to generic third-party copy |
| ExamTopics: ~93 providers / 1,000+ exams; Pro $199.99/3 months; test-engine fidelity | dumpsgate.com comparison (2026-11-27) + review sites | **Unverified first-hand** — examtopics.com was not directly fetched in this study |
| KIPS/STEP/Maqsad/MDCAT.online bank sizes and fees (STEP 30,000+ MCQs; MDCAT.online 45,000+ MCQs + SM-2; KIPS PKR 45–75k) | Play listing, academy marketing, blog.clicks.com.pk ranking (which reads as sponsored for its #1 pick) | **Unverified marketing; the clicks.com.pk ranking in particular should not be quoted** |
| Thervu (thervu.in) feature set — palette, spaced revision, weak-area tests, bilingual per-question switching | thervu.in/features | Verified as *that site's own claims* — but note it is an **Indian (Tamil Nadu) product, not thevu.app**, despite the near-identical name appearing in the same search results. Do not merge the two in any later workstream. |

---

## 10. Sources (all fetched/searched 8 Dec 2026)

- thevu.app — homepage, /about/, /pricing/, /service-policy/, /terms-and-conditions/
- testbook.com — homepage; test-series pages (RRB NTPC, SSC CHSL, CTET, Railway PGT, Patna HC Stenographer via angular.testbook.com); CBT instruction PDFs on blogmedia.testbook.com / cdn.testbook.com (5-state palette, Save & Next / Mark for Review & Next)
- Third-party Testbook analyses: deepaksood619.github.io (competitor teardown), claveprep.com (paid-vs-free comparison, 2026-12-05)
- IndiaBIX: indiabix.com via top5india.com review (2026), codingasik.com domain analysis, newlearnknowledge.com section breakdown
- pakmcqs.com (category/app pages, Play listing), pakmcqs.org homepage, mcqsbase.com comparison (biased, flagged), hypestat.com CrUX/traffic data for pakmcqs.com
- gotest.com.pk — homepage, GK and Mathematics subject pages, PPSC Labour Officer page; highyield.pk comparison (biased, flagged)
- smartprep.pk homepage (full fetch); mcqstop.com online-test page (full fetch); paktestpreparation.com, educativz.com, parcha.danixsoft.com homepages (search-result depth)
- ExamTopics via dumpsgate.com comparison (2026-11-27) and exam-topics.net review — secondary only, flagged
- MDCAT market context: kipsvirtual.com course pages, STEP by PGC Play listing, maqsad.io comparison page, blog.clicks.com.pk ranking (flagged as marketing-like)
- Test Arena baseline: test-arena-1nz.pages.dev homepage (full fetch) + repo `assets/js/engine.js`, `assets/data/*.json`

*End of Workstream D. No site files were edited; this file is the only output.*
