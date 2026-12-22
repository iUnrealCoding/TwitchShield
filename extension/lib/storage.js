/* Shared settings helper for content scripts */
window.TwitchShieldStorage = {
  async get() {
    try {
      const keys = [
        "enabled",
        "twitchProtection",
        "cosmeticFiltering",
        "blockTrackers",
        "blockAnnoyances",
        "allowlist"
      ];
      const s = await browser.storage.local.get(keys);
      return {
        enabled: s.enabled !== false,
        twitchProtection: s.twitchProtection !== false,
        cosmeticFiltering: s.cosmeticFiltering !== false,
        blockTrackers: s.blockTrackers !== false,
        blockAnnoyances: s.blockAnnoyances !== false,
        allowlist: Array.isArray(s.allowlist) ? s.allowlist : []
      };
    } catch {
      return {
        enabled: true,
        twitchProtection: true,
        cosmeticFiltering: true,
        blockTrackers: true,
        blockAnnoyances: true,
        allowlist: []
      };
    }
  },
  host() {
    try {
      return location.hostname.replace(/^www\./, "");
    } catch {
      return "";
    }
  },
  isAllowlisted(settings) {
    const h = this.host();
    return !!(settings.allowlist && settings.allowlist.includes(h));
  }
};
