async function refresh() {
  const el = document.getElementById("status");
  try {
    const res = await browser.runtime.sendMessage({ type: "getStatus" });
    if (res?.ok) {
      el.textContent = `Active · v${res.version} · Twitch protection on`;
    } else {
      el.textContent = "Extension loaded";
    }
  } catch {
    el.textContent = "Open on a page after enabling the extension";
  }
}
refresh();
