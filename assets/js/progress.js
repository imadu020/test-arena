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

  /* Spaced review queue — plain interval arithmetic on stored attempt
     dates, nothing more: a topic scoring under 60% becomes due again
     2 days after its first saved mock attempt, 5 days after its second,
     then 10 days after the third and later ones. "Attempts" counts the
     saved full-mock attempts whose breakdown includes the topic. */
  var DAY_MS = 86400000;
  function computeReviewQueue(histories, nowMs) {
    var now = typeof nowMs === "number" ? nowMs : Date.now();
    var items = [];
    (histories || []).forEach(function (h) {
      var tmap = {}, torder = [];
      (h.entries || []).forEach(function (e) {
        if (!e || e.mode === "practice" || !Array.isArray(e.topics)) return;
        var t = entryTime(e);
        e.topics.forEach(function (r) {
          if (!r || typeof r.total !== "number" || !r.total) return;
          if (!tmap[r.topic]) {
            tmap[r.topic] = { topic: r.topic, total: 0, correct: 0, attempts: 0, last: 0 };
            torder.push(r.topic);
          }
          var s = tmap[r.topic];
          s.total += r.total;
          s.correct += (typeof r.correct === "number" ? r.correct : 0);
          s.attempts++;
          if (t > s.last) s.last = t;
        });
      });
      torder.forEach(function (tn) {
        var s = tmap[tn];
        var pct = s.total ? Math.round((s.correct / s.total) * 100) : 0;
        if (pct >= 60 || !s.last) return;
        var intervalDays = s.attempts >= 3 ? 10 : (s.attempts === 2 ? 5 : 2);
        var dueAt = s.last + intervalDays * DAY_MS;
        items.push({ topic: s.topic, slug: h.slug, name: h.name, catname: h.catname,
                     pct: pct, attempts: s.attempts, intervalDays: intervalDays,
                     lastWhen: new Date(s.last).toISOString(), dueAt: dueAt,
                     due: dueAt <= now });
      });
    });
    return items.sort(function (a, b) { return a.pct - b.pct || a.dueAt - b.dueAt; });
  }

  if (typeof module !== "undefined" && module.exports) {
    module.exports = { computeProgress: computeProgress, computeReviewQueue: computeReviewQueue };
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

    /* ---------- Beyond-Winners tools: review queue + adaptive re-test ---------- */
    var weakItems = computeReviewQueue(histories, Date.now());
    var dueItems = weakItems.filter(function (i) { return i.due; });
    var weakBySlug = {};
    weakItems.forEach(function (i) {
      (weakBySlug[i.slug] = weakBySlug[i.slug] || []).push(i);
    });
    var tools = el("div", "progress-tools");

    var queueBox = el("div", "note-box queue-box");
    queueBox.appendChild(el("h2", null, "Review queue"));
    if (!totalAttempts) {
      queueBox.appendChild(el("p", null,
        "Finish a mock first — topics you score under 60% on will come back here a few days after each attempt, ready for another practice round. The timing is a simple rule based on your past scores: a weak topic returns after 2 days, then 5, then 10."));
    } else {
      queueBox.appendChild(el("p", "queue-count",
        "Due for review today: " + dueItems.length + " topic" + (dueItems.length === 1 ? "" : "s")));
      if (!dueItems.length) {
        queueBox.appendChild(el("p", "small",
          weakItems.length
            ? "Nothing is due today. Weak topics return here 2 days after an attempt, then 5, then 10 — based on your past scores."
            : "No weak topics right now — nothing under 60% in your saved mock attempts, so nothing is queued."));
      }
      dueItems.forEach(function (i) {
        var row = el("div", "queue-row");
        var info = el("div", "queue-info");
        info.appendChild(el("strong", null, i.topic));
        info.appendChild(document.createTextNode(
          " — " + i.name + " · " + i.pct + "% across your saved attempts · last attempted " +
          (fmtWhen(i.lastWhen) || "earlier") + " · due again after " + i.intervalDays + " days"));
        row.appendChild(info);
        var pa = el("a", "btn ghost queue-btn", "Practise this topic");
        pa.href = "/mock/" + i.slug + "/#practice=" + encodeURIComponent(i.topic);
        row.appendChild(pa);
        queueBox.appendChild(row);
      });
    }
    tools.appendChild(queueBox);

    var adaptBox = el("div", "note-box adaptive-retest-box");
    adaptBox.appendChild(el("h2", null, "Adaptive re-test"));
    if (!totalAttempts) {
      adaptBox.appendChild(el("p", null,
        "Finish a mock first — then one tap builds a personal practice set drawn only from your weakest topics (under 60%), weakest first, from the scores saved on this device."));
    } else if (!weakItems.length) {
      adaptBox.appendChild(el("p", null,
        "No topics under 60% in your saved mock attempts — there is nothing weak to re-test right now. Take another mock and any topic that slips under 60% will appear here."));
    } else {
      adaptBox.appendChild(el("p", "small",
        "One tap builds a practice set from only your weakest topics, weakest first — based on your past scores."));
      Object.keys(weakBySlug).forEach(function (slug) {
        var items = weakBySlug[slug];
        var row = el("div", "queue-row");
        var info = el("div", "queue-info");
        info.appendChild(el("strong", null, items[0].name));
        info.appendChild(document.createTextNode(" — weakest: " +
          items.map(function (i) { return i.topic + " (" + i.pct + "%)"; }).join(" · ")));
        row.appendChild(info);
        var aa = el("a", "btn queue-btn", "Re-test weak topics");
        aa.href = "/mock/" + slug + "/#adaptive";
        row.appendChild(aa);
        adaptBox.appendChild(row);
      });
    }
    tools.appendChild(adaptBox);
    rootEl.appendChild(tools);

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
        /* each stored attempt gets its own printable report — the index is
           the entry's position in this mock's saved history (newest first) */
        var hist = histories.filter(function (h) { return h.slug === m.slug; })[0];
        (hist ? hist.entries : []).slice(0, 3).forEach(function (e, i) {
          if (!e || typeof e.score !== "number") return;
          var line = el("p", "attempt-line");
          line.appendChild(document.createTextNode(
            (fmtWhen(e.when) || "Earlier") + " · " + (e.mode === "practice" ? "Practice" : "Mock test") +
            " · " + e.score + " / " + e.max + " (" + (typeof e.pct === "number" ? e.pct : 0) + "%) · "));
          var ra = el("a", null, "Printable report");
          ra.href = "/report/?m=" + encodeURIComponent(m.slug) + "&i=" + i;
          line.appendChild(ra);
          card.appendChild(line);
        });
      });
      grid.appendChild(card);
    });
    rootEl.appendChild(grid);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", render);
  else render();
})();
