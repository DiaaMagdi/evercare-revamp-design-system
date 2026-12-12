// CommonJS for npm bundlers and a classic script for local HTML files.
(function () {
  const active = new WeakMap();

  function init(root) {
    if (active.has(root)) return active.get(root);
    const controller = new AbortController();
    const { signal } = controller;
    const find = (id) => root.querySelector("#" + CSS.escape(id));

    for (const list of root.querySelectorAll('.tabs[role="tablist"]')) {
      const tabs = [...list.querySelectorAll(':scope > [role="tab"]')];
      function select(tab) {
        for (const item of tabs) {
          const selected = item === tab;
          item.setAttribute("aria-selected", String(selected));
          item.tabIndex = selected ? 0 : -1;
          const panel = find(item.getAttribute("aria-controls"));
          if (panel) panel.hidden = !selected;
        }
      }
      select(
        tabs.find((tab) => tab.getAttribute("aria-selected") === "true") ||
          tabs[0],
      );
      tabs.forEach((tab, index) => {
        tab.addEventListener("click", () => select(tab), { signal });
        tab.addEventListener(
          "keydown",
          (event) => {
            const step = getComputedStyle(list).direction === "rtl" ? -1 : 1;
            const target = new Map([
              ["Home", 0],
              ["End", tabs.length - 1],
              ["ArrowRight", index + step],
              ["ArrowLeft", index - step],
            ]).get(event.key);
            if (target === undefined) return;
            event.preventDefault();
            const next = tabs[(target + tabs.length) % tabs.length];
            select(next);
            next.focus();
          },
          { signal },
        );
      });
    }

    root.addEventListener(
      "click",
      (event) => {
        const trigger = event.target.closest("[data-ec-open], [data-ec-close]");
        if (!trigger || !root.contains(trigger)) return;
        if (trigger.hasAttribute("data-ec-close")) {
          trigger.closest("dialog")?.close();
          return;
        }
        const dialog = find(trigger.dataset.ecOpen);
        if (!dialog?.matches("dialog") || dialog.open) return;
        dialog.addEventListener("close", () => trigger.focus(), {
          once: true,
          signal,
        });
        dialog.showModal();
      },
      { signal },
    );

    function dispose() {
      controller.abort();
      active.delete(root);
    }
    active.set(root, dispose);
    return dispose;
  }
  if (typeof exports === "object") exports.init = init;
  else window.EvercareWeb = { init };
})();
