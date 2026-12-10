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
  mark();
  addEventListener("load", mark);
  addEventListener("resize", mark);
  setTimeout(mark, 1000);
  setTimeout(mark, 3000);
})();
