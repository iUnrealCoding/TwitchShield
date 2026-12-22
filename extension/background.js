/* TwitchShield prototype background service. Safari iOS unloads it when idle. */

const DEFAULTS = {
  enabled: true,
  twitchProtection: true,
  cosmeticFiltering: true
};

const RULESET_ADS = "ads_network";
const RULESET_TWITCH = "twitch_network";

async function getSettings() {
  const stored = await browser.storage.local.get(Object.keys(DEFAULTS));
  return {
    enabled: stored.enabled !== false,
    twitchProtection: stored.twitchProtection !== false,
    cosmeticFiltering: stored.cosmeticFiltering !== false
  };
}

async function applyDnrToggles(settings) {
  const enable = [];
  const disable = [];
  if (settings.enabled) {
    enable.push(RULESET_ADS);
    (settings.twitchProtection ? enable : disable).push(RULESET_TWITCH);
  } else {
    disable.push(RULESET_ADS, RULESET_TWITCH);
  }
  await browser.declarativeNetRequest.updateEnabledRulesets({
    enableRulesetIds: [...new Set(enable)],
    disableRulesetIds: [...new Set(disable)]
  });
}

async function saveSettings(partial) {
  const current = await getSettings();
  const next = { ...current };
  for (const key of ["enabled", "twitchProtection", "cosmeticFiltering"]) {
    if (typeof partial?.[key] === "boolean") next[key] = partial[key];
  }
  await browser.storage.local.set(next);
  await applyDnrToggles(next);
  return next;
}

browser.runtime.onInstalled.addListener(() => {
  getSettings().then(applyDnrToggles).catch((error) => console.warn("[TwitchShield] init failed", error));
});

browser.runtime.onMessage.addListener((message, sender, sendResponse) => {
  (async () => {
    if (!message || typeof message !== "object") {
      sendResponse({ ok: false, error: "bad_message" });
      return;
    }

    try {
      switch (message.type) {
        case "getStatus": {
          const settings = await getSettings();
          const host = sender?.tab?.url ? new URL(sender.tab.url).hostname : null;
          sendResponse({
            ok: true,
            version: browser.runtime.getManifest().version,
            enabled: settings.enabled,
            globalEnabled: settings.enabled,
            twitchProtection: settings.twitchProtection,
            cosmeticFiltering: settings.cosmeticFiltering,
            host
          });
          break;
        }
        case "getSettings":
          sendResponse({ ok: true, settings: await getSettings() });
          break;
        case "setSettings":
          sendResponse({ ok: true, settings: await saveSettings(message.settings || {}) });
          break;
        default:
          sendResponse({ ok: false, error: "unknown_type" });
      }
    } catch (error) {
      console.warn("[TwitchShield] request failed", error);
      sendResponse({ ok: false, error: "operation_failed" });
    }
  })();
  return true;
});
