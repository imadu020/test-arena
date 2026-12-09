/* Test Arena — headless end-to-end proof of the mock engine.
   Serves the built site locally, opens the PPSC mock in jsdom, starts the
   test, answers all 50 questions through the real UI (first 25 correct,
   last 25 deliberately wrong), finishes, and asserts the marked results,
   the per-topic table, the weak-topic report and the 50-item review.
   Expected PPSC score: 25 − 25×0.25 = 18.75 / 50. */
import { createRequire } from "module";
import http from "http";
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";

const require = createRequire(import.meta.url);
const { JSDOM } = require("/home/hatch/workspace/scholarship-platform/node_modules/jsdom");
const ROOT = path.dirname(fileURLToPath(import.meta.url)) + "/..";

const MIME = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css",
               ".json": "application/json", ".png": "image/png", ".svg": "image/svg+xml", ".txt": "text/plain" };
const server = http.createServer((req, res) => {
  let p = decodeURIComponent(req.url.split("?")[0]);
  if (p.endsWith("/")) p += "index.html";
  const file = path.join(ROOT, p);
  fs.readFile(file, (err, data) => {
    if (err) { res.writeHead(404); res.end("nf"); return; }
    res.writeHead(200, { "Content-Type": MIME[path.extname(file)] || "application/octet-stream" });
    res.end(data);
  });
});
await new Promise(r => server.listen(8137, r));

async function loadPage(urlPath, extra) {
  const html = await new Promise((resolve, reject) => {
    http.get("http://127.0.0.1:8137" + urlPath, res => {
      let d = ""; res.on("data", c => d += c); res.on("end", () => resolve(d));
    }).on("error", reject);
  });
  return new JSDOM(html, { url: "http://127.0.0.1:8137" + urlPath,
    resources: "usable", runScripts: "dangerously", pretendToBeVisual: true,
    /* jsdom has no window.fetch (real browsers do) — polyfill it for the harness */
    beforeParse(window) {
      window.fetch = (u, o) => fetch(new URL(u, window.location.href).href, o);
      window.scrollTo = window.scrollTo || function () {};
      window.confirm = () => true;
      if (window.HTMLElement) window.HTMLElement.prototype.scrollIntoView = function () {};
      if (extra) extra(window);
    } });
}
async function waitFor(fn, tries = 50) {
  for (let i = 0; i < tries; i++) { const v = fn(); if (v) return v; await new Promise(r => setTimeout(r, 200)); }
  return null;
}
const bank = JSON.parse(fs.readFileSync(ROOT + "/assets/data/ppsc-general-knowledge.json", "utf8"));
const sleep = ms => new Promise(r => setTimeout(r, ms));
let failures = 0;
const check = (name, ok) => { console.log((ok ? "PASS" : "FAIL") + "  " + name); if (!ok) failures++; };

try {
  const dom = await loadPage("/mock/ppsc-general-knowledge/");
  const { window } = dom;
  const doc = window.document;

  /* wait for the engine intro */
  let startBtn = null;
  for (let i = 0; i < 50 && !startBtn; i++) {
    await sleep(200);
    startBtn = [...doc.querySelectorAll("button")].find(b => b.textContent.includes("Start the mock test"));
  }
  check("intro loads with Start button", !!startBtn);
  check("intro shows 50 questions + negative marking",
    doc.getElementById("mock-root").textContent.includes("50 questions") &&
    doc.getElementById("mock-root").textContent.includes("Negative marking"));

  startBtn.click();
  await sleep(100);
  check("quiz renders question 1 with timer", !!doc.getElementById("ta-timer") &&
    doc.querySelector(".q-text").textContent === bank.questions[0].q);

  /* answer all 50 through the UI */
  for (let qi = 0; qi < 50; qi++) {
    const q = bank.questions[qi];
    const want = qi < 25 ? q.answer : (q.answer + 1) % 4; /* first half right, second half wrong */
    const opts = doc.querySelectorAll(".opt");
    if (opts.length !== 4) { check("4 options on Q" + (qi + 1), false); break; }
    opts[want].click();
    await sleep(10);
    if (qi < 49) {
      [...doc.querySelectorAll("button")].find(b => b.textContent.includes("Next")).click();
      await sleep(10);
    }
  }
  check("all 50 answered via UI", doc.querySelector(".q-count").textContent.includes("50 answered"));

  [...doc.querySelectorAll("button")].find(b => b.textContent.includes("Finish")).click();
  await sleep(150);

  const score = doc.querySelector(".score-big");
  check("results render with score hero", !!score);
  check("score is exactly 18.75 / 50 (25 right, 25 wrong × −0.25)",
    score && score.textContent.trim() === "18.75 / 50");
  check("score sub-line counts 25 correct / 25 wrong / 0 skipped",
    doc.querySelector(".score-sub").textContent.includes("25 correct") &&
    doc.querySelector(".score-sub").textContent.includes("25 wrong") &&
    doc.querySelector(".score-sub").textContent.includes("0 skipped"));
  const topicRows = doc.querySelectorAll("table.topics")[0].querySelectorAll("tr");
  check("topic table has header + 8 topic rows", topicRows.length === 9);
  check("weak-topic report names weak topics",
    doc.getElementById("mock-root").textContent.includes("Start revision here"));
  const reviews = doc.querySelectorAll(".review-item");
  check("review lists all 50 questions with explanations", reviews.length === 50 &&
    [...reviews].every(r => r.querySelector(".r-exp") && r.querySelector(".r-exp").textContent.length > 10));
  const rightCount = doc.querySelectorAll(".review-item.right").length;
  const wrongCount = doc.querySelectorAll(".review-item.wrong").length;
  check("review marks 25 right / 25 wrong", rightCount === 25 && wrongCount === 25);

  /* second page smoke test: MDCAT intro */
  const dom2 = await loadPage("/mock/mdcat-biology/");
  let ok2 = false;
  for (let i = 0; i < 50 && !ok2; i++) {
    await sleep(200);
    ok2 = dom2.window.document.getElementById("mock-root").textContent.includes("No negative marking");
  }
  check("MDCAT mock intro loads (no negative marking)", ok2);
  dom2.window.close();

  /* ---------- NEW (perfection pass): ECAT mock — practice mode, timed test, history, Urdu ---------- */
  const ecat = JSON.parse(fs.readFileSync(ROOT + "/assets/data/ecat-mathematics.json", "utf8"));
  const dom3 = await loadPage("/mock/ecat-mathematics/");
  const doc3 = dom3.window.document;
  const startBtn3 = await waitFor(() =>
    [...doc3.querySelectorAll("button")].find(b => b.textContent.includes("Start the mock test")));
  check("ECAT intro loads with Start button", !!startBtn3);
  check("ECAT intro shows the current no-negative-marking rule (UET Fall 2026)",
    doc3.getElementById("mock-root").textContent.includes("No negative marking"));

  /* Urdu toggle: UI strings switch, questions stay */
  const urBtn = [...doc3.querySelectorAll("button")].find(b => b.textContent.includes("اردو"));
  check("Urdu toggle offered on intro", !!urBtn);
  urBtn.click(); await sleep(60);
  const urStart = [...doc3.querySelectorAll("button")].find(b => b.textContent.includes("موک ٹیسٹ شروع کریں"));
  check("Urdu toggle switches the interface to Urdu", !!urStart);
  [...doc3.querySelectorAll("button")].find(b => b.textContent.trim() === "English").click();
  await sleep(60);

  /* practice mode: Differentiation topic (7 questions), instant feedback */
  const sel = doc3.querySelector(".topic-select");
  check("practice topic picker exists", !!sel);
  sel.value = "Differentiation";
  [...doc3.querySelectorAll("button")].find(b => b.textContent.includes("Start practice")).click();
  await sleep(60);
  const diffQs = ecat.questions.filter(q => q.topic === "Differentiation");
  check("practice renders first Differentiation question",
    doc3.querySelector(".q-text") && doc3.querySelector(".q-text").textContent === diffQs[0].q);
  doc3.querySelectorAll(".opt")[diffQs[0].answer].click();
  await sleep(60);
  check("practice gives instant feedback (right option marked + explanation shown)",
    !!doc3.querySelector(".opt.right") && !!doc3.querySelector(".practice-exp"));
  for (let pi = 1; pi < diffQs.length; pi++) {
    [...doc3.querySelectorAll("button")].find(b => b.textContent.includes("Next question")).click();
    await sleep(40);
    doc3.querySelectorAll(".opt")[0].click();
    await sleep(40);
  }
  [...doc3.querySelectorAll("button")].find(b => b.textContent.includes("Practice complete")).click();
  await sleep(120);
  check("practice summary renders a score out of 7",
    !!doc3.querySelector(".score-big") && /\/ 7$/.test(doc3.querySelector(".score-big").textContent.trim()));
  const hist1 = JSON.parse(dom3.window.localStorage.getItem("ta-hist-ecat-mathematics") || "[]");
  check("practice attempt saved to history", hist1.length >= 1 && hist1[0].mode === "practice");

  /* timed ECAT test from the practice summary screen: 20 right, 30 wrong -> 20 / 50
     (UET's Fall 2026 rules deduct nothing for a wrong answer — no negative marking) */
  [...doc3.querySelectorAll("button")].find(b => b.textContent.includes("Start the mock test")).click();
  await sleep(80);
  for (let qi = 0; qi < 50; qi++) {
    const q = ecat.questions[qi];
    const want = qi < 20 ? q.answer : (q.answer + 1) % 4;
    doc3.querySelectorAll(".opt")[want].click();
    await sleep(8);
    if (qi < 49) { [...doc3.querySelectorAll("button")].find(b => b.textContent.includes("Next")).click(); await sleep(8); }
  }
  [...doc3.querySelectorAll("button")].find(b => b.textContent.includes("Finish")).click();
  await sleep(150);
  const score3 = doc3.querySelector(".score-big");
  check("ECAT score is exactly 20 / 50 (20 right, 30 wrong × 0 — no negative marking)",
    score3 && score3.textContent.trim() === "20 / 50");
  check("ECAT topic table has header + 8 topic rows", doc3.querySelectorAll("table.topics")[0].querySelectorAll("tr").length === 9);
  const hist2 = JSON.parse(dom3.window.localStorage.getItem("ta-hist-ecat-mathematics") || "[]");
  check("timed attempt saved to history as a test", hist2.length >= 2 && hist2[0].mode === "test");
  check("history block renders on results", doc3.getElementById("mock-root").textContent.includes("previous attempts"));
  check("timed history entry saves per-topic results for the progress dashboard",
    Array.isArray(hist2[0].topics) && hist2[0].topics.length === 8 &&
    hist2[0].topics.every(t => typeof t.correct === "number" && typeof t.total === "number"));
  dom3.window.close();

  /* ---------- NEW (progress layer): /progress/ dashboard — surface links, empty + seeded states ---------- */
  const homeSrc = fs.readFileSync(ROOT + "/index.html", "utf8");
  check("homepage surfaces a My Progress entry",
    homeSrc.includes('href="/progress/"') && homeSrc.includes("My Progress"));
  const mockSrc = fs.readFileSync(ROOT + "/mock/ppsc-general-knowledge/index.html", "utf8");
  check("mock pages surface a My Progress entry",
    mockSrc.includes('href="/progress/"') && mockSrc.includes("My Progress"));

  /* empty state: a fresh browser has no ta-hist-* keys at all */
  const domP = await loadPage("/progress/");
  const emptyRoot = await waitFor(() => {
    const r = domP.window.document.getElementById("progress-root");
    return r && r.textContent.includes("Take a mock to see your progress here") ? r : null;
  });
  check("progress dashboard shows the honest empty state with no attempts", !!emptyRoot);
  check("progress dashboard labels history as saved on this device only",
    !!emptyRoot && emptyRoot.textContent.includes("Saved on this device only"));
  domP.window.close();

  /* seeded state: 3 PPSC test attempts (scores climbing, English weak) in the
     engine's own ta-hist-<slug> store + 1 old-style MDCAT entry with no topics */
  const seedTopic = (topic, correct, total) => ({ topic, total, correct, pct: Math.round((correct / total) * 100) });
  const seedPPSC = [
    { when: "2026-12-05T10:00:00.000Z", mode: "test", score: 35, max: 50, pct: 70,
      topics: [seedTopic("English", 4, 10), seedTopic("Mathematics", 9, 10)] },
    { when: "2026-12-03T10:00:00.000Z", mode: "test", score: 25, max: 50, pct: 50,
      topics: [seedTopic("English", 3, 10), seedTopic("Mathematics", 8, 10)] },
    { when: "2026-12-01T10:00:00.000Z", mode: "test", score: 20, max: 50, pct: 40,
      topics: [seedTopic("English", 2, 10), seedTopic("Mathematics", 7, 10)] }
  ];
  const seedMDCAT = [{ when: "2026-12-04T10:00:00.000Z", mode: "test", score: 22, max: 50, pct: 44 }];
  const domS = await loadPage("/progress/", (w) => {
    w.localStorage.setItem("ta-hist-ppsc-general-knowledge", JSON.stringify(seedPPSC));
    w.localStorage.setItem("ta-hist-mdcat-biology", JSON.stringify(seedMDCAT));
  });
  const seedRoot = await waitFor(() => {
    const r = domS.window.document.getElementById("progress-root");
    return r && r.textContent.includes("Attempts: 3 (3 mock tests, 0 practice)") ? r : null;
  });
  check("seeded dashboard renders per-category stats from stored history", !!seedRoot);
  const seedText = seedRoot ? seedRoot.textContent : "";
  check("seeded dashboard summary counts real attempts only (4 across 2 of 19 categories)",
    seedText.includes("4 attempts across 2 of 19 categories"));
  check("seeded dashboard shows PPSC best + latest score",
    seedText.includes("Best mock score: 35 / 50 (70%)") && seedText.includes("Latest: 35 / 50 (70%)"));
  check("seeded dashboard trend is Improving (latest mock 70% vs previous 50%)",
    seedText.includes("Improving") && seedText.includes("latest mock 70% vs previous 50%"));
  check("seeded dashboard names the weak topic from saved per-topic results (English 30%)",
    seedText.includes("Weak topics:") && seedText.includes("English (30%)") && !seedText.includes("Mathematics (80%)"));
  check("seeded dashboard is honest for old entries with no topic breakdown (MDCAT)",
    seedText.includes("no topic breakdown was saved") &&
    seedText.includes("finish one more mock test to see whether you are improving"));
  domS.window.close();

  /* ---------- NEW: resume an interrupted attempt (progress pre-seeded) ---------- */
  const mdcat = JSON.parse(fs.readFileSync(ROOT + "/assets/data/mdcat-biology.json", "utf8"));
  const progAnswers = new Array(50).fill(null);
  for (let i = 0; i < 3; i++) progAnswers[i] = mdcat.questions[i].answer;
  const prog = { answers: progAnswers, current: 3, leftSec: 3000,
                 order: Array.from({ length: 50 }, (_, i) => i) };
  const dom4 = await loadPage("/mock/mdcat-biology/", (w) => {
    w.localStorage.setItem("ta-prog-mdcat-biology", JSON.stringify(prog));
  });
  const doc4 = dom4.window.document;
  const resumeBtn = await waitFor(() =>
    [...doc4.querySelectorAll("button")].find(b => b.textContent.includes("Resume your unfinished attempt")));
  check("resume offered for an interrupted attempt", !!resumeBtn);
  resumeBtn.click(); await sleep(80);
  check("resume restores question 4 with 3 answered",
    doc4.querySelector(".q-count") && doc4.querySelector(".q-count").textContent.includes("Question 4 of 50") &&
    doc4.querySelector(".q-count").textContent.includes("3 answered"));
  dom4.window.close();

  /* ---------- NEW (Beyond Winners Wave A): adaptive re-test, review queue, plan, report ---------- */
  const { grade } = require(ROOT + "/assets/js/engine.js");
  const { computeReviewQueue } = require(ROOT + "/assets/js/progress.js");
  const { buildPlan } = require(ROOT + "/assets/js/plan.js");
  const DAY = 86400000;
  const NOW = Date.parse("2026-12-10T12:00:00.000Z");
  const agoISO = d => new Date(NOW - d * DAY).toISOString();
  const qEntry = (d, topics, mode) => ({ when: agoISO(d), mode: mode || "test", score: 10, max: 50, pct: 20, topics });
  const qTopic = (topic, correct, total) => ({ topic, total, correct, pct: Math.round((correct / total) * 100) });

  /* spaced review queue maths on seeded history dates:
     1st attempt -> due after 2 days; 2nd -> 5 days; 3rd+ -> 10 days */
  const queue = computeReviewQueue([{ slug: "s", name: "S", entries: [
    qEntry(3, [qTopic("A-once-3d", 1, 10)]),                       /* due (2d rule) */
    qEntry(1, [qTopic("B-once-1d", 1, 10)]),                       /* not due yet */
    qEntry(4, [qTopic("C-twice-4d", 1, 10)]), qEntry(9, [qTopic("C-twice-4d", 1, 10)]),   /* 5d rule: not due */
    qEntry(6, [qTopic("D-twice-6d", 1, 10)]), qEntry(9, [qTopic("D-twice-6d", 1, 10)]),   /* 5d rule: due */
    qEntry(9, [qTopic("E-thrice-9d", 1, 10)]), qEntry(12, [qTopic("E-thrice-9d", 1, 10)]), qEntry(15, [qTopic("E-thrice-9d", 1, 10)]), /* 10d: not due */
    qEntry(11, [qTopic("F-thrice-11d", 1, 10)]), qEntry(13, [qTopic("F-thrice-11d", 1, 10)]), qEntry(16, [qTopic("F-thrice-11d", 1, 10)]), /* 10d: due */
    qEntry(30, [qTopic("G-strong", 9, 10)]),                       /* >=60%: never queued */
    qEntry(30, [qTopic("H-practice-only", 0, 10)], "practice")     /* practice entries do not count */
  ] }], NOW);
  const byTopic = Object.fromEntries(queue.map(i => [i.topic, i]));
  check("review queue: weak topic is due 2 days after its first attempt",
    !!byTopic["A-once-3d"] && byTopic["A-once-3d"].due === true && byTopic["A-once-3d"].intervalDays === 2);
  check("review queue: weak topic is NOT due 1 day after its first attempt",
    !!byTopic["B-once-1d"] && byTopic["B-once-1d"].due === false);
  check("review queue: second attempt stretches the interval to 5 days (4d not due, 6d due)",
    byTopic["C-twice-4d"].intervalDays === 5 && byTopic["C-twice-4d"].due === false &&
    byTopic["D-twice-6d"].due === true);
  check("review queue: third attempt stretches the interval to 10 days (9d not due, 11d due)",
    byTopic["E-thrice-9d"].intervalDays === 10 && byTopic["E-thrice-9d"].due === false &&
    byTopic["F-thrice-11d"].due === true);
  check("review queue: strong topics and practice-only topics are never queued",
    !("G-strong" in byTopic) && !("H-practice-only" in byTopic));

  /* exam-day plan maths: covers every syllabus topic, weak first + repeated */
  const ppscTopics = [];
  { const seen = new Map();
    bank.questions.forEach(q => seen.set(q.topic, (seen.get(q.topic) || 0) + 1));
    seen.forEach((count, topic) => ppscTopics.push({ topic, count })); }
  const plan = buildPlan(ppscTopics, [{ topic: "English", pct: 30 }], "2026-12-07", "2027-01-04");
  const plannedTopics = plan.weeks.flatMap(w => w.topics);
  check("plan: 28 days out builds a 4-week plan", plan.weekCount === 4 && plan.weeks.length === 4);
  check("plan: covers ALL syllabus topics of the chosen category",
    ppscTopics.every(t => plannedTopics.includes(t.topic)));
  check("plan: weakest topic is scheduled in week 1 and repeated (appears exactly twice)",
    plan.weeks[0].topics.includes("English") &&
    plannedTopics.filter(t => t === "English").length === 2 &&
    plannedTopics.filter(t => t === "Pakistan Affairs").length === 1);
  check("plan: a past exam date is refused honestly",
    buildPlan(ppscTopics, [], "2026-12-07", "2026-12-01").error === "past");

  /* review queue + adaptive + report links on /progress/ (dates relative to real now) */
  const relISO = d => new Date(Date.now() - d * DAY).toISOString();
  const seedQueue = [{ when: relISO(3), mode: "test", score: 20, max: 50, pct: 40,
    topics: [{ topic: "English", total: 6, correct: 1, pct: 17 },
             { topic: "Pakistan Affairs", total: 10, correct: 9, pct: 90 }] }];
  const domQ = await loadPage("/progress/", (w) => {
    w.localStorage.setItem("ta-hist-ppsc-general-knowledge", JSON.stringify(seedQueue));
  });
  const queueRoot = await waitFor(() => {
    const r = domQ.window.document.getElementById("progress-root");
    return r && r.textContent.includes("Due for review today:") ? r : null;
  });
  check("progress page shows the spaced review queue with the due count",
    !!queueRoot && queueRoot.textContent.includes("Due for review today: 1 topic"));
  check("progress page due row offers one-tap practice for the due topic",
    !!queueRoot && [...queueRoot.querySelectorAll("a")].some(a =>
      (a.getAttribute("href") || "").includes("/mock/ppsc-general-knowledge/#practice=English")));
  check("progress page offers the adaptive re-test for the mock with weak topics",
    !!queueRoot && [...queueRoot.querySelectorAll("a")].some(a =>
      a.getAttribute("href") === "/mock/ppsc-general-knowledge/#adaptive"));
  check("progress page links each stored attempt to its printable report",
    !!queueRoot && [...queueRoot.querySelectorAll("a")].some(a =>
      a.getAttribute("href") === "/report/?m=ppsc-general-knowledge&i=0"));
  domQ.window.close();

  /* adaptive re-test via #adaptive: the set contains ONLY the weak topic */
  const domA = await loadPage("/mock/ppsc-general-knowledge/#adaptive", (w) => {
    w.localStorage.setItem("ta-hist-ppsc-general-knowledge", JSON.stringify(seedQueue));
  });
  const docA = domA.window.document;
  const firstTopic = await waitFor(() => docA.querySelector(".q-topic"));
  check("adaptive deep link starts a practice set immediately", !!firstTopic);
  const seenTopics = [];
  for (let step = 0; step < 20; step++) {
    const t = docA.querySelector(".q-topic");
    if (!t) break;
    seenTopics.push(t.textContent);
    docA.querySelectorAll(".opt")[0].click();
    await sleep(30);
    const nextB = [...docA.querySelectorAll("button")].find(b => b.textContent.includes("Next question"));
    if (nextB) { nextB.click(); await sleep(30); continue; }
    const doneB = [...docA.querySelectorAll("button")].find(b => b.textContent.includes("Practice complete"));
    if (doneB) { doneB.click(); await sleep(80); }
    break;
  }
  check("adaptive set contains ONLY weak-topic questions (English ×6, nothing else)",
    seenTopics.length === 6 && seenTopics.every(t => t === "English"));
  const histA = JSON.parse(domA.window.localStorage.getItem("ta-hist-ppsc-general-knowledge") || "[]");
  check("adaptive practice saves a per-topic history entry for its single weak topic",
    histA[0].mode === "practice" && histA[0].topics.length === 1 && histA[0].topics[0].topic === "English");
  domA.window.close();

  /* adaptive with no history: honest finish-a-mock-first state */
  const domE = await loadPage("/mock/mdcat-biology/#adaptive");
  const emptyNote = await waitFor(() => {
    const r = domE.window.document.getElementById("mock-root");
    return r && r.textContent.includes("Finish a mock first") ? r : null;
  });
  check("adaptive with empty history shows the honest 'finish a mock first' state", !!emptyNote);
  domE.window.close();

  /* results screen: adaptive button builds a set of exactly the just-marked weak topics */
  const matric = JSON.parse(fs.readFileSync(ROOT + "/assets/data/matric-maths.json", "utf8"));
  const zeroAnswers = new Array(50).fill(0);
  const expected = grade(matric, zeroAnswers);
  check("premise: answering option A throughout leaves weak topics in Matric Maths",
    expected.weak.length > 0);
  const domM = await loadPage("/mock/matric-maths/");
  const docM = domM.window.document;
  const startM = await waitFor(() =>
    [...docM.querySelectorAll("button")].find(b => b.textContent.includes("Start the mock test")));
  startM.click(); await sleep(80);
  for (let qi = 0; qi < 50; qi++) {
    docM.querySelectorAll(".opt")[0].click(); await sleep(6);
    if (qi < 49) { [...docM.querySelectorAll("button")].find(b => b.textContent.includes("Next")).click(); await sleep(6); }
  }
  [...docM.querySelectorAll("button")].find(b => b.textContent.includes("Finish")).click();
  await sleep(150);
  const retestBtn = [...docM.querySelectorAll("button")].find(b => b.textContent.includes("Re-test your weak topics"));
  check("results screen offers one-tap adaptive re-test of the weak topics", !!retestBtn);
  check("results screen links to the printable report of the attempt just saved",
    [...docM.querySelectorAll("a")].some(a => a.getAttribute("href") === "/report/?m=matric-maths&i=0"));
  retestBtn.click(); await sleep(80);
  const seenM = [];
  for (let step = 0; step < 60; step++) {
    const t = docM.querySelector(".q-topic");
    if (!t) break;
    seenM.push(t.textContent);
    docM.querySelectorAll(".opt")[0].click(); await sleep(20);
    const nextB = [...docM.querySelectorAll("button")].find(b => b.textContent.includes("Next question"));
    if (nextB) { nextB.click(); await sleep(20); continue; }
    break;
  }
  const expectedWeakNames = expected.weak.map(w => w.topic);
  const expectedCount = matric.questions.filter(q => expectedWeakNames.includes(q.topic)).length;
  check("results adaptive set contains ONLY the weak topics, weakest first, all of them",
    seenM.length === expectedCount && seenM.every(t => expectedWeakNames.includes(t)) &&
    seenM[0] === expectedWeakNames[0]);
  domM.window.close();

  /* exam-day plan page: builds a plan covering the whole PPSC syllabus */
  const domPlan = await loadPage("/plan/");
  const docPlan = domPlan.window.document;
  const buildBtn = await waitFor(() => docPlan.getElementById("plan-build"));
  check("plan page renders the planner form", !!buildBtn);
  docPlan.getElementById("plan-cat").value = "ppsc-general-knowledge";
  const examDate = new Date(Date.now() + 28 * DAY);
  docPlan.getElementById("plan-date").value =
    examDate.getFullYear() + "-" + String(examDate.getMonth() + 1).padStart(2, "0") + "-" + String(examDate.getDate()).padStart(2, "0");
  buildBtn.click(); await sleep(80);
  const planOut = docPlan.getElementById("plan-out").textContent;
  check("plan page covers every PPSC syllabus topic",
    ppscTopics.every(t => planOut.includes(t.topic)));
  check("plan page labels the schedule as week by week", planOut.includes("Week 1") && planOut.includes("Week 4"));
  domPlan.window.close();

  /* printable report: renders a stored attempt verbatim, weakest first */
  const seedReport = [{ when: "2026-12-05T10:00:00.000Z", mode: "test", score: 35, max: 50, pct: 70,
    topics: [{ topic: "Mathematics", total: 10, correct: 9, pct: 90 },
             { topic: "English", total: 10, correct: 3, pct: 30 }] }];
  const domR = await loadPage("/report/?m=ppsc-general-knowledge&i=0", (w) => {
    w.localStorage.setItem("ta-hist-ppsc-general-knowledge", JSON.stringify(seedReport));
  });
  const repRoot = await waitFor(() => {
    const r = domR.window.document.getElementById("report-root");
    return r && r.textContent.includes("35 / 50") ? r : null;
  });
  check("report renders the stored attempt's score verbatim", !!repRoot);
  const repText = repRoot ? repRoot.textContent : "";
  check("report shows the attempt date, mode and percentage",
    repText.includes("Mock test") && repText.includes("2026") && repText.includes("70% correct"));
  check("report lists topics weakest first (English 30% before Mathematics 90%)",
    repText.indexOf("English") > -1 && repText.indexOf("English") < repText.indexOf("Mathematics") &&
    repText.includes("Weak — revise this"));
  domR.window.close();
  const domR2 = await loadPage("/report/?m=ppsc-general-knowledge&i=0");
  const missRoot = await waitFor(() => {
    const r = domR2.window.document.getElementById("report-root");
    return r && r.textContent.includes("not saved on this device") ? r : null;
  });
  check("report is honest when the attempt is not stored on this device", !!missRoot);
  domR2.window.close();

  /* ---------- NEW (Phase 2 E1): flags, bookmarks, clear answer, filters, labels, practice save, guard, honesty notes ---------- */
  const { toggleBookmarkIn, reviewCounts } = require(ROOT + "/assets/js/engine.js");

  /* pure helpers: bookmark store round-trips, review counts are true */
  let bm = toggleBookmarkIn({}, "ppsc-general-knowledge", 3);
  bm = toggleBookmarkIn(bm, "ppsc-general-knowledge", 1);
  check("E1 pure: bookmark store adds indices sorted per bank",
    JSON.stringify(bm) === JSON.stringify({ "ppsc-general-knowledge": [1, 3] }));
  bm = toggleBookmarkIn(bm, "ppsc-general-knowledge", 3);
  bm = toggleBookmarkIn(bm, "ppsc-general-knowledge", 1);
  check("E1 pure: bookmark store removes indices and drops the empty bank key",
    JSON.stringify(bm) === "{}");
  const rc = reviewCounts(
    [{ picked: 0, isRight: true }, { picked: 1, isRight: false }, { picked: null, isRight: false }, { picked: null, isRight: false }],
    [true, false, true, false]);
  check("E1 pure: reviewCounts tallies all/right/wrong/skipped/flagged exactly",
    rc.all === 4 && rc.right === 1 && rc.wrong === 1 && rc.skipped === 2 && rc.flagged === 2);

  const unloadPrevented = (w) => {
    const ev = new w.Event("beforeunload", { cancelable: true });
    w.dispatchEvent(ev);
    return ev.defaultPrevented === true;
  };

  /* --- main E1 flow on a fresh PPSC attempt --- */
  const domF = await loadPage("/mock/ppsc-general-knowledge/");
  const docF = domF.window.document;
  const startF = await waitFor(() =>
    [...docF.querySelectorAll("button")].find(b => b.textContent.includes("Start the mock test")));
  check("E1: no beforeunload guard on the intro screen", !unloadPrevented(domF.window));
  startF.click(); await sleep(80);
  check("E1: beforeunload guard registers once a timed attempt is in progress", unloadPrevented(domF.window));

  /* flag Q1, then answer it correctly: palette must show answered+flagged */
  docF.querySelector(".flag-btn").click(); await sleep(40);
  docF.querySelectorAll(".opt")[bank.questions[0].answer].click(); await sleep(40);
  const pal1 = docF.querySelectorAll(".palette button")[0];
  check("E1: palette shows the answered+flagged state together",
    pal1.classList.contains("done") && pal1.classList.contains("flagged") && pal1.classList.contains("now"));
  check("E1: palette legend lists all five states",
    docF.querySelectorAll(".palette-legend .legend-item").length === 5 &&
    docF.querySelector(".palette-legend").textContent.includes("Answered + flagged") &&
    docF.querySelector(".palette-legend").textContent.includes("Not seen yet"));
  const progF = JSON.parse(domF.window.localStorage.getItem("ta-prog-ppsc-general-knowledge") || "{}");
  check("E1: flag persists into the saved attempt state (ta-prog.flags)",
    Array.isArray(progF.flags) && progF.flags[0] === true && progF.answers[0] === bank.questions[0].answer);
  const progFStr = domF.window.localStorage.getItem("ta-prog-ppsc-general-knowledge");

  /* bookmark Q2 (authored index 1, unshuffled) — store round-trips */
  [...docF.querySelectorAll("button")].find(b => b.textContent.includes("Next")).click(); await sleep(40);
  docF.querySelector(".bookmark-btn").click(); await sleep(30);
  check("E1: bookmark toggle writes ta-bookmarks keyed by bank + authored index",
    domF.window.localStorage.getItem("ta-bookmarks") === JSON.stringify({ "ppsc-general-knowledge": [1] }) &&
    domF.window.TestArenaBookmarks.has("ppsc-general-knowledge", 1) === true);
  docF.querySelector(".bookmark-btn").click(); await sleep(30);
  const bmOff = domF.window.localStorage.getItem("ta-bookmarks");
  check("E1: bookmark toggle off removes the entry", bmOff === "{}" || bmOff === null);
  docF.querySelector(".bookmark-btn").click(); await sleep(30);
  /* answer Q2 deliberately wrong, then finish: 1 right, 1 wrong, 48 skipped, 1 flagged.
     Since 9 Dec the Finish button opens the pre-submit check screen (the old
     native confirm dialog is gone): it must list the 48 unanswered + 1 flagged,
     and only "Finish now" reaches the results. */
  docF.querySelectorAll(".opt")[(bank.questions[1].answer + 1) % 4].click(); await sleep(40);
  [...docF.querySelectorAll("button")].find(b => b.textContent.includes("Finish")).click();
  await sleep(120);
  check("E1: Finish with unanswered/flagged questions opens the check screen, not results",
    !!docF.querySelector(".check-title") && !docF.querySelector(".score-hero") &&
    docF.body.textContent.includes("48 question(s) still unanswered") &&
    docF.body.textContent.includes("1 question(s) flagged for review") &&
    docF.querySelectorAll(".check-chip").length === 49);
  [...docF.querySelectorAll("button")].find(b => b.textContent.includes("Finish now")).click();
  await sleep(150);
  check("E1: results label the marks number unambiguously",
    docF.querySelector(".score-label") && docF.querySelector(".score-label").textContent.includes("Score (marks after deduction)"));
  check("E1: results label the accuracy number as % correct",
    docF.querySelector(".score-accuracy") && docF.querySelector(".score-accuracy").textContent.includes("% correct") &&
    docF.querySelector(".score-accuracy").textContent.includes("2%"));
  check("E1: beforeunload guard is removed once results render", !unloadPrevented(domF.window));

  /* review filters: chip counts true, show/hide exact */
  const chips = Object.fromEntries([...docF.querySelectorAll(".filter-chip")].map(c => [c.getAttribute("data-filter"), c]));
  check("E1: review filter chips carry true counts (All 50 / Wrong 1 / Skipped 48 / Flagged 1)",
    chips.all.textContent.includes("(50)") && chips.wrong.textContent.includes("(1)") &&
    chips.skipped.textContent.includes("(48)") && chips.flagged.textContent.includes("(1)"));
  const visibleItems = () => [...docF.querySelectorAll(".review-item")].filter(i => i.style.display !== "none");
  chips.wrong.click(); await sleep(30);
  check("E1: Wrong filter shows exactly the 1 wrong item",
    visibleItems().length === 1 && visibleItems()[0].getAttribute("data-cat") === "wrong");
  chips.skipped.click(); await sleep(30);
  check("E1: Skipped filter shows exactly the 48 skipped items",
    visibleItems().length === 48 && visibleItems().every(i => i.getAttribute("data-cat") === "skipped"));
  chips.flagged.click(); await sleep(30);
  check("E1: Flagged filter shows exactly the flagged item, marked in the review",
    visibleItems().length === 1 && visibleItems()[0].getAttribute("data-flagged") === "1" &&
    visibleItems()[0].textContent.includes("Flagged for review"));
  chips.all.click(); await sleep(30);
  check("E1: All filter restores all 50 review items", visibleItems().length === 50);
  /* bookmark from a review item (Q1, authored index 0) joins the same store */
  docF.querySelectorAll(".review-item")[0].querySelector(".bookmark-btn").click(); await sleep(30);
  check("E1: bookmarking from the review writes the same ta-bookmarks store",
    domF.window.localStorage.getItem("ta-bookmarks") === JSON.stringify({ "ppsc-general-knowledge": [0, 1] }));
  domF.window.close();

  /* flag survives a simulated reload: seed a fresh page with the saved attempt */
  const domFR = await loadPage("/mock/ppsc-general-knowledge/", (w) => {
    w.localStorage.setItem("ta-prog-ppsc-general-knowledge", progFStr);
  });
  const docFR = domFR.window.document;
  const resumeFR = await waitFor(() =>
    [...docFR.querySelectorAll("button")].find(b => b.textContent.includes("Resume your unfinished attempt")));
  check("E1: resume is offered after a reload with a flagged attempt saved", !!resumeFR);
  resumeFR.click(); await sleep(80);
  const palFR = docFR.querySelectorAll(".palette button")[0];
  check("E1: flag + answer survive reload/resume (palette + flag button state)",
    palFR.classList.contains("done") && palFR.classList.contains("flagged") &&
    docFR.querySelector(".flag-btn").getAttribute("aria-pressed") === "true");
  domFR.window.close();

  /* clear answer changes the grade exactly: a wrong pick (−0.25) cleared -> 0 / 50, not −0.25 */
  const domC = await loadPage("/mock/ppsc-general-knowledge/");
  const docC = domC.window.document;
  const startC = await waitFor(() =>
    [...docC.querySelectorAll("button")].find(b => b.textContent.includes("Start the mock test")));
  startC.click(); await sleep(80);
  docC.querySelectorAll(".opt")[(bank.questions[0].answer + 1) % 4].click(); await sleep(40);
  check("E1 premise: answering marks the question attempted",
    docC.querySelector(".q-count").textContent.includes("1 answered"));
  docC.querySelector(".clear-btn").click(); await sleep(40);
  check("E1: Clear answer un-answers the current question (counts as skipped)",
    docC.querySelector(".q-count").textContent.includes("0 answered") &&
    !docC.querySelectorAll(".palette button")[0].classList.contains("done"));
  [...docC.querySelectorAll("button")].find(b => b.textContent.includes("Finish")).click();
  await sleep(120);
  /* 49 unanswered -> the check screen opens first; finish from there */
  [...docC.querySelectorAll("button")].find(b => b.textContent.includes("Finish now")).click();
  await sleep(150);
  check("E1: cleared answer grades exactly as skipped (0 / 50, not −0.25)",
    docC.querySelector(".score-big") && docC.querySelector(".score-big").textContent.trim() === "0 / 50");
  domC.window.close();

  /* practice-mode save + resume (ECAT Differentiation, 7 questions) */
  const domP2 = await loadPage("/mock/ecat-mathematics/");
  const docP2 = domP2.window.document;
  await waitFor(() => [...docP2.querySelectorAll("button")].find(b => b.textContent.includes("Start the mock test")));
  check("E1: ECAT intro carries the current-rules marking honesty note",
    docP2.getElementById("mock-root").textContent.includes("Fall 2026") &&
    docP2.getElementById("mock-root").textContent.includes("no negative marking"));
  docP2.querySelector(".topic-select").value = "Differentiation";
  [...docP2.querySelectorAll("button")].find(b => b.textContent.includes("Start practice")).click();
  await sleep(60);
  docP2.querySelectorAll(".opt")[diffQs[0].answer].click(); await sleep(40);
  [...docP2.querySelectorAll("button")].find(b => b.textContent.includes("Next question")).click(); await sleep(40);
  docP2.querySelectorAll(".opt")[0].click(); await sleep(40);
  const pracSaved = JSON.parse(domP2.window.localStorage.getItem("ta-prac-ecat-mathematics") || "null");
  check("E1: practice progress is saved (ta-prac-<slug> with position + picks)",
    !!pracSaved && pracSaved.pos === 1 && Array.isArray(pracSaved.picks) &&
    pracSaved.picks[0] === diffQs[0].answer && pracSaved.picks[1] === 0 && pracSaved.list.length === 7);
  check("E1: no beforeunload guard in untimed practice mode", !unloadPrevented(domP2.window));
  const pracStr = domP2.window.localStorage.getItem("ta-prac-ecat-mathematics");
  domP2.window.close();
  const domP3 = await loadPage("/mock/ecat-mathematics/", (w) => {
    w.localStorage.setItem("ta-prac-ecat-mathematics", pracStr);
  });
  const docP3 = domP3.window.document;
  const resumePracBtn = await waitFor(() =>
    [...docP3.querySelectorAll("button")].find(b => b.textContent.includes("Resume saved practice")));
  check("E1: returning to the mock offers practice resume", !!resumePracBtn);
  resumePracBtn.click(); await sleep(60);
  check("E1: practice resume restores position 2 of 7 with the saved pick's feedback shown",
    docP3.querySelector(".q-count") && docP3.querySelector(".q-count").textContent.includes("question 2 of 7") &&
    !!docP3.querySelector(".opt.right") && !!docP3.querySelector(".practice-exp"));
  domP3.window.close();

  /* MDCAT honesty note on the engine-rendered intro */
  const domMD = await loadPage("/mock/mdcat-biology/");
  const mdNote = await waitFor(() => {
    const r = domMD.window.document.getElementById("mock-root");
    return r && r.textContent.includes("covers Biology only") ? r : null;
  });
  check("E1: MDCAT mock intro states Biology-only scope on the mock page itself",
    !!mdNote && mdNote.textContent.includes("Chemistry, Physics, English and Logical Reasoning"));
  domMD.window.close();
  window.close();
} finally {
  server.close();
}
console.log(failures === 0 ? "\nENGINE E2E: ALL CHECKS PASSED" : `\nENGINE E2E: ${failures} FAILURE(S)`);
process.exit(failures ? 1 : 0);
