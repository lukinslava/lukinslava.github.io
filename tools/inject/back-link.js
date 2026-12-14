// Case pages: a "← Cases" link next to the logo in the fixed header, back to the Cases tab
// of the homepage (tools/case/index.html opens the tab from the #cases hash); in Russian
// (localStorage "lang", see i18n.js) it leads to the Russian homepage.
(() => {
  let ru = false;
  try { ru = localStorage.getItem("lang") === "ru"; } catch (e) {}
  const a = document.createElement("a");
  a.href = ru ? "/ru#cases" : "/#cases";
  a.className = "back-to-cases";
  a.textContent = ru ? "← Кейсы" : "← Cases";
  const css = document.createElement("style");
  css.textContent = `.back-to-cases{position:fixed;z-index:10;top:20px;left:72px;height:24px;line-height:24px;
    font:16px/24px "Helvetica Neue",Helvetica,Arial,sans-serif;color:#111;text-decoration:none;}
    .back-to-cases:hover{opacity:.6}`;
  document.head.append(css);
  document.body.append(a);
})();
