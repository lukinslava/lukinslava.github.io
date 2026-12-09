// Case pages: a "← Cases" link next to the logo in the fixed header, back to the Cases tab
// of the homepage (tools/case/index.html opens the tab from the #cases hash).
(() => {
  const a = document.createElement("a");
  a.href = "/#cases";
  a.className = "back-to-cases";
  a.textContent = "← Cases";
  const css = document.createElement("style");
  css.textContent = `.back-to-cases{position:fixed;z-index:10;top:20px;left:72px;height:24px;line-height:24px;
    font:16px/24px "Helvetica Neue",Helvetica,Arial,sans-serif;color:#111;text-decoration:none;}
    .back-to-cases:hover{opacity:.6}`;
  document.head.append(css);
  document.body.append(a);
})();
