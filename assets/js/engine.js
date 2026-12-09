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

  /* Pure bookmark-store transform. The store is a plain object:
     { "<bank-slug>": [originalBankIndex, ...sorted] } — indices are into
     the AUTHORED bank's questions array (never shuffled positions). */
  function toggleBookmarkIn(map, slug, idx) {
    var next = {};
    Object.keys(map || {}).forEach(function (k) { if (Array.isArray(map[k])) next[k] = map[k].slice(); });
    var arr = next[slug] ? next[slug].slice() : [];
    var at = arr.indexOf(idx);
    if (at >= 0) arr.splice(at, 1); else { arr.push(idx); arr.sort(function (a, b) { return a - b; }); }
    if (arr.length) next[slug] = arr; else delete next[slug];
    return next;
  }
  /* Pure review-filter counts: wrong = answered but not right,
     skipped = never answered, flagged = flag set (any answer state). */
  function reviewCounts(detail, flags) {
    var c = { all: detail.length, right: 0, wrong: 0, skipped: 0, flagged: 0 };
    detail.forEach(function (d, i) {
      if (d.picked === null) c.skipped++;
      else if (d.isRight) c.right++;
      else c.wrong++;
      if (flags && flags[i]) c.flagged++;
    });
    return c;
  }

  if (typeof module !== "undefined" && module.exports) {
    module.exports = { grade: grade, toggleBookmarkIn: toggleBookmarkIn, reviewCounts: reviewCounts };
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
      flag: "Flag for review", flagged: "Flagged for review",
      bookmark: "Bookmark this question", bookmarked: "Bookmarked",
      clearAnswer: "Clear answer",
      legendAnswered: "Answered", legendFlagged: "Flagged", legendAnsFlag: "Answered + flagged",
      legendCurrent: "Current", legendUnseen: "Not seen yet",
      filterAll: "All", filterWrong: "Wrong", filterSkipped: "Skipped", filterFlagged: "Flagged",
      scoreMarksLabel: "Score (marks after deduction)",
      pctCorrectLabel: "% correct",
      practiceScoreLabel: "Practice score (questions correct)",
      bookmarksTitle: "Your bookmarked questions (saved on this device)",
      bookmarksNote: "Tap one to practise it. Bookmarks live in this browser only — the full list also shows on this page whenever you return.",
      resumePractice: function (label, a, b) { return "Resume saved practice — " + label + " · question " + a + " of " + b; },
      loadFail: "This mock test could not be loaded. Check your connection and refresh the page.",
      retry: "Try loading again",
      checkTitle: "Before you finish — check these",
      checkUnanswered: function (n) { return n + " question(s) still unanswered:"; },
      checkFlagged: function (n) { return n + " question(s) flagged for review:"; },
      checkAll: "Every question is answered. The timer keeps running while you check.",
      checkKeep: "Keep answering", checkFinish: "Finish now & see results",
      calc: "Calculator", calcClose: "Close calculator",
      urduNote: "Note: the questions on this mock are in English. The اردو button changes the instructions and buttons only.",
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
      flag: "جائزے کے لیے نشان لگائیں", flagged: "نشان زد — جائزے کے لیے",
      bookmark: "یہ سوال محفوظ کریں", bookmarked: "محفوظ شدہ",
      clearAnswer: "جواب صاف کریں",
      legendAnswered: "حل شدہ", legendFlagged: "نشان زد", legendAnsFlag: "حل شدہ + نشان زد",
      legendCurrent: "موجودہ", legendUnseen: "ابھی نہیں دیکھا",
      filterAll: "تمام", filterWrong: "غلط", filterSkipped: "چھوڑے گئے", filterFlagged: "نشان زد",
      scoreMarksLabel: "اسکور (کٹوتی کے بعد نمبر)",
      pctCorrectLabel: "% درست",
      practiceScoreLabel: "مشق اسکور (درست سوالات)",
      bookmarksTitle: "آپ کے محفوظ کردہ سوالات (صرف اسی آلے پر)",
      bookmarksNote: "کسی ایک پر ٹیپ کریں تو اس کی مشق شروع ہو جائے گی۔ محفوظ سوالات صرف اسی براؤزر میں رہتے ہیں۔",
      resumePractice: function (label, a, b) { return "محفوظ مشق جاری رکھیں — " + label + " · سوال " + a + " از " + b; },
      loadFail: "یہ موک ٹیسٹ لوڈ نہیں ہو سکا۔ اپنا کنکشن چیک کر کے صفحہ دوبارہ لوڈ کریں۔",
      retry: "دوبارہ لوڈ کریں",
      checkTitle: "ختم کرنے سے پہلے — یہ چیک کریں",
      checkUnanswered: function (n) { return n + " سوالات ابھی بلا جواب ہیں:"; },
      checkFlagged: function (n) { return n + " سوالات جائزے کے لیے نشان زد ہیں:"; },
      checkAll: "ہر سوال کا جواب دیا جا چکا ہے۔ چیک کے دوران ٹائمر چلتا رہتا ہے۔",
      checkKeep: "جواب جاری رکھیں", checkFinish: "ابھی ختم کریں اور نتیجہ دیکھیں",
      calc: "کیلکولیٹر", calcClose: "کیلکولیٹر بند کریں",
      urduNote: "نوٹ: اس موک کے سوالات انگریزی میں ہیں۔ اردو بٹن صرف ہدایات اور بٹنوں کی زبان بدلتا ہے۔",
      keys: "اشارہ: کی بورڈ پر 1 تا 4 (یا A تا D) دبا کر جواب دیں اور تیر والے بٹنوں سے آگے پیچھے جائیں۔"
    }
  };

  /* ---------- browser layer ---------- */
  var root = document.getElementById("mock-root");
  if (!root) return;
  var slug = root.getAttribute("data-test");
  var bank = null;        /* bank as authored */
  var wbank = null;       /* working bank (possibly shuffled) */
  var answers = [], flags = [], current = 0, timerId = null, leftSec = 0, finished = false;
  var mode = "test";      /* "test" | "practice" */
  var pList = [], pPos = 0, pPicked = null, pCorrect = 0, pLabel = "", pStats = {}, pPicks = [];
  var introNote = null;   /* one-shot note (e.g. adaptive asked for with no history) */
  var lastRes = null;     /* last graded result, so the results screen survives a language toggle */
  var pendingFocus = null; /* selector to refocus after a re-render (a11y: never strand keyboard/SR users) */
  var calcOpen = false, calcVal = "";
  var lang = "en";
  try { lang = localStorage.getItem("ta-lang") === "ur" ? "ur" : "en"; } catch (e) {}
  function S() { return STR[lang]; }
  function store(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function read(k, dflt) { try { var v = localStorage.getItem(k); return v ? JSON.parse(v) : dflt; } catch (e) { return dflt; } }

  /* ---------- beforeunload guard (timed attempts only) ---------- */
  function guardHandler(e) { e.preventDefault(); e.returnValue = ""; return ""; }
  function guardOn() { window.addEventListener("beforeunload", guardHandler); }
  function guardOff() { window.removeEventListener("beforeunload", guardHandler); }

  /* ---------- bookmarks (device-local, per bank + authored question index) ----------
     Storage format (documented for the pages worker):
       localStorage key "ta-bookmarks"
       value: JSON object { "<bank-slug>": [authoredQuestionIndex, ...] }
       Indices are positions in the authored bank JSON's questions array,
       sorted ascending, de-duplicated; a bank key is removed when empty. */
  var BM_KEY = "ta-bookmarks";
  function readBookmarks() { var m = read(BM_KEY, {}); return (m && typeof m === "object" && !Array.isArray(m)) ? m : {}; }
  function isBookmarked(origIdx) { var a = readBookmarks()[slug]; return Array.isArray(a) && a.indexOf(origIdx) >= 0; }
  function toggleBookmark(origIdx) { store(BM_KEY, toggleBookmarkIn(readBookmarks(), slug, origIdx)); return isBookmarked(origIdx); }
  function bookmarkButton(origIdx, onChange) {
    var b = el("button", "btn ghost bookmark-btn");
    b.type = "button";
    b.setAttribute("data-bookmark-index", String(origIdx));
    function paint() {
      var on = isBookmarked(origIdx);
      b.className = "btn ghost bookmark-btn" + (on ? " on" : "");
      b.textContent = on ? "★ " + S().bookmarked : "☆ " + S().bookmark;
      b.setAttribute("aria-pressed", on ? "true" : "false");
    }
    paint();
    b.addEventListener("click", function () { toggleBookmark(origIdx); paint(); if (onChange) onChange(); });
    return b;
  }
  /* Render helper the pages worker can reuse on engine pages (and the
     format above is all /progress/ needs to render its own list). */
  window.TestArenaBookmarks = {
    key: BM_KEY,
    read: readBookmarks,
    has: function (s, i) { var a = readBookmarks()[s]; return Array.isArray(a) && a.indexOf(i) >= 0; },
    renderInto: function (container, bankSlug, bankData) {
      if (!container || !bankData || !bankData.questions) return 0;
      var idxs = readBookmarks()[bankSlug] || [];
      container.innerHTML = "";
      container.setAttribute("data-ta-bookmarks", bankSlug);
      idxs.forEach(function (ix) {
        var q = bankData.questions[ix]; if (!q) return;
        var item = document.createElement("div");
        item.className = "bookmark-item";
        item.setAttribute("data-qindex", String(ix));
        item.textContent = (ix + 1) + ". " + q.q;
        container.appendChild(item);
      });
      return idxs.length;
    }
  };

  /* ---------- honesty notes rendered by the engine ---------- */
  function honestyNote() {
    var text = null;
    if (slug === "ecat-mathematics") {
      text = "Marking note: UET's current ECAT rules (Fall 2026 announcement) give +4 for a correct answer and deduct nothing for a wrong one — there is no negative marking, so attempt every question. This mock follows the same rule at +1 per question, scored out of 50.";
    } else if (slug === "mdcat-biology") {
      text = "Scope note: this mock covers Biology only. The real MDCAT also includes Chemistry, Physics, English and Logical Reasoning — there are no mocks for those subjects here yet.";
    }
    if (!text) return null;
    var n = el("div", "note-box honesty-note");
    n.appendChild(document.createTextNode(text));
    return n;
  }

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
      else if (finished && lastRes) { renderResults(lastRes); }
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
    guardOff();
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
    if (lang === "ur" && !bank.intro_ur) box.appendChild(el("p", "small", S().urduNote));
    if (lang === "en" && !bank.intro_ur) box.appendChild(el("p", "small", S().urduNote));
    var meta = el("div", "mock-meta");
    [bank.questions.length + " " + S().questions,
     bank.minutes + " " + S().minutes,
     bank.negative > 0 ? S().neg(bank.negative) : S().noNeg,
     S().instant
    ].forEach(function (t) { meta.appendChild(el("span", null, t)); });
    box.appendChild(meta);
    box.appendChild(el("p", "small", S().timerNote));
    box.appendChild(el("p", "small", S().keys));
    var hn = honestyNote();
    if (hn) box.appendChild(hn);

    var prog = read("ta-prog-" + slug, null);
    var hasResume = !!(prog && prog.answers && (prog.answers.some(function (a) { return a !== null; }) ||
        (Array.isArray(prog.flags) && prog.flags.some(function (f) { return !!f; }))));
    if (hasResume) {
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
    /* one primary door: when a resume exists it is primary and Start steps back */
    var btn = el("button", hasResume ? "btn ghost" : "btn", S().start);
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
    /* saved practice (ta-prac-<slug>) — resume offered on return */
    var savedPrac = read("ta-prac-" + slug, null);
    if (savedPrac && Array.isArray(savedPrac.list) && savedPrac.list.length) {
      var rpb = el("button", "btn resume-practice-btn",
        S().resumePractice(savedPrac.label || "", (savedPrac.pos || 0) + 1, savedPrac.list.length));
      rpb.addEventListener("click", function () { resumePractice(savedPrac); });
      prac.appendChild(rpb);
    }
    box.appendChild(prac);

    /* bookmarked questions for this bank — tap one to practise just it */
    var bmIdx = readBookmarks()[slug] || [];
    if (bmIdx.length) {
      var bmbox = el("div", "practice-box bookmarks-box");
      bmbox.appendChild(el("h3", null, S().bookmarksTitle));
      bmbox.appendChild(el("p", "small", S().bookmarksNote));
      var bmlist = el("div", "ta-bookmarks-list");
      bmlist.setAttribute("data-ta-bookmarks", slug);
      bmIdx.forEach(function (ix) {
        var q = bank.questions[ix]; if (!q) return;
        var item = el("button", "bookmark-item", (ix + 1) + ". " + q.q);
        item.type = "button";
        item.setAttribute("data-qindex", String(ix));
        item.addEventListener("click", function () { startPracticeSet([ix], S().bookmarksTitle); });
        bmlist.appendChild(item);
      });
      bmbox.appendChild(bmlist);
      box.appendChild(bmbox);
    }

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
      var abtn = el("button", "btn ghost", S().adaptiveBtn(countQuestions(weakHist)));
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
             negative: bank.negative, intro: bank.intro, calculator: !!bank.calculator, questions: qs,
             order: qs.map(function (q) { return bank.questions.indexOf(q); }) };
  }

  function startTest(shuffled, resume) {
    mode = "test"; finished = false;
    if (resume) {
      wbank = { slug: bank.slug, title: bank.title, minutes: bank.minutes, negative: bank.negative,
                intro: bank.intro, calculator: !!bank.calculator,
                questions: resume.order.map(function (ix) { return bank.questions[ix]; }),
                order: resume.order };
      answers = resume.answers.slice();
      flags = (Array.isArray(resume.flags) ? resume.flags : []).map(function (f) { return !!f; });
      while (flags.length < wbank.questions.length) flags.push(false);
      current = resume.current || 0;
      leftSec = resume.leftSec;
    } else {
      wbank = buildWorking(shuffled);
      answers = new Array(wbank.questions.length).fill(null);
      flags = new Array(wbank.questions.length).fill(false);
      current = 0;
      leftSec = bank.minutes * 60;
    }
    guardOn();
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
    store("ta-prog-" + slug, { answers: answers, flags: flags, current: current, leftSec: leftSec, order: wbank.order });
  }

  /* after a re-render, put keyboard/screen-reader focus back on the
     equivalent control instead of stranding it on <body> */
  function refocus() {
    if (!pendingFocus) return;
    var t = root.querySelector(pendingFocus);
    pendingFocus = null;
    if (t && t.focus) t.focus();
  }

  function renderQuiz() {
    var q = wbank.questions[current];
    applyDir();
    root.innerHTML = "";
    var live = el("div", "sr-only");
    live.setAttribute("aria-live", "polite");
    live.textContent = S().qOf(current + 1, wbank.questions.length,
      answers.filter(function (a) { return a !== null; }).length);
    root.appendChild(live);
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
    if (wbank.calculator) {
      var calcBtn = el("button", "btn ghost calc-btn", "🧮 " + S().calc);
      calcBtn.type = "button";
      calcBtn.setAttribute("aria-expanded", calcOpen ? "true" : "false");
      calcBtn.addEventListener("click", function () {
        calcOpen = !calcOpen; pendingFocus = ".calc-btn"; renderQuiz();
      });
      top.appendChild(calcBtn);
    }
    top.appendChild(langToggle());
    root.appendChild(top);
    if (calcOpen && wbank.calculator) root.appendChild(calcPanel());

    root.appendChild(el("span", "q-topic", q.topic));
    root.appendChild(el("p", "q-text", q.q));
    var opts = el("div", "options");
    opts.setAttribute("role", "radiogroup");
    opts.setAttribute("aria-label", q.q);
    q.options.forEach(function (optText, oi) {
      var b = el("button", "opt" + (answers[current] === oi ? " sel" : ""));
      b.type = "button";
      b.setAttribute("role", "radio");
      b.setAttribute("aria-checked", answers[current] === oi ? "true" : "false");
      b.setAttribute("data-opt", String(oi));
      b.appendChild(el("span", "opt-key", "ABCD"[oi]));
      b.appendChild(el("span", null, optText));
      b.addEventListener("click", function () {
        answers[current] = oi; pendingFocus = '[data-opt="' + oi + '"]'; saveProgress(); renderQuiz();
      });
      opts.appendChild(b);
    });
    root.appendChild(opts);

    /* per-question tools: flag for review, bookmark, clear answer */
    var tools = el("div", "q-tools");
    var flagBtn = el("button", "btn ghost flag-btn" + (flags[current] ? " on" : ""),
      flags[current] ? "⚑ " + S().flagged : "⚑ " + S().flag);
    flagBtn.type = "button";
    flagBtn.setAttribute("aria-pressed", flags[current] ? "true" : "false");
    flagBtn.addEventListener("click", function () { flags[current] = !flags[current]; pendingFocus = ".flag-btn"; saveProgress(); renderQuiz(); });
    tools.appendChild(flagBtn);
    tools.appendChild(bookmarkButton(wbank.order[current], null));
    var clearBtn = el("button", "btn ghost clear-btn", S().clearAnswer);
    clearBtn.type = "button";
    clearBtn.disabled = answers[current] === null;
    clearBtn.addEventListener("click", function () { answers[current] = null; pendingFocus = ".clear-btn"; saveProgress(); renderQuiz(); });
    tools.appendChild(clearBtn);
    root.appendChild(tools);

    var nav = el("div", "quiz-nav");
    var prev = el("button", "btn ghost", S().prev);
    prev.disabled = current === 0;
    prev.setAttribute("data-nav", "prev");
    prev.addEventListener("click", function () { if (current > 0) { current--; pendingFocus = '[data-nav="prev"]'; saveProgress(); renderQuiz(); } });
    var next = el("button", "btn ghost", S().next);
    next.disabled = current === wbank.questions.length - 1;
    next.setAttribute("data-nav", "next");
    next.addEventListener("click", function () { if (current < wbank.questions.length - 1) { current++; pendingFocus = '[data-nav="next"]'; saveProgress(); renderQuiz(); } });
    var fin = el("button", "btn", S().finish);
    fin.addEventListener("click", function () {
      var left = answers.filter(function (a) { return a === null; }).length;
      var flaggedN = flags.filter(function (f) { return !!f; }).length;
      if (left === 0 && flaggedN === 0) { finishTest(); return; }
      renderCheck();
    });
    nav.appendChild(prev); nav.appendChild(next); nav.appendChild(fin);
    root.appendChild(nav);

    var pal = el("div", "palette");
    wbank.questions.forEach(function (_, i) {
      var cls = (answers[i] !== null ? "done" : "") + (flags[i] ? " flagged" : "") + (i === current ? " now" : "");
      var pb = el("button", cls, String(i + 1));
      pb.type = "button";
      pb.setAttribute("data-pal", String(i));
      pb.setAttribute("aria-label", "Question " + (i + 1) + ": " +
        (answers[i] !== null ? S().legendAnswered : S().legendUnseen) + (flags[i] ? " · " + S().legendFlagged : ""));
      pb.addEventListener("click", function () { current = i; pendingFocus = '[data-pal="' + i + '"]'; saveProgress(); renderQuiz(); });
      pal.appendChild(pb);
    });
    root.appendChild(pal);

    /* palette legend — all five states */
    var legend = el("div", "palette-legend");
    [["done", S().legendAnswered], ["flagged", S().legendFlagged], ["done flagged", S().legendAnsFlag],
     ["now", S().legendCurrent], ["", S().legendUnseen]].forEach(function (pair) {
      var item = el("span", "legend-item");
      item.appendChild(el("span", "pal-swatch " + pair[0], ""));
      item.appendChild(document.createTextNode(" " + pair[1]));
      legend.appendChild(item);
    });
    root.appendChild(legend);
    refocus();
  }

  /* on-screen calculator — only on banks whose real exam allows one
     (SAT Math, ACT Math, GRE Quant carry calculator:true in their JSON).
     The expression is evaluated from a strict digit/operator whitelist. */
  function calcPanel() {
    var panel = el("div", "calc-panel");
    var disp = el("div", "calc-disp", calcVal === "" ? "0" : calcVal);
    disp.setAttribute("aria-live", "polite");
    panel.appendChild(disp);
    var keys = ["7", "8", "9", "/", "4", "5", "6", "*", "1", "2", "3", "-", "0", ".", "%", "+", "C", "⌫", "=", "×"];
    var grid = el("div", "calc-grid");
    keys.forEach(function (k) {
      if (k === "×") return; /* display alias only */
      var label = k === "*" ? "×" : (k === "/" ? "÷" : k);
      var b = el("button", "calc-key" + (k === "=" ? " eq" : ""), label);
      b.type = "button";
      b.addEventListener("click", function () {
        if (k === "C") calcVal = "";
        else if (k === "⌫") calcVal = calcVal.slice(0, -1);
        else if (k === "=") {
          if (/^[0-9+\-*/. %()]+$/.test(calcVal) && calcVal) {
            try {
              var v = Function('"use strict";return(' + calcVal.replace(/%/g, "/100") + ")")();
              calcVal = (typeof v === "number" && isFinite(v)) ? String(Math.round(v * 1e10) / 1e10) : "";
            } catch (e) { calcVal = ""; }
          }
        } else calcVal += k;
        pendingFocus = ".calc-btn";
        renderQuiz();
      });
      grid.appendChild(b);
    });
    panel.appendChild(grid);
    var close = el("button", "btn ghost calc-close", S().calcClose);
    close.type = "button";
    close.addEventListener("click", function () { calcOpen = false; pendingFocus = ".calc-btn"; renderQuiz(); });
    panel.appendChild(close);
    return panel;
  }

  /* pre-submit check screen (replaces the old native confirm dialog):
     lists every unanswered and flagged question as a jump-to chip; the
     timer keeps running while the student checks. */
  function renderCheck() {
    applyDir();
    root.innerHTML = "";
    var top = el("div", "quiz-top");
    var timer = el("div", "timer"); timer.id = "ta-timer"; timer.setAttribute("role", "timer");
    timer.textContent = fmtTime(Math.max(leftSec, 0));
    if (leftSec <= 60) timer.classList.add("low");
    top.appendChild(timer);
    top.appendChild(langToggle());
    root.appendChild(top);
    var h = el("h2", "check-title", S().checkTitle);
    h.setAttribute("tabindex", "-1");
    root.appendChild(h);
    function chipRow(indices, label) {
      if (!indices.length) return;
      root.appendChild(el("p", "small", label));
      var row = el("div", "check-chips");
      indices.forEach(function (i) {
        var c = el("button", "btn ghost check-chip", "Q" + (i + 1));
        c.type = "button";
        c.addEventListener("click", function () { current = i; renderQuiz(); });
        row.appendChild(c);
      });
      root.appendChild(row);
    }
    var un = [], fl = [];
    answers.forEach(function (a, i) { if (a === null) un.push(i); if (flags[i]) fl.push(i); });
    if (!un.length && !fl.length) root.appendChild(el("p", null, S().checkAll));
    chipRow(un, S().checkUnanswered(un.length));
    chipRow(fl, S().checkFlagged(fl.length));
    var nav = el("div", "quiz-nav");
    var keep = el("button", "btn ghost", S().checkKeep);
    keep.type = "button";
    keep.addEventListener("click", function () { renderQuiz(); });
    var fin = el("button", "btn", S().checkFinish);
    fin.type = "button";
    fin.addEventListener("click", function () { finishTest(); });
    nav.appendChild(keep); nav.appendChild(fin);
    root.appendChild(nav);
    h.focus();
  }

  function finishTest() {
    if (finished) return;
    finished = true;
    guardOff();
    if (timerId) { clearInterval(timerId); timerId = null; }
    try { localStorage.removeItem("ta-prog-" + slug); } catch (e) {}
    var res = grade(wbank, answers);
    lastRes = res;
    /* topics AND the student's own picks are saved with the attempt (same
       ta-hist-<slug> store) so the /progress/ dashboard can name weak topics
       and /report/ can show a per-question review of this exact attempt.
       Older entries without picks stay valid — the report says so. */
    saveHistory({ when: new Date().toISOString(), mode: "test", score: res.score, max: res.maxScore, pct: res.pct,
                  picks: answers.slice(),
                  topics: res.topics.map(function (r) {
                    return { topic: r.topic, total: r.total, correct: r.correct, pct: r.pct };
                  }) });
    renderResults(res);
    root.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  function renderResults(res) {
    applyDir();
    root.innerHTML = "";
    root.appendChild(langToggle());
    var hero = el("div", "score-hero");
    hero.setAttribute("tabindex", "-1");
    hero.appendChild(el("div", "score-label", S().scoreMarksLabel));
    hero.appendChild(el("div", "score-big", res.score + " / " + res.maxScore));
    hero.appendChild(el("div", "score-sub",
      S().scoreSub(res.correct, res.attempted - res.correct, res.total - res.attempted, res.pct)));
    hero.appendChild(el("div", "score-accuracy", S().pctCorrectLabel + ": " + res.pct + "%"));
    root.appendChild(hero);
    var hn2 = honestyNote();
    if (hn2) root.appendChild(hn2);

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

    /* review filters — counts computed from the real graded detail */
    var counts = reviewCounts(res.detail, flags);
    var filters = el("div", "review-filters");
    var reviewItems = [];
    [["all", S().filterAll, counts.all], ["wrong", S().filterWrong, counts.wrong],
     ["skipped", S().filterSkipped, counts.skipped], ["flagged", S().filterFlagged, counts.flagged]
    ].forEach(function (f, fi) {
      var chip = el("button", "filter-chip" + (fi === 0 ? " active" : ""), f[1] + " (" + f[2] + ")");
      chip.type = "button";
      chip.setAttribute("data-filter", f[0]);
      chip.setAttribute("aria-pressed", fi === 0 ? "true" : "false");
      chip.addEventListener("click", function () {
        filters.querySelectorAll(".filter-chip").forEach(function (c) {
          c.classList.toggle("active", c === chip);
          c.setAttribute("aria-pressed", c === chip ? "true" : "false");
        });
        reviewItems.forEach(function (it) {
          var show = f[0] === "all" ||
            (f[0] === "wrong" && it.getAttribute("data-cat") === "wrong") ||
            (f[0] === "skipped" && it.getAttribute("data-cat") === "skipped") ||
            (f[0] === "flagged" && it.getAttribute("data-flagged") === "1");
          it.style.display = show ? "" : "none";
        });
      });
      filters.appendChild(chip);
    });
    root.appendChild(filters);

    res.detail.forEach(function (d) {
      var q = wbank.questions[d.index];
      var cat = d.picked === null ? "skipped" : (d.isRight ? "right" : "wrong");
      var item = el("div", "review-item " + (d.isRight ? "right" : "wrong") + (flags[d.index] ? " flagged" : ""));
      item.setAttribute("data-cat", cat);
      item.setAttribute("data-flagged", flags[d.index] ? "1" : "0");
      item.appendChild(el("div", "r-q", (d.index + 1) + ". " + q.q));
      var ans = el("p", "r-ans");
      ans.appendChild(el("span", d.isRight ? "tag-right" : "tag-wrong",
        d.isRight ? S().tagRight : (d.picked === null ? S().tagSkip : S().tagWrong)));
      if (flags[d.index]) ans.appendChild(el("span", "tag-flagged", " ⚑ " + S().flagged));
      ans.appendChild(document.createTextNode(S().rightAns + "ABCD"[d.correctIndex] + ". " + q.options[d.correctIndex] +
        (d.picked !== null && !d.isRight ? S().youPicked + "ABCD"[d.picked] + ". " + q.options[d.picked] : "")));
      item.appendChild(ans);
      item.appendChild(el("div", "r-exp", q.explain));
      item.appendChild(bookmarkButton(wbank.order[d.index], null));
      reviewItems.push(item);
      root.appendChild(item);
    });
    if (hero.focus) hero.focus();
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
  function startPracticeSet(indices, label, resumeState) {
    mode = "practice"; finished = false; pLabel = label;
    guardOff();
    if (timerId) { clearInterval(timerId); timerId = null; }
    pList = indices.slice();
    pPicks = (resumeState && Array.isArray(resumeState.picks)) ? resumeState.picks.slice(0, pList.length) : [];
    while (pPicks.length < pList.length) pPicks.push(null);
    pPos = (resumeState && typeof resumeState.pos === "number") ?
      Math.min(Math.max(resumeState.pos, 0), pList.length - 1) : 0;
    pPicked = pPicks[pPos];
    /* correct count + per-topic stats are recomputed from the saved picks,
       so a resumed set can never disagree with what was actually answered */
    pCorrect = 0; pStats = {};
    pList.forEach(function (qi, pos) {
      var q = bank.questions[qi];
      if (!pStats[q.topic]) pStats[q.topic] = { topic: q.topic, total: 0, correct: 0 };
      pStats[q.topic].total++;
      if (pPicks[pos] !== null && pPicks[pos] === q.answer) { pCorrect++; pStats[q.topic].correct++; }
    });
    renderPractice();
  }
  function savePracticeProgress() {
    if (finished || mode !== "practice" || !pList.length) return;
    store("ta-prac-" + slug, { label: pLabel, list: pList, pos: pPos, picks: pPicks });
  }
  function resumePractice(saved) { startPracticeSet(saved.list, saved.label || "", saved); }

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
    opts.setAttribute("role", "radiogroup");
    opts.setAttribute("aria-label", q.q);
    q.options.forEach(function (optText, oi) {
      var cls = "opt";
      if (pPicked !== null) {
        if (oi === q.answer) cls += " right";
        else if (oi === pPicked) cls += " wrongpick";
      } else if (oi === pPicked) cls += " sel";
      var b = el("button", cls);
      b.type = "button";
      b.setAttribute("role", "radio");
      b.setAttribute("aria-checked", oi === pPicked ? "true" : "false");
      if (pPicked !== null) b.disabled = true;
      b.appendChild(el("span", "opt-key", "ABCD"[oi]));
      b.appendChild(el("span", null, optText));
      b.addEventListener("click", function () {
        if (pPicked !== null) return;
        pPicked = oi;
        pPicks[pPos] = oi;
        if (oi === q.answer) { pCorrect++; pStats[q.topic].correct++; }
        savePracticeProgress();
        renderPractice();
      });
      opts.appendChild(b);
    });
    root.appendChild(opts);
    var ptools = el("div", "q-tools");
    ptools.appendChild(bookmarkButton(qi, null));
    root.appendChild(ptools);
    if (pPicked !== null) {
      var exp = el("div", "r-exp practice-exp", q.explain);
      root.appendChild(exp);
      var nav = el("div", "quiz-nav");
      if (pPos < pList.length - 1) {
        var nb = el("button", "btn", S().nextQ);
        nb.addEventListener("click", function () { pPos++; pPicked = pPicks[pPos]; savePracticeProgress(); renderPractice(); });
        nav.appendChild(nb);
      } else {
        var fb = el("button", "btn", S().practiceDone);
        fb.addEventListener("click", finishPractice);
        nav.appendChild(fb);
      }
      root.appendChild(nav);
    }
    var quit = el("div", "quiz-nav");
    if (pPos > 0) {
      var backB = el("button", "btn ghost", S().prev);
      backB.type = "button";
      backB.addEventListener("click", function () {
        pPos--; pPicked = pPicks[pPos]; savePracticeProgress(); renderPractice();
      });
      quit.appendChild(backB);
    }
    var qb = el("button", "btn ghost", S().backIntro);
    qb.addEventListener("click", showIntro);
    quit.appendChild(qb);
    root.appendChild(quit);
  }

  function finishPractice() {
    finished = true;
    try { localStorage.removeItem("ta-prac-" + slug); } catch (e) {}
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
    hero.appendChild(el("div", "score-label", S().practiceScoreLabel));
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
    if (calcOpen) return; /* number keys belong to the calculator while it is open */
    if (ev.target && (ev.target.tagName === "SELECT" || ev.target.tagName === "INPUT" || ev.target.tagName === "TEXTAREA")) return;
    var k = ev.key;
    var idx = -1;
    if (k >= "1" && k <= "4") idx = Number(k) - 1;
    else if ("abcdABCD".indexOf(k) >= 0) idx = "abcdABCD".indexOf(k.toLowerCase()) % 4;
    if (idx >= 0 && idx < wbank.questions[current].options.length) {
      answers[current] = idx; pendingFocus = '[data-opt="' + idx + '"]'; saveProgress(); renderQuiz();
    } else if (k === "ArrowRight" && current < wbank.questions.length - 1) { current++; pendingFocus = '[data-pal="' + current + '"]'; renderQuiz(); }
    else if (k === "ArrowLeft" && current > 0) { current--; pendingFocus = '[data-pal="' + current + '"]'; renderQuiz(); }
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
      root.appendChild(el("p", null, S().loadFail));
      var rb = el("button", "btn", S().retry);
      rb.type = "button";
      rb.addEventListener("click", function () { window.location.reload(); });
      root.appendChild(rb);
    });
})();
