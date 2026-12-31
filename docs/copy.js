// コマンドの枠かボタンをクリックすると、中身をコピーする
(() => {
  const en = document.documentElement.lang === "en";
  const T = en ? ["Copy", "Copied", "Press Ctrl+C / ⌘C"] : ["コピー", "コピーしました", "Ctrl+C / ⌘C でコピー"];
  const select = el => { const s = getSelection(); s.removeAllRanges(); const r = document.createRange(); r.selectNodeContents(el); s.addRange(r); };
  async function copy(code) {
    try { await navigator.clipboard.writeText(code.textContent); return true; } catch {}
    // https でないページなどでは、選択してからコピーする
    select(code); const ok = document.execCommand("copy"); if (ok) getSelection().removeAllRanges(); return ok;
  }
  for (const pre of document.querySelectorAll("#install pre, #build pre")) {
    const box = document.createElement("div"), b = document.createElement("button"); let timer;
    box.className = "copy"; b.type = "button"; b.textContent = T[0]; b.setAttribute("aria-live", "polite");
    pre.replaceWith(box); box.append(pre, b);
    const run = async () => {
      const ok = await copy(pre.firstElementChild);
      b.textContent = ok ? T[1] : T[2]; b.classList.toggle("ok", ok);
      clearTimeout(timer); timer = setTimeout(() => { b.textContent = T[0]; b.classList.remove("ok"); }, 2000);
    };
    b.addEventListener("click", run);
    // 一部だけを選択しているときは、じゃましない
    pre.addEventListener("click", () => { if (getSelection().isCollapsed) run(); });
  }
})();
