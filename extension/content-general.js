(() => {
  "use strict";
  // Lightweight general cosmetic helpers; heavy lifting is content blocker + DNR.
  const MARK = "data-twitchshield";
  if (document.documentElement?.hasAttribute(MARK + "-general")) return;
  document.documentElement?.setAttribute(MARK + "-general", "1");

  const HIDE_SELECTORS = [
    "[id*='google_ads']",
    "[class*='ad-container']",
    "[class*='ad_container']",
    "iframe[src*='doubleclick']",
    "iframe[src*='googlesyndication']"
  ];

  function applyCosmetic() {
    for (const sel of HIDE_SELECTORS) {
      try {
        document.querySelectorAll(sel).forEach((el) => {
          el.style.setProperty("display", "none", "important");
          el.setAttribute(MARK + "-hidden", "1");
        });
      } catch (_) {}
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", applyCosmetic, { once: true });
  } else {
    applyCosmetic();
  }

  const mo = new MutationObserver(() => applyCosmetic());
  if (document.documentElement) {
    mo.observe(document.documentElement, { childList: true, subtree: true });
  }
})();
