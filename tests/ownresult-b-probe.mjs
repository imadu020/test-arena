/* Test Arena — OWN-RESULT MATRIX probe (Workstream B, Phase 1 deep review).
   For EVERY one of the 9 mocks, drives the REAL UI in jsdom through:
   MIXED (10 correct / 10 wrong / 30 skipped, full review-truth audit of all
   50 review items + per-topic table audit), ALL-CORRECT, ALL-WRONG,
   HALF-SKIPPED (25 correct / 25 skipped), RETAKE cleanliness, REFRESH
   (reload -> resume) and TIMER EXPIRY probes, then cross-checks the saved
   history against /progress/ and /report/.
   Expected scores are computed INDEPENDENTLY here from the bank JSON
   (+1 per correct, -bank.negative per wrong, skipped = 0) — never by
   calling the engine's own grade() for the expectation.
   Writes raw results to /tmp/ownresult-b-results.json. */
import { createRequire } from "module";
import http from "http";
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";

const require = createRequire(import.meta.url);
const { JSDOM } = require("/home/hatch/workspace/scholarship-platform/node_modules/jsdom");
const ROOT = path.dirname(fileURLToPath(import.meta.url)) + "/..";
const PORT = 8141;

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
await new Promise(r => server.listen(PORT, r));

const sleep = ms => new Promise(r => setTimeout(r, ms));
async function loadPage(urlPath, seed) {
  const html = await new Promise((resolve, reject) => {
    http.get(`http://127.0.0.1:${PORT}` + urlPath, res => {
      let d = ""; res.on("data", c => d += c); res.on("end", () => resolve(d));
    }).on("error", reject);
  });
  return new JSDOM(html, { url: `http://127.0.0.1:${PORT}` + urlPath,
    resources: "usable", runScripts: "dangerously", pretendToBeVisual: true,
    beforeParse(window) {
      window.fetch = (u, o) => fetch(new URL(u, window.location.href).href, o);
      window.scrollTo = window.scrollTo || function () {};
      window.confirm = () => true;
      if (window.HTMLElement) window.HTMLElement.prototype.scrollIntoView = function () {};
      if (seed) seed(window);
    } });
}
async function waitFor(fn, tries = 60, gap = 150) {
  for (let i = 0; i < tries; i++) { const v = fn(); if (v) return v; await sleep(gap); }
  return null;
}
const btn = (doc, txt) => [...doc.querySelectorAll("button")].find(b => b.textContent.includes(txt));
const fmt = s => String(Math.floor(s / 60)).padStart(2, "0") + ":" + String(s % 60).padStart(2, "0");
const fmtScore = n => String(Math.round(n * 100) / 100);

/* ---------- independent expectation (hand-computed from bank data) ---------- */
function expected(bank, answers) {
  const neg = bank.negative || 0;
  let score = 0, correct = 0, attempted = 0;
  const topics = {};
  bank.questions.forEach((q, i) => {
    const t = topics[q.topic] || (topics[q.topic] = { topic: q.topic, total: 0, correct: 0, attempted: 0 });
    t.total++;
    const p = answers[i];
    if (p != null) { attempted++; t.attempted++; if (p === q.answer) { correct++; t.correct++; score += 1; } else score -= neg; }
  });
  return { score: Math.round(score * 100) / 100, max: bank.questions.length, correct,
           attempted, skipped: bank.questions.length - attempted,
           pct: Math.round((correct / bank.questions.length) * 100),
           topics: Object.values(topics) };
}
const PATTERNS = {
  mixed:      bank => bank.questions.map((q, i) => i < 10 ? q.answer : i < 20 ? (q.answer + 1) % 4 : null),
  allCorrect: bank => bank.questions.map(q => q.answer),
  allWrong:   bank => bank.questions.map(q => (q.answer + 1) % 4),
  halfSkipped: bank => bank.questions.map((q, i) => i < 25 ? q.answer : null)
};

/* ---------- UI driver ---------- */
async function startFromIntro(doc) {
  const b = await waitFor(() => btn(doc, "Start the mock test"));
  if (!b) return false;
  b.click(); await sleep(30);
  return !!doc.querySelector(".q-text");
}
async function startFromResults(doc) {
  const again = await waitFor(() => btn(doc, "Take this mock again"));
  if (!again) return false;
  again.click(); await sleep(30);
  return startFromIntro(doc);
}
function cleanState(doc, bank) {
  const sel = doc.querySelector(".opt.sel");
  const timer = doc.getElementById("ta-timer");
  const qc = doc.querySelector(".q-count");
  return { noCarriedSelection: !sel,
           timerText: timer ? timer.textContent.trim() : null,
           timerFull: timer && timer.textContent.trim() === fmt(bank.minutes * 60),
           zeroAnswered: !!qc && qc.textContent.includes("0 answered"),
           onQuestion1: !!qc && qc.textContent.includes("Question 1 of 50") };
}
async function runPattern(doc, bank, answers) {
  for (let i = 0; i < answers.length; i++) {
    if (answers[i] == null) continue;
    /* navigate to question i via the palette (buttons labelled 1..50) */
    const pal = doc.querySelectorAll(".palette button");
    if (pal[i]) { pal[i].click(); await sleep(2); }
    const opts = doc.querySelectorAll(".opt");
    opts[answers[i]].click(); await sleep(2);
  }
  btn(doc, "Finish").click();
  await sleep(120);
  /* 9 Dec: Finish with unanswered/flagged questions opens the pre-submit
     check screen (replaces the old confirm dialog) — finish from there */
  if (doc.querySelector(".check-title")) {
    btn(doc, "Finish now").click();
    await sleep(120);
  }
  const big = doc.querySelector(".score-big");
  const sub = doc.querySelector(".score-sub");
  const topicRows = [];
  const tbl = doc.querySelector("table.topics");
  if (tbl) [...tbl.querySelectorAll("tr")].slice(1).forEach(tr => {
    const td = [...tr.querySelectorAll("td")].map(x => x.textContent.trim());
    topicRows.push({ topic: td[0], correctTotal: td[1], pct: td[2], verdict: td[3] });
  });
  const hist = JSON.parse(doc.defaultView.localStorage.getItem("ta-hist-" + bank.slug) || "[]");
  return { displayed: big ? big.textContent.trim() : null,
           sub: sub ? sub.textContent.trim() : null,
           topicRows, histTop: hist[0] || null, histLen: hist.length };
}
function auditTopics(exp, rows) {
  const problems = [];
  let sumC = 0, sumT = 0;
  const byName = Object.fromEntries(rows.map(r => [r.topic, r]));
  if (rows.length !== exp.topics.length) problems.push(`topic row count ${rows.length} != ${exp.topics.length}`);
  for (const t of exp.topics) {
    const r = byName[t.topic];
    if (!r) { problems.push("missing topic row " + t.topic); continue; }
    const wantCT = `${t.correct} / ${t.total}`;
    const wantPct = Math.round((t.correct / t.total) * 100) + "%";
    if (r.correctTotal !== wantCT) problems.push(`${t.topic}: shown ${r.correctTotal} want ${wantCT}`);
    if (r.pct !== wantPct) problems.push(`${t.topic}: shown pct ${r.pct} want ${wantPct}`);
    sumC += t.correct; sumT += t.total;
  }
  if (sumC !== exp.correct || sumT !== exp.total) problems.push("topic sums do not equal totals");
  return problems;
}
function auditReview(doc, bank, answers) {
  const problems = [];
  const items = doc.querySelectorAll(".review-item");
  if (items.length !== 50) return [`review item count ${items.length} != 50`];
  items.forEach((item, i) => {
    const q = bank.questions[i];
    const picked = answers[i];
    const isRight = picked != null && picked === q.answer;
    const qEl = item.querySelector(".r-q");
    if (!qEl || qEl.textContent !== `${i + 1}. ${q.q}`) problems.push(`Q${i + 1}: question text mismatch`);
    if (item.classList.contains("right") !== isRight) problems.push(`Q${i + 1}: right/wrong class wrong`);
    const ans = item.querySelector(".r-ans");
    const txt = ans ? ans.textContent : "";
    const wantRight = `right answer: ${"ABCD"[q.answer]}. ${q.options[q.answer]}`;
    if (!txt.includes(wantRight)) problems.push(`Q${i + 1}: correct answer not shown truthfully`);
    if (picked != null && !isRight) {
      const wantPick = `you picked ${"ABCD"[picked]}. ${q.options[picked]}`;
      if (!txt.includes(wantPick)) problems.push(`Q${i + 1}: REVIEW LIE — picked ${"ABCD"[picked]} but review says: ${txt}`);
      if (!txt.includes("✗ Wrong")) problems.push(`Q${i + 1}: wrong pick not tagged Wrong`);
    } else if (isRight) {
      if (!txt.includes("✓ Correct")) problems.push(`Q${i + 1}: right pick not tagged Correct`);
      if (txt.includes("you picked")) problems.push(`Q${i + 1}: right pick wrongly shows 'you picked'`);
    } else {
      if (!txt.includes("✗ Skipped")) problems.push(`Q${i + 1}: skipped not tagged Skipped`);
    }
    const exp = item.querySelector(".r-exp");
    if (!exp || exp.textContent !== q.explain) problems.push(`Q${i + 1}: explanation mismatch`);
  });
  return problems;
}

/* ---------- main matrix ---------- */
const SLUGS = ["ppsc-general-knowledge", "fpsc-general-knowledge", "mdcat-biology", "ecat-mathematics",
  "css-english", "nts-gat-general", "army-initial-test", "inter-physics", "matric-maths"];
const results = { mocks: [], progress: null, reports: [] };
const finalHistories = {};

for (const slug of SLUGS) {
  const bank = JSON.parse(fs.readFileSync(`${ROOT}/assets/data/${slug}.json`, "utf8"));
  const M = { slug, title: bank.title, minutes: bank.minutes, negative: bank.negative || 0, runs: {}, problems: [] };
  console.log(`\n=== ${slug} (neg=${M.negative}, ${bank.minutes} min) ===`);

  /* pure-grade cross-check for all 4 patterns (independent expectation) */
  const { grade } = require(`${ROOT}/assets/js/engine.js`);
  M.gradeCrossCheck = {};
  for (const [name, make] of Object.entries(PATTERNS)) {
    const ans = make(bank);
    const exp = expected(bank, ans);
    const g = grade(bank, ans);
    const ok = g.score === exp.score && g.correct === exp.correct && g.attempted === exp.attempted && g.maxScore === 50;
    const topicOk = g.topics.every(t => { const e = exp.topics.find(x => x.topic === t.topic); return e && e.correct === t.correct && e.total === t.total && e.attempted === t.attempted; });
    M.gradeCrossCheck[name] = { expected: exp.score, grade: g.score, ok: ok && topicOk };
    if (!(ok && topicOk)) M.problems.push(`grade() mismatch on ${name}: expected ${exp.score}, grade() ${g.score}`);
  }

  /* ---- UI session: mixed -> retake/all-correct -> all-wrong -> half-skipped ---- */
  const dom = await loadPage(`/mock/${slug}/`);
  const doc = dom.window.document;
  const order = ["mixed", "allCorrect", "allWrong", "halfSkipped"];
  for (let r = 0; r < order.length; r++) {
    const name = order[r];
    const ans = PATTERNS[name](bank);
    const exp = expected(bank, ans);
    const started = r === 0 ? await startFromIntro(doc) : await startFromResults(doc);
    if (!started) { M.problems.push(`${name}: could not start test`); break; }
    const clean = cleanState(doc, bank);
    const out = await runPattern(doc, bank, ans);
    const wantScore = `${fmtScore(exp.score)} / 50`;
    const wantSub = `${exp.correct} correct · ${exp.attempted - exp.correct} wrong · ${exp.skipped} skipped · ${exp.pct}% correct`;
    const topicProblems = auditTopics({ ...exp, total: 50 }, out.topicRows);
    const run = { expectedScore: exp.score, displayedScore: out.displayed, wantScore,
      scorePass: out.displayed === wantScore,
      subDisplayed: out.sub, subPass: out.sub === wantSub,
      correct: exp.correct, wrong: exp.attempted - exp.correct, skipped: exp.skipped,
      topicProblems, retakeClean: r === 0 ? null : clean,
      histTopScore: out.histTop ? out.histTop.score : null, histLen: out.histLen,
      histPass: !!out.histTop && out.histTop.score === exp.score && out.histTop.max === 50 && out.histTop.mode === "test" };
    if (name === "mixed") run.reviewProblems = auditReview(doc, bank, ans);
    M.runs[name] = run;
    console.log(`${name}: expected ${exp.score} displayed ${out.displayed} scorePass=${run.scorePass} subPass=${run.subPass} topics=${topicProblems.length ? topicProblems.join(";") : "OK"} hist=${run.histPass ? "OK" : "BAD"}` + (run.reviewProblems ? ` review=${run.reviewProblems.length ? run.reviewProblems.join(";") : "OK(50/50)"}` : ""));
    if (!run.scorePass) M.problems.push(`${name}: SCORE MISMATCH expected ${wantScore} displayed ${out.displayed}`);
    if (!run.subPass) M.problems.push(`${name}: sub-line mismatch: "${out.sub}" want "${wantSub}"`);
    topicProblems.forEach(p => M.problems.push(`${name} topics: ${p}`));
    if (run.reviewProblems) run.reviewProblems.forEach(p => M.problems.push(`${name} review: ${p}`));
    if (!run.histPass) M.problems.push(`${name}: history top entry wrong (score=${out.histTop && out.histTop.score})`);
    if (r > 0 && !(clean.noCarriedSelection && clean.timerFull && clean.zeroAnswered && clean.onQuestion1))
      M.problems.push(`${name}: retake NOT clean: ${JSON.stringify(clean)}`);
  }
  const histFinal = JSON.parse(dom.window.localStorage.getItem("ta-hist-" + slug) || "[]");
  M.finalHistory = histFinal.map(h => ({ mode: h.mode, score: h.score, max: h.max, pct: h.pct }));
  const wantOrder = [PATTERNS.halfSkipped, PATTERNS.allWrong, PATTERNS.allCorrect, PATTERNS.mixed]
    .map(p => expected(bank, p(bank)).score);
  M.historyOrderPass = JSON.stringify(M.finalHistory.map(h => h.score)) === JSON.stringify(wantOrder);
  if (!M.historyOrderPass) M.problems.push(`final history order/scores ${JSON.stringify(M.finalHistory.map(h => h.score))} want ${JSON.stringify(wantOrder)}`);
  finalHistories[slug] = histFinal;
  dom.window.close();

  /* ---- REFRESH mid-test probe ---- */
  const picks = bank.questions.slice(0, 7).map((q, i) => i % 2 === 0 ? q.answer : (q.answer + 1) % 4);
  const domR = await loadPage(`/mock/${slug}/`);
  const docR = domR.window.document;
  await startFromIntro(docR);
  for (let i = 0; i < 7; i++) {
    docR.querySelectorAll(".opt")[picks[i]].click(); await sleep(2);
    if (i < 6) { btn(docR, "Next").click(); await sleep(2); }
  }
  const progSaved = JSON.parse(domR.window.localStorage.getItem("ta-prog-" + slug) || "null");
  domR.window.close();
  const refresh = { savedAnswersMatch: !!progSaved && picks.every((p, i) => progSaved.answers[i] === p),
                    savedLeftSec: progSaved ? progSaved.leftSec : null, savedCurrent: progSaved ? progSaved.current : null };
  const domR2 = await loadPage(`/mock/${slug}/`, w => {
    w.localStorage.setItem("ta-prog-" + slug, JSON.stringify(progSaved));
  });
  const docR2 = domR2.window.document;
  const resumeBtn = await waitFor(() => btn(docR2, "Resume your unfinished attempt"));
  refresh.resumeOffered = !!resumeBtn;
  if (resumeBtn) {
    resumeBtn.click(); await sleep(60);
    const qc = docR2.querySelector(".q-count");
    refresh.afterResumeCount = qc ? qc.textContent.trim() : null;
    const timerEl = docR2.getElementById("ta-timer");
    const tsec = timerEl ? timerEl.textContent.split(":").reduce((a, b) => a * 60 + +b, 0) : null;
    refresh.timerAfterResumeSec = tsec;
    refresh.timerPlausible = tsec != null && progSaved && tsec <= progSaved.leftSec && tsec >= progSaved.leftSec - 6;
    let answersOk = true; const detail = [];
    for (let i = 0; i < 7; i++) {
      docR2.querySelectorAll(".palette button")[i].click(); await sleep(2);
      const sel = docR2.querySelector(".opt.sel");
      const selIdx = sel ? [...docR2.querySelectorAll(".opt")].indexOf(sel) : null;
      detail.push(selIdx);
      if (selIdx !== picks[i]) answersOk = false;
    }
    docR2.querySelectorAll(".palette button")[7].click(); await sleep(2);
    refresh.q8NoSelection = !docR2.querySelector(".opt.sel");
    refresh.resumedSelections = detail;
    refresh.answersPreserved = answersOk;
  }
  M.refresh = refresh;
  console.log(`refresh: offered=${refresh.resumeOffered} answersPreserved=${refresh.answersPreserved} count="${refresh.afterResumeCount}" timer saved=${refresh.savedLeftSec} after=${refresh.timerAfterResumeSec} plausible=${refresh.timerPlausible} q8clean=${refresh.q8NoSelection}`);
  if (!refresh.resumeOffered || !refresh.answersPreserved || !refresh.timerPlausible || !refresh.q8NoSelection)
    M.problems.push(`refresh probe problem: ${JSON.stringify(refresh)}`);
  domR2.window.close();

  /* ---- TIMER EXPIRY probe ---- */
  const expAns = bank.questions.map((q, i) => i < 5 ? q.answer : null);
  const expExp = expected(bank, expAns);
  const progExp = { answers: expAns, current: 5, leftSec: 2, order: Array.from({ length: 50 }, (_, i) => i) };
  const domX = await loadPage(`/mock/${slug}/`, w => {
    w.localStorage.setItem("ta-prog-" + slug, JSON.stringify(progExp));
  });
  const docX = domX.window.document;
  const rb = await waitFor(() => btn(docX, "Resume your unfinished attempt"));
  let expiry = { resumeOffered: !!rb };
  if (rb) {
    rb.click();
    const big = await waitFor(() => docX.querySelector(".score-big"), 40, 250);
    expiry.autoSubmitted = !!big;
    expiry.displayed = big ? big.textContent.trim() : null;
    expiry.expected = `${fmtScore(expExp.score)} / 50`;
    expiry.pass = expiry.displayed === expiry.expected;
    expiry.sub = docX.querySelector(".score-sub") ? docX.querySelector(".score-sub").textContent.trim() : null;
    expiry.progCleared = domX.window.localStorage.getItem("ta-prog-" + slug) === null;
    const hx = JSON.parse(domX.window.localStorage.getItem("ta-hist-" + slug) || "[]");
    expiry.historyScore = hx.length ? hx[0].score : null;
  }
  M.expiry = expiry;
  console.log(`expiry: autoSubmitted=${expiry.autoSubmitted} displayed=${expiry.displayed} expected=${expiry.expected} pass=${expiry.pass} progCleared=${expiry.progCleared} hist=${expiry.historyScore}`);
  if (!expiry.pass || !expiry.progCleared || expiry.historyScore !== expExp.score)
    M.problems.push(`expiry probe problem: ${JSON.stringify(expiry)}`);
  domX.window.close();

  results.mocks.push(M);
}

/* ---------- HISTORY TRUTH: /progress/ + /report/ seeded with the real run histories ---------- */
const domP = await loadPage("/progress/", w => {
  for (const [slug, h] of Object.entries(finalHistories)) w.localStorage.setItem("ta-hist-" + slug, JSON.stringify(h));
});
const progRoot = await waitFor(() => {
  const r = domP.window.document.getElementById("progress-root");
  return r && r.textContent.includes("attempts across") ? r : null;
});
const progText = progRoot ? progRoot.textContent : "";
results.progress = {
  summaryOk: progText.includes("36 attempts across 9 of 9 categories"),
  summarySnippet: (progText.match(/So far on this device:[^.]*\./) || [""])[0],
  cards: []
};
for (const M of results.mocks) {
  const bank = JSON.parse(fs.readFileSync(`${ROOT}/assets/data/${M.slug}.json`, "utf8"));
  const card = [...domP.window.document.querySelectorAll(".progress-card")]
    .find(c => c.textContent.includes(bank.title.replace(" Mock Test", "").replace(" Mock", "")) || c.querySelector("a.card-go[href='/mock/" + M.slug + "/']"));
  const ct = card ? card.textContent : "";
  const latest = expected(bank, PATTERNS.halfSkipped(bank));
  const ok = ct.includes("Attempts: 4 (4 mock tests, 0 practice)") &&
             ct.includes(`Best mock score: 50 / 50 (100%)`) &&
             ct.includes(`Latest: ${fmtScore(latest.score)} / 50 (${latest.pct}%)`);
  results.progress.cards.push({ slug: M.slug, ok, snippet: ct.slice(0, 300) });
  console.log(`progress ${M.slug}: ${ok ? "OK" : "MISMATCH — " + ct.slice(0, 200)}`);
  if (!ok) results.mocks.find(m => m.slug === M.slug).problems.push("progress card mismatch: " + ct.slice(0, 250));
}
domP.window.close();

/* /report/ for newest (i=0, half-skipped) and oldest (i=3, mixed) attempt of two sample mocks + all slugs i=0 */
for (const slug of SLUGS) {
  for (const idx of [0, 3]) {
    if (slug !== "ppsc-general-knowledge" && slug !== "ecat-mathematics" && idx === 3) continue;
    const bank = JSON.parse(fs.readFileSync(`${ROOT}/assets/data/${slug}.json`, "utf8"));
    const pat = idx === 0 ? PATTERNS.halfSkipped : PATTERNS.mixed;
    const exp = expected(bank, pat(bank));
    const domRep = await loadPage(`/report/?m=${slug}&i=${idx}`, w => {
      w.localStorage.setItem("ta-hist-" + slug, JSON.stringify(finalHistories[slug]));
    });
    const repRoot = await waitFor(() => {
      const r = domRep.window.document.getElementById("report-root");
      return r && r.querySelector(".score-big") ? r : null;
    });
    const shown = repRoot ? repRoot.querySelector(".score-big").textContent.trim() : null;
    const ok = shown === `${fmtScore(exp.score)} / 50`;
    results.reports.push({ slug, idx, expected: `${fmtScore(exp.score)} / 50`, shown, ok });
    console.log(`report ${slug} i=${idx}: shown=${shown} expected=${fmtScore(exp.score)} / 50 ${ok ? "OK" : "MISMATCH"}`);
    if (!ok) results.mocks.find(m => m.slug === slug).problems.push(`report i=${idx} mismatch: shown ${shown} want ${fmtScore(exp.score)} / 50`);
    domRep.window.close();
  }
}

fs.writeFileSync("/tmp/ownresult-b-results.json", JSON.stringify(results, null, 2));
server.close();
const totalProblems = results.mocks.reduce((n, m) => n + m.problems.length, 0);
console.log(`\nTOTAL PROBLEMS: ${totalProblems}`);
results.mocks.forEach(m => console.log(`${m.slug}: ${m.problems.length ? m.problems.join(" | ") : "ALL PASS"}`));
process.exit(totalProblems ? 1 : 0);
