/* TwitchShield background — non-persistent friendly */

browser.runtime.onInstalled.addListener(() => {
  console.log("[TwitchShield] installed");
});

browser.runtime.onMessage.addListener((message, _sender, sendResponse) => {
  if (message?.type === "ping") {
    sendResponse({ ok: true, name: "TwitchShield" });
    return true;
  }
  if (message?.type === "getStatus") {
    sendResponse({
      ok: true,
      version: browser.runtime.getManifest().version,
      twitchProtection: true,
      dnr: true
    });
    return true;
  }
  return false;
});
