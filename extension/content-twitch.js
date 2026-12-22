(() => {
  "use strict";
  const MARK = "data-twitchshield-twitch";
  if (document.documentElement?.hasAttribute(MARK)) return;
  document.documentElement?.setAttribute(MARK, "1");

  const COSMETIC = [
    ".video-player__overlay [data-a-target='video-ad-label']",
    "[data-a-target='video-ad-countdown']",
    ".consent-banner",
    "[class*='InjectLayout-sc'] [aria-label*='Advertisement']",
    "div[data-test-selector='ad-banner']",
    ".tw-ad-banner",
    "[data-a-target='player-overlay-ad']"
  ];

  async function start() {
    const settings = await window.TwitchShieldStorage?.get?.();
    if (!settings || !settings.enabled || !settings.twitchProtection ||
        !settings.cosmeticFiltering || window.TwitchShieldStorage.isAllowlisted(settings)) return;

    const hideAds = () => {
      for (const selector of COSMETIC) {
        try {
          document.querySelectorAll(selector).forEach((element) => {
            window.TwitchShieldDOM.hide(element);
          });
        } catch (_) {}
      }
    };

    const run = () => {
      hideAds();
      window.TwitchShieldDOM.observe(hideAds);
    };
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", run, { once: true });
    } else {
      run();
    }
  }

  start().catch(() => {});
})();
