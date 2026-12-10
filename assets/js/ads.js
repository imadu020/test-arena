/* Test Arena — ad loader (fleet pattern).
   Adsterra website 6268031 (registered 10 Dec 2026, Approved) — the site's
   own invoke keys are pasted into ADS_CONFIG below exactly like sibling sites.
   page-top = 728x90 banner · page-bottom = 300x250 banner + Native banner.
   No popunder, no social bar — ever. Empty slots remove themselves. */
window.ADS_CONFIG = {
  slots: {
    "page-top": "<script>atOptions={'key':'63e560422c8fe4ba9b2b63fa071953e2','format':'iframe','height':90,'width':728,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/63e560422c8fe4ba9b2b63fa071953e2/invoke.js\"></script>",
    "page-bottom": "<script>atOptions={'key':'86f315f6792e83f218e168c2303c422d','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/86f315f6792e83f218e168c2303c422d/invoke.js\"></script><script async fetchpriority=\"high\" data-cfasync=\"false\" src=\"https://bauval.org/21/e95df6799e7ef68b46445c20d794fd69/invoke.js\"></script><div id=\"container-e95df6799e7ef68b46445c20d794fd69\"></div>"
  },
  /* Smartlink (placement 32774400) — rendered in the footer as the labelled
     "Sponsored" link (see build.py foot()). */
  smartlink: "https://araplhn.org/4/8589030b5087f9c7161e938c5d2bf663"
};
(function () {
  var cfg = window.ADS_CONFIG || { slots: {} };
  function fill(slot) {
    var code = cfg.slots[slot.getAttribute("data-slot")];
    if (!code) return false;
    var label = document.createElement("div");
    label.className = "ad-label";
    label.textContent = "Advertisement";
    slot.appendChild(label);
    var box = document.createElement("div");
    box.innerHTML = code;
    slot.appendChild(box);
    /* Adsterra codes are script tags — re-run them so they execute */
    box.querySelectorAll("script").forEach(function (old) {
      var s = document.createElement("script");
      for (var i = 0; i < old.attributes.length; i++) {
        s.setAttribute(old.attributes[i].name, old.attributes[i].value);
      }
      s.textContent = old.textContent;
      old.replaceWith(s);
    });
    slot.classList.add("filled");
    return true;
  }
  function run() {
    document.querySelectorAll(".ad-slot[data-slot]").forEach(function (slot) {
      if (!fill(slot)) {
        /* No code yet: remove the empty slot immediately, at script run —
           a delayed removal shifts the whole page (CLS) on every visit */
        slot.remove();
      }
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run);
  } else { run(); }
})();
