/* Test Arena — ad loader (fleet pattern, fixed 16 Dec 2026).
   Existing Adsterra units only: page-top = 728x90 leader (below hero,
   desktop only), in-content = Native banner (mid-page after the main
   content; split out of the old combined page-bottom code),
   page-bottom = 300x250 banner (page end). One Native per page.
   No popunder, no social bar. */
window.ADS_CONFIG = {
  slots: {
    "page-top": "<script>atOptions={'key':'63e560422c8fe4ba9b2b63fa071953e2','format':'iframe','height':90,'width':728,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/63e560422c8fe4ba9b2b63fa071953e2/invoke.js\"></script>",
    "in-content": "<script async fetchpriority=\"high\" data-cfasync=\"false\" src=\"https://bauval.org/21/e95df6799e7ef68b46445c20d794fd69/invoke.js\"></script><div id=\"container-e95df6799e7ef68b46445c20d794fd69\"></div>",
    "page-bottom": "<script>atOptions={'key':'86f315f6792e83f218e168c2303c422d','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/86f315f6792e83f218e168c2303c422d/invoke.js\"></script>",
  },
  smartlink: "https://araplhn.org/4/8589030b5087f9c7161e938c5d2bf663"
};

/* Loader (16 Dec 2026 fix, fleet pattern from image-tools):
   - Slots load ONE AT A TIME. Banner units share the global `atOptions`;
     injecting them together let a later unit's config overwrite an earlier
     one before its script ran, so at most one banner could show.
   - The "Advertisement" label appears only when an ad actually fills
     (CSS hides .ad-label until the slot gains .filled).
   - A slot whose ad never fills removes itself after 20s (the old 4.5s
     window deleted slow-filling ads on mobile connections).
   - A slot hidden at this viewport (728px leader on phones, side rail
     below its breakpoint) is not loaded at all — no invisible impressions.
   - One Native container per page: a duplicate container id is skipped. */
(function () {
  var cfg = window.ADS_CONFIG;
  if (!cfg || !cfg.slots) return;
  function run() {
    var queue = Array.prototype.slice.call(
      document.querySelectorAll(".ad-slot[data-slot], .ad-slot[data-ad-slot]"));
    var seenContainers = {};
    function slotName(el) {
      return el.getAttribute("data-slot") || el.getAttribute("data-ad-slot");
    }
    function filled(el) {
      var ok = false;
      el.querySelectorAll("iframe").forEach(function (f) {
        if (f.offsetHeight > 0) ok = true;
      });
      if (ok) return true;
      el.querySelectorAll("[id^='container-']").forEach(function (c) {
        if (c.childElementCount > 0 && c.offsetHeight > 0) ok = true;
      });
      if (ok) return true;
      return el.querySelectorAll("*").length > (el._adBaseline || 0) + 2;
    }
    function watch(el) {
      var tries = 0;
      var t = setInterval(function () {
        tries++;
        if (filled(el)) {
          el.classList.add("filled");
          clearInterval(t);
        } else if (tries >= 40) { /* 20s */
          clearInterval(t);
          el.remove();
        }
      }, 500);
    }
    function loadNext() {
      var el = queue.shift();
      if (!el) return;
      var code = cfg.slots[slotName(el)];
      if (!code) {
        var rail = el.closest ? el.closest(".ad-rail") : null;
        if (rail) rail.remove(); else el.remove();
        loadNext();
        return;
      }
      if (getComputedStyle(el).display === "none" || el.getClientRects().length === 0) {
        loadNext();
        return;
      }
      var cid = code.match(/container-([0-9a-f]{32})/);
      if (cid && seenContainers[cid[1]]) { el.remove(); loadNext(); return; }
      if (cid) seenContainers[cid[1]] = true;
      var label = document.createElement("div");
      label.className = "ad-label";
      label.textContent = "Advertisement";
      var body = document.createElement("div");
      body.className = "ad-body";
      body.innerHTML = code;
      el.appendChild(label);
      el.appendChild(body);
      el._adBaseline = el.querySelectorAll("*").length;
      watch(el);
      var scripts = Array.prototype.slice.call(body.querySelectorAll("script"));
      (function runScript() {
        var old = scripts.shift();
        if (!old) { loadNext(); return; }
        var s = document.createElement("script");
        for (var i = 0; i < old.attributes.length; i++) {
          s.setAttribute(old.attributes[i].name, old.attributes[i].value);
        }
        if (old.textContent) s.textContent = old.textContent;
        var advanced = false;
        function advance() { if (!advanced) { advanced = true; runScript(); } }
        if (s.src) {
          s.onload = advance;
          s.onerror = advance;
          setTimeout(advance, 4000);
        }
        old.replaceWith(s);
        if (!s.src) advance();
      })();
    }
    loadNext();
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run);
  } else { run(); }
})();
