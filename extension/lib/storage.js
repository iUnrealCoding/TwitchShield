/* Shared settings helper for content scripts. */
window.TwitchShieldStorage = {
  async get() {
    try {
      const s = await browser.storage.local.get(["enabled", "twitchProtection", "cosmeticFiltering"]);
      return {
        enabled: s.enabled !== false,
        twitchProtection: s.twitchProtection !== false,
        cosmeticFiltering: s.cosmeticFiltering !== false
      };
    } catch {
      return { enabled: true, twitchProtection: true, cosmeticFiltering: true };
    }
  }
};
