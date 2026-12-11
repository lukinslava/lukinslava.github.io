// Marks text blocks that span the page so case-style.css can narrow them to a centred
// reading column. Table cells and other side-by-side text stay as Framer laid them out.
// A data attribute, not a class: React rewrites className on re-render, not unknown attributes.
(() => {
  const mark = () => {
    for (const el of document.querySelectorAll('[data-framer-component-type="RichTextContainer"]')) {
      const parent = el.parentElement;
      // a table row lays text blocks side by side: leave those alone
      const ps = parent && getComputedStyle(parent);
      const row = ps && ((ps.display.includes("flex") && ps.flexDirection.startsWith("row")) || ps.display.includes("grid"));
      const wide = parent && !row && parent.getBoundingClientRect().width > 760;
      if (wide) el.setAttribute("data-cs-col", "");
      else el.removeAttribute("data-cs-col");
    }
  };
  // tables: a column of rows, each row laying two or more text blocks side by side
  const RT = '[data-framer-component-type="RichTextContainer"]';
  const isRow = (el) => {
    const st = getComputedStyle(el);
    return st.display.includes("flex") && st.flexDirection.startsWith("row") &&
      [...el.children].filter((c) => c.matches(RT)).length >= 2;
  };
  const tables = () => {
    const seen = new Set();
    for (const rt of document.querySelectorAll(RT)) {
      const row = rt.parentElement, table = row && row.parentElement;
      if (!table || seen.has(table) || !isRow(row)) continue;
      seen.add(table);
      const rows = [...table.children].filter(isRow);
      if (rows.length < 2) continue;
      table.setAttribute("data-cs-table", "");
      rows.forEach((r, i) => r.setAttribute(i === 0 ? "data-cs-thead" : "data-cs-tr", ""));
    }
    // side-by-side lists ("Before" / "After"): a row of columns, each a heading and several lines
    for (const el of document.querySelectorAll("div")) {
      if (el.hasAttribute("data-cs-cols") || el.children.length < 2) continue;
      const st = getComputedStyle(el);
      if (!(st.display.includes("flex") && st.flexDirection.startsWith("row"))) continue;
      const cols = [...el.children];
      if (cols.every((c) => c.querySelectorAll(RT).length >= 3 && !c.querySelector("img, video")) && !el.parentElement.closest("[data-cs-cols]")) {
        if (el.getBoundingClientRect().width > 760 || el.style.maxWidth) el.setAttribute("data-cs-cols", "");
      }
    }
    // numbered sub-headings written as a one-item list ("1. Sync Points: ...")
    for (const ol of document.querySelectorAll("ol.framer-text")) {
      const items = ol.querySelectorAll(":scope > li");
      if (items.length === 1 && items[0].textContent.length < 90) ol.setAttribute("data-cs-sub", "");
    }
  };
  const all = () => { mark(); tables(); };
  all();
  addEventListener("load", all);
  addEventListener("resize", all);
  setTimeout(all, 1000);
  setTimeout(all, 3000);
})();
