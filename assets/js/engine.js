/* Test Arena — mock test engine.
   Timed, auto-marked mock tests with per-topic results and a weak-topic
   report. Question banks are static JSON in /assets/data/. Everything runs
   in the visitor's browser; no account, no server, no uploads.
   v2 (perfection pass): per-topic untimed practice mode with instant
   feedback, a results history kept in the visitor's own browser, resume
   of an interrupted attempt, optional question shuffle, keyboard
   answering, and an English/Urdu interface toggle. */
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

  /* ---------- interface strings (English / اردو) ---------- */
  var STR = {
    en: {
      questions: "questions", minutes: "minutes",
      neg: function (n) { return "Negative marking: −" + n + " per wrong answer"; },
      noNeg: "No negative marking", instant: "Instant results + topic report",
      timerNote: "The timer starts when you press Start. You can move back and forth between questions; unanswered questions score zero. When time ends, the test submits itself. Leave mid-way and this device will offer to resume where you stopped.",
      start: "Start the mock test", resume: "Resume your unfinished attempt",
      shuffle: "Shuffle the question order",
      practiceTitle: "Practise one topic (untimed)",
      practiceNote: "Pick a topic and answer with instant feedback — the right answer and explanation appear as soon as you choose. No timer, no pressure: this is the revision mode.",
      pickTopic: "Choose a topic", startPractice: "Start practice",
      qOf: function (a, b, n) { return "Question " + a + " of " + b + " · " + n + " answered"; },
      prev: "← Previous", next: "Next →", finish: "Finish & see results",
      confirm: function (n) { return "You still have " + n + " unanswered question(s). Finish anyway?"; },
      topicsTitle: "Your topics, weakest first",
      thTopic: "Topic", thCorrect: "Correct", thPct: "Score %", thVerdict: "Verdict",
      weakV: "Weak — revise this", okV: "Solid",
      weakHead: "Start revision here: ",
      weakTail: ". These topics scored under 60% — they are the cheapest marks to win back before the real test. Practise them one at a time with the practice mode on this page.",
      noWeakHead: "No weak topic under 60%. ",
      noWeakTail: "Every topic held up. Push for speed next — the real test is a race against the same clock.",
      again: "Take this mock again", backIntro: "Back to the test start",
      reviewTitle: "Every question, explained",
      tagRight: "✓ Correct", tagWrong: "✗ Wrong", tagSkip: "✗ Skipped",
      rightAns: " — right answer: ", youPicked: " · you picked ",
      scoreSub: function (c, w, s, p) { return c + " correct · " + w + " wrong · " + s + " skipped · " + p + "% correct"; },
      histTitle: "Your previous attempts (saved only in this browser)",
      thWhen: "When", thMode: "Mode", thScore: "Score", modeTest: "Mock test", modePractice: "Practice",
      bestLine: function (s, m) { return "Best mock score so far: " + s + " / " + m; },
      practiceOf: function (a, b, t) { return "Practice · " + t + " · question " + a + " of " + b; },
      nextQ: "Next question →", practiceDone: "Practice complete",
      practiceSummary: function (c, t, topic) { return "You answered " + c + " of " + t + " " + topic + " questions correctly. The explanations above are the revision — re-read the ones you missed, then try the full mock."; },
      practiceAnother: "Practise another topic",
      adaptiveHead: "Adaptive re-test — your weakest topics only",
      adaptiveNote: "Built from your past scores on this device: only the topics where you scored under 60%, weakest first. Nothing else is in this set.",
      adaptiveBtn: function (n) { return "Re-test your weak topics (" + n + " questions)"; },
      adaptiveLabel: "Your weakest topics",
      adaptiveEmpty: "Finish a mock first — once a full mock is marked, your weak topics (under 60%) show up here, and one tap builds a practice set from those topics alone.",
      adaptiveSummary: function (c, t) { return "You answered " + c + " of " + t + " questions from your weakest topics correctly. Re-read the explanations for the ones you missed — then take the full mock again and watch the weak list shrink."; },
      reportLink: "Printable report for this attempt",
      loadFail: "This mock test could not be loaded. Check your connection and refresh the page.",
      keys: "Tip: on a keyboard, press 1–4 (or A–D) to answer, and use the arrow keys to move."
    },
    ur: {
      questions: "سوالات", minutes: "منٹ",
      neg: function (n) { return "منفی مارکنگ: ہر غلط جواب پر −" + n; },
      noNeg: "منفی مارکنگ نہیں", instant: "فوری نتیجہ + موضوع وار رپورٹ",
      timerNote: "جب آپ شروع دبائیں گے تو ٹائمر چل پڑے گا۔ آپ سوالات کے درمیان آگے پیچھے جا سکتے ہیں؛ بلا جواب سوال پر صفر نمبر ملتا ہے۔ وقت ختم ہونے پر ٹیسٹ خود جمع ہو جاتا ہے۔ درمیان میں چھوڑ دیں تو یہی آلہ آپ کو وہیں سے جاری رکھنے کی پیشکش کرے گا۔",
      start: "موک ٹیسٹ شروع کریں", resume: "رکا ہوا ٹیسٹ جاری رکھیں",
      shuffle: "سوالات کی ترتیب بدل کر لائیں",
      practiceTitle: "ایک موضوع کی مشق (بغیر ٹائمر)",
      practiceNote: "ایک موضوع منتخب کریں — جواب چنتے ہی درست جواب اور وضاحت سامنے آ جائے گی۔ کوئی ٹائمر نہیں، کوئی دباؤ نہیں: یہ دہرائی کا طریقہ ہے۔",
      pickTopic: "موضوع منتخب کریں", startPractice: "مشق شروع کریں",
      qOf: function (a, b, n) { return "سوال " + a + " از " + b + " · " + n + " حل شدہ"; },
      prev: "← پچھلا", next: "اگلا →", finish: "ختم کریں اور نتیجہ دیکھیں",
      confirm: function (n) { return "ابھی " + n + " سوالات بلا جواب ہیں۔ پھر بھی ختم کریں؟"; },
      topicsTitle: "آپ کے موضوعات — کمزور ترین پہلے",
      thTopic: "موضوع", thCorrect: "درست", thPct: "اسکور %", thVerdict: "رائے",
      weakV: "کمزور — اسے دہرائیں", okV: "ٹھوس",
      weakHead: "یہاں سے دہرائی شروع کریں: ",
      weakTail: "۔ ان موضوعات میں اسکور 60 فیصد سے کم ہے — اصل ٹیسٹ سے پہلے یہی نمبر سب سے آسانی سے واپس مل سکتے ہیں۔ اسی صفحے کے مشق کے طریقے سے انہیں ایک ایک کر کے دہرائیں۔",
      noWeakHead: "کوئی کمزور موضوع نہیں۔ ",
      noWeakTail: "ہر موضوع 60 فیصد سے اوپر رہا۔ اب رفتار بڑھائیں — اصل ٹیسٹ بھی اسی گھڑی کے خلاف دوڑ ہے۔",
      again: "یہ موک دوبارہ دیں", backIntro: "ٹیسٹ کے آغاز پر واپس",
      reviewTitle: "ہر سوال، وضاحت کے ساتھ",
      tagRight: "✓ درست", tagWrong: "✗ غلط", tagSkip: "✗ چھوڑا گیا",
      rightAns: " — درست جواب: ", youPicked: " · آپ نے منتخب کیا: ",
      scoreSub: function (c, w, s, p) { return c + " درست · " + w + " غلط · " + s + " چھوڑے گئے · " + p + "% درست"; },
      histTitle: "آپ کی پچھلی کوششیں (صرف اسی براؤزر میں محفوظ)",
      thWhen: "کب", thMode: "طریقہ", thScore: "اسکور", modeTest: "موک ٹیسٹ", modePractice: "مشق",
      bestLine: function (s, m) { return "اب تک کا بہترین موک اسکور: " + s + " / " + m; },
      practiceOf: function (a, b, t) { return "مشق · " + t + " · سوال " + a + " از " + b; },
      nextQ: "اگلا سوال →", practiceDone: "مشق مکمل",
      practiceSummary: function (c, t, topic) { return "آپ نے " + topic + " کے " + t + " سوالات میں سے " + c + " درست کیے۔ اوپر دی گئی وضاحتیں ہی دہرائی ہیں — جو رہ گئے انہیں دوبارہ پڑھیں، پھر پورا موک آزمائیں۔"; },
      practiceAnother: "کسی اور موضوع کی مشق کریں",
      adaptiveHead: "انطباقی دوبارہ ٹیسٹ — صرف آپ کے کمزور ترین موضوعات",
      adaptiveNote: "یہ سیٹ اسی آلے پر محفوظ آپ کے ماضی کے اسکورز سے بنایا گیا ہے: صرف وہ موضوعات جن میں آپ کا اسکور 60 فیصد سے کم رہا، کمزور ترین پہلے۔ اس سیٹ میں اور کچھ نہیں۔",
      adaptiveBtn: function (n) { return "کمزور موضوعات دوبارہ آزمائیں (" + n + " سوالات)"; },
      adaptiveLabel: "آپ کے کمزور ترین موضوعات",
      adaptiveEmpty: "پہلے ایک مکمل موک دیں — موک پر نمبر لگنے کے بعد آپ کے کمزور موضوعات (60 فیصد سے کم) یہاں نظر آئیں گے، اور ایک ٹیپ سے صرف انہی کی مشق بن جائے گی۔",
      adaptiveSummary: function (c, t) { return "آپ نے اپنے کمزور ترین موضوعات کے " + t + " سوالات میں سے " + c + " درست کیے۔ جو رہ گئے ان کی وضاحتیں دوبارہ پڑھیں — پھر پورا موک دوبارہ دیں اور دیکھیں کمزور فہرست سکڑتی ہے۔"; },
      reportLink: "اس کوشش کی پرنٹ رپورٹ",
      loadFail: "یہ موک ٹیسٹ لوڈ نہیں ہو سکا۔ اپنا کنکشن چیک کر کے صفحہ دوبارہ لوڈ کریں۔",
      keys: "اشارہ: کی بورڈ پر 1 تا 4 (یا A تا D) دبا کر جواب دیں اور تیر والے بٹنوں سے آگے پیچھے جائیں۔"
    }
  };

  /* ---------- browser layer ---------- */
  var root = document.getElementById("mock-root");
  if (!root) return;
  var slug = root.getAttribute("data-test");
  var bank = null;        /* bank as authored */
  var wbank = null;       /* working bank (possibly shuffled) */
  var answers = [], current = 0, timerId = null, leftSec = 0, finished = false;
  var mode = "test";      /* "test" | "practice" */
  var pList = [], pPos = 0, pPicked = null, pCorrect = 0, pLabel = "", pStats = {};
  var introNote = null;   /* one-shot note (e.g. adaptive asked for with no history) */
  var lang = "en";
  try { lang = localStorage.getItem("ta-lang") === "ur" ? "ur" : "en"; } catch (e) {}
  function S() { return STR[lang]; }
  function store(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function read(k, dflt) { try { var v = localStorage.getItem(k); return v ? JSON.parse(v) : dflt; } catch (e) { return dflt; } }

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
  function applyDir() {
    root.setAttribute("dir", lang === "ur" ? "rtl" : "ltr");
    root.setAttribute("lang", lang === "ur" ? "ur" : "en");
  }
  function langToggle() {
    var b = el("button", "btn ghost lang-btn", lang === "ur" ? "English" : "اردو میں دیکھیں");
    b.type = "button";
    b.addEventListener("click", function () {
      lang = lang === "ur" ? "en" : "ur";
      try { localStorage.setItem("ta-lang", lang); } catch (e) {}
      if (mode === "practice" && pList.length && !finished) { renderPractice(); }
      else if (!finished && wbank && timerId) { renderQuiz(); }
      else showIntro();
    });
    return b;
  }

  /* ---------- history ---------- */
  function saveHistory(entry) {
    var h = read("ta-hist-" + slug, []);
    h.unshift(entry);
    store("ta-hist-" + slug, h.slice(0, 20));
    store("ta-last-" + slug, { when: entry.when, score: entry.score, max: entry.max, pct: entry.pct });
  }
  function historyBlock() {
    var h = read("ta-hist-" + slug, []);
    if (!h.length) return null;
    var wrap = el("div", "history");
    wrap.appendChild(el("h3", null, S().histTitle));
    var best = null;
    h.forEach(function (e) { if (e.mode === "test" && (best === null || e.pct > best.pct)) best = e; });
    if (best) wrap.appendChild(el("p", "small", S().bestLine(best.score, best.max)));
    var table = el("table", "topics hist-table");
    var thead = el("tr");
    [S().thWhen, S().thMode, S().thScore, S().thPct].forEach(function (t) { thead.appendChild(el("th", null, t)); });
    table.appendChild(thead);
    h.slice(0, 5).forEach(function (e) {
      var tr = el("tr");
      tr.appendChild(el("td", null, new Date(e.when).toLocaleDateString()));
      tr.appendChild(el("td", null, e.mode === "practice" ? S().modePractice : S().modeTest));
      tr.appendChild(el("td", null, e.score + " / " + e.max));
      tr.appendChild(el("td", null, e.pct + "%"));
      table.appendChild(tr);
    });
    wrap.appendChild(table);
    return wrap;
  }

  /* ---------- adaptive re-test (rules-based, from saved history) ---------- */
  /* Weak topics = topics under 60% aggregated across this mock's saved
     full-test attempts — the same rule the /progress/ dashboard uses.
     Practice attempts do not feed it, so the list only moves when a real
     mock is re-taken. Plain arithmetic on the visitor's own scores. */
  function weakFromHistory() {
    var h = read("ta-hist-" + slug, []);
    var map = {}, order = [];
    h.forEach(function (e) {
      if (!e || e.mode !== "test" || !Array.isArray(e.topics)) return;
      e.topics.forEach(function (r) {
        if (!r || typeof r.total !== "number" || !r.total) return;
        if (!map[r.topic]) { map[r.topic] = { topic: r.topic, total: 0, correct: 0 }; order.push(r.topic); }
        map[r.topic].total += r.total;
        map[r.topic].correct += (typeof r.correct === "number" ? r.correct : 0);
      });
    });
    return order.map(function (t) {
      var s = map[t];
      s.pct = s.total ? Math.round((s.correct / s.total) * 100) : 0;
      return s;
    }).filter(function (s) { return s.pct < 60; })
      .sort(function (a, b) { return a.pct - b.pct || b.total - a.total; });
  }
  function countQuestions(weakList) {
    var set = {};
    weakList.forEach(function (w) { set[w.topic] = true; });
    return bank.questions.filter(function (q) { return set[q.topic]; }).length;
  }
  /* Build a practice set containing ONLY the given topics' questions,
     weakest topic first. Returns false when there is nothing to build. */
  function startAdaptive(weakList) {
    if (!weakList || !weakList.length || !bank) return false;
    var idx = [];
    weakList.forEach(function (w) {
      bank.questions.forEach(function (q, i) { if (q.topic === w.topic) idx.push(i); });
    });
    if (!idx.length) return false;
    startPracticeSet(idx, S().adaptiveLabel);
    return true;
  }

  /* ---------- intro ---------- */
  function topicNames() {
    var seen = [], map = {};
    bank.questions.forEach(function (q) { if (!map[q.topic]) { map[q.topic] = 0; seen.push(q.topic); } map[q.topic]++; });
    return seen.map(function (t) { return { topic: t, count: map[t] }; });
  }

  function showIntro() {
    finished = false; mode = "test"; wbank = null;
    if (timerId) { clearInterval(timerId); timerId = null; }
    applyDir();
    root.innerHTML = "";
    var box = el("div", "mock-intro");
    box.appendChild(langToggle());
    if (introNote) {
      var nb = el("div", "note-box");
      nb.appendChild(document.createTextNode(introNote));
      box.appendChild(nb);
      introNote = null;
    }
    var introText = (lang === "ur" && bank.intro_ur) ? bank.intro_ur : bank.intro;
    box.appendChild(el("p", null, introText));
    var meta = el("div", "mock-meta");
    [bank.questions.length + " " + S().questions,
     bank.minutes + " " + S().minutes,
     bank.negative > 0 ? S().neg(bank.negative) : S().noNeg,
     S().instant
    ].forEach(function (t) { meta.appendChild(el("span", null, t)); });
    box.appendChild(meta);
    box.appendChild(el("p", "small", S().timerNote));
    box.appendChild(el("p", "small", S().keys));

    var prog = read("ta-prog-" + slug, null);
    if (prog && prog.answers && prog.answers.some(function (a) { return a !== null; })) {
      var rb = el("button", "btn", S().resume);
      rb.addEventListener("click", function () { resumeTest(prog); });
      box.appendChild(rb);
      box.appendChild(document.createTextNode(" "));
    }
    var shufWrap = el("label", "shuffle-wrap");
    var shuf = document.createElement("input");
    shuf.type = "checkbox"; shuf.id = "ta-shuffle";
    shufWrap.appendChild(shuf);
    shufWrap.appendChild(document.createTextNode(" " + S().shuffle));
    box.appendChild(shufWrap);
    var btn = el("button", "btn", S().start);
    btn.addEventListener("click", function () { startTest(shuf.checked, null); });
    box.appendChild(btn);

    /* practice mode */
    var prac = el("div", "practice-box");
    prac.appendChild(el("h3", null, S().practiceTitle));
    prac.appendChild(el("p", "small", S().practiceNote));
    var sel = document.createElement("select");
    sel.className = "topic-select"; sel.setAttribute("aria-label", S().pickTopic);
    topicNames().forEach(function (t) {
      var o = document.createElement("option");
      o.value = t.topic; o.textContent = t.topic + " (" + t.count + ")";
      sel.appendChild(o);
    });
    prac.appendChild(sel);
    var pb = el("button", "btn ghost", S().startPractice);
    pb.addEventListener("click", function () { startPractice(sel.value); });
    prac.appendChild(pb);
    box.appendChild(prac);

    /* adaptive re-test: a practice set built only from this visitor's
       weakest topics (<60% across their saved mock attempts on this device) */
    var weakHist = weakFromHistory();
    if (weakHist.length) {
      var abox = el("div", "practice-box adaptive-box");
      abox.appendChild(el("h3", null, S().adaptiveHead));
      abox.appendChild(el("p", "small", S().adaptiveNote));
      abox.appendChild(el("p", "small", weakHist.map(function (w) {
        return w.topic + " (" + w.pct + "%)";
      }).join(" · ")));
      var abtn = el("button", "btn", S().adaptiveBtn(countQuestions(weakHist)));
      abtn.addEventListener("click", function () { startAdaptive(weakHist); });
      abox.appendChild(abtn);
      box.appendChild(abox);
    }

    var hist = historyBlock();
    if (hist) box.appendChild(hist);
    root.appendChild(box);
  }

  /* ---------- timed test ---------- */
  function buildWorking(shuffled) {
    var qs = bank.questions.slice();
    if (shuffled) {
      for (var i = qs.length - 1; i > 0; i--) {
        var j = Math.floor(Math.random() * (i + 1));
        var tmp = qs[i]; qs[i] = qs[j]; qs[j] = tmp;
      }
    }
    return { slug: bank.slug, title: bank.title, minutes: bank.minutes,
             negative: bank.negative, intro: bank.intro, questions: qs,
             order: qs.map(function (q) { return bank.questions.indexOf(q); }) };
  }

  function startTest(shuffled, resume) {
    mode = "test"; finished = false;
    if (resume) {
      wbank = { slug: bank.slug, title: bank.title, minutes: bank.minutes, negative: bank.negative,
                intro: bank.intro,
                questions: resume.order.map(function (ix) { return bank.questions[ix]; }),
                order: resume.order };
      answers = resume.answers.slice();
      current = resume.current || 0;
      leftSec = resume.leftSec;
    } else {
      wbank = buildWorking(shuffled);
      answers = new Array(wbank.questions.length).fill(null);
      current = 0;
      leftSec = bank.minutes * 60;
    }
    renderQuiz();
    var tick = 0;
    timerId = setInterval(function () {
      leftSec--; tick++;
      var t = document.getElementById("ta-timer");
      if (t) { t.textContent = fmtTime(Math.max(leftSec, 0)); if (leftSec <= 60) t.classList.add("low"); }
      if (tick % 5 === 0) saveProgress();
      if (leftSec <= 0) finishTest();
    }, 1000);
  }
  function resumeTest(prog) { startTest(false, prog); }
  function saveProgress() {
    if (finished || mode !== "test" || !wbank) return;
    store("ta-prog-" + slug, { answers: answers, current: current, leftSec: leftSec, order: wbank.order });
  }

  function renderQuiz() {
    var q = wbank.questions[current];
    applyDir();
    root.innerHTML = "";
    var top = el("div", "quiz-top");
    var timer = el("div", "timer"); timer.id = "ta-timer"; timer.setAttribute("role", "timer"); timer.textContent = fmtTime(Math.max(leftSec, 0));
    if (leftSec <= 60) timer.classList.add("low");
    top.appendChild(timer);
    var prog = el("div", "progress");
    var bar = el("div", "progress-bar"); var fill = el("i");
    var answered = answers.filter(function (a) { return a !== null; }).length;
    fill.style.width = Math.round((answered / wbank.questions.length) * 100) + "%";
    bar.appendChild(fill); prog.appendChild(bar);
    prog.appendChild(el("div", "q-count", S().qOf(current + 1, wbank.questions.length, answered)));
    top.appendChild(prog);
    top.appendChild(langToggle());
    root.appendChild(top);

    root.appendChild(el("span", "q-topic", q.topic));
    root.appendChild(el("p", "q-text", q.q));
    var opts = el("div", "options");
    q.options.forEach(function (optText, oi) {
      var b = el("button", "opt" + (answers[current] === oi ? " sel" : ""));
      b.type = "button";
      b.appendChild(el("span", "opt-key", "ABCD"[oi]));
      b.appendChild(el("span", null, optText));
      b.addEventListener("click", function () { answers[current] = oi; saveProgress(); renderQuiz(); });
      opts.appendChild(b);
    });
    root.appendChild(opts);

    var nav = el("div", "quiz-nav");
    var prev = el("button", "btn ghost", S().prev);
    prev.disabled = current === 0;
    prev.addEventListener("click", function () { if (current > 0) { current--; renderQuiz(); } });
    var next = el("button", "btn ghost", S().next);
    next.disabled = current === wbank.questions.length - 1;
    next.addEventListener("click", function () { if (current < wbank.questions.length - 1) { current++; renderQuiz(); } });
    var fin = el("button", "btn", S().finish);
    fin.addEventListener("click", function () {
      var left = answers.filter(function (a) { return a === null; }).length;
      if (left > 0 && !window.confirm(S().confirm(left))) return;
      finishTest();
    });
    nav.appendChild(prev); nav.appendChild(next); nav.appendChild(fin);
    root.appendChild(nav);

    var pal = el("div", "palette");
    wbank.questions.forEach(function (_, i) {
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
    if (timerId) { clearInterval(timerId); timerId = null; }
    try { localStorage.removeItem("ta-prog-" + slug); } catch (e) {}
    var res = grade(wbank, answers);
    /* topics are saved with the attempt (same ta-hist-<slug> store) so the
       /progress/ dashboard can name weak topics from real past attempts.
       Older entries without topics stay valid — the dashboard says so. */
    saveHistory({ when: new Date().toISOString(), mode: "test", score: res.score, max: res.maxScore, pct: res.pct,
                  topics: res.topics.map(function (r) {
                    return { topic: r.topic, total: r.total, correct: r.correct, pct: r.pct };
                  }) });
    renderResults(res);
    root.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  function renderResults(res) {
    applyDir();
    root.innerHTML = "";
    var hero = el("div", "score-hero");
    hero.appendChild(el("div", "score-big", res.score + " / " + res.maxScore));
    hero.appendChild(el("div", "score-sub",
      S().scoreSub(res.correct, res.attempted - res.correct, res.total - res.attempted, res.pct)));
    root.appendChild(hero);

    root.appendChild(el("h3", null, S().topicsTitle));
    var table = el("table", "topics");
    var thead = el("tr");
    [S().thTopic, S().thCorrect, S().thPct, S().thVerdict].forEach(function (h) { thead.appendChild(el("th", null, h)); });
    table.appendChild(thead);
    res.topics.forEach(function (r) {
      var tr = el("tr");
      tr.appendChild(el("td", null, r.topic));
      tr.appendChild(el("td", null, r.correct + " / " + r.total));
      tr.appendChild(el("td", null, r.pct + "%"));
      tr.appendChild(el("td", r.pct < 60 ? "weak" : "ok-t", r.pct < 60 ? S().weakV : S().okV));
      table.appendChild(tr);
    });
    root.appendChild(table);

    if (res.weak.length) {
      var w = el("div", "note-box");
      w.appendChild(el("strong", null, S().weakHead));
      w.appendChild(document.createTextNode(res.weak.map(function (r) { return r.topic; }).join(" · ") + S().weakTail));
      root.appendChild(w);
    } else {
      var g = el("div", "note-box");
      g.appendChild(el("strong", null, S().noWeakHead));
      g.appendChild(document.createTextNode(S().noWeakTail));
      root.appendChild(g);
    }

    var again = el("button", "btn", S().again);
    again.addEventListener("click", showIntro);
    root.appendChild(again);

    /* one tap from the results: re-test only the weak topics just marked,
       and a printable report of the attempt just saved (it is the newest
       entry — index 0 — in this mock's history) */
    var postNav = el("div", "quiz-nav");
    if (res.weak.length) {
      var abtn2 = el("button", "btn", S().adaptiveBtn(countQuestions(res.weak)));
      abtn2.addEventListener("click", function () { startAdaptive(res.weak); });
      postNav.appendChild(abtn2);
    }
    var reportA = el("a", "btn ghost", S().reportLink);
    reportA.href = "/report/?m=" + encodeURIComponent(slug) + "&i=0";
    postNav.appendChild(reportA);
    root.appendChild(postNav);

    var hist = historyBlock();
    if (hist) root.appendChild(hist);

    root.appendChild(el("h3", null, S().reviewTitle));
    res.detail.forEach(function (d) {
      var q = wbank.questions[d.index];
      var item = el("div", "review-item " + (d.isRight ? "right" : "wrong"));
      item.appendChild(el("div", "r-q", (d.index + 1) + ". " + q.q));
      var ans = el("p", "r-ans");
      ans.appendChild(el("span", d.isRight ? "tag-right" : "tag-wrong",
        d.isRight ? S().tagRight : (d.picked === null ? S().tagSkip : S().tagWrong)));
      ans.appendChild(document.createTextNode(S().rightAns + "ABCD"[d.correctIndex] + ". " + q.options[d.correctIndex] +
        (d.picked !== null && !d.isRight ? S().youPicked + "ABCD"[d.picked] + ". " + q.options[d.picked] : "")));
      item.appendChild(ans);
      item.appendChild(el("div", "r-exp", q.explain));
      root.appendChild(item);
    });
  }

  /* ---------- practice mode ---------- */
  function startPractice(topic) {
    var idx = [];
    bank.questions.forEach(function (q, i) { if (q.topic === topic) idx.push(i); });
    startPracticeSet(idx, topic);
  }

  /* A practice set is any ordered list of question indices with a label —
     one topic (classic practice) or several weak topics (adaptive re-test).
     Per-topic results are tracked as it runs so the saved history entry
     carries the same breakdown shape a full mock saves. */
  function startPracticeSet(indices, label) {
    mode = "practice"; finished = false; pLabel = label; pPos = 0; pPicked = null; pCorrect = 0;
    if (timerId) { clearInterval(timerId); timerId = null; }
    pList = indices.slice();
    pStats = {};
    pList.forEach(function (qi) {
      var t = bank.questions[qi].topic;
      if (!pStats[t]) pStats[t] = { topic: t, total: 0, correct: 0 };
      pStats[t].total++;
    });
    renderPractice();
  }

  function renderPractice() {
    applyDir();
    root.innerHTML = "";
    var qi = pList[pPos];
    var q = bank.questions[qi];
    var top = el("div", "quiz-top");
    top.appendChild(el("div", "q-count", S().practiceOf(pPos + 1, pList.length, pLabel)));
    top.appendChild(langToggle());
    root.appendChild(top);
    root.appendChild(el("span", "q-topic", q.topic));
    root.appendChild(el("p", "q-text", q.q));
    var opts = el("div", "options");
    q.options.forEach(function (optText, oi) {
      var cls = "opt";
      if (pPicked !== null) {
        if (oi === q.answer) cls += " right";
        else if (oi === pPicked) cls += " wrongpick";
      } else if (oi === pPicked) cls += " sel";
      var b = el("button", cls);
      b.type = "button";
      if (pPicked !== null) b.disabled = true;
      b.appendChild(el("span", "opt-key", "ABCD"[oi]));
      b.appendChild(el("span", null, optText));
      b.addEventListener("click", function () {
        if (pPicked !== null) return;
        pPicked = oi;
        if (oi === q.answer) { pCorrect++; pStats[q.topic].correct++; }
        renderPractice();
      });
      opts.appendChild(b);
    });
    root.appendChild(opts);
    if (pPicked !== null) {
      var exp = el("div", "r-exp practice-exp", q.explain);
      root.appendChild(exp);
      var nav = el("div", "quiz-nav");
      if (pPos < pList.length - 1) {
        var nb = el("button", "btn", S().nextQ);
        nb.addEventListener("click", function () { pPos++; pPicked = null; renderPractice(); });
        nav.appendChild(nb);
      } else {
        var fb = el("button", "btn", S().practiceDone);
        fb.addEventListener("click", finishPractice);
        nav.appendChild(fb);
      }
      root.appendChild(nav);
    }
    var quit = el("div", "quiz-nav");
    var qb = el("button", "btn ghost", S().backIntro);
    qb.addEventListener("click", showIntro);
    quit.appendChild(qb);
    root.appendChild(quit);
  }

  function finishPractice() {
    finished = true;
    var total = pList.length;
    var pct = total ? Math.round((pCorrect / total) * 100) : 0;
    var rows = Object.keys(pStats).map(function (t) {
      var s = pStats[t];
      return { topic: s.topic, total: s.total, correct: s.correct,
               pct: s.total ? Math.round((s.correct / s.total) * 100) : 0 };
    }).sort(function (a, b) { return a.pct - b.pct || b.total - a.total; });
    saveHistory({ when: new Date().toISOString(), mode: "practice", score: pCorrect, max: total, pct: pct,
                  topics: rows });
    applyDir();
    root.innerHTML = "";
    var hero = el("div", "score-hero");
    hero.appendChild(el("div", "score-big", pCorrect + " / " + total));
    hero.appendChild(el("div", "score-sub", S().practiceDone + " · " + pLabel));
    root.appendChild(hero);
    root.appendChild(el("p", null, rows.length === 1
      ? S().practiceSummary(pCorrect, total, rows[0].topic)
      : S().adaptiveSummary(pCorrect, total)));
    var nav = el("div", "quiz-nav");
    var again = el("button", "btn", S().practiceAnother);
    again.addEventListener("click", showIntro);
    var full = el("button", "btn ghost", S().start);
    full.addEventListener("click", function () { startTest(false, null); });
    nav.appendChild(again); nav.appendChild(full);
    root.appendChild(nav);
    var hist = historyBlock();
    if (hist) root.appendChild(hist);
    root.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  /* ---------- keyboard ---------- */
  document.addEventListener("keydown", function (ev) {
    if (finished || !wbank || mode !== "test" || !timerId) return;
    if (ev.target && (ev.target.tagName === "SELECT" || ev.target.tagName === "INPUT" || ev.target.tagName === "TEXTAREA")) return;
    var k = ev.key;
    var idx = -1;
    if (k >= "1" && k <= "4") idx = Number(k) - 1;
    else if ("abcdABCD".indexOf(k) >= 0) idx = "abcdABCD".indexOf(k.toLowerCase()) % 4;
    if (idx >= 0 && idx < wbank.questions[current].options.length) {
      answers[current] = idx; saveProgress(); renderQuiz();
    } else if (k === "ArrowRight" && current < wbank.questions.length - 1) { current++; renderQuiz(); }
    else if (k === "ArrowLeft" && current > 0) { current--; renderQuiz(); }
  });

  fetch("/assets/data/" + slug + ".json")
    .then(function (r) { if (!r.ok) throw new Error("bank missing"); return r.json(); })
    .then(function (data) {
      bank = data;
      /* deep links from /progress/: #adaptive builds the weak-topic set,
         #practice=<topic> opens that topic's practice set directly */
      var hash = "";
      try { hash = window.location.hash || ""; } catch (e) {}
      if (hash === "#adaptive") {
        if (!startAdaptive(weakFromHistory())) {
          introNote = S().adaptiveEmpty;
          showIntro();
        }
      } else if (hash.indexOf("#practice=") === 0) {
        var want = decodeURIComponent(hash.slice("#practice=".length));
        if (topicNames().some(function (t) { return t.topic === want; })) startPractice(want);
        else showIntro();
      } else showIntro();
    })
    .catch(function () {
      root.innerHTML = "";
      root.appendChild(el("p", null, STR.en.loadFail));
    });
})();
