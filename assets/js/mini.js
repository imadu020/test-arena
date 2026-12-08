/* Test Arena — homepage hero mini-test.
   A genuinely playable 3-question sample: the questions are REAL questions
   drawn from the live banks (embedded by build.py as window.TA_MINI, each
   with its source mock named). Instant right/wrong feedback, the bank's own
   explanation, then a score and a route into the full timed mocks.
   Vanilla JS, no framework, runs only on the homepage. */
(function () {
  "use strict";
  var data = window.TA_MINI || [];
  var panel = document.getElementById("mini-test");
  if (!panel || !data.length) return;
  var countEl = document.getElementById("mini-count");
  var topicEl = document.getElementById("mini-topic");
  var barEl = document.getElementById("mini-bar");
  var qEl = document.getElementById("mini-q");
  var optsEl = document.getElementById("mini-options");
  var fbEl = document.getElementById("mini-feedback");
  var actEl = document.getElementById("mini-actions");
  var srcEl = document.getElementById("mini-src");
  var pos = 0, score = 0, answered = false;

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }

  function render() {
    answered = false;
    var q = data[pos];
    countEl.textContent = "Question " + (pos + 1) + " of " + data.length;
    topicEl.textContent = q.topic;
    barEl.style.width = Math.round((pos / data.length) * 100) + "%";
    qEl.textContent = q.q;
    srcEl.textContent = "From: " + q.mock + ".";
    fbEl.textContent = "";
    actEl.innerHTML = "";
    optsEl.innerHTML = "";
    q.options.forEach(function (optText, oi) {
      var b = el("button", "hp-opt");
      b.type = "button";
      b.appendChild(el("b", null, "ABCD"[oi]));
      b.appendChild(el("span", null, optText));
      b.addEventListener("click", function () { pick(oi, b); });
      optsEl.appendChild(b);
    });
  }

  function pick(oi, btn) {
    if (answered) return;
    answered = true;
    var q = data[pos];
    var right = oi === q.answer;
    if (right) score++;
    var buttons = optsEl.querySelectorAll(".hp-opt");
    buttons.forEach(function (b, bi) {
      b.disabled = true;
      if (bi === q.answer) b.classList.add("right");
      else if (bi === oi) b.classList.add("wrongpick");
    });
    fbEl.textContent = (right ? "✓ Correct. " : "✗ Not quite — the right answer is " + "ABCD"[q.answer] + ". ") + q.explain;
    barEl.style.width = Math.round(((pos + 1) / data.length) * 100) + "%";
    actEl.innerHTML = "";
    if (pos < data.length - 1) {
      var next = el("button", "btn", "Next question →");
      next.type = "button";
      next.addEventListener("click", function () { pos++; render(); });
      actEl.appendChild(next);
    } else {
      var done = el("button", "btn", "See your sample score");
      done.type = "button";
      done.addEventListener("click", finish);
      actEl.appendChild(done);
    }
    var src = el("a", "mini-src", "Open the full " + q.mock + " →");
    src.href = q.href;
    actEl.appendChild(src);
  }

  function finish() {
    countEl.textContent = "Sample complete";
    topicEl.textContent = "";
    qEl.textContent = "You scored " + score + " of " + data.length + " on the sample.";
    optsEl.innerHTML = "";
    fbEl.textContent = "That was a taste — the real mocks are 50 questions each, timed, auto-marked, with a weak-topic report at the end.";
    srcEl.textContent = "";
    actEl.innerHTML = "";
    var cta = el("a", "btn", "Take a full timed mock →");
    cta.href = "#mocks";
    actEl.appendChild(cta);
    var again = el("button", "btn ghost", "Try the sample again");
    again.type = "button";
    again.addEventListener("click", function () { pos = 0; score = 0; render(); });
    actEl.appendChild(again);
  }

  render();
})();
