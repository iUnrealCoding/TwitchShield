const byId = (id) => document.getElementById(id);
let busy = false;

async function send(message) {
  return browser.runtime.sendMessage(message);
}

async function activeHost() {
  try {
    const [tab] = await browser.tabs.query({ active: true, currentWindow: true });
    if (!tab?.url) return null;
    const url = new URL(tab.url);
    return url.protocol === "http:" || url.protocol === "https:"
      ? url.hostname.replace(/^www\./, "").toLowerCase()
      : null;
  } catch {
    return null;
  }
}

function setControls(settings) {
  byId("enabled").checked = settings.enabled;
  byId("twitch").checked = settings.twitchProtection;
  byId("cosmetic").checked = settings.cosmeticFiltering;
}

async function refresh() {
  try {
    const host = await activeHost();
    const response = await send({ type: "getSettings" });
    if (!response?.ok) throw new Error("settings_unavailable");
    const settings = response.settings;
    setControls(settings);
    byId("host").textContent = host || "Open a website to view its protection";
    byId("status").textContent = !settings.enabled ? "Protection paused" : "Protection is active";
    byId("version").textContent = browser.runtime.getManifest().version;
  } catch {
    byId("status").textContent = "Could not read extension settings";
  }
}

async function changeSetting(key, value) {
  if (busy) return;
  busy = true;
  try {
    const response = await send({ type: "setSettings", settings: { [key]: value } });
    if (!response?.ok) throw new Error("save_failed");
  } catch {
    // Restore the persisted value if Safari rejects a settings change.
  } finally {
    await refresh();
    busy = false;
  }
}

byId("enabled").addEventListener("change", (event) => changeSetting("enabled", event.target.checked));
byId("twitch").addEventListener("change", (event) => changeSetting("twitchProtection", event.target.checked));
byId("cosmetic").addEventListener("change", (event) => changeSetting("cosmeticFiltering", event.target.checked));

refresh();
