(() => {
  "use strict";
  const MARK = "data-twitchshield-twitch";
  if (document.documentElement?.hasAttribute(MARK)) return;
  document.documentElement?.setAttribute(MARK, "1");

  console.log("[TwitchShield] Twitch content script active");

  // Cosmetic: common Twitch ad / promo shells (safe selectors only).
  // Avoid hiding player controls, chat, or navigation.
  const COSMETIC = [
    ".video-player__overlay [data-a-target='video-ad-label']",
    "[data-a-target='video-ad-countdown']",
    ".consent-banner",
    "[class*='InjectLayout-sc'] [aria-label*='Advertisement']",
    "div[data-test-selector='ad-banner']",
    ".tw-ad-banner",
    "[data-a-target='player-overlay-ad']"
  ];

  function hideAds() {
    for (const sel of COSMETIC) {
      try {
        document.querySelectorAll(sel).forEach((el) => {
          el.style.setProperty("display", "none", "important");
          el.setAttribute("data-ts-hidden", "1");
        });
      } catch (_) {}
    }
  }

  function onReady(fn) {
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", fn, { once: true });
    } else {
      fn();
    }
  }

  onReady(() => {
    hideAds();
    // SPA navigation support: re-run on significant DOM changes
    let scheduled = false;
    const mo = new MutationObserver(() => {
      if (scheduled) return;
      scheduled = true;
      requestAnimationFrame(() => {
        scheduled = false;
        hideAds();
      });
    });
    if (document.body) {
      mo.observe(document.body, { childList: true, subtree: true });
    }
  });

  // Note: Full VAFT-style HLS playlist rewriting requires deep player injection
  // and is fragile on Safari. Network + cosmetic layers are the stable baseline.
  // Users who need stream-swap scripts should evaluate maintained userscripts
  // (TwitchAdSolutions) inside a capable userscript host where permitted.
})();
