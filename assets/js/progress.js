/* Test Arena — My Progress dashboard (/progress/).
   Reads ONLY the attempt history the mock engine already keeps in this
   browser (localStorage keys "ta-hist-<mock-slug>", newest first, entries
   {when, mode, score, max, pct, topics?}). Nothing is uploaded, no account,
   no new store: clearing the browser's site data clears this page too.
   Older history entries predate the per-topic field — for those, this page
   honestly says no topic breakdown was saved instead of guessing. */
(function () {
  "use strict";

  function entryTime(e) {
    var t = Date.parse(e && e.when);
    return isNaN(t) ? 0 : t;
  }

  /* histories: [{slug, name, cat, catname, url, entries:[...]}] -> per-category stats */
  function computeProgress(histories) {
    var byCat = {}, order = [];
    (histories || []).forEach(function (h) {
      var key = h.cat || h.slug;
      if (!byCat[key]) {
        byCat[key] = { cat: key, catname: h.catname || h.name, mocks: [], entries: [] };
        order.push(key);
      }
      var c = byCat[key];
      c.mocks.push({ slug: h.slug, name: h.name, url: h.url });
      (h.entries || []).forEach(function (e) {
        if (e && typeof e.score === "number" && typeof e.max === "number") {
          c.entries.push({ when: e.when, mode: e.mode === "practice" ? "practice" : "test",
                           score: e.score, max: e.max,
                           pct: typeof e.pct === "number" ? e.pct : (e.max ? Math.round((e.score / e.max) * 100) : 0),
                           topics: Array.isArray(e.topics) ? e.topics : null,
                           mockName: h.name });
        }
      });
    });
    return order.map(function (key) {
      var c = byCat[key];
      var desc = c.entries.slice().sort(function (a, b) { return entryTime(b) - entryTime(a); });
      var asc = desc.slice().reverse();
      var tests = desc.filter(function (e) { return e.mode === "test"; });
      var testsAsc = asc.filter(function (e) { return e.mode === "test"; });
      var best = null;
      tests.forEach(function (e) {
        if (!best || e.pct > best.pct || (e.pct === best.pct && entryTime(e) > entryTime(best))) best = e;
      });
      /* weak topics: aggregate the saved per-topic results across mock attempts */
      var tmap = {}, torder = [], hasTopics = false;
      testsAsc.forEach(function (e) {
        if (!e.topics) return;
        hasTopics = true;
        e.topics.forEach(function (r) {
          if (!r || typeof r.total !== "number" || !r.total) return;
          if (!tmap[r.topic]) { tmap[r.topic] = { topic: r.topic, total: 0, correct: 0 }; torder.push(r.topic); }
          tmap[r.topic].total += r.total;
          tmap[r.topic].correct += (typeof r.correct === "number" ? r.correct : 0);
        });
      });
      var topicStats = torder.map(function (t) {
        var s = tmap[t];
        return { topic: s.topic, total: s.total, correct: s.correct,
                 pct: s.total ? Math.round((s.correct / s.total) * 100) : 0 };
      });
      var weak = topicStats.filter(function (s) { return s.pct < 60; })
        .sort(function (a, b) { return a.pct - b.pct || b.total - a.total; });
      /* trend: latest mock-test % vs the previous one — real attempts only */
      var trend = null;
      if (testsAsc.length >= 2) {
        var prev = testsAsc[testsAsc.length - 2], last = testsAsc[testsAsc.length - 1];
        var diff = last.pct - prev.pct;
        trend = { kind: diff >= 1 ? "improving" : (diff <= -1 ? "declining" : "steady"),
                  lastPct: last.pct, prevPct: prev.pct };
      }
      return { cat: c.cat, catname: c.catname, mocks: c.mocks,
               attempts: c.entries.length,
               testAttempts: tests.length,
               practiceAttempts: c.entries.length - tests.length,
               best: best, latest: desc.length ? desc[0] : null,
               weak: weak, hasTopics: hasTopics, trend: trend };
    });
  }

  if (typeof module !== "undefined" && module.exports) {
    module.exports = { computeProgress: computeProgress };
    return; /* node test harness — no DOM work */
  }

  /* ---------- browser layer ---------- */
  var rootEl = document.getElementById("progress-root");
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
  function fmtWhen(iso) {
    var t = entryTime({ when: iso });
    return t ? new Date(t).toLocaleDateString() : "";
  }
  function scoreText(e) { return e.score + " / " + e.max + " (" + e.pct + "%)"; }

  function render() {
    var histories = cats.map(function (m) {
      return { slug: m.slug, name: m.name, cat: m.cat, catname: m.catname,
               url: "/mock/" + m.slug + "/", entries: readHist(m.slug) };
    });
    var stats = computeProgress(histories);
    var totalAttempts = stats.reduce(function (n, s) { return n + s.attempts; }, 0);
    var started = stats.filter(function (s) { return s.attempts > 0; }).length;

    rootEl.innerHTML = "";
    rootEl.appendChild(el("p", "small progress-note",
      "Saved on this device only — your attempts live in this browser, never on a server. No sign-up, and the mocks stay free."));

    if (!totalAttempts) {
      var empty = el("div", "note-box progress-empty");
      empty.appendChild(el("strong", null, "No attempts yet. "));
      empty.appendChild(document.createTextNode(
        "Take a mock to see your progress here — attempts, best and latest scores, weak topics and whether you are improving, category by category."));
      rootEl.appendChild(empty);
      var cta = el("p", null);
      var a = el("a", "btn", "Start a free mock test");
      a.href = "/#mocks";
      cta.appendChild(a);
      rootEl.appendChild(cta);
    } else {
      var sum = el("div", "progress-summary");
      sum.appendChild(el("p", null,
        "So far on this device: " + totalAttempts + " attempt" + (totalAttempts === 1 ? "" : "s") +
        " across " + started + " of " + stats.length + " categories. Every number below comes from your own saved attempts."));
      rootEl.appendChild(sum);
    }

    var grid = el("div", "cards progress-grid");
    stats.forEach(function (s) {
      var card = el("div", "card progress-card");
      card.appendChild(el("span", "badge" + (s.attempts ? "" : " soon"), s.attempts ? "In progress" : "Not started"));
      card.appendChild(el("span", "card-title", s.catname));
      var lines = el("div", "progress-lines");
      if (!s.attempts) {
        lines.appendChild(el("p", null, "No attempts yet on this device."));
      } else {
        lines.appendChild(el("p", null, "Attempts: " + s.attempts +
          " (" + s.testAttempts + " mock test" + (s.testAttempts === 1 ? "" : "s") + ", " +
          s.practiceAttempts + " practice)"));
        lines.appendChild(el("p", null, s.best
          ? "Best mock score: " + scoreText(s.best)
          : "Best mock score: no full mock finished yet"));
        if (s.latest) {
          lines.appendChild(el("p", null, "Latest: " + scoreText(s.latest) + " — " +
            (s.latest.mode === "practice" ? "practice" : "mock test") +
            (fmtWhen(s.latest.when) ? ", " + fmtWhen(s.latest.when) : "")));
        }
        if (s.trend) {
          var label = s.trend.kind === "improving" ? "↗ Improving" :
                      s.trend.kind === "declining" ? "↘ Declining" : "→ Steady";
          lines.appendChild(el("p", "trend trend-" + s.trend.kind,
            "Trend: " + label + " — latest mock " + s.trend.lastPct + "% vs previous " + s.trend.prevPct + "%"));
        } else {
          lines.appendChild(el("p", "small", "Trend: finish one more mock test to see whether you are improving."));
        }
        if (s.weak.length) {
          var w = el("p", "progress-weak");
          w.appendChild(el("strong", null, "Weak topics: "));
          w.appendChild(document.createTextNode(
            s.weak.slice(0, 3).map(function (t) { return t.topic + " (" + t.pct + "%)"; }).join(" · ")));
          lines.appendChild(w);
        } else if (s.hasTopics) {
          lines.appendChild(el("p", null, "Weak topics: none under 60% in your saved mock attempts."));
        } else {
          lines.appendChild(el("p", "small",
            "Weak topics: no topic breakdown was saved with your earlier attempts — finish a full mock and your weak topics will appear here."));
        }
      }
      card.appendChild(lines);
      s.mocks.forEach(function (m) {
        var link = el("a", "card-go", (s.attempts ? "Practise again: " : "Start: ") + m.name + " →");
        link.href = m.url;
        card.appendChild(link);
      });
      grid.appendChild(card);
    });
    rootEl.appendChild(grid);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", render);
  else render();
})();
