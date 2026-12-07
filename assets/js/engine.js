/* Test Arena — mock test engine.
   Timed, auto-marked mock tests with per-topic results and a weak-topic
   report. Question banks are static JSON in /assets/data/. Everything runs
   in the visitor's browser; no account, no server, no uploads. */
(function () {
  "use strict";

  /* ---------- pure core (also used by the node test harness) ---------- */
  function grade(bank, answers) {
    var neg = bank.negative || 0;
    var score = 0, correct = 0, attempted = 0;
    var topics = {}; /* topic -> {total, correct, attempted} */
    var detail = [];
    bank.questions.forEach(function (q, i) {
      var t = topics[q.topic] || (topics[q.topic] = { total: 0, correct: 0, attempted: 0 });
      t.total++;
      var picked = (answers && answers[i] != null) ? answers[i] : null;
      var isRight = picked !== null && picked === q.answer;
      if (picked !== null) { attempted++; t.attempted++; }
      if (isRight) { correct++; t.correct++; score += 1; }
      else if (picked !== null && neg > 0) { score -= neg; }
      detail.push({ index: i, picked: picked, correctIndex: q.answer, isRight: isRight });
    });
    var topicRows = Object.keys(topics).map(function (name) {
      var t = topics[name];
      return { topic: name, total: t.total, correct: t.correct, attempted: t.attempted,
               pct: t.total ? Math.round((t.correct / t.total) * 100) : 0 };
    }).sort(function (a, b) { return a.pct - b.pct || b.total - a.total; });
    var weak = topicRows.filter(function (r) { return r.pct < 60; });
    return {
      score: Math.round(score * 100) / 100,
      maxScore: bank.questions.length,
      correct: correct, attempted: attempted,
      total: bank.questions.length,
      pct: bank.questions.length ? Math.round((correct / bank.questions.length) * 100) : 0,
      topics: topicRows, weak: weak, detail: detail
    };
  }

  if (typeof module !== "undefined" && module.exports) {
    module.exports = { grade: grade };
    return; /* node test harness — no DOM work */
  }

  /* ---------- browser layer ---------- */
  var root = document.getElementById("mock-root");
  if (!root) return;
  var slug = root.getAttribute("data-test");
  var bank = null, answers = [], current = 0, timerId = null, leftSec = 0, finished = false;

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }
  function fmtTime(s) {
    var m = Math.floor(s / 60), r = s % 60;
    return (m < 10 ? "0" : "") + m + ":" + (r < 10 ? "0" : "") + r;
  }

  function showIntro() {
    root.innerHTML = "";
    var box = el("div", "mock-intro");
    box.appendChild(el("p", null, bank.intro));
    var meta = el("div", "mock-meta");
    [bank.questions.length + " questions",
     bank.minutes + " minutes",
     bank.negative > 0 ? ("Negative marking: −" + bank.negative + " per wrong answer") : "No negative marking",
     "Instant results + topic report"
    ].forEach(function (t) { meta.appendChild(el("span", null, t)); });
    box.appendChild(meta);
    box.appendChild(el("p", "small", "The timer starts when you press Start. You can move back and forth between questions; unanswered questions score zero. When time ends, the test submits itself."));
    var btn = el("button", "btn", "Start the mock test");
    btn.addEventListener("click", startTest);
    box.appendChild(btn);
    root.appendChild(box);
  }

  function startTest() {
    answers = new Array(bank.questions.length).fill(null);
    current = 0; finished = false;
    leftSec = bank.minutes * 60;
    renderQuiz();
    timerId = setInterval(function () {
      leftSec--;
      var t = document.getElementById("ta-timer");
      if (t) { t.textContent = fmtTime(Math.max(leftSec, 0)); if (leftSec <= 60) t.classList.add("low"); }
      if (leftSec <= 0) finishTest();
    }, 1000);
  }

  function renderQuiz() {
    var q = bank.questions[current];
    root.innerHTML = "";
    var top = el("div", "quiz-top");
    var timer = el("div", "timer"); timer.id = "ta-timer"; timer.textContent = fmtTime(leftSec);
    top.appendChild(timer);
    var prog = el("div", "progress");
    var bar = el("div", "progress-bar"); var fill = el("i");
    var answered = answers.filter(function (a) { return a !== null; }).length;
    fill.style.width = Math.round((answered / bank.questions.length) * 100) + "%";
    bar.appendChild(fill); prog.appendChild(bar);
    prog.appendChild(el("div", "q-count", "Question " + (current + 1) + " of " + bank.questions.length + " · " + answered + " answered"));
    top.appendChild(prog);
    root.appendChild(top);

    root.appendChild(el("span", "q-topic", q.topic));
    root.appendChild(el("p", "q-text", q.q));
    var opts = el("div", "options");
    q.options.forEach(function (optText, oi) {
      var b = el("button", "opt" + (answers[current] === oi ? " sel" : ""));
      b.type = "button";
      b.appendChild(el("span", "opt-key", "ABCD"[oi]));
      b.appendChild(el("span", null, optText));
      b.addEventListener("click", function () { answers[current] = oi; renderQuiz(); });
      opts.appendChild(b);
    });
    root.appendChild(opts);

    var nav = el("div", "quiz-nav");
    var prev = el("button", "btn ghost", "← Previous");
    prev.disabled = current === 0;
    prev.addEventListener("click", function () { if (current > 0) { current--; renderQuiz(); } });
    var next = el("button", "btn ghost", "Next →");
    next.disabled = current === bank.questions.length - 1;
    next.addEventListener("click", function () { if (current < bank.questions.length - 1) { current++; renderQuiz(); } });
    var fin = el("button", "btn", "Finish & see results");
    fin.addEventListener("click", function () {
      var left = answers.filter(function (a) { return a === null; }).length;
      if (left > 0 && !window.confirm("You still have " + left + " unanswered question(s). Finish anyway?")) return;
      finishTest();
    });
    nav.appendChild(prev); nav.appendChild(next); nav.appendChild(fin);
    root.appendChild(nav);

    var pal = el("div", "palette");
    bank.questions.forEach(function (_, i) {
      var pb = el("button", (answers[i] !== null ? "done" : "") + (i === current ? " now" : ""), String(i + 1));
      pb.type = "button";
      pb.addEventListener("click", function () { current = i; renderQuiz(); });
      pal.appendChild(pb);
    });
    root.appendChild(pal);
  }

  function finishTest() {
    if (finished) return;
    finished = true;
    if (timerId) clearInterval(timerId);
    var res = grade(bank, answers);
    try {
      localStorage.setItem("ta-last-" + slug, JSON.stringify({
        when: new Date().toISOString(), score: res.score, max: res.maxScore, pct: res.pct
      }));
    } catch (e) { /* private mode — results still show */ }
    renderResults(res);
    root.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  function renderResults(res) {
    root.innerHTML = "";
    var hero = el("div", "score-hero");
    hero.appendChild(el("div", "score-big", res.score + " / " + res.maxScore));
    hero.appendChild(el("div", "score-sub",
      res.correct + " correct · " + (res.attempted - res.correct) + " wrong · " +
      (res.total - res.attempted) + " skipped · " + res.pct + "% correct"));
    root.appendChild(hero);

    root.appendChild(el("h3", null, "Your topics, weakest first"));
    var table = el("table", "topics");
    var thead = el("tr");
    ["Topic", "Correct", "Score %", "Verdict"].forEach(function (h) { thead.appendChild(el("th", null, h)); });
    table.appendChild(thead);
    res.topics.forEach(function (r) {
      var tr = el("tr");
      tr.appendChild(el("td", null, r.topic));
      tr.appendChild(el("td", null, r.correct + " / " + r.total));
      tr.appendChild(el("td", null, r.pct + "%"));
      var v = el("td", r.pct < 60 ? "weak" : "ok-t", r.pct < 60 ? "Weak — revise this" : "Solid");
      tr.appendChild(v);
      table.appendChild(tr);
    });
    root.appendChild(table);

    if (res.weak.length) {
      var w = el("div", "note-box");
      w.appendChild(el("strong", null, "Start revision here: "));
      w.appendChild(document.createTextNode(res.weak.map(function (r) { return r.topic; }).join(" · ") +
        ". These topics scored under 60% — they are the cheapest marks to win back before the real test."));
      root.appendChild(w);
    } else {
      var g = el("div", "note-box");
      g.appendChild(el("strong", null, "No weak topic under 60%. "));
      g.appendChild(document.createTextNode("Every topic held up. Push for speed next — the real test is a race against the same clock."));
      root.appendChild(g);
    }

    var again = el("button", "btn", "Take this mock again");
    again.addEventListener("click", showIntro);
    root.appendChild(again);

    root.appendChild(el("h3", null, "Every question, explained"));
    res.detail.forEach(function (d) {
      var q = bank.questions[d.index];
      var item = el("div", "review-item " + (d.isRight ? "right" : "wrong"));
      item.appendChild(el("div", "r-q", (d.index + 1) + ". " + q.q));
      var ans = el("p", "r-ans");
      ans.appendChild(el("span", d.isRight ? "tag-right" : "tag-wrong", d.isRight ? "✓ Correct" : "✗ " + (d.picked === null ? "Skipped" : "Wrong")));
      ans.appendChild(document.createTextNode(" — right answer: " + "ABCD"[d.correctIndex] + ". " + q.options[d.correctIndex] +
        (d.picked !== null && !d.isRight ? " · you picked " + "ABCD"[d.picked] + ". " + q.options[d.picked] : "")));
      item.appendChild(ans);
      item.appendChild(el("div", "r-exp", q.explain));
      root.appendChild(item);
    });
  }

  fetch("/assets/data/" + slug + ".json")
    .then(function (r) { if (!r.ok) throw new Error("bank missing"); return r.json(); })
    .then(function (data) { bank = data; showIntro(); })
    .catch(function () {
      root.innerHTML = "";
      root.appendChild(el("p", null, "This mock test could not be loaded. Check your connection and refresh the page."));
    });
})();
