window.TwitchShieldDOM = {
  hide(el, mark = "data-ts-hidden") {
    if (!el || el.nodeType !== 1) return;
    try {
      el.style.setProperty("display", "none", "important");
      el.style.setProperty("visibility", "hidden", "important");
      el.style.setProperty("pointer-events", "none", "important");
      el.setAttribute(mark, "1");
    } catch (_) {}
  },
  queryAll(selectors) {
    const out = [];
    for (const sel of selectors) {
      try {
        document.querySelectorAll(sel).forEach((n) => out.push(n));
      } catch (_) {}
    }
    return out;
  },
  observe(callback, root = document.documentElement) {
    let scheduled = false;
    const run = () => {
      scheduled = false;
      try {
        callback();
      } catch (_) {}
    };
    const mo = new MutationObserver(() => {
      if (scheduled) return;
      scheduled = true;
      requestAnimationFrame(run);
    });
    if (root) mo.observe(root, { childList: true, subtree: true });
    return mo;
  }
};
