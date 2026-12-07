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

async function loadPage(urlPath) {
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
      if (window.HTMLElement) window.HTMLElement.prototype.scrollIntoView = function () {};
    } });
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
  const topicRows = doc.querySelectorAll("table.topics tr");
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
  window.close();
} finally {
  server.close();
}
console.log(failures === 0 ? "\nENGINE E2E: ALL CHECKS PASSED" : `\nENGINE E2E: ${failures} FAILURE(S)`);
process.exit(failures ? 1 : 0);
