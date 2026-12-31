// コマンドの枠かボタンをクリックすると、中身をコピーする
(() => {
  const en = document.documentElement.lang === "en";
  const T = en ? ["Copy", "Copied", "Press Ctrl+C / ⌘C"] : ["コピー", "コピーしました", "Ctrl+C / ⌘C でコピー"];
  const svg = d => `<svg viewBox="0 0 24 24" aria-hidden="true">${d}</svg>`;
  const COPY = svg('<rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15H4a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v1"/>'), DONE = svg('<path d="M4 12.5l5.5 5.5L20 7"/>');
  const select = el => { const s = getSelection(); s.removeAllRanges(); const r = document.createRange(); r.selectNodeContents(el); s.addRange(r); };
  async function copy(code) {
    try { await navigator.clipboard.writeText(code.textContent); return true; } catch {}
    // https でないページなどでは、選択してからコピーする
    select(code); const ok = document.execCommand("copy"); if (ok) getSelection().removeAllRanges(); return ok;
  }
  for (const pre of document.querySelectorAll("#install pre, #build pre")) {
    const box = document.createElement("div"), b = document.createElement("button"); let timer;
    box.className = "copy"; b.type = "button"; b.setAttribute("aria-live", "polite");
    const show = (icon, label) => { b.innerHTML = icon; b.title = label; b.setAttribute("aria-label", label); };
    show(COPY, T[0]);
    pre.replaceWith(box); box.append(pre, b);
    const run = async () => {
      const ok = await copy(pre.firstElementChild);
      show(ok ? DONE : COPY, ok ? T[1] : T[2]);
      clearTimeout(timer); timer = setTimeout(() => show(COPY, T[0]), 2000);
    };
    b.addEventListener("click", run);
    // 一部だけを選択しているときは、じゃましない
    pre.addEventListener("click", () => { if (getSelection().isCollapsed) run(); });
  }
})();
