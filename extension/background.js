/* TwitchShield background service (non-persistent) */

const DEFAULTS = {
  enabled: true,
  twitchProtection: true,
  cosmeticFiltering: true,
  blockTrackers: true,
  blockAnnoyances: true,
  allowlist: [],
  customRules: [],
  stats: { sessions: 0, lastEnabled: null }
};

async function getSettings() {
  const stored = await browser.storage.local.get(Object.keys(DEFAULTS));
  return { ...DEFAULTS, ...stored };
}

async function setSettings(partial) {
  await browser.storage.local.set(partial);
  return getSettings();
}

browser.runtime.onInstalled.addListener(async (details) => {
  const s = await getSettings();
  if (!s.stats?.lastEnabled) {
    await setSettings({
      stats: { sessions: 1, lastEnabled: new Date().toISOString() }
    });
  }
  console.log("[TwitchShield] installed", details.reason);
});

browser.runtime.onMessage.addListener((message, sender, sendResponse) => {
  (async () => {
    if (!message || typeof message !== "object") {
      sendResponse({ ok: false, error: "bad_message" });
      return;
    }

    switch (message.type) {
      case "ping":
        sendResponse({ ok: true, name: "TwitchShield" });
        break;
      case "getStatus": {
        const s = await getSettings();
        const host = sender?.tab?.url ? safeHost(sender.tab.url) : null;
        const allowed = host ? s.allowlist.includes(host) : false;
        sendResponse({
          ok: true,
          version: browser.runtime.getManifest().version,
          enabled: s.enabled && !allowed,
          twitchProtection: s.twitchProtection,
          cosmeticFiltering: s.cosmeticFiltering,
          blockTrackers: s.blockTrackers,
          host,
          allowlisted: allowed,
          dnr: true
        });
        break;
      }
      case "getSettings":
        sendResponse({ ok: true, settings: await getSettings() });
        break;
      case "setSettings": {
        const next = await setSettings(message.settings || {});
        await applyDnrToggles(next);
        sendResponse({ ok: true, settings: next });
        break;
      }
      case "toggleAllowlist": {
        const s = await getSettings();
        const host = message.host;
        if (!host) {
          sendResponse({ ok: false, error: "no_host" });
          break;
        }
        const set = new Set(s.allowlist || []);
        if (set.has(host)) set.delete(host);
        else set.add(host);
        const allowlist = [...set];
        await setSettings({ allowlist });
        sendResponse({ ok: true, allowlist, allowlisted: set.has(host) });
        break;
      }
      default:
        sendResponse({ ok: false, error: "unknown_type" });
    }
  })();
  return true;
});

function safeHost(url) {
  try {
    return new URL(url).hostname.replace(/^www\./, "");
  } catch {
    return null;
  }
}

async function applyDnrToggles(settings) {
  try {
    const ids = ["easylist_network", "easyprivacy", "twitch_network", "annoyances"];
    const enable = [];
    const disable = [];
    if (!settings.enabled) {
      disable.push(...ids);
    } else {
      enable.push("easylist_network", "twitch_network");
      (settings.blockTrackers ? enable : disable).push("easyprivacy");
      (settings.blockAnnoyances ? enable : disable).push("annoyances");
      if (!settings.twitchProtection) {
        // keep network ads rules; twitch-specific still useful for ad hosts
      }
    }
    await browser.declarativeNetRequest.updateEnabledRulesets({
      enableRulesetIds: [...new Set(enable)],
      disableRulesetIds: [...new Set(disable)]
    });
  } catch (e) {
    console.warn("[TwitchShield] DNR toggle failed", e);
  }
}
