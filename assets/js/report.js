/* Test Arena — Printable Result Report (/report/?m=<mock-slug>&i=<index>).
   Renders ONE stored attempt from this browser's ta-hist-<slug> history
   (index 0 = newest) as a clean print view: score, date, mode and the
   per-topic breakdown, weakest first — exactly as the engine saved it.
   Nothing is recomputed and nothing is uploaded; if the attempt is not in
   this browser, the page says so plainly. */
(function () {
  "use strict";

  var rootEl = document.getElementById("report-root");
  if (!rootEl) return;
  var cats = (typeof window !== "undefined" && window.TA_PROGRESS_CATS) || [];

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }
  function readHist(slug) {
    try {
      var v = localStorage.getItem("ta-hist-" + slug);
      var arr = v ? JSON.parse(v) : [];
      return Array.isArray(arr) ? arr : [];
    } catch (e) { return []; }
  }

  function render() {
    var params = new URLSearchParams(window.location.search);
    var slug = params.get("m") || "";
    var idx = parseInt(params.get("i") || "0", 10);
    if (isNaN(idx) || idx < 0) idx = 0;
    var meta = cats.filter(function (c) { return c.slug === slug; })[0] || null;
    var entry = readHist(slug)[idx] || null;
    rootEl.innerHTML = "";

    if (!meta || !entry || typeof entry.score !== "number") {
      var miss = el("div", "note-box");
      miss.appendChild(el("strong", null, "That attempt is not saved on this device. "));
      miss.appendChild(document.createTextNode(
        "Reports are built from the attempts stored in this browser — open this link in the same browser you took the mock in, or finish a mock and use the report link on your progress page."));
      rootEl.appendChild(miss);
      var back = el("p", null);
      var a = el("a", "btn", "Open My Progress");
      a.href = "/progress/";
      back.appendChild(a);
      rootEl.appendChild(back);
      return;
    }

    rootEl.appendChild(el("p", "kicker", meta.catname + " · Result report"));
    rootEl.appendChild(el("h1", null, meta.name));
    var when = entry.when ? new Date(entry.when) : null;
    rootEl.appendChild(el("p", "report-meta",
      (entry.mode === "practice" ? "Practice" : "Mock test") +
      (when && !isNaN(when.getTime()) ? " · " + when.toLocaleString() : "") +
      " · saved on this device only"));
    var hero = el("div", "score-hero");
    hero.appendChild(el("div", "score-big", entry.score + " / " + entry.max));
    hero.appendChild(el("div", "score-sub",
      (typeof entry.pct === "number" ? entry.pct : 0) + "% correct"));
    rootEl.appendChild(hero);

    if (Array.isArray(entry.topics) && entry.topics.length) {
      rootEl.appendChild(el("h2", null, "Topics, weakest first"));
      var rows = entry.topics.slice().sort(function (a, b) {
        var pa = typeof a.pct === "number" ? a.pct : 0;
        var pb = typeof b.pct === "number" ? b.pct : 0;
        return pa - pb || (b.total || 0) - (a.total || 0);
      });
      var table = el("table", "topics");
      var thead = el("tr");
      ["Topic", "Correct", "Score %", "Verdict"].forEach(function (h) {
        thead.appendChild(el("th", null, h));
      });
      table.appendChild(thead);
      rows.forEach(function (r) {
        var pct = typeof r.pct === "number" ? r.pct
          : (r.total ? Math.round((r.correct / r.total) * 100) : 0);
        var tr = el("tr");
        tr.appendChild(el("td", null, r.topic));
        tr.appendChild(el("td", null, r.correct + " / " + r.total));
        tr.appendChild(el("td", null, pct + "%"));
        tr.appendChild(el("td", pct < 60 ? "weak" : "ok-t",
          pct < 60 ? "Weak — revise this" : "Solid"));
        table.appendChild(tr);
      });
      rootEl.appendChild(table);
      var weak = rows.filter(function (r) {
        return (typeof r.pct === "number" ? r.pct : 0) < 60;
      });
      if (weak.length) {
        rootEl.appendChild(el("p", null,
          "Start revision here: " + weak.map(function (r) { return r.topic; }).join(" · ") +
          " — these topics scored under 60%. The adaptive re-test on the mock page builds a practice set from exactly these topics."));
      }
    } else {
      rootEl.appendChild(el("p", "note-box",
        "No topic breakdown was saved with this attempt — it predates per-topic saving. Finish a new mock and its report will list every topic, weakest first."));
    }

    /* per-question review of this exact attempt — the engine now saves the
       student's own picks with each finished mock, so the report can show
       what they chose against the right answer, question by question */
    if (entry.mode === "test" && Array.isArray(entry.picks)) {
      var qh = el("h2", null, "Question by question — your answers");
      rootEl.appendChild(qh);
      var qwrap = el("div", null);
      rootEl.appendChild(qwrap);
      fetch("/assets/data/" + slug + ".json")
        .then(function (r) { if (!r.ok) throw new Error("bank"); return r.json(); })
        .then(function (bank) {
          bank.questions.forEach(function (q, i) {
            var pick = i < entry.picks.length ? entry.picks[i] : null;
            var right = pick !== null && pick === q.answer;
            var item = el("div", "review-item " + (right ? "right" : "wrong"));
            item.appendChild(el("div", "r-q", (i + 1) + ". " + q.q));
            var ans = el("p", "r-ans");
            ans.appendChild(el("span", right ? "tag-right" : "tag-wrong",
              right ? "✓ Correct" : (pick === null ? "✗ Skipped" : "✗ Wrong")));
            ans.appendChild(document.createTextNode(
              " — right answer: " + "ABCD"[q.answer] + ". " + q.options[q.answer] +
              (pick !== null && !right ? " · you picked " + "ABCD"[pick] + ". " + q.options[pick] : "")));
            item.appendChild(ans);
            item.appendChild(el("div", "r-exp", q.explain));
            qwrap.appendChild(item);
          });
        })
        .catch(function () {
          qwrap.appendChild(el("p", "note-box",
            "The question bank could not be loaded, so the per-question review is unavailable right now — the score and topic breakdown above are complete."));
        });
    } else if (entry.mode === "test") {
      rootEl.appendChild(el("p", "note-box",
        "This attempt predates per-question saving, so its report shows the score and topics only. Finish a new mock and its report will include every question with your answer beside the right one."));
    }

    var nav = el("p", "no-print");
    var pb = el("button", "btn", "Print this report");
    pb.type = "button";
    pb.addEventListener("click", function () { window.print(); });
    nav.appendChild(pb);
    nav.appendChild(document.createTextNode(" "));
    var pa = el("a", "btn ghost", "Back to My Progress");
    pa.href = "/progress/";
    nav.appendChild(pa);
    rootEl.appendChild(nav);
    rootEl.appendChild(el("p", "small",
      "Test Arena is a free practice site; this report records a practice attempt on this device, not an official result."));
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", render);
  else render();
})();
