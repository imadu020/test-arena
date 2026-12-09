/* Test Arena — OWN-RESULT matrix for the 8 Dec 2026 WORLDWIDE WAVE-2 banks.
   For EVERY wave-2 bank (USAT-M x2, USAT-CS, HAT-II, NET x2, ACT x4, GRE x2, JEE, NEET), drives the
   REAL UI in jsdom through ALL-CORRECT, ALL-WRONG and HALF-SKIPPED patterns,
   cross-checks engine.grade() against an independently computed expectation,
   audits the per-topic table row-by-row and the FULL review (every item must
   show the option actually clicked, the true key and the bank's explanation).
   Expectations are computed here from the bank JSON — never from the engine. */
import { createRequire } from "module";
import http from "http";
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";

const require = createRequire(import.meta.url);
const { JSDOM } = require("/home/hatch/workspace/scholarship-platform/node_modules/jsdom");
const ROOT = path.dirname(fileURLToPath(import.meta.url)) + "/..";
const PORT = 8143;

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
async function loadPage(urlPath) {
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
    } });
}
async function waitFor(fn, tries = 60, gap = 150) {
  for (let i = 0; i < tries; i++) { const v = fn(); if (v) return v; await sleep(gap); }
  return null;
}
const btn = (doc, txt) => [...doc.querySelectorAll("button")].find(b => b.textContent.includes(txt));
const fmt = s => String(Math.floor(s / 60)).padStart(2, "0") + ":" + String(s % 60).padStart(2, "0");

function expected(bank, answers) {
  const neg = bank.negative || 0;
  let score = 0, correct = 0, attempted = 0;
  const topics = {};
  bank.questions.forEach((q, i) => {
    const t = topics[q.topic] || (topics[q.topic] = { topic: q.topic, total: 0, correct: 0 });
    t.total++;
    const p = answers[i];
    if (p != null) { attempted++; if (p === q.answer) { correct++; t.correct++; score += 1; } else score -= neg; }
  });
  return { score: Math.round(score * 100) / 100, correct, attempted,
           skipped: bank.questions.length - attempted, topics: Object.values(topics) };
}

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

async function runPattern(doc, bank, answers) {
  for (let i = 0; i < answers.length; i++) {
    if (answers[i] == null) continue;
    const pal = doc.querySelectorAll(".palette button");
    if (pal[i]) { pal[i].click(); await sleep(2); }
    const opts = doc.querySelectorAll(".opt");
    opts[answers[i]].click(); await sleep(2);
  }
  btn(doc, "Finish").click();
  await sleep(150);
  /* 9 Dec: Finish with unanswered questions opens the pre-submit check
     screen (replaces the old confirm dialog) — finish from there */
  if (doc.querySelector(".check-title")) {
    btn(doc, "Finish now").click();
    await sleep(150);
  }
  const big = doc.querySelector(".score-big");
  const tbl = doc.querySelector("table.topics");
  const topicRows = [];
  if (tbl) [...tbl.querySelectorAll("tr")].slice(1).forEach(tr => {
    const td = [...tr.querySelectorAll("td")].map(x => x.textContent.trim());
    topicRows.push({ topic: td[0], correctTotal: td[1], pct: td[2] });
  });
  return { displayed: big ? big.textContent.trim() : null, topicRows };
}

function auditTopics(exp, rows) {
  const problems = [];
  const byName = Object.fromEntries(rows.map(r => [r.topic, r]));
  if (rows.length !== exp.topics.length) problems.push(`topic rows ${rows.length} != ${exp.topics.length}`);
  for (const t of exp.topics) {
    const r = byName[t.topic];
    if (!r) { problems.push("missing topic row " + t.topic); continue; }
    const wantCT = `${t.correct} / ${t.total}`;
    const wantPct = Math.round((t.correct / t.total) * 100) + "%";
    if (r.correctTotal !== wantCT) problems.push(`${t.topic}: shown ${r.correctTotal} want ${wantCT}`);
    if (r.pct !== wantPct) problems.push(`${t.topic}: pct ${r.pct} want ${wantPct}`);
  }
  return problems;
}

function auditReview(doc, bank, answers) {
  const problems = [];
  const items = doc.querySelectorAll(".review-item");
  if (items.length !== bank.questions.length) return [`review items ${items.length} != ${bank.questions.length}`];
  items.forEach((item, i) => {
    const q = bank.questions[i];
    const picked = answers[i];
    const isRight = picked != null && picked === q.answer;
    if (item.classList.contains("right") !== isRight) problems.push(`Q${i + 1}: right/wrong class wrong`);
    const txt = item.querySelector(".r-ans") ? item.querySelector(".r-ans").textContent : "";
    if (!txt.includes(`right answer: ${"ABCD"[q.answer]}. ${q.options[q.answer]}`)) problems.push(`Q${i + 1}: key not shown truthfully`);
    if (picked != null && !isRight && !txt.includes(`you picked ${"ABCD"[picked]}. ${q.options[picked]}`)) problems.push(`Q${i + 1}: REVIEW LIE on picked option`);
    if (picked == null && !txt.includes("Skipped")) problems.push(`Q${i + 1}: skipped not tagged`);
    const exp = item.querySelector(".r-exp");
    if (!exp || exp.textContent !== q.explain) problems.push(`Q${i + 1}: explanation mismatch`);
  });
  return problems;
}

const SLUGS = ["usat-medical-mock", "usat-medical-pattern", "usat-cs-mock", "hat-ii-mock",
  "net-business-mock", "net-applied-mock", "act-english", "act-math", "act-reading", "act-science",
  "gre-quant", "gre-verbal", "jee-main-mock", "neet-mock"];
const { grade } = require(`${ROOT}/assets/js/engine.js`);
let failures = 0, checks = 0;
const check = (name, ok, extra = "") => { checks++; if (!ok) { failures++; console.log("FAIL  " + name + (extra ? " — " + extra : "")); } else console.log("PASS  " + name); };

for (const slug of SLUGS) {
  const bank = JSON.parse(fs.readFileSync(`${ROOT}/assets/data/${slug}.json`, "utf8"));
  const n = bank.questions.length;
  const half = Math.floor(n / 2);
  const PATTERNS = {
    allCorrect: bank.questions.map(q => q.answer),
    allWrong: bank.questions.map(q => (q.answer + 1) % 4),
    halfSkipped: bank.questions.map((q, i) => i < half ? q.answer : null),
  };
  console.log(`\n=== ${slug} (${n} questions, ${bank.minutes} min, neg=${bank.negative || 0}) ===`);
  for (const [name, answers] of Object.entries(PATTERNS)) {
    const exp = expected(bank, answers);
    const g = grade(bank, answers);
    check(`${slug}/${name}: grade() cross-check`, g.score === exp.score && g.correct === exp.correct && g.maxScore === n,
      `grade=${g.score} expected=${exp.score}`);
  }
  const dom = await loadPage(`/mock/${slug}/`);
  const doc = dom.window.document;
  check(`${slug}: intro starts`, await startFromIntro(doc));
  const timer = doc.getElementById("ta-timer");
  check(`${slug}: timer shows full ${bank.minutes} min`, !!timer && timer.textContent.trim() === fmt(bank.minutes * 60),
    timer ? timer.textContent.trim() : "no timer");
  let first = true;
  for (const [name, answers] of Object.entries(PATTERNS)) {
    if (!first) check(`${slug}/${name}: retake starts clean`, await startFromResults(doc));
    first = false;
    const exp = expected(bank, answers);
    const out = await runPattern(doc, bank, answers);
    const wantScore = `${exp.score} / ${n}`;
    check(`${slug}/${name}: displayed score true`, out.displayed === wantScore, `shown "${out.displayed}" want "${wantScore}"`);
    const tp = auditTopics(exp, out.topicRows);
    check(`${slug}/${name}: topic table true`, tp.length === 0, tp.slice(0, 3).join("; "));
    const rp = auditReview(doc, bank, answers);
    check(`${slug}/${name}: review truth (${n} items)`, rp.length === 0, rp.slice(0, 3).join("; "));
  }
  dom.window.close();
}
server.close();
console.log(`\nNEW-BANK OWN-RESULT: ${checks - failures}/${checks} checks passed, ${failures} failure(s)`);
process.exit(failures ? 1 : 0);
