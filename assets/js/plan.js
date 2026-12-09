/* Test Arena — Exam-Day Plan (/plan/).
   Pick a category and an exam date; the plan is generated from that
   category's syllabus topics — the exact topic list of its question bank,
   embedded by the build — spread week by week up to the exam date. When
   the visitor has saved mock attempts for the category on this device,
   their weakest topics (under 60%, from the same ta-hist-<slug> store the
   engine writes) are scheduled earliest and repeated once more later in
   the plan. Plain rules and arithmetic — no "AI", nothing uploaded. */
(function () {
  "use strict";

  var DAY_MS = 86400000;

  /* topics: [{topic, count}] in syllabus order.
     weak: [{topic, pct}] (any order; filtered to the syllabus, sorted here).
     Returns {error} or {days, weekCount, weakTopics, weeks:[{week, from, to, topics}]} */
  function buildPlan(topics, weak, startISO, examISO) {
    var start = Date.parse(startISO), exam = Date.parse(examISO);
    if (isNaN(start) || isNaN(exam)) return { error: "date" };
    var days = Math.round((exam - start) / DAY_MS);
    if (days < 0) return { error: "past" };
    var weekCount = Math.max(1, Math.ceil(days / 7));
    var inBank = {};
    (topics || []).forEach(function (t) { inBank[t.topic] = true; });
    var weakList = (weak || []).filter(function (w) { return w && inBank[w.topic]; })
      .slice().sort(function (a, b) { return a.pct - b.pct; });
    var weakSet = {};
    weakList.forEach(function (w) { weakSet[w.topic] = true; });
    /* every syllabus topic once, weakest first; then the weak topics once
       more, so they are both earliest and most frequent */
    var slots = weakList.map(function (w) { return w.topic; })
      .concat((topics || []).map(function (t) { return t.topic; })
        .filter(function (t) { return !weakSet[t]; }))
      .concat(weakList.map(function (w) { return w.topic; }));
    var weeks = [], i = 0;
    var base = Math.floor(slots.length / weekCount), rem = slots.length % weekCount;
    for (var w = 0; w < weekCount; w++) {
      var size = base + (w < rem ? 1 : 0);
      weeks.push({
        week: w + 1,
        from: new Date(start + w * 7 * DAY_MS).toISOString(),
        to: new Date(Math.min(start + (w * 7 + 6) * DAY_MS, exam)).toISOString(),
        topics: slots.slice(i, i + size)
      });
      i += size;
    }
    return { days: days, weekCount: weekCount,
             weakTopics: weakList.map(function (w) { return w.topic; }), weeks: weeks };
  }

  if (typeof module !== "undefined" && module.exports) {
    module.exports = { buildPlan: buildPlan };
    return; /* node test harness — no DOM work */
  }

  /* ---------- browser layer ---------- */
  var rootEl = document.getElementById("plan-root");
  if (!rootEl) return;
  var data = (typeof window !== "undefined" && window.TA_PLAN_DATA) || [];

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
  /* weakest topics across EVERY mock in the chosen category (not just one
     mock), same aggregation rule as /progress/ — topic names repeat across
     a category's sets, so the plan personalises from all of them */
  function weakForCat(catname) {
    var slugs = data.filter(function (c) { return c.catname === catname; })
      .map(function (c) { return c.slug; });
    var map = {}, order = [];
    slugs.forEach(function (slug) { readHist(slug).forEach(function (e) {
      if (!e || e.mode !== "test" || !Array.isArray(e.topics)) return;
      e.topics.forEach(function (r) {
        if (!r || typeof r.total !== "number" || !r.total) return;
        if (!map[r.topic]) { map[r.topic] = { topic: r.topic, total: 0, correct: 0 }; order.push(r.topic); }
        map[r.topic].total += r.total;
        map[r.topic].correct += (typeof r.correct === "number" ? r.correct : 0);
      });
    }); });
    return order.map(function (t) {
      var s = map[t];
      return { topic: s.topic, pct: s.total ? Math.round((s.correct / s.total) * 100) : 0 };
    }).filter(function (s) { return s.pct < 60; });
  }
  function fmtDay(iso) {
    var t = Date.parse(iso);
    return isNaN(t) ? "" : new Date(t).toLocaleDateString(undefined,
      { day: "numeric", month: "short" });
  }
  function isoDay(d) {
    return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") +
      "-" + String(d.getDate()).padStart(2, "0");
  }

  function render() {
    rootEl.innerHTML = "";
    var form = el("div", "plan-form no-print");
    var sel = document.createElement("select");
    sel.className = "topic-select"; sel.id = "plan-cat";
    sel.setAttribute("aria-label", "Choose a category");
    var groups = {}, gorder = [];
    data.forEach(function (c) {
      if (!groups[c.catname]) { groups[c.catname] = []; gorder.push(c.catname); }
      groups[c.catname].push(c);
    });
    gorder.forEach(function (g) {
      var og = document.createElement("optgroup");
      og.label = g;
      groups[g].forEach(function (c) {
        var o = document.createElement("option");
        o.value = c.slug;
        o.textContent = c.name;
        og.appendChild(o);
      });
      sel.appendChild(og);
    });
    form.appendChild(sel);
    var date = document.createElement("input");
    date.type = "date"; date.className = "topic-select"; date.id = "plan-date";
    date.setAttribute("aria-label", "Exam date");
    var def = new Date(Date.now() + 28 * DAY_MS);
    date.value = isoDay(def);
    /* the exam date is remembered per category on this device, so the
       countdown is waiting when the student comes back */
    function loadDate() {
      try {
        var v = localStorage.getItem("ta-plan-date-" + sel.value);
        if (v && Date.parse(v) >= Date.parse(isoDay(new Date()))) date.value = v;
      } catch (e) {}
    }
    sel.addEventListener("change", loadDate);
    loadDate();
    form.appendChild(date);
    var btn = el("button", "btn", "Build my plan");
    btn.type = "button"; btn.id = "plan-build";
    form.appendChild(btn);
    rootEl.appendChild(form);
    rootEl.appendChild(el("p", "small no-print",
      "The topic list is the syllabus of the mock's question bank. If you have finished a mock in the chosen category on this device, your weakest topics are placed first and repeated — based on your past scores. Nothing is uploaded."));
    var out = el("div", "plan-out");
    out.id = "plan-out";
    rootEl.appendChild(out);

    btn.addEventListener("click", function () {
      var cat = data.filter(function (c) { return c.slug === sel.value; })[0];
      if (!cat) return;
      try { localStorage.setItem("ta-plan-date-" + cat.slug, date.value); } catch (e) {}
      var weak = weakForCat(cat.catname);
      var plan = buildPlan(cat.topics, weak, isoDay(new Date()), date.value);
      out.innerHTML = "";
      if (plan.error === "past") {
        out.appendChild(el("p", "note-box",
          "That exam date has already passed — pick a future date and build the plan again."));
        return;
      }
      if (plan.error) {
        out.appendChild(el("p", "note-box", "Pick an exam date to build the plan."));
        return;
      }
      out.appendChild(el("h2", null, cat.name + " — your plan to " +
        new Date(Date.parse(date.value)).toLocaleDateString(undefined,
          { day: "numeric", month: "long", year: "numeric" })));
      out.appendChild(el("p", null,
        plan.days + " day" + (plan.days === 1 ? "" : "s") + " to go · " +
        plan.weekCount + " week" + (plan.weekCount === 1 ? "" : "s") + " · " +
        cat.topics.length + " syllabus topics" +
        (plan.weakTopics.length
          ? " · your weakest topics (" + plan.weakTopics.join(", ") +
            ") are scheduled first and repeated once more, based on your past scores."
          : " · no saved mock attempts for this category on this device yet, so topics run in syllabus order — finish a mock and rebuild to put your weakest first.")));
      plan.weeks.forEach(function (w) {
        var box = el("div", "plan-week");
        box.appendChild(el("h3", null, "Week " + w.week + " · " + fmtDay(w.from) + " – " + fmtDay(w.to)));
        if (!w.topics.length) {
          box.appendChild(el("p", "small", "Full mock week — sit the complete mock under the clock and re-check your weak topics."));
        } else {
          var ul = el("ul", "notes");
          w.topics.forEach(function (t) { ul.appendChild(el("li", null, t)); });
          box.appendChild(ul);
        }
        out.appendChild(box);
      });
      out.appendChild(el("p", "small",
        "Final week tip: sit the full timed mock at least twice and re-test any topic still under 60% with the adaptive re-test on the mock page."));
      var printBtn = el("button", "btn ghost no-print", "Print this plan");
      printBtn.type = "button";
      printBtn.addEventListener("click", function () { window.print(); });
      out.appendChild(printBtn);
    });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", render);
  else render();
})();
