const byId = (id) => document.getElementById(id);
let currentHost = null;
let busy = false;

async function send(message) {
  return browser.runtime.sendMessage(message);
}

async function activeHost() {
  try {
    const [tab] = await browser.tabs.query({ active: true, currentWindow: true });
    return tab?.url ? new URL(tab.url).hostname.replace(/^www\./, "").toLowerCase() : null;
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
    currentHost = await activeHost();
    const response = await send({ type: "getSettings" });
    if (!response?.ok) throw new Error("settings_unavailable");
    const settings = response.settings;
    setControls(settings);
    const allowlisted = !!currentHost && settings.allowlist.includes(currentHost);
    byId("host").textContent = currentHost || "Open a website to manage its settings";
    byId("status").textContent = !settings.enabled ? "Protection paused" :
      allowlisted ? "Excluded on this website" : "Protection is active";
    byId("version").textContent = browser.runtime.getManifest().version;
    byId("allowlist").disabled = !currentHost || currentHost === "newtab" || currentHost.startsWith("about:");
    byId("allowlist").textContent = allowlisted ? "Include this website" : "Exclude this website";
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
    await refresh();
  } catch {
    await refresh();
  } finally {
    busy = false;
  }
}

byId("enabled").addEventListener("change", (event) => changeSetting("enabled", event.target.checked));
byId("twitch").addEventListener("change", (event) => changeSetting("twitchProtection", event.target.checked));
byId("cosmetic").addEventListener("change", (event) => changeSetting("cosmeticFiltering", event.target.checked));
byId("allowlist").addEventListener("click", async () => {
  if (!currentHost || busy) return;
  busy = true;
  try {
    await send({ type: "toggleAllowlist", host: currentHost });
    await refresh();
  } finally {
    busy = false;
  }
});

refresh();
