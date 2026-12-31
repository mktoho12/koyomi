// アプリの画面と操作を、ブラウザ用に書き直したもの（Blood のプログラムそのものではない）
(() => {
  const el = document.getElementById("demo"); if (!el) return;
  const FIRST = 2022, LAST = 2099, D = 864e5;
  const en = document.documentElement.lang === "en";
  const W = en ? ["Su","Mo","Tu","We","Th","Fr","Sa"] : [..."日月火水木金土"], P = ["睦月","如月","弥生","卯月","皐月","水無月","文月","葉月","長月","神無月","霜月","師走"];
  const C = ["#f25f5c","#f49ac1","#ffb3c6","#f7a8d8","#8fd694","#9d8df1","#4cc9f0","#ffd166","#f4a259","#e07a3f","#d1603d","#9ad1f5"];
  const ME = ["January","February","March","April","May","June","July","August","September","October","November","December"];
  const ANIMAL = ["Rat","Ox","Tiger","Rabbit","Dragon","Snake","Horse","Sheep","Monkey","Rooster","Dog","Boar"];
  const HE = {"元日":"New Year's Day","成人の日":"Coming of Age Day","建国記念の日":"National Foundation Day","天皇誕生日":"Emperor's Birthday","春分の日":"Vernal Equinox Day","昭和の日":"Showa Day","憲法記念日":"Constitution Memorial Day","みどりの日":"Greenery Day","こどもの日":"Children's Day","海の日":"Marine Day","山の日":"Mountain Day","敬老の日":"Respect for the Aged Day","秋分の日":"Autumnal Equinox Day","スポーツの日":"Sports Day","文化の日":"Culture Day","勤労感謝の日":"Labor Thanksgiving Day","振替休日":"Substitute Holiday","国民の休日":"Citizens' Holiday"};
  const STEM = [["甲","きのえ"],["乙","きのと"],["丙","ひのえ"],["丁","ひのと"],["戊","つちのえ"],["己","つちのと"],["庚","かのえ"],["辛","かのと"],["壬","みずのえ"],["癸","みずのと"]];
  const BRANCH = [["子","ね"],["丑","うし"],["寅","とら"],["卯","う"],["辰","たつ"],["巳","み"],["午","うま"],["未","ひつじ"],["申","さる"],["酉","とり"],["戌","いぬ"],["亥","い"]];
  const DIGIT = ["█▀█|█ █|▀▀▀","▀█ | █ |▀▀▀","▀▀█|█▀▀|▀▀▀","▀▀█| ▀█|▀▀▀","█ █|▀▀█|  ▀","█▀▀|▀▀█|▀▀▀","█▀▀|█▀█|▀▀▀","▀▀█|  █|  ▀","█▀█|█▀█|▀▀▀","█▀█|▀▀█|▀▀▀"];
  const at = (y, m, d) => new Date(Date.UTC(y, m, d)), add = (d, n) => new Date(+d + n * D);
  const Y = d => d.getUTCFullYear(), ok = d => Y(d) >= FIRST && Y(d) <= LAST;
  const equinox = (y, base) => Math.floor((base + 242194 * (y - 1980)) / 1e6) - Math.floor((y - 1980) / 4);
  const named = d => {
    const k = (d.getUTCMonth() + 1) * 100 + d.getUTCDate(), nth = d.getUTCDay() === 1 ? Math.ceil(d.getUTCDate() / 7) : 0;
    const fixed = {101:"元日",211:"建国記念の日",223:"天皇誕生日",429:"昭和の日",503:"憲法記念日",504:"みどりの日",505:"こどもの日",811:"山の日",1103:"文化の日",1123:"勤労感謝の日"}[k];
    if (fixed) return fixed;
    if (k === 300 + equinox(Y(d), 20843100)) return "春分の日";
    if (k === 900 + equinox(Y(d), 23248800)) return "秋分の日";
    return {"1-2":"成人の日","7-3":"海の日","9-3":"敬老の日","10-2":"スポーツの日"}[`${d.getUTCMonth() + 1}-${nth}`] || "";
  };
  const holiday = d => {
    const n = named(d); if (n) return n;
    for (let p = add(d, -1); named(p); p = add(p, -1)) if (p.getUTCDay() === 0) return "振替休日";
    return named(add(d, -1)) && named(add(d, 1)) ? "国民の休日" : "";
  };
  const now = new Date(), today = at(now.getFullYear(), now.getMonth(), now.getDate());
  const forecast = d => /^(春分|秋分)の日$/.test(named(d)) && Y(d) > Y(today) + (today.getUTCMonth() >= 1 ? 1 : 0);
  let sel = ok(today) ? today : at(LAST, 0, 1), zoom = false;
  const small = matchMedia("(max-width:760px)");
  const go = d => { if (ok(d)) sel = d; };
  const month = n => { const y = Y(sel), m = sel.getUTCMonth() + n; go(at(y, m, Math.min(sel.getUTCDate(), at(y, m + 1, 0).getUTCDate()))); };
  const label = d => en ? `${ME[d.getUTCMonth()].slice(0, 3)} ${d.getUTCDate()}` : `${d.getUTCMonth() + 1}月${d.getUTCDate()}日`;
  const hname = h => en ? HE[h] || h : h, days = n => `${n} day${n === 1 ? "" : "s"}`;
  const digits = y => [0, 1, 2].map(r => [...String(y)].map(c => DIGIT[c].split("|")[r]).join(" ")).map((l, r) => [...l].map((c, x) => c === " " ? "" : `<rect x="${x}" y="${r * 2}" width="1.02" height="${c === "█" ? 2.02 : 1.02}" fill="${["#ff8a5c","#f9aa5a","#f4c95d"][r]}"/>`).join("")).join("");
  function draw() {
    const y = Y(sel), z = y - 4, n = Math.round((today - at(y, 0, 1)) / D), rest = Math.round((at(y + 1, 0, 1) - today) / D) - 1, diff = Math.round((sel - today) / D);
    el.classList.toggle("zoom", zoom || small.matches);
    el.querySelector(".hd svg").innerHTML = digits(y);
    el.querySelector(".hd div").innerHTML = en
      ? `<b>Reiwa ${y - 2018} &nbsp;Year of the ${ANIMAL[z % 12]} &nbsp;Holidays: Japan</b>` + (Y(today) === y ? `<i>${n < 7 ? "Happy New Year!" : "Today is " + label(today)}</i><small>Day ${n + 1} / ${days(rest)} left</small>` : `<small>Today is ${label(today)}, ${Y(today)}</small>`)
      : `<b>${y}年　令和${y - 2018}年　${STEM[z % 10][0]}${BRANCH[z % 12][0]}（${STEM[z % 10][1]}${BRANCH[z % 12][1]}）</b>` +
      (Y(today) === y ? `<i>${n < 7 ? "あけましておめでとうございます" : "きょうは " + label(today)}</i><small>今年の ${n + 1} 日目 / 残り ${rest} 日</small>` : `<small>きょうは ${Y(today)}年${label(today)}</small>`);
    el.querySelector(".months").innerHTML = P.map((p, m) => {
      let g = W.map((w, i) => `<span class="w ${i ? i === 6 ? "b" : "" : "r"}">${w}</span>`).join("") + "<span></span>".repeat(at(y, m, 1).getUTCDay());
      for (let d = at(y, m, 1); d.getUTCMonth() === m; d = add(d, 1)) {
        const w = d.getUTCDay(), h = holiday(d);
        const c = +d === +sel ? "s" : +d === +today ? "t" : (h ? "h r" : w === 0 ? "r" : w === 6 ? "b" : "");
        g += `<span class="${c}" data-d="${+d}">${d.getUTCDate()}${h ? `<em>${hname(h)}</em>` : ""}</span>`;
      }
      return `<div class="m${m === sel.getUTCMonth() ? " on" : ""}" data-m="${m}" style="--c:${C[m]}"><h4><b>${en ? ME[m] : m + 1 + "月"}</b> ${en ? "" : p}</h4><div class="g">${g}</div></div>`;
    }).join("");
    const h = holiday(sel);
    const day = en ? `${["Sun","Mon","Tue","Wed","Thu","Fri","Sat"][sel.getUTCDay()]}, ${label(sel)}` : `${label(sel)}（${W[sel.getUTCDay()]}）`;
    const away = en ? (diff === 0 ? "today" : diff > 0 ? `in ${days(diff)}` : `${days(-diff)} ago`) : (diff === 0 ? "今日" : diff > 0 ? `あと ${diff} 日` : `${-diff} 日前`);
    el.querySelector(".ft").innerHTML = `<b>${day}</b>${h ? `<strong>${hname(h)}${forecast(sel) ? (en ? " (estimate)" : "（予測）") : ""}</strong>` : ""}<span>${away}</span>`;
  }
  const act = { ArrowLeft: () => go(add(sel, -1)), ArrowRight: () => go(add(sel, 1)), ArrowUp: () => go(add(sel, -7)), ArrowDown: () => go(add(sel, 7)), n: () => month(1), p: () => month(-1), N: () => month(12), P: () => month(-12), t: () => go(today), Enter: () => { zoom = !zoom; } };
  Object.assign(act, { h: act.ArrowLeft, l: act.ArrowRight, k: act.ArrowUp, j: act.ArrowDown, PageDown: act.n, PageUp: act.p, " ": act.Enter });
  el.addEventListener("keydown", e => {
    if (e.ctrlKey || e.metaKey || e.altKey || !Object.hasOwn(act, e.key) || (/^(Enter| )$/.test(e.key) && e.target !== el)) return;
    e.preventDefault(); act[e.key](); draw();
  });
  el.addEventListener("click", e => {
    const b = e.target.closest("button"), d = e.target.closest("[data-d]"), m = e.target.closest("[data-m]");
    if (b) act[b.dataset.k](); else if (d) sel = new Date(+d.dataset.d); else if (m && !el.classList.contains("zoom")) sel = at(Y(sel), +m.dataset.m, 1); else return;
    draw();
  });
  small.addEventListener("change", draw); draw();
  window.koyomiHoliday = (y, m, d) => holiday(at(y, m - 1, d));
})();
