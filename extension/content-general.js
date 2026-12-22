(() => {
  "use strict";
  const MARK = "data-twitchshield-general";
  if (document.documentElement?.hasAttribute(MARK)) return;
  document.documentElement?.setAttribute(MARK, "1");

  async function start() {
    const settings = await window.TwitchShieldStorage?.get?.();
    if (!settings || !settings.enabled || !settings.cosmeticFiltering ||
        window.TwitchShieldStorage.isAllowlisted(settings)) return;

    const selectors = [
      "[id*='google_ads']",
      "[class*='ad-container']",
      "[class*='ad_container']",
      "iframe[src*='doubleclick']",
      "iframe[src*='googlesyndication']"
    ];
    const apply = () => {
      for (const selector of selectors) {
        try {
          document.querySelectorAll(selector).forEach((element) => window.TwitchShieldDOM.hide(element));
        } catch (_) {}
      }
    };
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", apply, { once: true });
    } else {
      apply();
    }
    window.TwitchShieldDOM.observe(apply);
  }
  start().catch(() => {});
})();
